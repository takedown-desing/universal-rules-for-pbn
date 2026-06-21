# 09. Деплой: Cloudflare Pages + GitHub Actions

Каноническое правило — `RULE-DEPLOYMENT.md` + `RULE-AUTOMATION.md` + `RULE-COMMON-PITFALLS.md` §6–8 + `NEW-SITE-CHECKLIST.md` §1–3.

Этот файл — объяснение "что происходит от `git push` до live URL" для нового сотрудника.

---

## Архитектура деплоя

```
  Ваш Git Bash                 GitHub                  Cloudflare
  ────────────                  ──────                  ──────────
  git push origin main   →   GitHub Repo         
                               │
                               ▼
                          GitHub Actions
                               │
                               │  (secrets:
                               │   CLOUDFLARE_API_TOKEN
                               │   CLOUDFLARE_ACCOUNT_ID)
                               │
                               │  npx wrangler pages deploy output
                               │  --project-name=<proj>
                               │  --branch=main
                               ▼
                                           Cloudflare Pages
                                                 │
                                                 │  (build step нет для pure HTML)
                                                 │  (deploy = upload всех файлов из output/)
                                                 │
                                                 ▼
                                        <proj>.pages.dev    (автоматический URL)
                                                 │
                                                 │  Custom domain mapping
                                                 ▼
                                         <client-domain>.com  (production)
```

Ключевой момент: **Cloudflare Pages не билдит ничего** для pure HTML проектов. Всё что надо — уже собрано в `output/`. CF просто заливает файлы + включает свой CDN.

---

## Что готовит каждый push

Порядок запуска скриптов (в `package.json` собран в одну команду `npm run deploy`):

```bash
node scripts/build-partials.js        # 1. inline partials (header/footer/sprite) в каждый HTML
node scripts/add_schema.js            # 2. inject JSON-LD @graph в <head>
node scripts/generate_sitemap.js      # 3. rebuild output/sitemap.xml
node scripts/generate_redirects.js    # 4. rebuild output/_redirects
node scripts/seo-checklist-audit.js   # 5. pre-deploy gate — 11 critical + cross-file drift
npx wrangler pages deploy output \     # 6. upload to CF Pages
  --project-name=$CF_PROJECT --branch=main
```

**Никогда не skip'ать и не reorder.** Без `build-partials.js` в прод уйдут устаревшие header/footer. Без `seo-checklist-audit.js` незаметно просочится битая page.

Детали — `RULE-AUTOMATION.md` §Canonical Deploy Pipeline.

---

## Что делает каждый скрипт

### 0. `build-partials.js` — shared HTML fragments

Читает `partials/*.html` (header, footer, svg-sprite, head-assets) → inline в каждую production HTML-страницу между парами маркеров:

```html
<!-- partial:header -->
<!-- ... текущий header inline ... -->
<!-- /partial:header -->
```

Каждый запуск — idempotent. Меняешь `partials/header.html` → следующий `build-partials.js` обновит header во всех страницах.

### 1. `add_schema.js` — JSON-LD

Через `cheerio` парсит каждый HTML, определяет тип страницы (homepage / service / blog / FAQ / contact), генерит соответствующий schema (`Organization`, `Service`, `Article`, `FAQPage`), inject'ит в `<head>` как `<script type="application/ld+json">`.

### 2. `generate_sitemap.js`

Рекурсивно сканирует `output/` на `index.html` файлы, строит `output/sitemap.xml` с `<loc>`, `<lastmod>`, `<changefreq>`, `<priority>`. Homepage priority=1.0, services=0.9, blog=0.6, legal=excluded.

### 3. `generate_redirects.js`

Строит `output/_redirects`. Начинается с `www → apex`, `http → https`, `trailing slash`. Добавляет custom redirects из `redirect-map.json` (если есть).

### 4. `seo-checklist-audit.js` — **Pre-deploy gate**

Критичный скрипт. На каждую HTML-страницу проверяет:
- ровно 1 canonical + ровно 1 `<h1>`
- title 50–60ch, meta description 140–160ch
- `<img>` с alt + width + height
- external links с `rel="nofollow noopener"`
- FAQPage JSON-LD question count == HTML `<details class="faq">` count
- Organization schema с обязательными полями
- НЕТ inline `<style>`
- НЕТ inline `style="..."` attrs
- НЕТ inline `<script>` (кроме JSON-LD)
- НЕТ em-dashes в body content

Cross-file: hash каждой partial marker region — fail если >1 варианта одного partial'a в разных страницах (означает, что `build-partials.js` не отработал где-то).

**Exit code != 0 если хоть одна проблема.** GitHub Actions падает, деплой не происходит.

### 5. `wrangler pages deploy`

Uploads `output/*` на Cloudflare Pages под `--project-name` в `--branch` (main / dev / preview). Возвращает URL: `<project>.pages.dev` (если production) или `<hash>.<project>.pages.dev` (если preview).

---

## GitHub Actions workflow

Типовой `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Cloudflare Pages
on:
  push:
    branches: [main]
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npm run deploy
        env:
          CLOUDFLARE_API_TOKEN: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          CLOUDFLARE_ACCOUNT_ID: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          CF_PROJECT: <project-slug>
```

Где `npm run deploy` — это скрипт из `package.json`:
```json
{
  "scripts": {
    "deploy": "node scripts/build-partials.js && node scripts/add_schema.js && node scripts/generate_sitemap.js && node scripts/generate_redirects.js && node scripts/seo-checklist-audit.js && wrangler pages deploy output --project-name=$CF_PROJECT --branch=main"
  }
}
```

