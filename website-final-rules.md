**Навигация:** [← README](./README.md) | **Phase 4: Post-launch** | Выполнять после деплоя сайта на домен
**Канон post-launch доводки.** Этот файл — источник истины для скилла **`/finalize-site`**. Пересекается с [CHECKLIST-LAUNCH.md](./CHECKLIST-LAUNCH.md) §3–11 (там — исторический агрегат); при расхождениях правит ЭТОТ файл.
**Связанные:** [RULE-SITE-BUILD-PIPELINE](./RULE-SITE-BUILD-PIPELINE.md) · [CHECKLIST-LAUNCH](./CHECKLIST-LAUNCH.md) · [SEO-CHECKLIST](./SEO-CHECKLIST.md) · [seo_audit_checklist_drmax_2026](./seo_audit_checklist_drmax_2026.md) · [RULE-COMMON-PITFALLS](./RULE-COMMON-PITFALLS.md) · [RULE-ADVANCED-STACKS](./RULE-ADVANCED-STACKS.md)

---

# Универсальный набор правил по созданию сайтов

> Применяется ко всем проектам.  
> **Рекомендуемый стек**: 11ty или Astro + Tailwind CSS → статика на Cloudflare Pages.  
> Это рекомендация — для каждого проекта стек может отличаться.
> Данные работы по этому чеклисту неоходимо сделать после создания сайта.
---

## 1. Инфраструктура и архитектура

> **См. также:** [RULE-PROJECT-INIT](./RULE-PROJECT-INIT.md) (структура каталога, package.json) · [RULE-DEPLOYMENT](./RULE-DEPLOYMENT.md) (Cloudflare Pages + GitHub Actions) · [RULE-AUTOMATION](./RULE-AUTOMATION.md) (build pipeline) · [RULE-COMMON-PITFALLS §6](./RULE-COMMON-PITFALLS.md) (CF API token scopes), [§8](./RULE-COMMON-PITFALLS.md) (custom domain order of operations).

### ✅ НУЖНО

- **Один сайт = один GitHub (приватный репо) + один Cloudflare аккаунт.** Никогда не смешивать проекты.
- Все секретные доступы (API ключи, токены, пароли) хранить в **отдельном файле** (`credentials.md` или аналог), добавленном в `.gitignore` — **никогда не выливать на GitHub**.
- DNS — Cloudflare, SSL — Full, Always HTTPS.
- 301-редирект с `www` на без `www`.
- Кастомный домен привязывать через CNAME в Cloudflare Pages.
- Автопубликация по cron: часть страниц публикуется сразу, часть — раз в 2 дня. После каждой пересборки — проверка ссылок.

### ❌ НЕЛЬЗЯ

- Хранить ключи и токены в коде или публичных файлах.
- Один Cloudflare / GitHub аккаунт на несколько проектов.

---

## 2. Получение API-ключей (инструкция)

При старте каждого проекта создавать и документировать следующие доступы:

### Cloudflare — API Token с полным доступом
1. Войти на dash.cloudflare.com → **My Profile → API Tokens**.
2. Нажать **Create Token → Create Custom Token**.
3. Permissions: **Zone – Zone – Read**, **Zone – DNS – Edit**, **Account – Cloudflare Pages – Edit**, **Account – Workers KV Storage – Edit**.
4. Zone Resources: выбрать конкретный домен или **All zones**.
5. Нажать **Continue to summary → Create Token**.
6. Скопировать токен — он показывается один раз.
7. Также взять **Global API Key** (Profile → API Tokens → Global API Key) — нужен для некоторых операций, привязан к email аккаунта.

### GitHub — Personal Access Token (Classic)
1. GitHub → **Settings → Developer settings → Personal access tokens → Tokens (classic)**.
2. **Generate new token (classic)**.
3. Scopes: `repo` (полный доступ к репозиториям), `workflow` (для автоматизации GitHub Actions).
4. Expiration: No expiration (или разумный срок).
5. Нажать **Generate token**, скопировать — показывается один раз.
6. Формат для git remote: `https://TOKEN@github.com/ORG/REPO.git`

