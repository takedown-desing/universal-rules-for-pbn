# 04. Конвейер: Gate 0 → Gate 4

Это **главная ментальная модель** нашей работы. Всё, что мы делаем — одна страница или 60 страниц — проходит через этот конвейер. Нарушать порядок нельзя.

Полное каноническое описание — `RULE-PAGE-CREATION-PIPELINE.md`. Здесь даю упрощённую карту и объяснение "для нового сотрудника".

---

## Общая картина

```
                  ┌──────────────────────────────┐
                  │    Gate 0: Кластеризация     │
                  │   keywords → CLUSTERS.md     │
                  │  1 кластер = 1 URL / страница │
                  └──────────────┬───────────────┘
                                 │
                                 ▼
                  ┌──────────────────────────────┐
                  │   Gate 1: Research (factы)   │
                  │  первоисточники, DeerFlow,   │
                  │  WebFetch законов / регуляторов│
                  └──────────────┬───────────────┘
                                 │
                                 ▼
                  ┌──────────────────────────────┐
                  │     Gate 2: Brief (факты)    │
                  │   drafts/briefs/{slug}.md    │
                  │  единственный источник правды│
                  └──────┬───────────────┬───────┘
                         │               │
                         │   параллельно │
                         │               ▼
                         │    ┌──────────────────────┐
                         │    │  Gate 2.5: Design    │
                         │    │  reconnaissance      │
                         │    │  (если есть          │
                         │    │  [design-reference]  │
                         │    │  конкуренты)         │
                         │    │    → DESIGN.md       │
                         │    └──────┬───────────────┘
                         │           │
                         ▼           ▼
                  ┌──────────────────────────────┐
                  │   Gate 3: Структура страницы │
                  │  H1/H2/H3, FAQ, schema plan, │
                  │  internal links, image slots │
                  │    drafts/structure/{slug}.md│
                  └──────────────┬───────────────┘
                                 │
                                 ▼
                  ┌──────────────────────────────┐
                  │  Gate 4: Вёрстка + контент   │
                  │  HTML + inline citations +   │
                  │  JSON-LD + FAQ byte-for-byte │
                  │       output/{slug}/index.html│
                  └──────────────┬───────────────┘
                                 │
                                 ▼
                  ┌──────────────────────────────┐
                  │   Deploy pipeline → live     │
                  │  schema → sitemap → audit →  │
                  │        wrangler deploy       │
                  └──────────────────────────────┘
```

Переход между gate — только при наличии **артефакта** предыдущего gate. Нет брифа — нельзя делать структуру. Нет структуры — нельзя писать HTML.

---

## Каждый gate коротко

### Gate 0 — Кластеризация

**Вопрос:** какие поисковые запросы целевой аудитории мы будем покрывать, и какой URL получит каждый кластер?

**Входы:**
- Raw keyword research (из DataForSEO, Ahrefs, ручной сбор из SERP по "якорям")
- Брендовое позиционирование клиента (из `master.md`)

**Процесс:**
- Собрать 300–600 ключевых фраз вокруг темы проекта
- Для каждой получить SERP top-10
- Кластеризовать по **SERP-overlap** (если у двух запросов ≥5 общих URL в топ-10 — они один кластер)
- Для каждого кластера определить: primary kw, intent (info/nav/commercial/transactional), page_type (pillar/supporting/guide/location), URL slug

**Выход:** `research/clusters/CLUSTERS.md` — таблица [cluster_id, primary kw, intent, page_type, url_slug, status].

**Gate 0 закрыт, когда:** у каждой будущей страницы есть строка в CLUSTERS.md с уникальным slug.

Полностью — `RULE-KEYWORD-CLUSTERING.md`.

### Gate 1 — Research

**Вопрос:** какие факты (цифры, даты, статьи закона, суммы, сроки) мы будем использовать на странице?

