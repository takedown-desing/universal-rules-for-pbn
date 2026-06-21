# RULE: INDEXING CONTROL
# Универсальное правило: что индексируется, что — нет, через какие механизмы.
# Применять при bootstrap (robots.txt, шаблоны meta) и для каждой страницы (per-page meta robots).

> **Принцип:** crawl budget — конечный ресурс. Индексируем только то, что должно ранжироваться. Параметрические варианты, фильтры, search results, тестовые страницы → noindex или disallow.
>
> **Связанные правила:** [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) (canonical) · [RULE-PAGINATION.md](RULE-PAGINATION.md) · [RULE-SITE-SEARCH.md](RULE-SITE-SEARCH.md) · [RULE-SEO.md](RULE-SEO.md) · [RULE-404-REDIRECTS.md](RULE-404-REDIRECTS.md) · [RULE-REDIRECT-TESTING.md](RULE-REDIRECT-TESTING.md)

---

## ТРИ МЕХАНИЗМА (выбор зависит от цели)

| Механизм | Где | Для чего | Crawl ограничивает? | Index ограничивает? |
|---|---|---|---|---|
| `<meta name="robots" content="...">` | `<head>` страницы | per-page index control | **НЕТ** (crawl нужен, чтобы прочитать meta) | **ДА** |
| `X-Robots-Tag` HTTP header | response header (Cloudflare Pages `_headers` или edge worker) | non-HTML файлы (PDF, images), bulk control | **НЕТ** | **ДА** |
| `robots.txt` `Disallow:` | `/robots.txt` | блокирует crawl (не индекс — disallowed URL может быть в индексе без сниппета) | **ДА** | НЕ ВСЕГДА |

**Главное правило:**
- Хочешь убрать из индекса страницу, которая может быть нужна → `noindex,follow` (не Disallow).
- Хочешь сэкономить crawl budget на крупных автогенерируемых разделах → `Disallow:`.
- Disallow + noindex одновременно = баг: краулер не зайдёт и не увидит noindex.

---

## INDEX/NOINDEX MATRIX (default policy)

| Тип страницы | Индекс? | Follow? | Mechanism |
|---|---|---|---|
| Homepage | ✅ index | ✅ follow | default (no meta) или `index,follow` явно |
| Service / commercial landing | ✅ index | ✅ follow | default |
| Pillar / hub guide | ✅ index | ✅ follow | default |
| Supporting guide / blog post | ✅ index | ✅ follow | default |
| Author landing `/about/experts/{slug}/` | ✅ index | ✅ follow | default |
| About / Contact | ✅ index | ✅ follow | default |
| Privacy / Terms / Cookie | ✅ index | ✅ follow | default (нужны для trust signal) |
| 404 page itself | ❌ noindex | ✅ follow | server returns 404 (не нужно noindex) |
| Sitemap HTML (`/sitemap/`) | ❌ noindex | ✅ follow | `noindex,follow` |
| Tag archive / category-with-thin-content | ❌ noindex | ✅ follow | `noindex,follow` |
| Search results (`/search/?q=...`) | ❌ noindex | ✅ follow | + `Disallow: /search/` см. [RULE-SITE-SEARCH.md](RULE-SITE-SEARCH.md) |
| Filter / sort / pagination duplicates (page 2+) | depends | depends | см. [RULE-PAGINATION.md](RULE-PAGINATION.md) |
| Staging / preview / test pages | ❌ noindex | ❌ nofollow | `noindex,nofollow` + `X-Robots-Tag: noindex` + Basic Auth |
| Thank-you / form-success page | ❌ noindex | ✅ follow | `noindex,follow` |
| Account / dashboard / authenticated zone | ❌ noindex | ❌ nofollow | `noindex,nofollow` + Disallow по auth-pattern |
| Print stylesheet variants (`?print=1`) | ❌ noindex | ✅ follow | canonical + noindex |
| API endpoints (JSON, XML) | n/a | n/a | `Disallow:` если crawl-spam |

---

## РЕАЛИЗАЦИЯ

### Per-page meta robots

```html
<head>
  <!-- Если index,follow — meta можно опустить (это default) -->
  <meta name="robots" content="noindex,follow">
</head>
```

Дополнительные директивы при необходимости:
- `noimageindex` — не индексировать картинки страницы
- `nosnippet` — не показывать сниппет в SERP
- `max-snippet:N` — ограничить длину сниппета
- `max-image-preview:large|standard|none`
- `unavailable_after: YYYY-MM-DD` — temporary content (промо)

### X-Robots-Tag header (для не-HTML файлов)

В `_headers` (Cloudflare Pages):

```
/private/*
  X-Robots-Tag: noindex, nofollow

/*.pdf
  X-Robots-Tag: noindex
```

**Кейс:** PDF-документы, которые мы не хотим в индексе (внутренние шаблоны, формы заявок).

### robots.txt — universal template

```
# robots.txt — {domain}
# Last updated: YYYY-MM-DD

User-agent: *
Allow: /

# Search results — heavy crawl waste
Disallow: /search/
Disallow: /*?q=
Disallow: /*?s=

# Filter / sort parameters
Disallow: /*?sort=
Disallow: /*?filter=
Disallow: /*?utm_

# Account / authenticated zones
Disallow: /account/
Disallow: /dashboard/
Disallow: /admin/

# Server-internal
Disallow: /cgi-bin/
Disallow: /tmp/
Disallow: /backup/

# Sitemap
Sitemap: https://{domain}/sitemap.xml
```

**Запрещено:**
- `Disallow: /` в production (полная блокировка случается = катастрофа).
- Disallow страниц, которые имеют backlinks (они останутся в индексе как «URL only», без сниппета — хуже, чем noindex).
- Disallow для страниц, которые нужно вывести из индекса (используй noindex).

