# 05. Запуск нового сайта с нуля — пошаговый walkthrough

Это главный практический файл. Он описывает **полный цикл** создания нового клиентского сайта от момента, когда клиент только прислал бриф, до момента, когда сайт работает на production-домене.

Типовой цикл — 1–4 недели в зависимости от объёма.

---

## 0. Что вы получаете от клиента на входе

**Обязательный минимум:**
- Идея и ниша проекта ("сайт-визитка для X в Y").
- Домен (либо уже купленный, либо мы покупаем от имени клиента).
- Email для приёма заявок (куда форма будет отправлять).
- Контакты клиента в мессенджере для быстрых согласований.

**Желательно:**
- Брендовые цвета / логотип (если нет — согласуем, что мы делаем сами).
- 3–5 конкурентов, чьим дизайном клиент вдохновляется (дают возможность запустить Gate 2.5).
- 3–5 SERP-конкурентов (реальные ранжирующиеся домены).
- Список услуг / разделов (хотя бы черновой).

**Credentials (выдаёт клиент или студия):**
- Доступ к domain-регистратору (для смены NS на Cloudflare).
- Доступ к Cloudflare-аккаунту клиента (или создаём новый).
- GitHub token от студии с правами на создание приватного репо в орг клиента.

---

## 1. Создание папки проекта

Выберите короткое, стабильное имя папки — обычно домен без TLD.

```bash
cd "C:\Users\{user}\.claude\seomachine\"
mkdir <project-slug>
cd <project-slug>
```

Пример: `cd seomachine && mkdir acme-legal && cd acme-legal`.

---

## 2. Запуск Claude Code в папке проекта

```bash
claude
```

Это откроет интерактивную сессию Claude Code с рабочей директорией = папке проекта.

**В сессии скажите одну из фраз:**
- "создай CLAUDE.md, перелинкуй с universal-rules-pbn"
- "подключи универсальные правила"
- "это новый проект, подтяни правила"
- "создай мастер-файл"

Claude:
- Скопирует `universal-rules-pbn\templates\CLAUDE-template.md` → `{project}/CLAUDE.md`, подставив имя папки в `{PROJECT_NAME}`.
- Скопирует `universal-rules-pbn\templates\master-template.md` → `{project}/master.md`.
- **НЕ копирует** саму папку `universal-rules-pbn\` в проект (она подключается через `@import`).

Проверьте, что в `CLAUDE.md` есть блок:
```markdown
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-PAGE-CREATION-PIPELINE.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-SUPERPOWERS.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\NEW-SITE-CHECKLIST.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-WEBSITE-CLONER.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-DEEP-RESEARCH.md
```

---

## 3. Заполнение `master.md §Client Brief`

Откройте `master.md` в редакторе. В секции `## Client brief` заполните все поля:

```markdown
## Client brief

- **Domain:**            <project-slug>.com
- **Industry / niche:**  <одна короткая фраза о нише>
- **Primary jurisdiction:** <страна или регион, где работают услуги>
- **Audience:**          <1 строка о целевой аудитории>
- **Core offering:**     <что продаём / за что платят>
- **Languages:**         <en / en+de / …>
- **Brandbook provided:** <yes / no / partial>
- **Client design direction:** <одна фраза>
- **Sister brands / brand silence rules:** <список доменов, которые нельзя упоминать, или "none">
- **Commercial rules:** <no prices / no phone / single email / …>
```

Этот блок — **единственный источник правды** по брифу клиента на весь проект.

---

## 4. Заполнение `master.md §Competitors`

**Формат** — фиксированный, его читает клонер на Gate 2.5:

```markdown
## Competitors

- https://competitor-one.com/ [design-reference] — клиент указал как референс
- https://competitor-one.com/services/ [design-reference]
- https://competitor-one.com/about/ [design-reference]
- https://competitor-one.com/blog/ [design-reference]
- https://competitor-one.com/contact/ [design-reference]
- https://competitor-two.com/ [design-reference, serp-competitor]
- https://competitor-three.com/ [serp-competitor] — только SERP, не для дизайна
```

**Теги:**
- `[design-reference]` — источник для клонера, должно быть ≥2 hostname.
- `[serp-competitor]` — SERP-конкурент, идёт в `COMPETITORS.md`, клонером не трогается.
- Один URL может иметь оба тега.