Отдельный workflow для cron-публикации гайдов (если есть scheduled contents) — детали в `NEW-SITE-CHECKLIST.md §3.3`.

---

## Cloudflare Secrets

Каждый сайт = **свой Cloudflare API Token**. Не переиспользуем между проектами.

### Для bootstrap (создание зоны, DNS, Email Routing)

Расширенный токен со scopes:
- Account — Cloudflare Pages — Edit
- Account — Zone — Edit
- Zone — DNS — Edit
- Zone — Email Routing Rules — Edit
- Account — Email Routing Addresses — Edit
- Zone Resources: All zones

После bootstrap — **ротируем на минимальный Pages-only токен для CI**.

### Для GitHub Actions CI

Минимальный scope:
- Account — Cloudflare Pages — Edit
- Account Resources: этот аккаунт

Установка:
```bash
gh secret set CLOUDFLARE_API_TOKEN --body '<minimal-token>' --repo <org>/<repo>
gh secret set CLOUDFLARE_ACCOUNT_ID --body '<account-id>' --repo <org>/<repo>
```

Проверить: `gh secret list --repo <org>/<repo>`.

---

## DNS + NS flow (новый домен)

**Порядок критичен.** Нарушение — Pages custom domain застрянет в `initializing` навсегда.

1. **Создать зону** в CF account (нужен Account-level Zone:Edit в токене).
2. **Прочитать nameserver-пару**, которую CF выдал для этой зоны (уникальна per-zone).
3. **Клиент меняет NS** у registrar (Namecheap / GoDaddy / REG.ru / и т.д.) на выданные CF пары.
4. **Ждём propagation** (минуты — 24 часа).
5. Зона `pending` → **`active`**.
6. Pages custom domain `initializing` → **`active`** + TLS certificate issued автоматически.

**Не пропускать шаг 2→3.** NS — уникальные.

Детали — `RULE-COMMON-PITFALLS.md §8`.

---

## Email Routing

В CF Dashboard → Email → Email Routing:

1. **Destination addresses** → Add destination → `info@<studio-email>`.
2. Дождаться email-верификации (человек должен нажать ссылку).
3. **Routing rules** → Add catch-all → destination = verified `info@<studio-email>`.
4. Теперь все `*@<client-domain>` летят на `info@<studio-email>`.

**Verification не bypass'ится через API** — человек обязан кликнуть ссылку. Планируйте момент, когда у оператора destination-ящика есть доступ.

---

## Resend domain verification (для формы)

В Resend Dashboard:

1. Domains → Add `<client-domain>`.
2. Resend выдаст 3 записи:
   - DKIM (`resend._domainkey`)
   - MX (`send.<client-domain>`)
   - SPF (`send.<client-domain>` TXT)
3. Добавить все три в Cloudflare DNS для зоны клиента.
4. Resend → Verify → статус `verified` обычно через 1–5 минут.
5. Контрольная отправка:
   ```bash
   curl -X POST 'https://api.resend.com/emails' \
     -H 'Authorization: Bearer <RESEND_API_KEY>' \
     -H 'Content-Type: application/json' \
     -d '{
       "from": "info@<client-domain>",
       "to": "<studio-email>",
       "subject": "Deploy test",
       "text": "Domain verified OK"
     }'
   ```
   → ожидаем `id` + `last_event: delivered` в dashboard.

Теперь `functions/api/contact.ts` может отправлять письма `from: info@<client-domain>`.

---

## Откат (rollback)

Cloudflare Pages сохраняет историю деплоев.

```
CF Dashboard → Pages → <project> → Deployments
→ Найти нужный предыдущий deployment
→ Rollback to this deploy
```

**Никогда не удаляем старые deployments вручную** — они нужны для rollback.

---

## Pre-deploy чеклист (ручной, перед первым production deploy)

Из `RULE-DEPLOYMENT.md` + `SEO-CHECKLIST.md` блоки 1–11:

- [ ] Все HTML valid (no broken tags)
- [ ] Все internal links не битые (нет 404)
- [ ] `sitemap.xml` актуален
- [ ] `_redirects` актуален
- [ ] `robots.txt` корректен
- [ ] `404.html` стилизован и информативен
- [ ] Все images optimized (<200 KB)
- [ ] Формы протестированы (Turnstile, honeypot, reply)
- [ ] Schema валидна (Google Rich Results Test)
- [ ] OG tags на всех страницах
- [ ] Favicon set complete
- [ ] `grep -c '—' output/**/*.html` == 0

---

## Staging (protected preview)

Иногда нужен protected preview для client review до production push.

Типовая настройка:
- Subdomain `staging.<client-domain>` → CNAME → `<project>.pages.dev`
- `functions/_middleware.ts` даёт `401` на staging host + `X-Robots-Tag: noindex`
- Basic auth credentials в env-variables Pages project (preview scope)
- После client approval → `git merge --ff-only dev` → main → production

---

## NEVER

- **Никогда** не комми́тим `.env` или credentials.
- **Никогда** не пушим `--force` в production branch.
- **Никогда** не переиспользуем Cloudflare API Token между проектами.
- **Никогда** не деплоим без `seo-checklist-audit.js` green.
- **Никогда** не деплоим без `sitemap.xml` и `404.html`.
- **Никогда** не редактируем `sitemap.xml` вручную — всегда regenerate.
- **Никогда** не кладём `<script>` с executable JS внутри `<head>` без `async`/`defer`.

---

## Дальше

- [10-troubleshooting.md](10-troubleshooting.md) — типовые ошибки деплоя и фиксы.
- [12-daily-checklist.md](12-daily-checklist.md) — рутинные проверки.
