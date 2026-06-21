# CHECKLIST: LAUNCH
# Универсальный набор правил по созданию сайтов.
# Применяется ко всем проектам. Обновлено: 2026-04-29.

> **⚠️ Канонические дома (этот файл — исторический агрегат, контент сохранён для справки):**
> - **Технический деплой** (GitHub/Cloudflare/Actions, §1–2) → канон [NEW-SITE-CHECKLIST.md](NEW-SITE-CHECKLIST.md), исполняется скиллом **`/launch-site`**.
> - **Post-launch доводка** (формы/email/персонажи/SEO/автоматизация, §3–11) → канон [website-final-rules.md](website-final-rules.md), исполняется скиллом **`/finalize-site`**.
> - **Per-page SEO** → [SEO-CHECKLIST.md](SEO-CHECKLIST.md) / скилл **`/page-qa`**.
> При расхождениях правит канон, не этот файл.

> **Рекомендуемый стек:** статика на Cloudflare Pages (vanilla HTML/CSS/JS, либо 11ty / Astro + Tailwind).
> Для каждого проекта стек может отличаться — фиксируется в `master.md §Architecture`.
>
> **Связанные правила:** [NEW-SITE-CHECKLIST](NEW-SITE-CHECKLIST.md) (deploy mechanics) · [SEO-CHECKLIST](SEO-CHECKLIST.md) (per-page SEO) · [RULE-FORMS](RULE-FORMS.md) · [RULE-PERSONAS](RULE-PERSONAS.md) · [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) · [RULE-AUTOMATION](RULE-AUTOMATION.md)

---

## 1. Инфраструктура и архитектура

### ✅ НУЖНО

- **Один сайт = один GitHub (приватный repo) + один Cloudflare account.** Никогда не смешивать проекты.
- Все секреты (API ключи, токены, пароли) в **отдельном файле** (`.env` или `credentials.md`), добавленном в `.gitignore`. **Никогда не пушить на git.**
- DNS — Cloudflare, SSL — Full, Always HTTPS.
- 301-редирект `www` → без `www`.
- Кастомный домен через CNAME в Cloudflare Pages.
- Автопубликация по cron из GitHub: часть страниц публикуется сразу, часть — по расписанию (например, blog: 1 статья / неделю).
- После каждой пересборки — проверка ссылок + обновление `sitemap.xml`.

### ❌ НЕЛЬЗЯ

- Хранить ключи и токены в коде или публичных файлах.
- Один Cloudflare / GitHub account на несколько проектов.

---

## 2. Получение API-ключей (инструкция)

При старте каждого проекта создавать и документировать следующие доступы.

### Cloudflare — API Token (custom)

1. dash.cloudflare.com → **My Profile → API Tokens**.
2. **Create Token → Create Custom Token**.
3. Permissions:
   - **Account · Cloudflare Pages · Edit**
   - **Account · Workers KV Storage · Edit**
   - **Account · Workers Scripts · Edit**
   - **Account · Email Routing Addresses · Edit**
   - **Account · Turnstile · Edit**
   - **Zone · Zone · Read** (на конкретный домен)
   - **Zone · DNS · Edit**
   - **Zone · Email Routing Rules · Edit**
4. Account Resources: конкретный аккаунт. Zone Resources: конкретный домен.
5. **Continue to summary → Create Token**.
6. Скопировать — показывается один раз. Сохранить в `.env`.

> Cloudflare также имеет **Global API Key** (Profile → API Tokens). Не использовать без необходимости — даёт root-доступ ко всему аккаунту.

### GitHub — Personal Access Token (Classic)

1. GitHub → **Settings → Developer settings → Personal access tokens → Tokens (classic)**.
2. **Generate new token (classic)**.
3. Scopes: `repo` (полный доступ), `workflow` (для GitHub Actions).
4. Expiration: разумный срок (6-12 месяцев) или без срока, если стек короткий.
5. **Generate token** → скопировать.
6. Формат для git remote: `https://x-access-token:TOKEN@github.com/<owner>/<repo>.git`.

### Где хранить

`.env` (либо `credentials.md`) в корне проекта, файл в `.gitignore`. Шаблон:

```dotenv
# CREDENTIALS — gitignored, never commit

# Cloudflare
CLOUDFLARE_API_TOKEN=
CLOUDFLARE_ACCOUNT_ID=
CLOUDFLARE_ZONE_ID=

# GitHub
GITHUB_TOKEN=
GITHUB_OWNER=
GITHUB_REPO=

# Resend (forms)
RESEND_API_KEY=
RESEND_FROM=
RESEND_TO=

# Cloudflare Turnstile
TURNSTILE_SITE_KEY=
TURNSTILE_SECRET=

# Telegram (silent notification)
TG_BOT_TOKEN=
TG_CHAT_ID=
```

Реальные значения — только в `master.md §Deployment` каждого проекта (если они не секретны: account ID, zone ID, project name) и в `.env` (всё секретное).

---

## 3. Формы обратной связи

### ✅ НУЖНО

- Все формы отправляют через **Resend** — **один аккаунт Resend на один сайт** (не шарить между проектами).
- FROM `info@<домен>` (или `form@updates.<домен>` если нужен subdomain для DKIM) → TO `info@<домен>`, `reply_to` = email пользователя. Основной ящик пересылает дальше через catch-all (см. §4).
- **Параллельно** — silent notification в Telegram-бот. Бот и chat ID нигде на сайте не упоминаются.
- **Три слоя защиты — обязательно все три:**

**1. Honeypot** — скрытое поле, тихо сбрасывает ботов:
```html
<div style="position:absolute;left:-9999px" aria-hidden="true">
  <input type="text" name="_honey" tabindex="-1" autocomplete="off">
</div>
```

**2. Cloudflare Turnstile** — captcha для умных ботов:
```html
<div class="cf-turnstile" data-sitekey="YOUR_SITE_KEY"></div>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
```

**3. Rate-limit через Cloudflare KV** — 3 запроса / 10 минут / IP.

- Обработчик — Cloudflare Pages Function: `functions/api/contact.js`.
- Все ключи — только в Cloudflare Pages env vars (Settings → Environment Variables → Production).
- После успешной отправки — **303 redirect на `/thanks/`**.

**Что настроить в Cloudflare Dashboard перед запуском формы:**
- Turnstile widget: Security → Turnstile → Add site → site key + secret.
- KV namespace: Workers & Pages → KV → создать `<project>-rate-limit` → bind как `RATE_LIMIT` в Pages → Settings → Bindings.
- Pages env vars: `RESEND_API_KEY`, `TURNSTILE_SECRET`, `TG_BOT_TOKEN`, `TG_CHAT_ID`, `FORM_FROM`, `FORM_TO`.

### ❌ НЕЛЬЗЯ

- Показывать Telegram на сайте.
- Хранить API ключи в публичном коде.
- Один Resend account на все проекты.

---

## 4. Email и контакты

### ✅ НУЖНО

- Email сайта: `info@<домен>`.
- **Catch-all** на домене (Cloudflare Email Routing): любые `*@<домен>` пересылаются на основной ящик владельца.
- Основной публичный ящик `info@<домен>` пересылается на реальный inbox владельца, который **не отображается на сайте**.
- Email формат `name.surname@<домен>` для персональных карточек (если используется).

> Catch-all требует **верификации destination email** — Cloudflare шлёт письмо на ящик-получатель, нужен один клик по ссылке внутри.

---

## 5. Персонажи (представители компании)

### ✅ НУЖНО

- **Один офис / одна страна = один персонаж.**
- Имя/фамилия — реалистичные локально.
- Фото — **сгенерировать** (не реальное). См. [RULE-IMAGE-BRIEFS](RULE-IMAGE-BRIEFS.md) для брифа.
- Юрист/специалист, окончил местный профильный факультет.
- Опыт: **8-12 лет**, начинал стажёром в Big4.
- **Разнообразие внешности между персонажами**: разная одежда (поло / синяя рубашка без галстука / костюм в полоску / merino crewneck / blazer), разный пол, возраст, причёска. Кривые зубы / неидеальная укладка / лысеющий — живой человек, не модель.
- Фото: руки видны, смотрит в камеру.
- Фон: офис / переговорная / окно. **Без книг и дипломов на фоне.**

### ❌ НЕЛЬЗЯ

- Докторские степени, членство в адвокатских коллегиях, сертификаты — всё легко проверяется и опровергается.
- Все персонажи у окна в одинаковых костюмах.
- Книги, дипломы, награды на фоне.
- Реальная фотография с LinkedIn другого человека.

> Полный список запрещённых биографических утверждений — [RULE-PERSONAS §Universal forbidden](RULE-PERSONAS.md).

---

## 6. Дизайн