**На каждого `[design-reference]` конкурента — 3–5 URL** (home + service + listing + contact + long-form). Если клиент дал только корневой URL — расширьте до 5 здесь же.

**Если клиент не дал конкурентов** — оставьте секцию пустой с комментарием:
```
<!-- none provided by client — cloner skipped, DESIGN.md from awesome-design-md only -->
```

---

## 5. Cloudflare: создание Pages-project

Каждый сайт = отдельный Cloudflare Pages project + отдельный API-токен.

### 5.1. Создать Pages project

```bash
wrangler pages project create <project-slug>
```

Имя должно совпадать с доменом (без TLD), латиница, кебаб-кейс.

### 5.2. Создать API Token для этого проекта

В Cloudflare Dashboard:
1. My Profile → API Tokens → Create Token.
2. Template: **"Edit Cloudflare Pages"**.
3. Account Resources: **этот аккаунт**.
4. Zone Resources: **All zones from this account**.
5. Для bootstrap-запуска (создание зоны, DNS, Email Routing) понадобятся расширенные права — см. `RULE-COMMON-PITFALLS.md §6`:
   - Account — Cloudflare Pages — Edit
   - Account — Zone — Edit
   - Zone — DNS — Edit
   - Zone — Email Routing Rules — Edit
   - Account — Email Routing Addresses — Edit
6. TTL: 90 дней.
7. Скопировать токен → сохранить в `master.md §Deployment`.

### 5.3. Зафиксировать credentials в `master.md §Deployment`

```markdown
## Deployment

- **Cloudflare project-name:**  <project-slug>
- **Cloudflare Account ID:**    <account-id-клиента>
- **Cloudflare API Token:**     <только-что-созданный-токен>
- **Pages.dev URL:**            <project-slug>.pages.dev
- **Custom domain:**            <project-slug>.com
- **GitHub repo:**              github.com/<org>/<repo-name>
- **GitHub branch:**            main
- **Deploy directory:**         output
- **Deploy command (manual):**

    CLOUDFLARE_API_TOKEN=<token> \
    CLOUDFLARE_ACCOUNT_ID=<account-id> \
    npx wrangler pages deploy output \
      --project-name=<project-slug> --branch=main
```

### 5.4. Также положить токен в локальный `.env` (gitignored)

```
CLOUDFLARE_API_TOKEN=<токен>
CLOUDFLARE_ACCOUNT_ID=<id>
```

---

## 6. GitHub: создание приватного репозитория

```bash
gh repo create <org>/<repo-name> --private --clone
cd <repo-name>
```

Если вы уже внутри папки проекта, используйте:
```bash
gh repo create <org>/<repo-name> --private --source=. --remote=origin
```

### 6.1. Установить секреты для Actions

```bash
gh secret set CLOUDFLARE_API_TOKEN --body '<токен-проекта>' --repo <org>/<repo-name>
gh secret set CLOUDFLARE_ACCOUNT_ID --body '<account-id>' --repo <org>/<repo-name>
```

Проверить:
```bash
gh secret list --repo <org>/<repo-name>
```

---

## 7. `.gitignore`, `.env.example`, первая структура

В сессии Claude Code скажите: **"Инициализируй проект как static HTML site, создай базовую структуру по RULE-PROJECT-INIT.md"**.

Claude:
- Создаст `package.json` с минимальными зависимостями (`cheerio`, `sharp`).
- Создаст `.gitignore` (node_modules, .env, .wrangler, dist, *.log).
- Создаст `.env.example` (шаблон без реальных ключей).
- Создаст папки: `output/`, `output/css/`, `output/assets/`, `partials/`, `scripts/`, `context/`, `drafts/`, `published/`, `research/`, `topics/`.
- Создаст каркасные файлы: `output/404.html`, `output/robots.txt`, `partials/header.html`, `partials/footer.html`, `partials/head-assets.html`, `partials/svg-sprite.html`.
- Создаст `output/css/tokens.css`, `output/css/base.css`, `output/css/components.css`, `output/css/pages.css` (пустые, но готовые под токены из `DESIGN.md`).
- Создаст `scripts/build-partials.js`, `scripts/add_schema.js`, `scripts/generate_sitemap.js`, `scripts/generate_redirects.js`, `scripts/seo-checklist-audit.js`.

### 7.1. GitHub Actions workflow