### Crawl-delay

Для большинства проектов — не задавать (Google игнорирует). Для Yandex / Bing допустимо при доказанной нагрузке.

---

## CRAWL BUDGET ОПТИМИЗАЦИЯ

Применимо к сайтам ≥ 1000 страниц (для меньших — irrelevant).

1. **Sitemap сегментирован** по типам контента (services, guides, blog, news) — Google может приоритизировать.
2. **Internal linking flat** — pillar в 1 клик от homepage (см. [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md)).
3. **Удалить orphan + low-value страницы** (см. [RULE-REDIRECT-TESTING.md §3.3](RULE-REDIRECT-TESTING.md)).
4. **Параметрические URL — Disallow или canonical** (не позволять crawl разные комбинации фильтров).
5. **Faceted navigation** — закрыть от crawl те facet-комбинации, которые не имеют поискового спроса.
6. **GSC → Crawl Stats** — мониторить, какой % crawl уходит на 4xx/5xx/redirect chains. Цель: > 80% crawl на 200-страницы.

---

## STAGING / PREVIEW SAFETY

Production deploy не должен случайно унаследовать staging-noindex.

- **Staging URL:** Basic Auth + `X-Robots-Tag: noindex, nofollow` + `<meta name="robots" content="noindex,nofollow">`.
- **Staging robots.txt:** `Disallow: /` (только на staging-домене / pages.dev).
- **Production robots.txt:** template из §robots.txt выше (без Disallow: /).
- **Pre-deploy check:** убедиться, что production не отдаёт staging-flag (smoke test в [RULE-REDIRECT-TESTING.md](RULE-REDIRECT-TESTING.md)).

**Cloudflare Pages специфика:** `pages.dev` preview-deployment по умолчанию не индексируется (CF добавляет `X-Robots-Tag: noindex`), но custom domain — да. Убедиться, что для production custom domain нет наследования staging-meta.

---

## АРТЕФАКТ: `INDEXING-POLICY.md` (опционально)

Для сайтов > 100 страниц — отдельный документ:

```markdown
# Indexing policy — {project}
**Last updated:** YYYY-MM-DD

## Default
All pages: index,follow (если не указано иное)

## Overrides per-section
| URL pattern | Policy | Mechanism | Reason |
|---|---|---|---|
| /search/ | noindex,follow + Disallow | meta + robots | search results — endless variations |
| /account/* | noindex,nofollow + Disallow | meta + robots | authenticated zone |
| /tag/{slug}/ | noindex,follow | meta | thin content archives |
| /*?utm_* | canonical to clean URL | rel=canonical | tracking params |
| /staging-* | noindex,nofollow + Basic Auth | meta + headers | preview safety |
```

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Default = index,follow.** Не пишем `<meta robots>` без необходимости.
2. **Никогда `Disallow: /` на production.**
3. **Не комбинировать Disallow + noindex** на одном URL (краулер не увидит noindex).
4. **Search results, filter combinations, account pages — noindex (или Disallow для крупных сайтов).**
5. **PDF/документы → X-Robots-Tag**, не скрытым meta (HTML meta не работает для бинарников).
6. **Staging изолирован** — Basic Auth + полный noindex.
7. **Sitemap содержит ТОЛЬКО index-able URL.** Disallow/noindex URL в sitemap = противоречие сигналов.
8. **GSC Coverage report — мониторить ежемесячно.** Соотношение Submitted / Indexed должно быть ≥ 90% (исключения — known patterns).

---

## ЧТО ЗАПРЕЩЕНО

- Disallow для страниц с входящими ссылками (URL появится в индексе без сниппета — хуже).
- Noindex на canonical target (если `/page/` canonical, нельзя его noindex'ить).
- `noindex,nofollow` без причины (теряется flow на legitimate ссылки).
- `Disallow: /` на production случайно.
- Staging-noindex просочился в production deploy.
- HTTP 200 + meta noindex для удалённой страницы (используй 410 Gone).
- Sitemap содержит noindex URL.
- `noindex` для CSS/JS файлов (Google не сможет рендерить страницу).

---

## АНТИПАТТЕРНЫ

1. **Robots.txt блокирует /css/ и /js/** → Google не видит layout → broken Mobile-Friendly Test.
2. **`Disallow:` потом задумались, что страница нужна** → backlinks к ней в индексе как URL-only.
3. **Параметрический URL индексируется параллельно с canonical** → split signals, никто не ранжируется.
4. **Staging проиндексирован** → duplicate content + manual penalty risk.
5. **Massive `Disallow:` после deindex без 410** → URL остаются в индексе с устаревшим snippet.
6. **`<meta robots="noindex">` через JS** — некоторые crawlers не выполняют JS, видят index.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) | Canonical strategy + параметры. |
| [RULE-PAGINATION.md](RULE-PAGINATION.md) | Pagination noindex policy. |
| [RULE-SITE-SEARCH.md](RULE-SITE-SEARCH.md) | Search results page — noindex + Disallow. |
| [RULE-SEO.md](RULE-SEO.md) | Sitemap.xml только index-able URL. |
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | `generate_sitemap.js` фильтрует noindex pages. |
| [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md) | `_headers` для X-Robots-Tag. |
| [RULE-REDIRECT-TESTING.md](RULE-REDIRECT-TESTING.md) | Smoke test проверяет staging-noindex не утёк в prod. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: meta robots соответствует policy для типа страницы. |

---

*Этот файл — обязательный. Default policy + overrides фиксируются в `INDEXING-POLICY.md` или в `CLAUDE.md`.*
