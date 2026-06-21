# RULE: PAGINATION
# Универсальное правило: обработка пагинированных списков (блог-индексы, search results, archives, categories).
# Применять при дизайне любых listing-страниц с > 1 page.

> **Принцип:** `rel="next"` / `rel="prev"` deprecated Google с 2019. Современный подход — self-canonical + view-all-page или infinite scroll с push-state. Не «канонически на page 1».
>
> **Связанные правила:** [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) · [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) (параметризация) · [RULE-SEO.md](RULE-SEO.md) · [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Блог-индекс с > 10 постов | **ДА** |
| Category / tag archive с > 10 items | **ДА** |
| Product listing > 20 items | **ДА** |
| Search results pages | **ДА** + см. [RULE-SITE-SEARCH.md](RULE-SITE-SEARCH.md) |
| Infinite scroll | **ДА** — особый случай |
| Single-page article без pagination | НЕТ |

---

## ТРИ ПОДХОДА

### Подход A — Numbered pagination + self-canonical (DEFAULT)

URL pattern: `/blog/`, `/blog/page/2/`, `/blog/page/3/`...

```html
<!-- /blog/ -->
<link rel="canonical" href="https://example.com/blog/">

<!-- /blog/page/2/ -->
<link rel="canonical" href="https://example.com/blog/page/2/">
```

**Правила:**
- **Self-canonical на каждой page**, НЕ canonical всех на page 1.
- **Не используем `rel="next"` / `rel="prev"`** (deprecated Google).
- **Visible pagination control:** `< Prev | 1 2 3 4 ... 10 | Next >` — внутренние ссылки.
- **Каждая page имеет уникальный title:** `Blog — Page 2 | Brand` (опционально, можно не менять).
- **Description можно не уникализировать** — Google может авто-генерировать для page 2+.
- **Index policy:** `index,follow` для всех pages (Google сам выбирает наиболее релевантную для query).

**Когда выбирать:** classical блог, category archives, product listings без альтернатив.

### Подход B — View-all + paginated

URL pattern:
- `/blog/all/` (все посты на одной странице)
- `/blog/`, `/blog/page/2/` (пагинированный для UX)

```html
<!-- /blog/page/2/ -->
<link rel="canonical" href="https://example.com/blog/all/">

<!-- /blog/all/ -->
<link rel="canonical" href="https://example.com/blog/all/">
```

**Правила:**
- Все paginated pages canonical → view-all.
- View-all индексируется и получает link equity всей серии.
- Не подходит для серий > 100 items (страница тяжёлая).

**Когда выбирать:** ограниченные серии (10–50 items), глубокая аналитика контента важнее UX-пагинации.

### Подход C — Infinite scroll + push-state (расширенный UX)

```javascript
// При загрузке next-page chunk через JS — обновляем URL через history.pushState
window.history.pushState({}, '', '/blog/page/2/');
```

**Правила:**
- **Каждая «scrolled in» страница имеет реальный URL** (через push-state).
- **Этот URL должен возвращать 200** при direct visit (server-side fallback).
- **Каждый чанк линкуется через `<a href>`** — Google не выполняет infinite-scroll JS.
- Это hybrid: client-side infinite scroll + server-side pagination.

**Когда выбирать:** social-style feeds, listing с бесконечной прокруткой как UX-цель.

**Запрещено:** infinite scroll БЕЗ server-side pagination URLs — Google видит только page 1, всё остальное orphan.

---

## CONTENT НА ПАГИНИРОВАННЫХ СТРАНИЦАХ

**Page 1 (главная страница listing):**
- H1: «Blog» / «Latest articles» / «Products»
- Intro paragraph 1–3 предложения (контекст коллекции).
- Optional: featured / pinned items.
- Pagination control внизу.
- **Index, follow.**

**Page 2+:**
- H1: тот же что page 1, либо «Blog — Page 2».
- **Без intro paragraph** (commodity / duplicate content risk если повторять).
- Listing items continue from where page 1 ended.
- Pagination control внизу.
- **Index, follow** (Google выбирает релевантную page для query).

**Запрещено:**
- Полное дублирование intro / sidebar контента на каждой page (thin content amplified).
- Меняющийся sort/filter parameter в canonical pages → split signals.

---

## SCHEMA НА PAGINATION

`CollectionPage` для listing-страниц:

```json
{
  "@type": "CollectionPage",
  "@id": "https://example.com/blog/page/2/#webpage",
  "name": "Blog — Page 2",
  "url": "https://example.com/blog/page/2/",
  "isPartOf": { "@id": "https://example.com/#website" },
  "mainEntity": {
    "@type": "ItemList",
    "itemListElement": [
      { "@type": "ListItem", "position": 11, "url": "https://example.com/blog/post-11/" },
      { "@type": "ListItem", "position": 12, "url": "https://example.com/blog/post-12/" }
    ]
  }
}
```

`position` — глобальная позиция в коллекции (page 2 начинается с 11, если page 1 имела 10 items).

---

## URL PATTERN ВЫБОР

| Pattern | Pros | Cons | Recommended? |
|---|---|---|---|
| `/blog/page/2/` | Чисто, читается, semantic | Требует rewrite rules | ✅ default |
| `/blog/?page=2` | Простой server-side | Параметр, требует canonical handling | ОК для legacy |
| `/blog/2/` | Кратко | Конфликт со slug `/blog/{post-slug}/` | ❌ |
| `/blog?p=2` | — | Очень короткий, нечитаемый | ❌ |

**Default:** `/blog/page/{N}/` (path-based).

---

## ВНУТРЕННЯЯ ЛИНКОВКА PAGINATION

В pagination-навигации:
```html
<nav aria-label="Pagination">
  <a href="/blog/" rel="prev">← Previous</a>
  <a href="/blog/page/2/" aria-current="page">2</a>
  <a href="/blog/page/3/">3</a>
  <span aria-hidden="true">...</span>
  <a href="/blog/page/10/">10</a>
  <a href="/blog/page/3/" rel="next">Next →</a>
</nav>
```

**`rel="next"`/`rel="prev"` в `<a>` — допустимы** (это HTML5 semantic), но НЕ в `<head>` (deprecated в `<head>` для Google).

---

## DEEP PAGES (PAGE > 10)

Если коллекция огромная (1000+ items, 100+ pages):
- **Не индексируем page 50+** — `noindex,follow` (см. [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md)).
- Глубокие пагинация-страницы — orphan для Google (depth > 10 кликов).
- Альтернатива: фасетная навигация (filter by category / date / tag) — каждая фасета имеет свой listing с глубиной ≤ 5 pages.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Self-canonical на каждой paginated page** (НЕ canonical всех на page 1, кроме view-all approach).
2. **Не используем `<link rel="next/prev">` в `<head>`** (deprecated Google).
3. **Visible pagination control** с `<a href>` ссылками.
4. **Каждая page имеет уникальный URL** (не fragment / hash).
5. **Infinite scroll = + push-state + server-side pagination URLs.**
6. **Page 2+ без duplicate intro** — только listing items.
7. **Deep pages (page > 10–50) → noindex** для крупных коллекций.

---

## ЧТО ЗАПРЕЩЕНО

- Canonical всех paginated pages на page 1 (deprecated approach Google explicitly disowned).
- `<link rel="next">` в `<head>` (deprecated Google 2019).
- Infinite scroll без real URLs (Google видит только page 1).
- Полное дублирование intro / FAQ блока на каждой paginated page.
- Mixed pagination patterns на одном сайте (`/blog/page/2/` и `/blog?page=3` параллельно).
- Pagination через JS-only без `<a href>` (Google не выполняет click).
- `noindex` на page 1 (она же главная коллекции).
- Pagination URL с tracking-params в canonical.

---

## АНТИПАТТЕРНЫ

1. **Все pagination → canonical page 1** — page 2+ деиндексируются → теряются deep posts.
2. **Infinite scroll** без push-state — Google never crawls past page 1 = orphan-страницы.
3. **Pagination через `?page=N` без rewrite на pretty URL** — выглядит legacy, шарится плохо.
4. **Page 2 копирует sidebar / featured / promo блок** — Google видит как duplicate content.
5. **Pagination depth 100+** — crawl budget waste.
6. **`rel="next/prev"` в head** — deprecated, ничего не даёт, занимает строки.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) | Deep pages → noindex policy. |
| [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) | URL pattern `/blog/page/{N}/`. |
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | CollectionPage + ItemList. |
| [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) | Pagination внутренние ссылки + breadcrumbs. |
| [RULE-SITE-SEARCH.md](RULE-SITE-SEARCH.md) | Search results — особый pagination case. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: self-canonical, no rel=next/prev в head. |

---

*Этот файл — обязательный для проектов с listing-страницами.*