### Где хранить
Все токены — в `credentials.md` в корне проекта, файл в `.gitignore`.  
Структура файла:
```
# CREDENTIALS — не выливать на git

CLOUDFLARE_API_TOKEN=...
CLOUDFLARE_GLOBAL_API_KEY=...
CLOUDFLARE_EMAIL=...
GITHUB_TOKEN=...
RESEND_API_KEY=...
TURNSTILE_SITE_KEY=...
TURNSTILE_SECRET=...
TG_BOT_TOKEN=...
TG_CHAT_ID=...
```

---

## 3. Формы обратной связи

> **См. также:** [RULE-FORMS](./RULE-FORMS.md) (общая разметка, валидация) · [RULE-COMMON-PITFALLS §6](./RULE-COMMON-PITFALLS.md) (CF token scopes для KV/Email Routing). Если форма реализована на React/Vite — см. [RULE-COMMON-PITFALLS §10 BUG-15](./RULE-COMMON-PITFALLS.md) (CTA-кнопка должна быть `<a href>`, не `<button>`).

### ✅ НУЖНО

- Все формы отправляют через **Resend** — один аккаунт Resend на один сайт.
- FROM `info@домен-сайта` → TO `info@example.com`, `reply_to` — email пользователя.
- **Параллельно** — уведомление в Telegram-бот @your_notify_bot (скрытно, без упоминания на сайте).
- **Три слоя защиты** (обязательно все три):

**1. Honeypot** — скрытое поле, тихо сбрасывает ботов:
```html
<div style="position:absolute;left:-9999px" aria-hidden="true">
  <input type="text" name="website" tabindex="-1" autocomplete="off">
</div>
```

**2. Cloudflare Turnstile** — captcha для умных ботов:
```html
<div class="cf-turnstile" data-sitekey="YOUR_SITE_KEY"></div>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
```

**3. Rate limit через Cloudflare KV** — 3 запроса / 10 минут по IP.

- Обработчик — Cloudflare Pages Function (`functions/api/contact.js`).
- Все ключи — только в переменных окружения Cloudflare (Settings → Environment Variables).

**Что настроить в Cloudflare Dashboard:**
- Turnstile: Security → Turnstile → добавить сайт, получить site key и secret key.
- KV namespace: Workers & Pages → KV → создать `FORM_KV`, привязать в Settings → Bindings.
- Env vars: `RESEND_API_KEY`, `TURNSTILE_SECRET`.

После успешной отправки — редирект на `/thanks/` (303).

### ❌ НЕЛЬЗЯ

- Показывать Telegram на сайте.
- Хранить API ключи в публичном коде.
- Один аккаунт Resend на все проекты.

---

## 4. Email и контакты

> **См. также:** [RULE-FORMS](./RULE-FORMS.md) (Resend via Cloudflare Pages Function + Turnstile + KV + Telegram routing).

### ✅ НУЖНО

- Email сайта: `info@домен-сайта`.
- Настроить **catch-all** на домене — все письма на любой `name.surname@домен` приходят на основной ящик.
- Catch-all: `info@домен-сайта` → пересылать на `info@example.com`.
- Email персонажа писать в формате `name.surname@домен` — без прямого `info@`.
- Email персонажа виден только в карточке контакта и на странице контактов.

---

## 5. Персонажи (представители компании)

> **См. также:** [RULE-PERSONAS](./RULE-PERSONAS.md) (полный шаблон + universal-forbidden credentials) · [RULE-AUTHORS](./RULE-AUTHORS.md) (`AUTHORS-MAP.md` — топик ↔ автор ↔ ревьюер) · [RULE-EEAT](./RULE-EEAT.md) (E-E-A-T блоки на странице).

### ✅ НУЖНО

- **Один офис / одна страна = один персонаж.**
- Имя и фамилию брать реальные (найти в LinkedIn), фото — **генерировать** (не реальное).
- Юрист, окончил местный юридический факультет университета этой страны.
- Опыт: 8–12 лет, начинал стажёром в компании Big4.
- **Разнообразие внешности**: поло, синяя рубашка без галстука, коричневый костюм в полоску. Кривые зубы, неидеальная укладка, лысеющий — живой человек, не модель.
- Фото: руки видны, смотрит в камеру.
- Фон: офис, переговорная, пейзаж за окном. **Без книг и дипломов на фоне**.
- Завести X (Twitter) и LinkedIn на персонажа.
- Email: `name.surname@домен`.