**Источники (приоритет):**
1. **Первоисточники:** регулятор (BaFin, FMA, FINMA, MAS, SEC и т.д.), законодательные порталы (eur-lex, admin.ch, fedlex), gov-сайты, налоговые службы.
2. **Shared wiki** (`knowledge-base/wiki/`) — если концепт уже разобран предыдущим проектом.
3. **DeerFlow** — для быстрого первичного прохода по новой теме или домену (потом всё равно верифицировать через первоисточник).
4. **НЕ используем** блоги конкурентов как источник правды, только как cross-reference.

**Инструменты:**
- `WebFetch` — прямое скачивание regulatory pages.
- DeerFlow (`http://localhost:2026/api/chat`) — deep research.
- `olw query "..."` — поиск по wiki.
- DataForSEO — для SERP/volume данных.

**Для массовых проектов (10+ страниц):** батч-пайплайн в `universal-rules-pbn\scripts\deep-research\` — один subagent на каждую страницу последовательно, выход — `research/deep/{slug}.md`.

**Gate 1 закрыт, когда:** для каждой страницы собран список первоисточников с URL и датой доступа, выписаны конкретные статьи/параграфы, на которые будем ссылаться.

Полностью — `RULE-PAGE-CREATION-PIPELINE.md` Шаг 1 + `RULE-DEEP-RESEARCH.md`.

### Gate 2 — Brief

**Вопрос:** все факты из Gate 1 зафиксированы в одном файле, чтобы при написании HTML мы не "вспоминали по памяти"?

**Файл:** `drafts/briefs/{slug}.md`

**Обязательные секции брифа:**
```
# Brief — {slug}
## Regulator
## Statute / Regulation (имя, дата, URL, статьи)
## Licence / Service class (тип, мин-капитал, substance)
## Timeline (pre-app, review, post-licensing)
## Tax (ставка, концессии)
## Compliance (AML/CFT, Travel Rule, STR, MLRO)
## Key events / timeline
## Recent market data (число лицензиатов, notable approvals)
## Sources (URLs с датой access)
## Known unknowns (что не получилось найти)
```

**Золотое правило:** при написании HTML на Gate 4 **все** цифры/даты/статьи берутся исключительно из брифа. Не из памяти, не из universal knowledge, не из другого брифа без cross-ref.

**Gate 2 закрыт, когда:** бриф существует, все секции заполнены, `## Sources` ссылается только на whitelist-регуляторов, все `Known unknowns` помечены.

Полностью — `RULE-PAGE-CREATION-PIPELINE.md` Шаг 2.

### Gate 2.5 — Design reconnaissance (опционально)

