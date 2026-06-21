# 06. Создание одной страницы: deep-dive

В файле [04-pipeline-overview.md](04-pipeline-overview.md) — обзор 4 gate. Здесь то же самое, но с **деталями**: что именно делает каждый subagent, какие артефакты на выходе каждого шага, как защищаемся от типовых ошибок.

Читайте этот файл, когда будете делать свою первую страницу.

---

## Концепт: **каждая страница = контракт**

Страница, которая ранжируется, собирается из трёх независимых контрактов:

1. **Контракт с поисковиком:** H1 правильный, schema валидная, canonical свой, sitemap знает о странице.
2. **Контракт с пользователем:** контент покрывает интент, цифры конкретные, ссылки не битые, форма работает.
3. **Контракт с процессом студии:** факт в тексте → трассируется к строке брифа → трассируется к URL первоисточника.

Когда вы работаете над страницей, вы обслуживаете все три контракта одновременно. Gate 0 → Gate 4 — это порядок, в котором каждый контракт формируется.

---

## Gate 0 — Кластер страницы

У каждой страницы есть **уникальный cluster_id** в `research/clusters/CLUSTERS.md`:

```
| cluster_id | primary_kw           | intent     | page_type  | url_slug              | status      |
|------------|----------------------|------------|------------|-----------------------|-------------|
| 0042       | company formation X  | commercial | supporting | /services/formation-x | brief-pending |
```

**Никогда не создаём страницу без записи в CLUSTERS.md.** Если нашли "хорошую тему" в процессе работы — сначала возвращаемся на Gate 0, добавляем строку, потом пишем.

**Антипаттерн:** назначать URL вручную. Если нужно сменить URL — правим `url_slug` в CLUSTERS.md, потом создаём страницу.

---

## Gate 1 — Research для одной страницы

### Шаг 1.1. Проверить shared wiki

```bash
olw query "что такое <concept>" --vault "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/knowledge-base"
```

Или прочитать `knowledge-base/wiki/<Concept>.md`. Если wiki покрывает тему — используем её как первичный контекст, но верифицируем ключевые цифры свежим WebFetch.

### Шаг 1.2. Определить первоисточники

Типичный список для B2B-сайтов:
- Регулятор ниши (отраслевая комиссия / надзор).
- Закон / статут (gov-портал, не блог).
- Налоговая служба.
- Реестр (Handelsregister, Trade Register, Companies House — в зависимости от юрисдикции).
- Статистическое ведомство (если нужны рыночные цифры).

### Шаг 1.3. WebFetch первоисточников

В Claude Code:
- **"Сделай WebFetch на <regulator URL>, выпиши артикулы / статьи, которые касаются <topic>, с точными номерами и датами"**.

Собираем:
- URL + дата доступа.
- Точные article/section numbers.
- Ключевые цифры (капитал, сроки, пороги).

### Шаг 1.4. DataForSEO — keyword snapshot

Minimum для страницы:
- Primary keyword + SV + CPC + competition.
- 3–5 secondary keywords + SV.
- SERP top-10 + featured snippet + People Also Ask.

Обычно делается через Python-модуль `data_sources/modules/dataforseo.py` в проекте.

### Шаг 1.5. Known unknowns

Что не удалось вытянуть (заблокирован gov-портал, PDF на локальном языке, API недоступно) — **задокументировать**. В брифе на Gate 2 будет секция `Known unknowns` с меткой "Best available estimate — PRIMARY SOURCE NOT ACCESSIBLE".

**Gate 1 закрыт:** есть список URL первоисточников + конкретные факты с цитатами + keyword data.

---

## Gate 2 — Brief

Файл: `drafts/briefs/{slug}.md`.

Шаблон — в `RULE-PAGE-CREATION-PIPELINE.md` Шаг 2. Основные секции:

```markdown
# Brief — {slug}
**Created:** YYYY-MM-DD · **Source keyword:** {primary keyword}

## Regulator
- Name, URL, scope

## Statute / Regulation
- Name, date, number, URL, ключевые статьи (с one-line summary)

## Licence / Service class
- Type, мин-капитал, security deposit, substance requirements

## Timeline
- Pre-application, regulator review, post-licensing ramp, total

## Tax
- Corporate tax rate, concessions, sector-specific rules

## Compliance
- AML/CFT regime, Travel Rule threshold, STR deadlines, MLRO qualifications

## Key events / timeline

## Recent market data

## Sources
1. {regulator URL} — accessed YYYY-MM-DD
2. {statute URL}

## Known unknowns
- {fact} — primary source {URL} returned 403
```