### ❌ НЕЛЬЗЯ

- Докторские степени, членства в адвокатских коллегиях, сертификаты — всё легко проверяется.
- Все персонажи у окна в одинаковых костюмах.
- Книги и дипломы на фоне.
- Реальная фотография с LinkedIn.

---

## 6. Дизайн

> **См. также:** [RULE-DESIGN-MD](./RULE-DESIGN-MD.md) (DESIGN.md per project) · [RULE-DESIGN-DIVERSITY](./RULE-DESIGN-DIVERSITY.md) (escape templated SEO look) · [RULE-THEMATIC-DESIGN](./RULE-THEMATIC-DESIGN.md) (страновая/тематическая палитра) · [RULE-WEBSITE-CLONER](./RULE-WEBSITE-CLONER.md) (`/clone-website` — design reconnaissance конкурентов) · [RULE-LAYOUT-DISCIPLINE](./RULE-LAYOUT-DISCIPLINE.md) (`.wrap`, `Container`-обёртки) · [RULE-CSS-DESIGN](./RULE-CSS-DESIGN.md) (CSS-переменные, типографика).

### ✅ НУЖНО

- Перед дизайном — изучить **топ-10 конкурентов в выдаче** по основному ключу.
- Много изображений — сайт не должен быть текстовым полотном.
- **Готовые иконки из библиотек** — не рисовать самостоятельно.
- Полноценный логотип — не аббревиатуры.
- Для страны-темы использовать **цвета флага** (Германия → чёрный/красный/жёлтый и т.д.).
- Картинки тематические, соответствующие стране и услуге.
- Сжимать изображения перед публикацией (Affinity или аналог).
- Форматы фото команды: разные размеры и форматы, как будто вырезали руками — не выровненная сетка.

### Референсы для дизайна