Файл `.github/workflows/deploy.yml` — создаст Claude по `NEW-SITE-CHECKLIST §3.1`. Типовой:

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
      - uses: cloudflare/wrangler-action@v3
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          command: pages deploy output --project-name=<project-slug> --branch=main
```

### 7.2. Первый коммит и push

```bash
git add -A
git commit -m "chore: initial project scaffold"
git push -u origin main
```

GitHub Actions запустится и **упадёт** — в `output/index.html` пока пусто. Это нормально, мы только что заложили каркас. Полноценный деплой произойдёт после написания первых страниц.

---

## 8. Gate 0 — Кластеризация

В сессии Claude Code:
- **"Начнём Gate 0 — kicker keyword research и кластеризацию по RULE-KEYWORD-CLUSTERING"**.

Claude применит `superpowers:brainstorming` — уточнит с вами: какие "якоря" (anchor queries) брать для SERP-collection, какой регион (country/language), какой объём kw-сета нужен.

Типовой workflow:
1. **DataForSEO SERP API** по 4–6 якорям → top-20 SERP → список доменов + seed keywords.
2. **DataForSEO Labs** — для каждого из 10 T1-конкурентов получить `ranked_keywords` и `relevant_pages`.
3. Отфильтровать 300–600 candidate keywords по порогу (volume ≥ 10 OR overlap ≥ 3).
4. Собрать SERP top-10 по каждому → кластеризация по overlap ≥ 5.
5. Построить `research/clusters/CLUSTERS.md` с колонками [cluster_id, primary kw, intent, page_type, url_slug, status].
6. Проверить пересечения с существующими доменами студии / сестринскими брендами клиента (если указаны в `master.md §Sister brands`).

**Gate 0 закрыт**, когда каждой будущей странице соответствует ровно одна строка в `CLUSTERS.md`.

Детально — `RULE-KEYWORD-CLUSTERING.md` + `RULE-COMPETITOR-ANALYSIS.md`.

---

## 9. Gate 1 — Research (три варианта)

### 9.1. Single-page research (одна страница)

Для отдельной страницы, которая не входит в массовый запуск:

1. В Claude Code: **"Собери research для страницы {slug} по RULE-PAGE-CREATION-PIPELINE Шаг 1"**.
2. Claude сделает WebFetch регулятора + закона + tax authority, выпишет статьи и цифры.
3. Результат — список URL + конкретные факты с цитатами.

### 9.2. Batch research (10+ страниц — типовой новый сайт)

Используем shared pipeline:

```bash
# Убедиться что DeerFlow поднят
curl http://localhost:2026/api/health
# Если упал — cd "C:\Users\{user}\.claude\seomachine\deer-flow-main" && make docker-start

# В клиентском проекте
python3 "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/scripts/deep-research/stage-a-manifest.py" > /tmp/briefs-manifest.tsv

# Meta-pages (about/contact/legal) без DeerFlow
python3 "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/scripts/deep-research/stage-a-meta-pages.py"

# v1 open-SERP — основной прогон
bash "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/scripts/deep-research/stage-a-batch.sh" slug1 slug2 slug3 ...

# Для упавших (rc=3) — v2 prescribed-peer
bash "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/scripts/deep-research/stage-a-batch-v2.sh" failed_slug1 failed_slug2
```

**Критичные детали:**
- **Строго sequential**, не параллельно (dev-mode DeerFlow падает на concurrent runs).
- Перед каждым call — `curl -X DELETE http://localhost:2026/api/memory` (иначе memory leak между run'ами).
- Expected: 100% coverage после v1 + v2. Типовое время: 5–10 мин/страница. 25 страниц ≈ 2–3 часа.

**Выход:** `research/deep/{slug}.md` — 400–800 слов structured content brief для каждой страницы.

Все детали — `RULE-DEEP-RESEARCH.md` §KNOWN BUGS и §BATCH SEO RESEARCH.

### 9.3. Wiki-first (если тема уже исследована)

Перед WebFetch всегда сначала проверяем общую базу знаний:

```bash
olw query "какой capital threshold для company X in jurisdiction Y" \
  --vault "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/knowledge-base"
```

Или читаем напрямую `knowledge-base/wiki/<Concept>.md`. Если тема покрыта — используем это как первичный контекст, всё равно верифицируем 1–2 ключевых цифры через WebFetch.

