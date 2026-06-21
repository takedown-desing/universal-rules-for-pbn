# RULE: TITLE, META, OG, TWITTER CARDS
# Универсальное правило: централизованные правила для title / meta description / Open Graph / Twitter Cards.
# Применять при структурировании каждой страницы (Шаг 3 PIPELINE) и при pre-deploy QA.

> **Принцип:** title и meta — самый дешёвый CRO-рычаг в SEO. Они одни могут поднять CTR на 30–60% без изменения контента. Формат не «придумываем по настроению», а по конкретным правилам.
>
> **Связанные правила:** [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) (head skeleton) · [RULE-SEO.md](RULE-SEO.md) · [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 3 — план до HTML)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Каждая страница — title + meta | **ДА** |
| Каждая страница, у которой возможны соцшары — OG + Twitter | **ДА** (default — везде) |
| Privacy / Terms / 404 / Sitemap | **ДА** — упрощённый набор |

---

## TITLE TAG

### Длина
- **Цель:** 50–60 символов (включая пробелы).
- **Лимит:** 600 пикселей (Google обрезает по пикселям, не по символам — узкие буквы проходят дольше).
- **Минимум:** 30 символов (короткий title часто переписывается Google).

### Формат
```
Primary keyword | Modifier or benefit | Brand
```

Примеры:
- ✅ `[Primary Keyword] in [Location/Context] | [Brand Name]`
- ✅ `[Service Name]: [Key Attribute] [Year] | [Brand]`
- ❌ `Welcome to our website | Brand` (no keyword, generic)
- ❌ `Brand | [Topic 1] | [Topic 2] | [Topic 3] | More` (kw-stuffing)

### Правила
1. **Primary keyword — front-loaded** (в первых 60% строки).
2. **Brand в конце** (после `|`). Можно опустить если brand длинный и съедает символы.
3. **Separator — только `|`.** Длинное тире (`—`, em-dash) в title ЗАПРЕЩЕНО (см. ниже). Один separator на странице, не миксуем.
4. **Уникальный title на каждой странице** (никаких дубликатов внутри сайта).
5. **CTR-hooks допустимы:**
   - Числа: `Top 7 ...`, `2026 Guide`, `Step-by-Step` (если уместно)
   - Скобки: `(Updated 2026)`, `(AG/GmbH)`, `(Free Template)`
   - Modifiers: `Free`, `Complete`, `Ultimate`, `Step-by-Step` — экономно, не на каждой странице
6. **Avoid clickbait** — обещание должно соответствовать контенту страницы.
7. **Не дублировать H1 1-в-1.** Title — для SERP (CTR), H1 — для пользователя на странице. Часто похожи, но не идентичны.

### Запрещено
- Title без primary keyword.
- Все CAPS.
- Эмодзи (Google часто удаляет, читается как спам).
- **Длинное тире `—` (em-dash) в title.** Только `|` как separator. Если в готовом title встретилось `—` — заменить на `|` или переформулировать.
- Year-stuffing на evergreen контенте.
- Дубликаты title на разных страницах.
- Brand в начале (теряем keyword positioning).

---

## META DESCRIPTION

### Длина
- **Цель:** 140–160 символов.
- **Лимит:** ~920 пикселей (примерно 155–160 символов).
- **Минимум:** 70 символов.