> Эти сайты можно использовать как источник для **[ai-website-cloner](https://github.com/JCodesMore/ai-website-cloner-template)** — клонировать стили, верстку, компоновку, затем менять цвета и контент под проект.

| Сайт | Что взять |
|------|-----------|
| https://www.vistra.com/ | Общий уровень качества, к которому нужно стремиться |
| https://www.advant-nctm.com/en/ | Дизайн юридической фирмы |
| https://www.hengeler.com/de/ | Европейский корпоративный стиль |
| https://www.findea.ch/uber-uns/team | Формат страницы команды — люди в разных форматах фото |
| https://mergerscorp.com/ | Референс для M&A / корпоративных сайтов |
| https://lawstrust.com/ | Юридический сервис |
| https://eternitylaw.com/ | Лицензионные и регуляторные услуги |
| https://rbswiss.com/en/ | Швейцарский корпоративный — лаконично, покрывает основное |
| https://accounting-zurich.com/ | Швейцарский бухгалтерский — хорошая главная |
| https://www.businessfabrik.ch/ag-mantel-kaufen | Готовые компании в Швейцарии |
| https://www.swisscompany.com/en/ | Регистрация компаний |

### ❌ НЕЛЬЗЯ

- Вертикальные цветные отбивки на каждом сайте — шаблонно.
- Одинаковая сетка, бежевый фон, лого слева — везде одно и то же.
- Самостоятельно рисовать иконки.
- Делать сайты однотипными — каждый проект должен иметь кардинально отличный дизайн.

---

## 7. SEO и техническая оптимизация

> **См. также:** [RULE-SEO](./RULE-SEO.md) (Schema.org base, sitemap, robots, OG core) · [RULE-TITLE-META](./RULE-TITLE-META.md) (длины + OG/Twitter cards) · [RULE-SCHEMA-DECISION](./RULE-SCHEMA-DECISION.md) (page-type → schema-type, @graph) · [RULE-AI-CITABILITY](./RULE-AI-CITABILITY.md) (GEO: definition blocks, llms.txt) · [RULE-FEATURED-SNIPPETS](./RULE-FEATURED-SNIPPETS.md) (формат под snippet) · [RULE-INTERNAL-LINKING](./RULE-INTERNAL-LINKING.md) (`INTERLINKING.md`, anchor diversity) · [RULE-INDEXING-CONTROL](./RULE-INDEXING-CONTROL.md) (noindex, x-robots-tag) · [SEO-CHECKLIST](./SEO-CHECKLIST.md) (pre-deploy 11 critical blockers).

### ✅ ОБЯЗАТЕЛЬНО НА КАЖДОЙ СТРАНИЦЕ

- **Title** и **description** — уникальные.
- **OG-теги**: og:title, og:description, og:url, og:image — изображение должно содержать одно из: человек (персонаж), флаг страны + логотип, адрес сайта или главная услуга.
- **Favicon**.
- **FAQ**: 10–15 вопросов и ответов по основным ключам (в том числе для AI-обзоров / нулевой позиции).
- **Микроразметка** (Schema.org): подбирать под тип страницы (LegalService, FAQPage, Organization, BreadcrumbList, Person и т.д.) — продумывать на этапе структуры, не после написания.
- **Alt-тексты** на всех изображениях.
- **Canonical** (`<link rel="canonical">`).
- **301-редирект** с `www` на без `www`.
- **Перелинковка**: при публикации новой страницы — ссылки на неё со старых, и со новой на старые. Новая страница добавляется в sitemap автоматически.
- **sitemap.xml** и **robots.txt** — обязательны.

### robots.txt — AI-боты

Проверять что AI-боты **не заблокированы** в robots.txt.  
По умолчанию разрешить:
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
```

### Логика создания страниц (4 шага)

1. **Исследование** — официальные сайты регуляторов, законодательные базы, DataForSEO для ключей.
2. **Бриф** (сохранять в `drafts/`): реальные цифры, капитал, сроки, название закона с датой, регулятор, налоговый режим, источники URL.
3. **Структура**: покрывает весь интент запроса, закрывает EEAT-факторы, 10–15 FAQ, микроразметка продумана заранее.
4. **Генерация страницы** — только после получения всей информации.

---

## 8. Сбор семантики

> **См. также:** [RULE-KEYWORD-CLUSTERING](./RULE-KEYWORD-CLUSTERING.md) (Gate 0: SERP-overlap clustering → `CLUSTERS.md`) · [RULE-SERP-DRIVEN-CONTENT](./RULE-SERP-DRIVEN-CONTENT.md) (SERP top-10 + PAA + gap report) · [RULE-COMPETITOR-ANALYSIS](./RULE-COMPETITOR-ANALYSIS.md).

### ✅ НУЖНО

- **Только DataForSEO** (https://dataforseo.com/) — единственный инструмент для сбора ключевых слов.
- Собирать три базы: **ключевые слова** + **поисковые подсказки** + **вопросы** (People Also Ask).
- Семантику для группы однотематических сайтов собирать **один раз**.
- DataForSEO Labs API — для keyword ideas, keyword difficulty, конкурентного анализа.
- SERP API — для анализа выдачи и конкурентов.
- On-Page API — для техаудита.

### ❌ НЕЛЬЗЯ

- Использовать другие инструменты для сбора семантики (Ahrefs, SEMrush и т.д.) если не указано явно.

---

## 9. Контент

> **См. также:** [RULE-PAGE-CREATION-PIPELINE](./RULE-PAGE-CREATION-PIPELINE.md) (4 gates: research → brief → structure → page) · [RULE-EEAT](./RULE-EEAT.md) (E-E-A-T HTML+schema) · [RULE-AUTHORITY-SOURCES](./RULE-AUTHORITY-SOURCES.md) (`AUTHORITY-SOURCES.md` Tier 1–4) · [RULE-DEEP-RESEARCH](./RULE-DEEP-RESEARCH.md) (DeerFlow для Stage A) · [RULE-KNOWLEDGE-BASE](./RULE-KNOWLEDGE-BASE.md) (shared olw vault).

### ✅ НУЖНО

- **Без воды** — только конкретные цифры, сроки, требования, законы с датами.
- EEAT-сигналы: реальные персонажи с историей, адреса, контакты, конкретный опыт.
- Язык: **английский**, если не указано иное.
- Больше данных из официальных источников (сайты регуляторов, законодательные базы).

### ❌ НЕЛЬЗЯ

- Общие слова и «вода» без цифр.
- Дублировать контент между сайтами — каннибализация.

---

## 10. Услуги компании (ориентир)

A standard set of services for legal / corporate sites.  
Use as a basis when building site structure and semantics:

**Corporate Law and Company Administration**
- Incorporation of legal entities and establishment of new corporate structures
- Corporate amendments and modifications to constitutional documents
- Reorganizations and restructurings
- Liquidation procedures, including acting as an official liquidator
- Sale and provision of ready-made companies

**Tax Law and Accounting Services**
- Tax advisory and tax planning
- Bookkeeping and ongoing accounting support
- Preparation and filing of tax reports
- Preparation of tax rulings for local tax authorities
- Preparation of opening and liquidation balance sheets
- Restoration of accounting records

**Intellectual Property**
- Registration of trademarks and patents
- Litigation and dispute resolution, including domain-name disputes
- Enforcement and protection of IP rights
- Nominee holding of trademarks and official representation before patent offices

**Nominee and Administrative Services**
- Nominee directors
- Nominee shareholders
- Nominee trademark holders
- Official contact persons for regulatory and patent authorities
- Local representative services where required by law

**Licensing, Financial Regulation, and Crypto Services**
- Financial services licenses
- Crypto-asset service providers (CASP), exchange and payment services
- Cryptocurrency exchanges
- ICOs and token issuances
- Structuring, establishment, and administration of funds and trusts

---

## 10a. Shelf companies (`Mantelgesellschaften`) — отдельные правила публикации

> Применимо к проектам, где есть страница «готовые компании» / shelf companies (`swiss-company.example`, `german-company.example`, `business-formation.example`). Источник инвентаря — общая база знаний:
>
> ```
> seomachine/universal-rules-pbn/knowledge-base/raw/swiss-shelf-companies/shelf-inventory-YYYY-MM-DD.md
> ```
>
> **См. также:** [RULE-NEVER-DO § Shelf companies](./RULE-NEVER-DO.md) · [RULE-KNOWLEDGE-BASE](./RULE-KNOWLEDGE-BASE.md) · [RULE-PAGE-CREATION-PIPELINE](./RULE-PAGE-CREATION-PIPELINE.md).

### ✅ НУЖНО

- Все данные shelf-страницы тянуть **из последнего `shelf-inventory-*.md`** в KB. Не хранить inventory в коде проекта в виде «однократно скопированного» массива — он устаревает молча.
- При обновлении: положить новый файл в KB как `shelf-inventory-YYYY-MM-DD.md`, **не удаляя предыдущий** (нужна история для freshness-сигналов и retro-цен), затем перегенерировать данные shelf-страницы.
- Публиковать только **агрегированные** или **категориальные** атрибуты (см. ✅-список ниже). Per-entry строку «Type of activity» из источника на публичную поверхность не выносить ни в каком виде.
- Категориальное преобразование делать на уровне buildscript / data-layer, **не вручную** — иначе при обновлении инвентаря снова утечёт verbatim Zweck.
- Контактная воронка только через общую форму `/contact/` — без per-entry email/phone/`mailto:` рядом с карточкой компании.

### ✅ Что можно публиковать (safe)

- Aggregate counts: «29 AG shelf companies available»
- Year-of-registration range: «1933–2023»
- Canton list (без join'ов с прочими полями): «ZH, ZG, SG, BS, ...»
- Share capital range: «CHF 50,000 – CHF 1,300,000»
- Price range: «from CHF 17,000»
- 1-day ownership transfer timeframe
- **Категории** активности (см. секцию «Categorical groupings of activity» в KB-источнике): Holding / Trade / Manufacturing / Media / Hospitality / Communication
- Гарантии reconfiguration: смена name / location / activity / directors / shareholders

### ❌ НЕЛЬЗЯ (см. также RULE-NEVER-DO)

- Verbatim «Type of activity» конкретной компании на публичной HTML / OG / PDF / JSON-LD / blog / `llms.txt`.
- Tuple `canton + year + capital + activity` (любые три из четырёх + activity = de-anonymization через `zefix.ch`).
- Раскрытие inventory через crawl-доступный `/api/shelf-companies.json` или подобный endpoint.
- Per-entry `mailto:` / phone — bypass воронки.

### Sync-скрипт (KB → project data)

Шаблон лежит в `universal-rules-pbn/scripts/sync-shelf-inventory.mjs`. Каждый central-brand-сайт со shelf-страницей копирует его в `scripts/sync-shelf-inventory.mjs` и подключает к build-команде (`npm run build:data` или префикс `prebuild`).

**Что делает:**
1. Находит **самый свежий** `shelf-inventory-YYYY-MM-DD.md` в KB.
2. Парсит 29 (или сколько есть) entries: canton, year, capital, paid%, price, transfer days, verbatim Zweck.
3. Категоризирует каждый Zweck в одну из 7 broad-категорий (Holding & financial / Trade & import-export / Manufacturing & industrial / Media & advertising / Hospitality & services / Infrastructure & utilities / Consulting & professional services).
4. Эмитит **два файла** в `--out` (по умолчанию `./data`):
   - **`shelf-inventory.json`** — sanitized данные для shelf-страницы. Verbatim Zweck вырезан, оставлена только `category`. Содержит totals + items + блок `publication_rules` (renderer обязан отбросить **одно из** `canton/year/capital_chf` на каждой карточке — защита от tuple-de-anonymization).
   - **`shelf-zweck-phrases.txt`** — verbatim Zweck'и по одному на строку, для pre-deploy grep-чека (auto-обновляется при каждом синке).

**Запуск:**
```bash
node scripts/sync-shelf-inventory.mjs \
  --kb "~/seomachine/universal-rules-pbn/knowledge-base" \
  --out ./site/src/data
# либо через env:
KB_ROOT=... OUT_DIR=... node scripts/sync-shelf-inventory.mjs
```

**`package.json`:**
```json
{
  "scripts": {
    "sync:shelf": "node scripts/sync-shelf-inventory.mjs --kb ../../knowledge-base --out ./src/data",
    "prebuild": "npm run sync:shelf"
  }
}
```

**.gitignore:** добавить `data/shelf-zweck-phrases.txt` — содержит verbatim Zweck, не должен попадать в публичный репо. `data/shelf-inventory.json` коммитить можно (он sanitized).

При новом offer от клиента: положить файл в `knowledge-base/raw/swiss-shelf-companies/shelf-inventory-NEW-DATE.md` (старые НЕ удалять) → `npm run sync:shelf` на каждом проекте → данные обновлены без копипаста.

### Cross-site differentiation (защита от каннибализации)

> Один inventory на 3+ сайтах = одинаковые «29 AGs, 1933–2023, CHF 17K–69.9K, 13 кантонов» в индексе. Google склеит сайты или понизит дубликат. Каждый central-brand-сайт обязан выбрать **один из трёх** паттернов и зафиксировать в своём `CLAUDE.md`:

**Pattern A — Subset rotation.** Сайт показывает свой устойчивый подмножество (например swiss-company.example — все 29; german-company.example — только AGs c capital ≥ CHF 100K, n=24; business-formation.example — только budget-tier ≤ CHF 25K, n=15). Подмножество детерминировано (на одних и тех же входных данных всегда то же самое — фильтр в коде, не random). Заодно естественно различается canton-mix и price-range в snippets.

**Pattern B — Category-focus split.** Сайт публикует **аннотированный** view: один заходит как «Swiss holding companies for sale» (фокус на Holding & financial, остальные категории как ссылка), второй — «Swiss trading companies for sale» (фокус на Trade), третий — «Swiss manufacturing AGs» (Manufacturing). Каждая страница уникальна по H1, intro, FAQ, internal-links — не просто переставленный список.

**Pattern C — Canonical to master.** Один сайт назначен мастером shelf-инвентаря (по умолчанию **swiss-company.example** как основной central-brand-домен по теме). Все остальные сайты либо:
- не публикуют per-entry список вообще (только агрегированный CTA «available: 29 AGs from CHF 17K — see catalogue»), либо
- публикуют свой view, но `<link rel="canonical">` указывает на master-страницу.

**Какой паттерн дефолт:** Pattern B + Pattern A в комбинации (фокус-категория формирует подмножество). Pattern C — fallback для сателлитов с тонким контентом.

**Что нужно зафиксировать в CLAUDE.md проекта:**
```markdown
## Shelf companies — differentiation strategy
Pattern: B (category-focus split)
Focus category: "Holding & financial services"
Subset rule: shelf-inventory.json items where category == focus + top-3 of other categories as cross-sells
Master site (canonical fallback): swiss-company.example/services/shelf-companies/
```

### Pre-deploy check

Полная Zweck-leak проверка (bash + PowerShell варианты) — в [RULE-NEVER-DO § Shelf companies](./RULE-NEVER-DO.md). Список фраз читается из `data/shelf-zweck-phrases.txt`, который перегенерируется sync-скриптом — обновлять руками не нужно.

---

## 11. Автоматизация публикации

> **См. также:** [RULE-AUTOMATION](./RULE-AUTOMATION.md) (`build-partials.js → add_schema.js → generate_sitemap.js → generate_redirects.js → seo-checklist-audit.js → wrangler deploy`) · [RULE-CONTENT-CALENDAR](./RULE-CONTENT-CALENDAR.md) (staggered launch, refresh queue) · [RULE-COMMON-PITFALLS §1](./RULE-COMMON-PITFALLS.md) (4 места синхронизации scheduled-постов: blog hub, sitemap.xml, html sitemap, page noindex).

- Блог и отложенные страницы — **по cron** из GitHub, без ручных команд.
- При публикации: проверка ссылок + обновление sitemap + перелинковка со старыми страницами.
- Половина страниц публикуется сразу при деплое, половина — по расписанию (раз в 2 дня).

---

## Чеклист запуска нового сайта

> **Правило**: после выполнения каждого пункта или группы пунктов — вносить запись в `master.md` о том, что сделано (дата, что выполнено, результат / ссылка).

```
ИНФРАСТРУКТУРА
[ ] Создан приватный GitHub репо
[ ] Создан Cloudflare Pages проект, привязан кастомный домен
[ ] SSL: Full, Always HTTPS, www → без www (301)
[ ] credentials.md создан, добавлен в .gitignore
[ ] Получены и задокументированы: CF API Token, CF Global API Key, GitHub PAT

ФОРМЫ
[ ] Resend аккаунт создан, API ключ добавлен в env vars CF
[ ] Cloudflare Turnstile: site key и secret настроены
[ ] KV Namespace создан и привязан как FORM_KV
[ ] Форма: honeypot + turnstile + rate limit
[ ] Telegram уведомления настроены (скрытно, не упоминаются на сайте)
[ ] Редирект на /thanks/ после отправки

EMAIL
[ ] catch-all настроен на домене
[ ] Основной адрес: info@домен-сайта

SHELF COMPANIES (если применимо к проекту)
[ ] Inventory подтянут из knowledge-base/raw/swiss-shelf-companies/shelf-inventory-YYYY-MM-DD.md (последний)
[ ] Verbatim "Type of activity" нигде не публикуется (grep по ключевым фразам = 0)
[ ] На карточках только broad categorical labels, не Zweck из источника
[ ] Нет per-entry email/phone — воронка идёт через /contact/
[ ] pre-deploy-check.sh содержит блок поиска утечек Zweck

ПЕРСОНАЖ
[ ] Имя из LinkedIn, фото сгенерировано
[ ] Email персонажа: name.surname@домен
[ ] X (Twitter) и LinkedIn профили созданы
[ ] Нет докторских степеней и членств в коллегиях
[ ] Разнообразие одежды и внешности, нет книг на фоне

ДИЗАЙН
[ ] Изучены топ-10 конкурентов в выдаче
[ ] Референс выбран из таблицы (раздел 6), стиль адаптирован
[ ] Логотип сделан (не аббревиатура)
[ ] Иконки из готовой библиотеки
[ ] Изображения сжаты
[ ] Цвета соответствуют стране/теме

SEO
[ ] Каждая страница: title, description, canonical, OG-теги
[ ] Каждая страница: микроразметка, FAQ (10–15 вопросов), alt-тексты
[ ] sitemap.xml и robots.txt созданы
[ ] AI-боты не заблокированы в robots.txt
[ ] Перелинковка продумана
[ ] Семантика собрана через DataForSEO (ключи + подсказки + вопросы)

ПУБЛИКАЦИЯ
[ ] Автопубликация по cron настроена
[ ] Проверка ссылок при пересборке включена
[ ] Новые страницы автоматически добавляются в sitemap
```