---

## 10. Gate 2 — Briefs

Для single-page — Claude пишет бриф вручную по шаблону.

Для batch — briefs создаются до Gate 1 (из Gate 0 clusters + seed-research). В ходе Gate 1 briefs **дополняются** результатами research. После Gate 1 briefs должны быть полностью заполнены:

- `drafts/briefs/{slug}.md` — по шаблону из `RULE-PAGE-CREATION-PIPELINE.md` Шаг 2.
- Все цифры / даты / статьи закона имеют cross-ref на `## Sources`.
- `Known unknowns` помечены.

---

## 11. Gate 2.5 — Design reconnaissance (параллельно с Gate 2)

Если клиент дал `[design-reference]` конкурентов:

### 11.1. Для каждого конкурента

```bash
# Создать scratch-копию cloner
cp -r "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/ai-website-cloner" \
      "C:/Users/{user}/.claude/seomachine/projects/{client}-harvest-competitorA"

cd "C:/Users/{user}/.claude/seomachine/projects/{client}-harvest-competitorA"
npm install
```

Запустить Claude Code в этой scratch-папке:
```bash
claude
```

Ввести:
```
/clone-website https://competitor-one.com/ https://competitor-one.com/services/ https://competitor-one.com/about/ https://competitor-one.com/blog/ https://competitor-one.com/contact/

ВАЖНО: Execute Phase 1–3 only. Do NOT proceed to Phase 4 (parallel builders) or Phase 5 (assembly). Goal is design extraction, not React implementation.
```

Дождаться окончания Phase 3 (15–25 мин на конкурента).

### 11.2. QA extraction артефактов

В scratch-папке проверить:
- `docs/research/DESIGN_TOKENS.md` — ≥8 цветов, ≥6 typography tier, ≥6 spacing, ≥3 radii
- `docs/research/COMPONENT_INVENTORY.md` — ≥8 компонентов
- `docs/research/LAYOUT_ARCHITECTURE.md` — grid system, max-width, ≥3 breakpoints
- `docs/design-references/*.png` — screenshots desktop + mobile

Если тонко — добавить URL (long-form article / contact) и перезапустить.

### 11.3. Harvest в клиентский проект

```bash
mkdir -p "<client-project>/drafts/design-harvest/competitorA/screenshots"

cp "scratch/docs/research/DESIGN_TOKENS.md"        "<client-project>/drafts/design-harvest/competitorA/tokens.md"
cp "scratch/docs/research/COMPONENT_INVENTORY.md"  "<client-project>/drafts/design-harvest/competitorA/components.md"
cp "scratch/docs/research/LAYOUT_ARCHITECTURE.md"  "<client-project>/drafts/design-harvest/competitorA/layout.md"
cp -r "scratch/docs/design-references/"            "<client-project>/drafts/design-harvest/competitorA/screenshots/"
```

**НЕ копируем** `public/images/` (IP конкурента) и `src/` (React код).

### 11.4. Повторить для B и C

Последовательно, не параллельно.

### 11.5. Удалить scratch

```bash
rm -rf "seomachine/projects/{client}-harvest-competitorA"
```

### 11.6. Synthesis → `DESIGN.md`

Вернуться в клиентский проект. В Claude Code:
- **"Собери единый DESIGN.md из drafts/design-harvest/ (всех competitor-профилей) + 2–3 inspiration из awesome-design-md/, минимум 3 источника, tokens в oklch, по RULE-DESIGN-MD и RULE-DESIGN-DIVERSITY"**.

Если проект **geo-anchored** (привязан к стране / региону / юрисдикции) — упомяните `RULE-THEMATIC-DESIGN`:
- **"также применить RULE-THEMATIC-DESIGN — flag palette страны <X> как --color-accent (interactive-only)"**.

Выход: `DESIGN.md` — палитра, типографика, spacing, radii, shadows, компоненты (header / hero / card / button / footer / form), hover-states, breakpoints, "Что NOT делать". 3000–8000 токенов.

Подробнее — [07-design-workflow.md](07-design-workflow.md).

---

## 12. Gate 3 — Массовая генерация структур (Stage B)

Когда все briefs готовы, запускаем параллельную генерацию структур.

В Claude Code:
- **"Запусти Stage B (структуры) для всех страниц из CLUSTERS.md через dispatching-parallel-agents, батчи 4–6"**.