**Золотое правило:** ничего, что не подкреплено ссылкой в `## Sources`, не должно попадать в бриф. Никаких "я помню, это примерно X".

**Gate 2 закрыт:** бриф заполнен, Sources ссылается только на whitelist (см. `RULE-AUTHORITY-SOURCES.md`), Known unknowns помечены, клиентский reviewer одобрил.

---

## Gate 2.5 — Design reconnaissance для одной страницы

Обычно Gate 2.5 делается **один раз на весь проект**, не per-page. Результат — единый `DESIGN.md` — потребляется всеми страницами на Gate 3 и Gate 4.

Детально — [07-design-workflow.md](07-design-workflow.md).

---

## Gate 3 — Структура страницы

Файл: `research/structures/{slug}.md` (или `drafts/structure/{slug}.md`).

### Входы на gate

- `drafts/briefs/{slug}.md` (факты)
- `DESIGN.md` (визуальный язык)
- `TAXONOMY.md` (URL-структура сайта)
- `INTERLINKING.md` (карта внутренних ссылок)
- `PERSONAS.md` (автор страницы для EEAT)
- `research/deep/{slug}.md` (deep-research от DeerFlow, если был)
- SERP top-10 + PAA

### 13 обязательных элементов структуры

Каждый subagent, который делает Gate 3, обязан выдать все 13:

1. **Search intent coverage** — какой интент, какие подинтенты SERP top-5 покрыты.
2. **H2-карта** — список H2 с 1-строчным описанием каждого. ≥8 для commercial, ≥10 для YMYL. Последняя = FAQ.
3. **FAQ 10–15 пар** — вопросы из PAA + SERP featured snippets + типовые вопросы клиента. Ответы 40–60 слов (для snippet capture).
4. **Schema plan** — JSON-LD `@graph`: type-specific (Article/Service/Product) + WebPage + BreadcrumbList + FAQPage + Person (если автор).
5. **EEAT closure:**
   - Experience: "From our practice" блок с кумулятивными числами.
   - Expertise: visible byline + reviewed-by.
   - Authority: 6–12 outbound auth-links из whitelist.
   - Trust: footer, canonical, HTTPS, last-updated.
6. **Internal linking plan** — inbound (откуда + anchors) + outbound (target + anchors) — минимум 5 inline internal links с anchor diversity (exact 10–20% / partial 30–40% / branded / generic / long-tail).
7. **Images plan** — hero (1200×520), inline (380×480), portrait, OG (1200×630). Каждое = 6 полей брифа (subject, composition, mood, palette, style, negatives) + alt + filename.
8. **Title + meta + OG** — title 50–60ch, meta 140–160ch, OG image 1200×630.
9. **AI extraction patterns** — ≥3 из 6 (definition block, comparison table, step list, data points с citations, FAQ, source attribution).
10. **Featured snippet targets** — если в SERP есть snippet, спроектировать формат: paragraph (40–60 слов), list (4–8), table (2–6×3–10).
11. **Accessibility plan** — один H1, иерархия H2/H3, semantic landmarks, `<label>` для форм, focus-visible, alt.
12. **Word count target** — среднее топ-3 SERP + 10–20%. Не ниже 1500 для commercial, 2500+ для YMYL.
13. **Special-case checks** — pagination / search / multilang / local — если применимо.

### Как это делается технически

**Для одной страницы:** Claude Code в вашей сессии открывает `promts/Промт для разработки структуры страницы.md` + вышеуказанные входы и выдаёт структуру.

**Для массового производства (10+ страниц):** через `superpowers:dispatching-parallel-agents`, батч 4–6 subagents, **один subagent = одна страница**. Каждый получает:
- `research/_subagent-context.md` (project-specific context pack)
- Полный (неурезанный) текст промта — не пересказ, литерально
- Бриф + deep-research + CLUSTERS row + facts-pack

Выход: `research/structures/{slug}.md`, 400–900 строк.

