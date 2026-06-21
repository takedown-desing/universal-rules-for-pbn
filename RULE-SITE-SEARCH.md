# RULE: ON-SITE SEARCH
# Универсальное правило: SearchAction schema, noindex search results, search UX.
# Применять только если на сайте включён on-site search.

> **Принцип:** on-site search results = endless URL variations + thin content + duplicate of canonical pages. Не индексируем результаты, но сообщаем Google о возможности через SearchAction schema.
>
> **Связанные правила:** [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) (noindex search) · [RULE-PAGINATION.md](RULE-PAGINATION.md) (search results pagination) · [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) (SearchAction) · [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) (URL pattern)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| На сайте есть on-site search (любая реализация) | **ДА** |
| Static site без search | НЕТ |
| Site search через Google Programmable Search | **ДА** + специфика Google CSE |

---

## URL PATTERN

**Default:** `/search/?q={query}`

```
/search/?q=swiss+ag+registration
/search/?q=swiss+ag&page=2
/search/?q=swiss+ag&category=licenses
```

**Запрещено:**
- `/search/{query}/` (path-based) — каждая search query генерирует новую URL в индексе.
- Search query в hash (`/#q=...`) — server-side не видит, нет real URL.
- Multiple search-pages parallel (`/find/`, `/search/`, `/results/`) — выбрать один.

---

## INDEXING POLICY

**Search results pages — `noindex,follow` + `Disallow:` в robots.txt.**

```html
<!-- /search/?q=anything -->
<head>
  <meta name="robots" content="noindex,follow">
  <link rel="canonical" href="https://example.com/search/">
</head>
```

`robots.txt`:
```
User-agent: *
Disallow: /search/
Disallow: /*?q=
Disallow: /*?s=
```

**Logic:**
1. **`noindex,follow`** — не индексируем (search results — endless variations + duplicate canonical pages content), но позволяем краулеру переходить по ссылкам в результатах (если случайно crawl'нул).
2. **`Disallow:`** — блокируем crawl (нет смысла тратить crawl budget). Не противоречит noindex, потому что noindex — для случая если URL попал в индекс через backlink.
3. **Canonical → `/search/`** (без params) — на случай если URL в индексе.

---

## SEARCHACTION SCHEMA

В global `WebSite` schema на homepage указываем, что у нас есть on-site search:

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://example.com/#website",
  "url": "https://example.com/",
  "name": "{Brand}",
  "potentialAction": {
    "@type": "SearchAction",
    "target": {
      "@type": "EntryPoint",
      "urlTemplate": "https://example.com/search/?q={search_term_string}"
    },
    "query-input": "required name=search_term_string"
  }
}
```

**Эффект:** Google может показать sitelinks search box в SERP по brand-query (только для крупных authoritative брендов, не all sites).

**Запрещено:**
- `urlTemplate` без `{search_term_string}` placeholder.
- Не самореализованный SearchAction (если schema есть, search должен работать).

---

## SEARCH RESULTS PAGE — STRUCTURE

```html
<main id="main">
  <h1>Search results for "{query}"</h1>
  <p>{N} results found.</p>

  <ol class="search-results">
    <li>
      <a href="{result-url}"><h2>{Result title}</h2></a>
      <p class="snippet">{Excerpt with <mark>{query terms}</mark> highlighted...}</p>
      <small><a href="{result-url}">{result-url}</a></small>
    </li>
    <!-- repeat -->
  </ol>

  <!-- Pagination if >10 results — see RULE-PAGINATION -->

  <!-- Empty-state if no results -->
  <div class="empty-state" hidden>
    <h2>No results for "{query}"</h2>
    <p>Try different keywords or browse our <a href="/blog/">latest articles</a>.</p>
  </div>