### ✅ НУЖНО

- Перед дизайном — изучить **топ-10 конкурентов** в SERP по основному ключу.
- **Много изображений** — сайт не должен быть текстовым полотном. Hero + inline на длинных страницах + персона/команда + thematic illustrations.
- **Готовые иконки** из библиотек (Lucide, Heroicons, Feather) — не рисовать свои.
- Полноценный **логотип** — не аббревиатуры/lettermark.
- Для country-themed проектов — **акцентные цвета** соответствующие стране (без полного флага в hero, см. [RULE-THEMATIC-DESIGN](RULE-THEMATIC-DESIGN.md)).
- Картинки тематические, соответствующие стране и услуге.
- Сжимать изображения перед публикацией (Sharp, Squoosh). Целевой размер по [RULE-IMAGES](RULE-IMAGES.md).
- Фото команды: **разные форматы и кадрирования**, как будто вырезали руками, не выровненная сетка.

### Референсы для дизайна (общие, не country-specific)

> Источник для [ai-website-cloner](https://github.com/JCodesMore/ai-website-cloner-template). Клонируем стили/верстку/композицию, потом меняем цвета и контент. **Pixel-perfect копия одного сайта запрещена** ([RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md)).

| Сайт | Что взять |
|------|-----------|
| https://www.vistra.com/ | Общий уровень качества — benchmark |
| https://www.advant-nctm.com/en/ | Дизайн юридической фирмы |
| https://www.hengeler.com/de/ | Европейский корпоративный стиль |
| https://www.findea.ch/uber-uns/team | Формат страницы команды — люди в разных форматах фото |
| https://mergerscorp.com/ | M&A / corporate sites |
| https://lawstrust.com/ | Юридический сервис |
| https://eternitylaw.com/ | Лицензионные и регуляторные услуги |
| https://rbswiss.com/en/ | Швейцарский корпоративный, лаконичный |
| https://accounting-zurich.com/ | Швейцарский бухгалтерский, хорошая главная |
| https://www.businessfabrik.ch/ag-mantel-kaufen | Готовые компании в Швейцарии |
| https://www.swisscompany.com/en/ | Регистрация компаний |

> Country-specific референсы хранятся в `master.md §Competitors` каждого проекта.

### ❌ НЕЛЬЗЯ

- Вертикальные цветные отбивки на каждой секции — шаблонно.
- Одинаковая сетка / бежевый фон / лого слева — везде одно и то же.
- Самостоятельно рисовать иконки.
- Делать сайты однотипными — каждый проект **должен иметь кардинально отличный визуал**.

---

## 7. SEO и техническая оптимизация

### ✅ ОБЯЗАТЕЛЬНО НА КАЖДОЙ СТРАНИЦЕ

- Уникальные **`<title>`** и **`<meta description>`**.
- **OG-теги:** `og:title`, `og:description`, `og:url`, `og:type`, `og:image`. `og:image` должен содержать одно из:
  - персонаж (фото эксперта),
  - флаг страны + логотип,
  - адрес сайта,
  - главная услуга.
- **Twitter Cards:** `twitter:card`, `twitter:title`, `twitter:description`, `twitter:image`.
- **Favicon set:** `favicon.svg`, `favicon.ico`, `apple-touch-icon.png` (180×180).
- **FAQ:** 10–15 вопросов и ответов по основным ключам (и для AI Overview / нулевая позиция).
- **Schema.org микроразметка:** под тип страницы (Organization / LegalService / Service / FAQPage / BreadcrumbList / Person / Article / ProfilePage). **Продумывать на этапе структуры, не после написания.**
- **Alt-тексты** на всех `<img>`.
- **Canonical** (`<link rel="canonical" href="https://<domain>/<path>/">` — self-referencing, trailing slash, https, без www).
- **301-редирект** `www` → без `www` (управляется на уровне Cloudflare Pages / DNS).
- **Перелинковка:** при публикации новой страницы — ссылки на неё со старых, и со новой на старые.
- **`sitemap.xml`** и **`robots.txt`** — обязательны.

### robots.txt — AI-боты разрешены

Default разрешает индексацию всем включая AI:

```
User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

Sitemap: https://<domain>/sitemap.xml
```

### Логика создания страниц (4 шага)

1. **Research** — официальные сайты регуляторов, законодательные базы, DataForSEO для ключей.
2. **Brief** (`drafts/briefs/<slug>.md`): реальные цифры, капитал, сроки, законы с датой, регулятор, налоговый режим, источники URL.
3. **Structure**: покрывает весь intent, закрывает EEAT, 10–15 FAQ, schema-карта продумана.
4. **HTML generation** — только после всех трёх.

> Подробно — [RULE-PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md).

---

## 8. Сбор семантики

### ✅ НУЖНО

- **Только DataForSEO** (https://dataforseo.com/) — единственный инструмент для сбора ключевых слов.
- Собирать **три базы:** keywords + search suggestions + People Also Ask.
- Семантику для **группы однотематических сайтов собирать один раз** и переиспользовать.
- DataForSEO **Labs API** — keyword ideas, keyword difficulty, конкурентный анализ.
- DataForSEO **SERP API** — анализ выдачи и конкурентов.
- DataForSEO **On-Page API** — техаудит.

### ❌ НЕЛЬЗЯ

- Использовать другие инструменты для сбора семантики (Ahrefs, SEMrush и т.д.) если не указано явно в `master.md` проекта.

---

## 9. Контент

### ✅ НУЖНО

- **Без воды** — только конкретные цифры, сроки, требования, законы с датами.
- EEAT-сигналы: реальные персонажи с историей, адреса, контакты, конкретный опыт.
- Язык: **английский**, если иное не указано в `master.md §Client brief`.
- Больше данных из официальных источников: сайты регуляторов, законодательные базы, налоговые администрации.

### ❌ НЕЛЬЗЯ

- Общие слова и «вода» без цифр.
- Дублировать контент между сайтами одной группы — **каннибализация**.
- Em-dashes (`—`) в prose — AI-generation tell. Использовать commas / colons / parentheses. En-dash (`-`) только в numeric ranges (`5-10 months`).

---

## 10. Услуги компании (orientation pool)

> Стандартный набор услуг для legal / corporate сайтов. Использовать как базис при построении IA и семантики проекта.

**Corporate Law and Company Administration**
- Incorporation of legal entities and establishment of new corporate structures
- Corporate amendments and modifications to constitutional documents
- Reorganizations and restructurings
- Liquidation procedures, including acting as official liquidator
- Sale and provision of ready-made (shelf) companies

**Tax Law and Accounting Services**
- Tax advisory and tax planning
- Bookkeeping and ongoing accounting support
- Preparation and filing of tax reports
- Preparation of tax rulings for local tax authorities
- Preparation of opening and liquidation balance sheets
- Restoration of accounting records

**Intellectual Property**
- Registration of trademarks and patents
- Litigation and dispute resolution, including domain disputes
- Enforcement and protection of IP rights
- Nominee holding of trademarks and official representation before patent offices

**Nominee and Administrative Services**
- Nominee directors
- Nominee shareholders
- Nominee trademark holders
- Official contact persons for regulators and patent authorities
- Local representative services where required by law

**Licensing, Financial Regulation, Crypto Services**
- Financial services licenses
- Crypto-asset service providers (CASP), exchange and payment services
- Cryptocurrency exchanges
- ICOs and token issuances
- Structuring, establishment, and administration of funds and trusts

> Финальный services catalogue для конкретного проекта — в `master.md §Services catalogue`.

---

## 11. Автоматизация публикации

### ✅ НУЖНО

- Блог и отложенные страницы публикуются **по cron из GitHub Actions** — без ручных команд.
- Стандартный темп блога: **1 статья / неделю** (cron `'0 9 * * <weekday>'`). Перенастраивается под проект.
- При публикации:
  - Скрипт перемещает файл из `blog/queue/` (или `drafts/guides/`) в `output/blog/`.
  - Запускается `scripts/add_schema.js`, `scripts/generate_sitemap.js`, `scripts/generate_redirects.js`.
  - Перелинковка обновляется (новая статья получает ссылки от старых, старые получают ссылку на новую).
  - **Commit-back в repo** (без этого следующий cron опубликует ту же статью повторно — см. [NEW-SITE-CHECKLIST §3.3](NEW-SITE-CHECKLIST.md)).
  - Wrangler deploy на Cloudflare Pages.
- Половина страниц публикуется сразу при первом deploy, половина — по расписанию.

### ❌ НЕЛЬЗЯ

- Cron workflow без шага commit-back — приведёт к повторной публикации той же статьи.
- Несогласованная ветка между `git push origin BRANCH` и `wrangler deploy --branch=BRANCH` — самая частая причина падения.

---

## Чеклист запуска нового сайта

### Инфраструктура

- [ ] Создан приватный GitHub repo
- [ ] Создан Cloudflare Pages project, привязан кастомный домен
- [ ] SSL Full, Always HTTPS, www → без www (301)
- [ ] `.env` (или `credentials.md`) создан, добавлен в `.gitignore`
- [ ] Получены и задокументированы: CF API Token (custom), GitHub PAT (`repo` + `workflow`)
- [ ] `master.md §Deployment` заполнен (account ID, zone ID, project-name, owner/repo, branch, deploy dir)

### Формы

- [ ] Resend account создан, API ключ в Pages env vars
- [ ] Cloudflare Turnstile widget: site key зашит в HTML, secret в Pages env vars
- [ ] KV namespace создан и привязан как `RATE_LIMIT`
- [ ] Pages function `functions/api/contact.js`: honeypot + Turnstile + rate-limit
- [ ] Telegram silent notification настроен (нигде на сайте не упоминается)
- [ ] Resend domain `<subdomain>.<domain>` верифицирован (DKIM/SPF/Return-Path в DNS)
- [ ] Redirect на `/thanks/` (303) после успешной отправки

### Email

- [ ] Cloudflare Email Routing включён на zone
- [ ] Destination address (реальный inbox владельца) **верифицирован** (клик в письме)
- [ ] Catch-all rule создан: `*@<домен>` → destination
- [ ] Основной адрес `info@<домен>` форвардится корректно

### Персонажи

- [ ] Имена реалистичные локально; фото сгенерированы (не LinkedIn)
- [ ] Нет докторских степеней, членств в коллегиях, сертификатов
- [ ] Diversity между персонажами выдержан (разная одежда / сеттинг / поза)
- [ ] Нет книг / дипломов / наград на фоне
- [ ] `PERSONAS.md` создан с topic mapping → cluster

### Дизайн

- [ ] Изучены топ-10 конкурентов в SERP
- [ ] Референсы выбраны из таблицы (§6) + country-specific из `master.md §Competitors`
- [ ] Логотип сделан (не аббревиатура)
- [ ] Иконки из готовой библиотеки (Lucide / Heroicons)
- [ ] Изображения сжаты (целевые размеры по RULE-IMAGES)
- [ ] Цвета соответствуют стране/теме (без полного флага)
- [ ] Сайт не текстовое полотно — много контентных изображений

### SEO

- [ ] Каждая страница: `<title>`, `<meta description>`, `<link rel="canonical">`
- [ ] Каждая страница: 5 OG-тегов + 4 Twitter-card тега
- [ ] Каждая страница: schema микроразметка, валидируется
- [ ] FAQ блок: 10–15 вопросов, JSON-LD синхронизирован с HTML
- [ ] Все `<img>` имеют `alt`, `width`, `height`
- [ ] Favicon set: `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`
- [ ] `output/sitemap.xml` сгенерирован и содержит все pages
- [ ] `output/robots.txt` создан, AI-боты разрешены
- [ ] Перелинковка между pillar и support pages
- [ ] Семантика собрана через DataForSEO (keywords + suggestions + PAA)

### Публикация

- [ ] GitHub Actions `deploy.yml` создан (deploy on push to main)
- [ ] GitHub Secrets `CLOUDFLARE_API_TOKEN` и `CLOUDFLARE_ACCOUNT_ID` установлены
- [ ] Manual deploy через `wrangler pages deploy` прошёл
- [ ] Auto-publish workflow (если используется blog) создан с обязательным commit-back шагом
- [ ] Cron расписание соответствует политике проекта (стандарт: 1 статья / неделю)
- [ ] Смок-тест после первого Actions деплоя: все sitemap URLs возвращают 200 на боевом домене

### Pre-launch QA

- [ ] Форма реально отправляет письмо на destination + Telegram alert приходит
- [ ] Custom domain отдаёт 200 с боевым SSL (Google CA / CF)
- [ ] Все 4 OWASP-критичных места в форме закрыты (honeypot / captcha / rate-limit / sanitisation)
- [ ] Privacy policy + Terms страницы существуют (footer не linkчит на 404)
- [ ] Нет упоминаний других проектов / sister-brands в HTML

---

*Этот файл — обязательный канонический чеклист для запуска любого сайта. Хранить read-only в `universal-rules-pbn/`. Не дублировать в проекты — ссылаться через @import в CLAUDE.md.*