**Когда запускать:** в `master.md §Competitors` есть ≥2 URL с тегом `[design-reference]`.
**Когда пропускать:** конкуренты не даны клиентом — DESIGN.md строится от `awesome-design-md\` inspiration.

**Процесс:**
1. Прочитать `master.md §Competitors`, отфильтровать `[design-reference]`, сгруппировать по hostname.
2. На каждого конкурента — 3–5 URL (home + service + listing + contact + long-form). Если клиент дал только корневой — расширить и закоммитить.
3. Последовательно (**не параллельно**) по одному конкуренту:
   - Создать scratch-папку в `seomachine\projects\{client}-design-harvest-{competitor}\`.
   - `npm install`, запустить `/clone-website <urls>` с инструкцией **"Phase 1–3 only, no React builders"**.
   - QA extraction артефактов (tokens, components, layout — см. `RULE-WEBSITE-CLONER.md`).
   - Harvest в `{client-project}/drafts/design-harvest/competitorX/`.
   - Удалить scratch.
4. Synthesis: один subagent merge'ит все harvested profiles + 2–3 inspiration из `awesome-design-md\` → единый `{client-project}/DESIGN.md`.

**Gate 2.5 закрыт, когда:** `DESIGN.md` существует, tokens в `oklch`, минимум 3 источника синтеза указаны, anti-patterns конкурентов зафиксированы.

Полностью — `RULE-WEBSITE-CLONER.md` и [07-design-workflow.md](07-design-workflow.md).

### Gate 3 — Структура

**Вопрос:** как будет устроена страница — H2/H3, FAQ, картинки, meta, schema — **до написания единого предложения**?

**Входы на gate:** бриф (Gate 2) + `DESIGN.md` (Gate 2.5) + `TAXONOMY.md` + `INTERLINKING.md` + SERP top-10 + PAA + `PERSONAS.md`.

**Обязательные элементы структуры (13 штук):**
1. Search intent coverage (info/nav/commercial/transactional + подинтенты)
2. H2-карта (минимум 8 для коммерческой, 10+ для YMYL, последняя = FAQ)
3. FAQ 10–15 пар Q/A, ответы 40–60 слов, все дублируются в `FAQPage.mainEntity` JSON-LD
4. Schema-карта (`Article`/`Service`/`Product` + `WebPage` + `BreadcrumbList` + `FAQPage` + `Person` если автор)
5. EEAT closure (Experience / Expertise / Authority / Trust)
6. Internal linking plan (inbound + outbound с anchor diversity)
7. Images plan (hero, inline, portrait, OG — 6 полей брифа на каждый)
8. Title + meta + OG (50–60ch / 140–160ch / 1200×630 OG)
9. AI extraction patterns (≥3 из 6)
10. Featured snippet targets (если в SERP есть snippet)
11. Accessibility plan (один H1, landmarks, alt, focus-visible)
12. Word count target (среднее топ-3 SERP + 10–20%)
13. Special-case (pagination / search / multilang / local — если применимо)

**Инструмент для массового Gate 3:** `superpowers:dispatching-parallel-agents`, **один subagent = одна страница**, батчи 4–6 параллельно. Каждый subagent получает полный (неурезанный) текст промта `universal-rules-pbn\promts\Промт для разработки структуры страницы.md` + project context + бриф + deep-research.

**Выход:** `research/structures/{slug}.md` — 400–900 строк со всеми 13 элементами.

**Запрещено на Gate 3:** писать содержимое абзацев (только заголовки + 1-строчные описания); начинать HTML.

Полностью — `RULE-PAGE-CREATION-PIPELINE.md` Шаг 3.

### Gate 4 — Вёрстка и контент

**Вопрос:** собрать страницу в production-ready HTML по утверждённой структуре.

**Правила вёрстки:**
- `RULE-HTML-STRUCTURE.md` (head, meta, viewport, semantic landmarks)
- `RULE-CSS-DESIGN.md` (внешние CSS-файлы, без inline style)
- `RULE-JAVASCRIPT.md` (vanilla JS, без framework)
- `RULE-IMAGES.md` (alt, width, height, lazy, eager на hero)
- `RULE-SEO.md` (canonical, sitemap, robots)
- `RULE-FORMS.md` (Cloudflare Function + Turnstile + honeypot + Resend + Telegram)

**Критичные детали:**
- Каждый факт в тексте → трассируется к строке брифа. Нет факта в брифе — вернуться на Gate 1, дополнить.
- FAQ HTML (`<details>/<summary>`) и JSON-LD `FAQPage.mainEntity` — **синхронизированы слово-в-слово**.
- Outbound links — `rel="nofollow noopener" target="_blank"`, deep-link на источник.
- Inline citations к Tier-1 источникам на каждый factual claim.
- **Em-dashes `—` запрещены.** Только запятая / точка / двоеточие / скобки. En-dash `–` разрешён ТОЛЬКО для числовых диапазонов.
- Featured snippet форматы строго по `RULE-FEATURED-SNIPPETS.md`.

**Инструмент для массового Gate 4:** `superpowers:dispatching-parallel-agents`, **один subagent = одна страница**, батчи **2–3** параллельно (не 4–6 — HTML с JSON-LD тяжёлый, риск truncation).

**Выход:** production-ready HTML в `output/{slug}/index.html`, 1500+ слов для commercial, 2500+ для YMYL.

**После вёрстки (parent orchestrator):**
```bash
node scripts/build-partials.js        # 1
node scripts/add_schema.js            # 2
node scripts/generate_sitemap.js      # 3
node scripts/generate_redirects.js    # 4
node scripts/seo-checklist-audit.js   # 5 — pre-deploy gate, 0 issues
npx wrangler pages deploy output \     # 6
  --project-name=<name> --branch=main