### Формат
- **Action-oriented** — описывает, что пользователь получит / что произойдёт.
- **Включает primary keyword** в первых 90 символах (Google bold'ит совпадения).
- **Содержит секунд-сигнал ценности** (число, конкретика, urgency).
- **Заканчивается soft CTA** (если уместно): «Learn how», «Book a call», «See pricing».

### Примеры
- ✅ `[Primary service] in [N] working days. We handle [step 1], [step 2], and [step 3]. From [price]. See process →`
- ❌ `We are a leading company that helps with [service]. Contact us for more information.` (generic, no kw, no value)

### Правила
1. **Уникальный meta description на каждой странице.**
2. **Primary keyword присутствует** в первых 90 символах.
3. **Конкретика > общие фразы.** Числа, сроки, имена, цены.
4. **Не дублирует title.**
5. **Если страница не имеет meta description — Google генерирует** из контента. На критичных страницах (commercial pages) — пишем сами.

### Запрещено
- Meta = first paragraph скопированный.
- «Welcome to our site, we are the best».
- Keyword stuffing.
- **Длинное тире `—` (em-dash) в meta description и любых meta-тегах** (`og:title`, `og:description`, `twitter:title`, `twitter:description` и т.д.). Использовать обычный дефис `-`, двоеточие `:` или переформулировать.
- Truncated mid-word (всегда влезает в 160 символов).

---

## TITLE/META — A/B TESTING

Title и meta — единственные SEO-элементы, которые можно тестировать без переписывания контента.

**Подход:**
1. После 30+ дней impression data в GSC — выявить страницы с CTR < SERP-position-average (e.g. позиция 5 имеет средний CTR ~7%; ниже = bad snippet).
2. Переписать title/meta с другим хуком.
3. Замерить через 30 дней.
4. Зафиксировать, что сработало (паттерны: числа, urgency, modifiers).
5. Применить выигравший паттерн на похожие страницы.

**Документировать в `CONTENT-CALENDAR.md`** (refresh-queue) или отдельном `META-EXPERIMENTS.md`.

---

## OPEN GRAPH (Facebook, LinkedIn, Telegram, etc.)

### Минимальный набор

```html
<meta property="og:type" content="website"> <!-- или "article" для contents -->
<meta property="og:url" content="https://example.com/{slug}/">
<meta property="og:title" content="{title — может отличаться от <title>}">
<meta property="og:description" content="{description — может отличаться от meta}">
<meta property="og:image" content="https://example.com/images/og/{slug}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alt of OG image}">
<meta property="og:locale" content="en_US"> <!-- _, не - -->
<meta property="og:site_name" content="{Brand}">
```

### Для article типа дополнительно
```html
<meta property="og:type" content="article">
<meta property="article:published_time" content="2026-04-18T00:00:00Z">
<meta property="article:modified_time" content="2026-05-01T00:00:00Z">
<meta property="article:author" content="https://example.com/about/experts/[author-slug]/">
<meta property="article:section" content="[Main topic section]">
<meta property="article:tag" content="[tag-1]">
<meta property="article:tag" content="[tag-2]">
```

### OG Image — спецификация
- **Dimensions:** 1200×630 (1.91:1 aspect ratio).
- **Format:** JPEG или PNG (не AVIF/WebP — старые socials не поддерживают).
- **Size:** ≤ 1 MB (предпочтительно ≤ 300 KB).
- **Filename:** `og-{slug}.jpg`.
- **Уникальный per-page** — не один общий OG image на весь сайт.
- **Бриф через [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md).**

### OG Image — обязательное содержимое (content mandate)

OG thumbnail живёт в соцленте среди десятков других — «голое» декоративное фото без brand/service-сигнала проваливается по CTR и не коммуницирует контекст. Каждое OG-изображение ОБЯЗАНО содержать **минимум один** из следующих recognition-элементов:

1. **Человек** — лицо / портрет / команда / руки за работой. Человеческий элемент якорит внимание в ленте лучше любой абстракции.
2. **Флаг страны + логотип** (комбо, не по отдельности). Country + brand сигнал вместе. *Примечание:* anti-cliché NEVER (no flag) действует на in-content / hero imagery; OG thumbnail — единственное допустимое место для флага, и только в комбинации с логотипом.
3. **URL сайта как видимый текст** (например, `example.com`) — прямой brand-locator.
4. **Название главной услуги** крупным текстом (например, «AG Registration», «Crypto Licence», «Corporate Tax Audit») — service-locator.

**Декоративное фото без единого из этих 4 сигналов — FORBIDDEN.** Стоковая картинка «workspace с ноутбуком», «Zurich skyline», «handshake» без логотипа/URL/подписи услуги — не проходит.

Рекомендуется комбинировать: человек + логотип + название услуги — максимальный CTR. Типовой лейаут: левая треть — портрет/человек, правые две трети — название услуги + логотип в углу.

### Запрещено
- OG image отсутствует — соцсети показывают что попало (часто favicon).
- OG image квадратный (показывается обрезанным в ленте).
- Текст в OG image мелкий — нечитаем в мобильной ленте.
- «Голое» декоративное фото без person / flag+logo / URL / service-name (см. content mandate выше).
- Флаг страны без логотипа (флаг в соло = cliché).
- Дублировать `<title>` в `og:title` 1-в-1, хотя можно если title уже хороший.

---

## TWITTER CARDS

### Минимальный набор

```html
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:url" content="https://example.com/{slug}/">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="https://example.com/images/og/{slug}.jpg">
<meta name="twitter:image:alt" content="{alt}">
```

### Опционально (если есть Twitter аккаунт)
```html
<meta name="twitter:site" content="@brand">
<meta name="twitter:creator" content="@author">
```

### Card type
- **`summary_large_image`** (default) — большое изображение + title/desc. Для большинства страниц.
- **`summary`** — маленькое квадратное превью. Не использовать.
- **`player`** — для видео-контента (см. [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md)).
- **`app`** — для приложений.

**Twitter:image dimensions:** минимум 300×157, максимум 4096×4096, aspect 2:1. **1200×630 совпадает с OG image** — переиспользуем тот же файл.

---

## СИНХРОНИЗАЦИЯ TITLE ↔ JSON-LD (микроразметка)

> **Принцип:** `<title>` страницы и его отражение в JSON-LD (`name` / `headline`) должны совпадать. Никаких расхождений. Правишь одно — синхронизируй второе в том же коммите.

Поисковые системы сверяют title тега `<title>` с микроразметкой; расхождение = сигнал низкого качества / потенциальный cloaking-флаг, и Google чаще переписывает SERP-сниппет по своему усмотрению.

### Правила
1. **`<title>` = источник истины.** JSON-LD-поле title-уровня должно совпадать с ним (допустимо без хвоста `| Brand`, т.к. brand уже в `publisher`/`provider`, но смысловая часть идентична слово-в-слово).
2. **Какое поле в каком типе:**
   - `Article` / `BlogPosting` / `NewsArticle` → `headline` = title (без `| Brand`).
   - `WebPage` / `CollectionPage` / `ProfilePage` → `name` = title.
   - `Service` / `Product` / `LocalBusiness` → `name` = название услуги/товара из title (без модификаторов и brand-хвоста).
3. **Длинное тире `—` запрещено и в JSON-LD-полях** — раз `<title>` чист от em-dash (см. выше), JSON-LD автоматически тоже.
4. **При любом изменении title** (ручное, A/B-тест, refresh) — обязательно обновить JSON-LD в той же правке. Это пункт pre-deploy QA.
5. **Автогенерация schema** (`add_schema.js` / template) должна читать `name`/`headline` ИЗ того же источника, что и `<title>`, а не из отдельного поля — тогда рассинхрон невозможен by design.

См. [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) (выбор типа schema) и [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) Шаг 3.4 (синхронизация HTML ↔ JSON-LD).

---

## АВТОГЕНЕРАЦИЯ vs РУЧНАЯ

| Element | Кто заполняет |
|---|---|
| `<title>` | Ручное per-page (на этапе Шага 3 структуры) |
| `<meta name="description">` | Ручное per-page |
| `og:title` / `og:description` | Default = `<title>` / `<meta description>`. Ручное переопределение если социальный контекст требует другой формулировки. |
| `og:image` | Бриф через [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md), файл предоставляет клиент |
| `og:type`, `og:url`, `og:site_name`, `og:locale` | Автогенерация на этапе build (`add_schema.js` или template) |
| `twitter:*` | Автогенерация (mirror OG) |
| `article:*` | Автогенерация из page meta-data (publishedAt, modifiedAt, author) |

---

## ВАЛИДАЦИЯ

После публикации:
- **Facebook Sharing Debugger** (developers.facebook.com/tools/debug) — корректность OG.
- **Twitter Card Validator** (cards-dev.twitter.com/validator) — корректность Twitter card.
- **LinkedIn Post Inspector** (linkedin.com/post-inspector) — корректность OG для LinkedIn.
- **Schema.org validator** + **Rich Results Test** — schema (см. [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md)).

При первом publish — прогнать через дебаггеры (соцсети кэшируют, повторные изменения требуют re-fetch).

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Title 50–60 символов**, primary keyword front-loaded, brand в конце. **Separator только `|` — длинное тире `—` запрещено в title и любых meta-тегах.**
2. **Meta description 140–160 символов**, конкретика + primary kw + soft CTA.
3. **Уникальные title и meta на каждой странице.**
3a. **JSON-LD title (`name`/`headline`) = `<title>` слово-в-слово.** Правишь одно — синхронизируй второе в том же коммите.
4. **OG image 1200×630**, уникальный per-page, ≤ 300 KB, содержит ≥1 из: person / flag+logo / visible URL / main-service name (см. content mandate).
5. **OG + Twitter cards на каждой странице** (минимальный набор).
6. **CTR-аудит ежеквартально** для top-30 страниц, A/B-тесты на bad-snippets.
7. **Locale в og:locale** (формат `en_US`, underscore).

---

## ЧТО ЗАПРЕЩЕНО

- Дубликаты title / meta description на нескольких страницах.
- Title без primary keyword.
- Brand в начале title.
- Все CAPS / emoji в title.
- Длинное тире `—` в title или любых meta-тегах.
- Рассинхрон title между `<title>` и JSON-LD (`name`/`headline`).
- Meta = первый абзац контента.
- OG image отсутствует или общий «logo only» на всём сайте.
- OG image меньше 1200×630 (показывается мелким).
- Twitter card type `summary` (вместо `summary_large_image`).
- A/B test на impressions < 1000 (статистически невалидно).

---

## АНТИПАТТЕРНЫ

1. **«Welcome to {brand}»** — нулевая семантика, max kw waste.
2. **Title копирует H1** — упускаем CTR-возможности (H1 для UX, title для SERP).
3. **Brand-first title** — keyword уезжает в конец, weight ↓.
4. **Meta description = noise** («We are passionate about quality») — Google игнорирует, генерирует свой из контента.
5. **OG image — favicon** — showing favicon в social feeds = непрофессионально.
6. **OG title = `<title>` 1-в-1** часто ОК, но соцсети не пропускают «| Brand» суффикс корректно — лучше переопределить.
7. **Меняем title каждый месяц** без замера — нельзя понять, что сработало.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) | head skeleton с placeholder для title/meta/OG. |
| [RULE-SEO.md](RULE-SEO.md) | Title/meta — часть базовой SEO-проверки. |
| [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) | OG image бриф (1200×630). |
| [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md) | Title для snippet capture (вопросная форма). |
| [RULE-CONTENT-CALENDAR.md](RULE-CONTENT-CALENDAR.md) | Refresh queue включает CTR-driven meta refresh. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 3.1 — title и meta планируются ДО HTML. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: title/meta unique + длины + OG image присутствует. |
| [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) | Per-locale title/meta + og:locale. |

---

*Этот файл — обязательный. Title и meta — самый высокий ROI per character на сайте.*
