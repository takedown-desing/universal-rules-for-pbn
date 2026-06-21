# RULE: URL STRUCTURE
# Универсальное правило: каноническая URL-стратегия проекта.
# Применять при назначении `url_slug` в `CLUSTERS.md` и при любом изменении URL.

> **Принцип:** URL — это публичный API сайта. Меняем редко, проектируем один раз. Каждая лишняя сегментация / параметр / падеж = лишний redirect через год.
>
> **Связанные правила:** [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) (slug назначается в `CLUSTERS.md`) · [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) (URL depth для silos) · [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) (canonical, params) · [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) (locale в URL) · [RULE-404-REDIRECTS.md](RULE-404-REDIRECTS.md) · [RULE-REDIRECT-TESTING.md](RULE-REDIRECT-TESTING.md)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Старт проекта — выбор URL-схемы | **ДА** — фиксируется в `CLAUDE.md` проекта |
| Назначение `url_slug` для нового кластера | **ДА** |
| Любое изменение существующего URL | **ДА** — обязательно через 301 (см. [RULE-404-REDIRECTS.md](RULE-404-REDIRECTS.md)) |
| Параметризация (filter, sort, page) | **ДА** |

---

## АРТЕФАКТ

URL-стратегия проекта зафиксирована в `CLAUDE.md` секции **URL conventions**. Изменения требуют обновления этого раздела + апдейта `CLUSTERS.md` slugs + добавления 301 в `_redirects`.

---

## КАНОНИЧЕСКИЕ ПРАВИЛА

### 0. Классификация типа страницы (фиксируется на этапе таксономии)

При создании сайта тип каждой страницы определяется детерминированно, и от него зависит путь, тип schema и навигационная зона:

| Тип контента | Что входит | Интент | Путь | Schema |
|---|---|---|---|---|
| **Информационный** | блог, статьи, гайды, глоссарий, how-to, сравнения, FAQ-хабы | informational | `/blog/*`, `/guides/*` | `Article` / `BlogPosting` |
| **Коммерческий** | лендинги услуг, продукты, юрисдикции, тарифы | commercial / transactional | `/services/*`, `/[service]/` | `Service` / `Product` |
| **Служебный (utility)** | «О компании», «Контакты», команда, Privacy/Terms, карьера | — | flat (`/about/`, `/contact/`, `/privacy/`) | `AboutPage` / `ContactPage` / `WebPage` |

- **Информация → блог и гайды. Коммерция → услуги.** Это правило по умолчанию, без исключений для контентных и коммерческих кластеров.
- **Служебные страницы — единственное исключение:** они не относятся ни к инфо-контенту, ни к коммерции, живут вне блог/услуги-кластеров и не участвуют в keyword-таксономии.

См. [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) Шаг 3.1 (Search intent coverage).

### 1. Структура и глубина

- **Depth ≤ 3 кликов** от homepage до любой commercial page (короче = лучше).
  - ✅ `/company-formation/` (depth 1)
  - ✅ `/guides/swiss-ag-registration/` (depth 2)
  - ❌ `/services/business/swiss/company-formation/` (depth 4 — re-flatten)
- **Один URL на сущность.** Никаких параллельных URL для одной страницы (`/company-formation` и `/services/company-formation` одновременно — выбрать один, второй — 301).
- **Тематическая группировка через папку**, только когда есть ≥ 5 child-страниц. `/guides/{slug}/` имеет смысл при ≥ 5 гайдах. Для одного гайда — flat: `/{slug}/`.

### 2. Slug формат

- **kebab-case:** `swiss-ag-registration`, не `swissAgRegistration` / `swiss_ag_registration` / `Swiss-AG-Registration`.
- **Нижний регистр:** только lowercase. Mixed case = redirect-risk на серверах case-sensitive.
- **ASCII-только.** Кириллица / умляуты в URL → punycode/URL-encoded → читается людьми и копи-пастится плохо. Если проект мультиязычный — slug на латинице, контент на нужном языке.
- **Длина 3–5 слов.** ≥ 6 слов = «keyword-stuffing» в URL.
- **Без stop-words** (a, the, of, for, with, in, on) кроме случаев, где без них смысл меняется.
  - ✅ `register-company-switzerland`
  - ❌ `how-to-register-a-company-in-switzerland`
- **Без дат**, кроме случаев когда дата — часть сущности (события, релизы).
  - ✅ `q1-2026-tax-changes` (если страница про конкретный квартал)
  - ❌ `register-company-2026` (если статья — evergreen)
- **Без stop-чисел** (1, 2 в slug — почти всегда лишние).
- **Не дублировать домен / бренд** в slug. URL уже содержит домен.

### 3. Trailing slash policy

**Выбрать ОДИН вариант на проекте и держать.** Mixed = duplicate-content risk.

| Вариант | Когда выбирать | Notes |
|---|---|---|
| **С trailing slash** `/company-formation/` | Cloudflare Pages default + Hugo / Jekyll. **Рекомендуем по умолчанию** для статических сайтов. | Каждая страница = `path/index.html` |
| **Без trailing slash** `/company-formation` | Next.js / Vercel default. | Требует server-routing rules |

**Закрепить в `CLAUDE.md`:** `URL trailing slash: yes` (или `no`). Все ссылки в HTML, sitemap, schema, redirects — следуют этому правилу. Любое отклонение → 301 на канонический вариант.

### 4. Локализация (если применимо)

Если проект multilang — детально в [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md). Краткая суть:

| Стратегия | URL pattern | Когда |
|---|---|---|
| Subdirectory (recommended) | `/en/company-formation/`, `/de/firmengruendung/` | Один домен, общий backlink-профиль |
| Subdomain | `en.example.com/`, `de.example.com/` | Изолированные стеки |
| ccTLD | `example.ch`, `example.de` | Локальная гео-таргетинг + локальный бренд |

**Запрещено:** geo-IP redirect (cloaking signal). Пользователь сам выбирает локаль через `<link rel="alternate" hreflang>`.

### 5. Параметры и filtering

- **Контентные URL — без параметров.** `?id=42` для страницы товара — антипаттерн. Должно быть `/products/{slug}/`.
- **Утилитарные параметры (sort, filter, page) ОК**, но:
  - `<link rel="canonical">` указывает на бесфильтровую версию.
  - `noindex,follow` для всех filter-комбинаций кроме canonical (см. [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md)).
  - Параметры в `?key=value&key2=value2` формате, не path.
- **UTM / tracking parameters:** не индексируются (rel=canonical), не используются как навигация.
- **Session IDs в URL** — запрещены.

### 6. Файловые расширения

- **Без `.html`/`.php`** в публичных URL.
- **Без `index`** в публичных URL (редирект `/{slug}/index.html` → `/{slug}/` на уровне CF Pages).

### 7. Versioning / archive

- **Не версионируем slug**. Если страница обновлена — тот же URL, обновлён `dateModified`. См. [RULE-AUTHORS.md §Updates](RULE-AUTHORS.md).
- Если страница deprecated — 410 Gone (если ничем не заменена) или 301 на актуальную (если заменена).
- Не оставляем `/old-{slug}/` в индексе.

---

## SLUG ОТ KEYWORD К URL

**Алгоритм:**
1. Берём primary kw из `CLUSTERS.md`.
2. Удаляем stop-words.
3. Lemmatize / снимаем падежи (для языков с падежами — slug всегда на латинице, см. §4).
4. Тематически переставляем (важное — впереди).
5. ≤ 5 слов.

| Primary kw | Slug |
|---|---|
| register company in [country] | `register-company-[country]` (в идеале) или `company-formation` (если silo-pillar) |
| [service type] for sale | `[service-type]` (silo-pillar) или `[service-type]-[modifier]` (specific) |
| accountant in [city] | `accounting` (silo-pillar) или `accounting-[city]` (если local) |

**Pillar slug — короткий и общий** (`/[main-service]/`).
**Supporting slug — конкретный** (`/guides/[specific-topic]/`).

---

## КАНОНИКАЛИЗАЦИЯ

На каждой странице:

```html
<link rel="canonical" href="https://{domain}{canonical-path}">
```

- **Canonical = self** в 99% случаев.
- **Canonical → другая URL** только при осознанном решении (e.g. пагинация → page 1, filter → бесфильтр, mobile-subdomain → desktop).
- **Absolute URL** в canonical, не relative.
- **Совпадает с trailing slash policy.**

---

## ЖЁСТКИЕ ПРАВИЛА

1. **URL зафиксирован при первой публикации.** Менять только при смысловой смене страницы + 301.
2. **kebab-case + lowercase + ASCII** на slug-ах.
3. **Trailing slash policy единая на проекте**, mixed запрещён.
4. **Один URL = одна страница.** Параллельные URL запрещены.
5. **Depth ≤ 3** для коммерческих страниц.
6. **Контентные URL без параметров.** Параметры — только утилитарные.
7. **`<link rel="canonical">` обязателен на каждой странице.**
8. **При любой смене URL — 301 single-hop** (см. [RULE-REDIRECT-TESTING.md](RULE-REDIRECT-TESTING.md)).

---

## ЧТО ЗАПРЕЩЕНО

- Snake_case / camelCase / PascalCase в URL.
- Mixed-case в slug-ах.
- Кириллица / non-ASCII в URL (для multilang проектов).
- Trailing slash mismatch внутри одного проекта.
- Параметры в контентных URL (`?id=42`).
- Дата в slug evergreen-страницы.
- Stop-words в slug без необходимости.
- Geo-IP redirect для локали.
- Дублирование бренда / домена в slug.
- Версия в URL (`/v2/`) для контентной страницы.

---

## АНТИПАТТЕРНЫ

1. **«Логичная иерархия с 5 папками»** — depth >3 убивает crawl-priority.
2. **Изменение slug каждый раз при «улучшении»** — копится legacy 301-цепочка.
3. **`/news/2025/04/article-slug/` для evergreen** — устаревает визуально через год.
4. **Один URL для filter и canonical**: `?filter=x` и `/category/` рендерят разный контент → confusing для Google.
5. **Auto-lowercase server-side без 301** — 200 на оба варианта = duplicate content.
6. **Параметризация slug-а** — `?slug=company-formation` вместо `/company-formation/`.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) | `url_slug` в `CLUSTERS.md` следует этому правилу. |
| [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) | Silo-структура определяет URL-depth. |
| [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) | Параметры → noindex + canonical. |
| [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) | Locale в URL — отдельная стратегия. |
| [RULE-404-REDIRECTS.md](RULE-404-REDIRECTS.md) | Любая смена URL = 301 в `_redirects`. |
| [RULE-REDIRECT-TESTING.md](RULE-REDIRECT-TESTING.md) | Smoke test проверяет, что URL отдаёт 200, redirect single-hop. |
| [RULE-PAGINATION.md](RULE-PAGINATION.md) | Параметризация и canonical для page-2+. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: canonical присутствует, URL соответствует policy. |

---

*Этот файл — обязательный. URL-policy фиксируется в `CLAUDE.md` проекта при bootstrap.*