```

Этот pipeline обычно запускает GitHub Actions автоматически на каждый push в `main`.

Полностью — `RULE-PAGE-CREATION-PIPELINE.md` Шаг 4 + `RULE-AUTOMATION.md` + `RULE-DEPLOYMENT.md`.

---

## Три стадии для массовых проектов (10+ страниц)

Когда на проекте 10+ страниц одновременно (типичный запуск нового сайта), Gate 1, Gate 3, Gate 4 выполняются в **три стадии** через `superpowers:dispatching-parallel-agents`:

```
Stage A — Research   (DeerFlow, СТРОГО sequential — 1 страница за раз)
          ↓
Stage B — Structure  (параллельно, батчи 4–6 subagents)
          ↓
Stage C — Content    (параллельно, батчи 2–3 subagents)
```

**Почему Stage A sequential:** у DeerFlow в dev-mode concurrency-баг — при 2+ параллельных запросах один зависает.

**Почему Stage B допускает 4–6:** структура 400–900 строк, без тяжёлого JSON-LD — LLM справляется.

**Почему Stage C только 2–3:** финальный HTML 800–1500 строк + JSON-LD @graph — 4+ параллельно даёт late-truncation (обрезанная schema / FAQ / последняя H2).

**Правило через все три стадии:** один subagent = одна страница. Запрещено "давай выдам тебе 10 структур в одном ответе" — гарантированно обрежется.

Детально — `RULE-SUPERPOWERS.md` §Three-stage SEO pipeline.

---

## Антипаттерны конвейера (что делают новички и потом переделывают)

1. **Писать HTML без брифа** — выдуманные цифры, дорогой рерайт после.
2. **Писать HTML без структурного плана** — тонкий контент, пропущенные подинтенты SERP.
3. **Копировать у конкурентов** — заголовки/темы можно, предложения нет.
4. **Читать бриф и писать "по памяти"** — каждое число должно быть открыто в брифе в момент написания.
5. **Собирать бриф из Википедии** — только первоисточники.
6. **Пропускать FAQ** — 10–15 пар Q/A обязательны.
7. **HTML ≠ JSON-LD FAQ** — Rich snippet Google перестанет показываться.
8. **Em-dashes в прозе** — читается как AI.
9. **Публикация без deploy-pipeline** — sitemap и schema должны регенерироваться.
10. **Один subagent на несколько страниц** — смешение контекстов, обрезание деталей.
11. **Сокращать текст промта под context limit** — subagent не выполнит все шаги.

---

## Параллельные tracks (не per-page, а отдельные workflow)

Кроме трёх стадий Gate 1/3/4, `dispatching-parallel-agents` используется для ещё четырёх отдельных workflows:

| Track | Что делает | Batch size |
|---|---|---|
| **Site-wide SEO audit** | Один subagent на URL — применяет T.E.E.A. чеклист, пишет `audit/findings/{slug}.md` | 4–6 |
| **Content refresh** | Обновить 20+ устаревших страниц под новый закон / SERP shift | 2–3 |
| **Multilang translation** | Перевод готовой страницы в target locale с hreflang | 2–3 |
| **Author bios** | Генерация 10+ страниц авторов /authors/{id}/ + Person schema | 4–6 |

У каждого — свой шаблон subagent'а в `universal-rules-pbn\templates\`. Детали — `RULE-SUPERPOWERS.md`.

---

## Дальше

[05-new-site-walkthrough.md](05-new-site-walkthrough.md) — пошаговый сценарий запуска нового сайта с нуля.