</main>
```

**Правила:**
- **H1 включает query** для UX clarity.
- **Подсветка query terms в snippets** через `<mark>`.
- **Empty state** — НЕ возвращаем 404 на «нулевые результаты» (это валидный 200 page, просто без results).
- **Empty state имеет fallback links** — homepage / popular categories.

---

## EMPTY-STATE HANDLING

**Запрещено:** возвращать 404 для пустого search.

**Правильно:** 200 + empty-state UI + alternative paths:

```html
<div class="empty-state">
  <h2>We couldn't find anything for "{query}"</h2>
  <p>Try:</p>
  <ul>
    <li>Different keywords ({suggested kw based on common searches})</li>
    <li><a href="/blog/">Browse all articles</a></li>
    <li><a href="/services/">Explore our services</a></li>
    <li><a href="/contact/">Ask us directly</a></li>
  </ul>
</div>
```

---

## ACCESSIBILITY

```html
<form role="search" action="/search/" method="get">
  <label for="search-input">Search this site</label>
  <input
    type="search"
    id="search-input"
    name="q"
    placeholder="Search..."
    aria-describedby="search-help"
    autocomplete="off">
  <small id="search-help" class="sr-only">Press Enter to submit your search</small>
  <button type="submit">Search</button>
</form>
```

**Правила:**
- **`role="search"`** на form (semantic landmark).
- **`<label>` обязателен** (можно sr-only).
- **`type="search"`** — semantic input type.
- **`name="q"`** — стандартный convention.
- **`aria-describedby`** для help text.

См. [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md).

---

## АНАЛИТИКА

GA4 / GSC tracking on-site search:
1. **GSC → не отслеживает on-site search** (это site-internal).
2. **GA4 → Site search reports** включить в config (Admin → Property → Reporting Identity → Search Term).
3. **Track search queries:** `search_term` event:
   ```js
   gtag('event', 'search', { search_term: query });
   ```
4. **Анализ:** quarterly review — какие queries популярны, что users не находят (zero-result queries) — индикатор content gap.

---

## SEARCH-DRIVEN CONTENT IDEAS

Zero-result queries — backlog для:
- Новых страниц (если есть spread в `CLUSTERS.md` для этого kw)
- FAQ дополнений на существующих страницах
- Internal linking improvements (содержание есть, но not findable)

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Search results — `noindex,follow` + `Disallow:` в robots.txt.**
2. **Canonical → `/search/`** (без params).
3. **`SearchAction` schema** на homepage WebSite object.
4. **URL pattern `/search/?q={query}`**, не path-based.
5. **Empty-state = 200, не 404**, с alternative paths.
6. **`role="search"` + `<label>`** на форме.
7. **GA4 site search tracking enabled.**
8. **Quarterly zero-result queries audit** → content gaps.

---

## ЧТО ЗАПРЕЩЕНО

- Index на search result pages (endless thin variations).
- Path-based search URLs (`/search/{query}/`).
- 404 на empty search results.
- Search hash-only (`/#q=...`) — нет real URL.
- Multiple parallel search implementations.
- Search без `<label>` / accessibility.
- SearchAction schema без рабочего поиска.
- Search index с только результатами (без pagination if > 10).

---

## АНТИПАТТЕРНЫ

1. **Search results индексируются** — десятки тысяч thin pages в Google.
2. **Empty-state = 404** — пользователь думает «сайт сломан».
3. **Search через JS-only** без server-side fallback — нет real URL, нельзя share.
4. **Поиск возвращает только title без snippet/context** — UX terrible.
5. **Highlighting query через CSS only** (без `<mark>`) — semantic loss.
6. **Search в page header без видимого `<label>`** — accessibility fail.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) | Search noindex + Disallow patterns. |
| [RULE-PAGINATION.md](RULE-PAGINATION.md) | Search results pagination — special case. |
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | SearchAction в WebSite. |
| [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) | URL pattern. |
| [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md) | Form label + role="search". |
| [RULE-CONTENT-CALENDAR.md](RULE-CONTENT-CALENDAR.md) | Zero-result queries → content backlog. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: search results noindex, SearchAction присутствует. |

---

*Этот файл — обязательный для проектов с on-site search.*