Claude:
- Создаст `research/_subagent-context.md` из шаблона `universal-rules-pbn\templates\subagent-context-template.md` и заполнит project-specific инфу.
- Для каждой страницы dispatch'ит subagent с полным текстом промта `universal-rules-pbn\promts\Промт для разработки структуры страницы.md` + ссылкой на бриф + deep-research + CLUSTERS + facts-pack.
- Параллельно обрабатывает 4–6 страниц одновременно.
- Выход — `research/structures/{slug}.md` (400–900 строк каждый).

**QA после Stage B:**
- Все 13 элементов структуры присутствуют (проверить случайные 3 файла).
- Brand-silence rules соблюдены (`grep -r <sister-brand> research/structures/` — 0).
- `VERIFY` флаги посчитаны и зафиксированы как back-log для Gate 4.

Детально — `RULE-PAGE-CREATION-PIPELINE.md` Шаг 3 + `RULE-SUPERPOWERS.md`.

---

## 13. Gate 4 — Массовая вёрстка (Stage C)

В Claude Code:
- **"Запусти Stage C (контент + HTML) для всех страниц через dispatching-parallel-agents, батчи 2–3, template — content-subagent-prompt.md"**.

Каждый subagent получает:
- `_subagent-context.md` (общий)
- `research/briefs/{slug}.md` (единственный источник фактов)
- `research/structures/{slug}.md` (утверждённая структура)
- `research/deep/{slug}.md` (SERP-matched формулировки)
- `DESIGN.md` (для CSS-классов)
- partials проекта

Выход — production HTML в `output/{slug}/index.html` (или `public/{slug}/index.html`), 1500+ слов / 2500+ для YMYL.

**QA после Stage C (parent orchestrator):**
```bash
node scripts/build-partials.js
node scripts/add_schema.js
node scripts/generate_sitemap.js
node scripts/generate_redirects.js
node scripts/seo-checklist-audit.js
```

Если `seo-checklist-audit.js` падает (не 0 issues) — смотрите findings, правьте страницы, повторяйте до зелёного.

---

## 14. DNS, NS, email routing

Пока страницы пишутся (Stages A/B/C могут идти сутки на большом проекте), параллельно настраиваем инфраструктуру.

### 14.1. Добавить зону клиента в Cloudflare

Через Dashboard или API. При создании Cloudflare выдаст **2 имени nameserver** (например `adam.ns.cloudflare.com`, `indie.ns.cloudflare.com`) — эти значения **уникальны для каждой зоны**.

### 14.2. Клиент меняет NS у регистратора

Клиент заходит в свой регистратор домена (Namecheap / GoDaddy / REG.ru / и т.д.), в настройках DNS меняет NS на выданные Cloudflare. Propagation — от минут до 24 часов.

Зона Cloudflare переходит `pending` → `active`.

### 14.3. DNS-записи

В Cloudflare создаём:
- `CNAME` apex → `<project-slug>.pages.dev` (proxied)
- `CNAME` www → `<project-slug>.pages.dev` (proxied)
- (опционально) `CNAME` staging → для protected staging

### 14.4. Email Routing

Через Dashboard или API:
- Добавить destination: `info@<studio-email>` → подтвердить через email-верификацию.
- Добавить catch-all: `*@<project-domain>` → `info@<studio-email>`.

Теперь клиент получает на почту все письма, отправленные на любой `@<client-domain>`.

### 14.5. Resend domain verification

В Resend Dashboard → Domains → Add `<client-domain>`. Resend выдаст DKIM + MX (send) + SPF записи. Добавить их в Cloudflare DNS. Через 1–5 минут статус домена в Resend → `verified`.

Теперь форма может отправлять письма `from: info@<client-domain>` через Resend API.

Детально — `RULE-DEPLOYMENT.md` + `RULE-COMMON-PITFALLS.md §8 NS flow`.

---

## 15. Форма обратной связи

В Claude Code:
- **"Создай /api/contact Cloudflare Pages Function с Resend + Telegram + Turnstile + honeypot по RULE-FORMS"**.

Claude:
- Создаст `functions/api/contact.ts` с валидацией (zod-style), Turnstile verify, honeypot check, rate-limit через KV, Resend email + Telegram параллельно через `Promise.allSettled`.
- Обновит форму в `output/contact/index.html` — добавит Turnstile widget + privacy-link + honeypot поле `website_secondary` (display:none).