**Антипаттерны:**
- "Давай я выдам тебе все 20 структур в одном ответе" — гарантированно обрежутся.
- Сокращать текст промта под context limit — subagent не выполнит все 7 шагов.
- Пересказывать промт вместо передачи литерально.
- Один subagent на несколько страниц — смешение контекстов.

**Gate 3 закрыт:** `research/structures/{slug}.md` содержит все 13 элементов, клиентский reviewer одобрил (или спецификации проекта одобрены автоматически).

---

## Gate 4 — Вёрстка и контент

Файл: `output/{slug}/index.html`.

### Правила вёрстки

Каждое правило — отдельный `RULE-*.md`, читайте их по мере надобности. Коротко:

**HTML-костяк** (`RULE-HTML-STRUCTURE.md`):
- `<!DOCTYPE html>` + `<html lang="en">`
- `<meta charset="UTF-8">` + `<meta name="viewport">` + `<link rel="canonical">`
- `<header>` → `<main>` → `<footer>` (semantic landmarks)
- Один `<h1>`, иерархия H2/H3/H4 без пропусков уровней.

**CSS** (`RULE-CSS-DESIGN.md`):
- Внешние стили в `output/css/`, подключаются через `<link rel="stylesheet">`.
- **Нет inline `<style>`**. **Нет inline `style="..."`**.
- Tokens в `tokens.css`, utility classes в `components.css`, page-specific в `pages.css`.

**JS** (`RULE-JAVASCRIPT.md`):
- Vanilla JS, внешние файлы, `defer`.
- Нет jQuery / React / Vue.
- Нет `var` — `const` / `let`.
- `<script type="application/ld+json">` inline разрешён (требование Google для schema).

**Images** (`RULE-IMAGES.md`):
- `width` + `height` обязательны (CLS защита).
- `loading="lazy"` для below-the-fold, `fetchpriority="high"` для hero.
- AVIF primary + WebP fallback + JPG ultimate.
- Alt текст — описательный, не stuffed.

**Ссылки:**
- Outbound: `rel="nofollow noopener noreferrer" target="_blank"` + deep-link на конкретный источник.
- Internal: без `nofollow`, anchor diversity.
- ≥5 inline internal links.

**Inline citations:**
- На каждый factual claim — ссылка на Tier-1 источник.
- См. `RULE-AI-CITABILITY.md §6`.

**FAQ sync:**
- HTML FAQ (обычно `<details><summary>` или H3/p в гайдах) и JSON-LD `FAQPage.mainEntity` — **синхронизированы слово-в-слово** (summary === name, p === answer text).
- Рассинхронизация убивает Rich Results.

**Em-dash:**
- Ноль em-dashes `—` в visible тексте.
- En-dash `–` разрешён ТОЛЬКО для числовых диапазонов: `3–6 months`.
- Для пояснений — запятая, точка, двоеточие, скобки.

**Запрещённая лексика** (`RULE-NEVER-DO.md`):
- `comprehensive`, `robust`, `seamless`, `cutting-edge`, `state-of-the-art`, `leverage`, `utilize`, `delve into`, `navigate the complexities`, `in today's`, `ever-evolving`, `dynamic landscape`, `it is important to note`, `in summary`, `tapestry`, `realm`, `journey`.

**Practitioner voice:**
- Не "we provide solutions that allow clients to...", а "we filed 22 applications between 2019 and 2025, 14 approved".
- "In our experience", "the common trap is", "contrast this with how Y handles the same issue".

### Как это делается технически

**Для одной страницы:** Claude Code пишет HTML на основе структуры + брифа + design-system. Важно: Claude работает **с брифом открытым** — любой факт → look up в брифе.

**Для массового производства:** `superpowers:dispatching-parallel-agents`, батч **2–3** subagent'а (не 4–6 — HTML тяжёлый по токенам, late-truncation risk). Каждый subagent получает:
- `research/_subagent-context.md`
- `research/briefs/{slug}.md` — единственный источник фактов
- `research/structures/{slug}.md` — утверждённая структура
- `research/deep/{slug}.md` — SERP-matched формулировки
- `DESIGN.md` + partials + CSS paths — из `CLAUDE.md`

Выход — production-ready HTML-файл в `output/{slug}/index.html`. Word count соответствует target из структуры.

### Parent orchestrator — что делает ПОСЛЕ Stage C

После сбора батча всех N страниц:

```bash
# 1. inline partials (header, footer, svg-sprite) во все HTML-файлы
node scripts/build-partials.js

# 2. inject / update JSON-LD @graph во все <head>
node scripts/add_schema.js

# 3. regenerate sitemap.xml из output/
node scripts/generate_sitemap.js

# 4. regenerate _redirects
node scripts/generate_redirects.js

# 5. pre-deploy gate — 11 блокеров + cross-file drift check
node scripts/seo-checklist-audit.js
# если !== 0 issues — править страницы, повторить
```

Только после green `seo-checklist-audit.js` → `npx wrangler pages deploy`.

### QA по `RULE-PAGE-CREATION-PIPELINE.md` §ДЛЯ РУКОВОДИТЕЛЯ

Для каждой страницы перед публикацией — чеклист:

**Foundation артефакты:**
- [ ] Запись в `CLUSTERS.md` с уникальным cluster_id, primary kw, intent, page_type, url_slug
- [ ] `drafts/briefs/{slug}.md` заполнен, Sources в whitelist
- [ ] `drafts/structure/{slug}.md` (или `research/structures/{slug}.md`) со всеми 13 элементами
- [ ] Запись в `INTERLINKING.md` (inbound + outbound с anchor texts)
- [ ] Author + reviewer в `AUTHORS-MAP.md`, оба в `PERSONAS.md`
- [ ] Image briefs созданы, файлы получены

**Страница содержит:**
- [ ] H2 совпадают с планом, question-form для info-страниц
- [ ] FAQ 10–15 синхронизированы слово-в-слово с FAQPage schema
- [ ] ≥3 AI-extraction patterns (definition / table / list / data points / FAQ / inline citations)
- [ ] Featured snippet target в первой трети страницы (если SERP имеет snippet)
- [ ] Visible byline + reviewed-by (для YMYL)
- [ ] "From our practice" блок (E¹) или явный waiver
- [ ] ≥6 outbound auth-links с `nofollow noopener target="_blank"` + deep-links + whitelist
- [ ] ≥5 inline internal links с anchor diversity
- [ ] Title 50–60ch + meta 140–160ch + OG image 1200×630
- [ ] Canonical self + правильный trailing slash
- [ ] Lighthouse Accessibility ≥ 95
- [ ] Schema валидна (Rich Results Test), type-specific
- [ ] `grep -c '—' output/{slug}/index.html` == 0 (нет em-dashes)
- [ ] hreflang reciprocal (если multilang)

**После deploy:**
- [ ] Smoke test пройден (page 200 status, canonical отвечает, sitemap содержит URL)
- [ ] `MASTER.md` / `CLUSTERS.md` статус обновлён (`brief-pending → live`)

Нет артефакта = блокировка публикации.

---

## Частые ошибки на gate 4 (и как их не допустить)

| Ошибка | Причина | Защита |
|---|---|---|
| Факт в тексте ≠ факт в брифе | "Писал по памяти" | Claude работает с открытым брифом, faq subagent получает бриф на вход |
| FAQ HTML ≠ FAQPage JSON-LD | Редактирование только HTML или только JSON | Автогенерация из одного источника; audit-скрипт сравнивает |
| Em-dash попал | Автозамена WYSIWYG / copy-paste из Word | `grep -c '—'` в pre-deploy check; правило `RULE-NEVER-DO` |
| Canonical не self | Copy-paste из другой страницы | Шаблон `BaseLayout` генерит canonical автоматически из URL |
| H1 отсутствует или 2+ | Невнимательная вёрстка | `seo-checklist-audit.js` блокирует |
| OG-image отсутствует | Забыли | Audit-скрипт блокирует |
| Внутренние ссылки < 5 | Не прошли по INTERLINKING.md | Параметр проверяется вручную + частично audit |
| Schema type-specific отсутствует | Только WebPage + BreadcrumbList | Audit + ручная валидация через Google Rich Results Test |

---

## Дальше

- [07-design-workflow.md](07-design-workflow.md) — как делается дизайн-система проекта.
- [08-knowledge-base.md](08-knowledge-base.md) — как использовать wiki для research.
- [09-deployment.md](09-deployment.md) — pre-deploy pipeline детально.
- [10-troubleshooting.md](10-troubleshooting.md) — типовые баги.