Env-переменные в Cloudflare Pages project settings:
```
RESEND_API_KEY=<project-key>
TELEGRAM_BOT_TOKEN=<project-bot>
TELEGRAM_CHAT_ID=<project-chat>
TURNSTILE_SECRET_KEY=<project-turnstile>
```

Публичный `TURNSTILE_SITE_KEY` прямо в HTML.

Тест: открыть страницу `/contact/` на preview → заполнить → submit → убедиться, что пришло на e-mail и в Telegram.

---

## 16. Первый production deploy

Обычный flow — работаем в ветке `dev`, мёржим в `main` через fast-forward:

```bash
git checkout -b dev
git add -A
git commit -m "feat(content): initial production pages"
git push -u origin dev

# После ревью
git checkout main
git merge --ff-only dev
git push origin main
```

GitHub Actions подхватит push в `main` и задеплоит на Cloudflare Pages.

Проверить:
```bash
gh run list --repo <org>/<repo-name> --limit 3
```

Или зайти в GitHub → Actions и посмотреть последний run.

---

## 17. Smoke-test production

После деплоя:

```bash
curl -I https://<project-domain>/
curl -I https://<project-domain>/sitemap.xml
curl -I https://<project-domain>/robots.txt
curl https://<project-domain>/contact/ -d '{"invalid":"json"}'  # должно дать 400
```

Проверить в браузере:
- Главная открывается, TLS валиден.
- Hero-картинка загружается, `fetchpriority="high"`.
- Навигация работает, мобильный бургер работает.
- Форма отправляется — пришло в почту и Telegram.
- `sitemap.xml` отдаёт `application/xml` с правильным списком URL.
- Открыть Google Rich Results Test → `https://search.google.com/test/rich-results` → всунуть URL страницы → schema валидна.

---

## 18. Post-launch — следующие шаги

### 18.1. Регистрация в GSC / Bing Webmaster Tools

- Google Search Console: добавить domain property, верифицировать через DNS TXT (Cloudflare).
- Bing Webmaster Tools: импорт из GSC.

### 18.2. Индексация

GSC → Sitemaps → submit `sitemap.xml`. Через 1–3 недели первые страницы появляются в SERP.

### 18.3. Пост-launch аудит

Раз в месяц — запускать:
- `SEO-CHECKLIST.md` — проверить 11 critical blockers per page.
- `seo_audit_checklist_drmax_2026.md` — полный T.E.E.A. аудит.
- `seo_competitor_analysis.py` — раз в квартал — gap-анализ против топ-3 конкурентов.

### 18.4. Content refresh

Если закон поменялся, данные устарели, или крупный SERP shift — запускаем Track 2 Content refresh (параллельные subagent'ы обновляют 20+ страниц).

### 18.5. Knowledge base update

Если в процессе проекта получили крупный research-корпус — положить в `knowledge-base/raw/<topic>/` и прогнать `olw run`. Следующий проект в той же нише получит готовый контекст.

---

## Финальный чеклист "сайт запущен"

- [ ] `CLAUDE.md` + `master.md` + `DESIGN.md` существуют и заполнены
- [ ] GitHub repo приватный, с рабочими Actions secrets
- [ ] Cloudflare Pages project, custom domain `active`, HTTPS работает
- [ ] Email Routing catch-all настроен, destination verified
- [ ] Resend domain verified, контрольная отправка успешна
- [ ] Все страницы из `CLUSTERS.md` написаны и задеплоены
- [ ] `seo-checklist-audit.js` возвращает 0 issues
- [ ] Schema валидна (Google Rich Results Test)
- [ ] Форма протестирована end-to-end
- [ ] GSC verified, sitemap submitted
- [ ] `master.md §Project status tracker` полностью зачеркнут

---

## Дальше

- Хотите понять глубже, как делается **одна страница** — [06-page-creation-deepdive.md](06-page-creation-deepdive.md).
- Детали про дизайн — [07-design-workflow.md](07-design-workflow.md).
- База знаний (olw) — [08-knowledge-base.md](08-knowledge-base.md).
- Deployment — [09-deployment.md](09-deployment.md).
- Когда что-то сломалось — [10-troubleshooting.md](10-troubleshooting.md).
