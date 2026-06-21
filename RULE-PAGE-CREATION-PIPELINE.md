# RULE: PAGE CREATION PIPELINE
# Обязательный порядок создания ЛЮБОЙ коммерческой/контентной страницы.
# Цель — не допускать переписывания страниц постфактум.

> **Принцип:** сначала кластеризация, потом исследование, потом факты, потом структура, потом верстка.
> Нарушение порядка приводит к дорогим рерайтам после публикации и внутренней каннибализации. Делаем один раз, делаем правильно.
>
> **Связанные правила:** [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) (Gate 0 — обязателен до Шага 1) · [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) · [RULE-SEO.md](RULE-SEO.md) · [SEO-CHECKLIST.md](SEO-CHECKLIST.md) · [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) · [RULE-IMAGES.md](RULE-IMAGES.md) · [RULE-CLAUDE-MD.md](RULE-CLAUDE-MD.md) · [RULE-PROJECT-INIT.md](RULE-PROJECT-INIT.md) · [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md) · [RULE-SUPERPOWERS.md](RULE-SUPERPOWERS.md) (process discipline: `brainstorming` на Gate 0, `writing-plans` для кластера, `dispatching-parallel-agents` для массового production Шагов 3 и 4, `verification-before-completion` перед финишем)

> **Исполняемая форма (2026-06):** шаги этого правила исполняются этапными скиллами —
> Шаг 0 → `/collect-queries`+`/plan-site` · Шаг 1 → `/page-research` · Шаг 2 → `/page-brief` ·
> Шаг 2.5 → `/design-site` (фаза 1) · Шаг 3 → `/page-structure` · Шаг 4 разделён: текст → `/page-content`,
> HTML-вёрстка → `/design-site` (фаза 2). Монолитный скилл `create-page` упразднён.

---

## КОГДА ПРИМЕНЯТЬ

| Страница | Применять? |
|---|---|
| Новая коммерческая страница (юрисдикция, услуга, товар, локация) | **ДА** |
| Новый pillar / hub / guide / сравнение | **ДА** |
| Переписывание существующей страницы, которая не ранжируется 60+ дней | **ДА** |
| Content refresh (закон изменился / данные устарели, 20+ страниц) | **ДА** — параллельно через `dispatching-parallel-agents` батч 2–3, template [`content-subagent-prompt.md` §Refresh mode](templates/content-subagent-prompt.md); детали — [RULE-SUPERPOWERS §Track 2](RULE-SUPERPOWERS.md) |
| Страница автора/эксперта | частично — шаги 1–2 пропускаются, обязательны 3–4 |
| Privacy / Terms / Cookie / Disclaimer / 404 / Sitemap / About / Contact | НЕТ (служебные) |

---

## ПОРЯДОК ШАГОВ (ЖЁСТКО ПОСЛЕДОВАТЕЛЬНО)

Каждый шаг имеет **gate** — нельзя переходить к следующему без артефакта предыдущего.

---

### ШАГ 0 — КЛАСТЕРИЗАЦИЯ (предусловие)

**Цель:** убедиться, что страница, которую мы собираемся писать, имеет запись в `research/clusters/CLUSTERS.md` с уникальным `cluster_id`, primary kw, intent, page_type, url_slug. Один кластер = одна страница.

**Действия:**
- Открыть `CLUSTERS.md` (см. [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md)).
- Найти строку с нашим primary kw. Если её нет — **СТОП**: сначала ре-кластеризация по RULE-KEYWORD-CLUSTERING, только потом возврат сюда.
- Если кластер существует, но статус `live` или назначен другому URL — это попытка каннибализации, не делаем новую страницу.

**Запрещено на шаге 0:**
- Создавать страницу под ключ без кластера
- Назначать вручную URL, отличный от `url_slug` в `CLUSTERS.md` (если нужно изменить — править `CLUSTERS.md`, не страницу)

**Gate 0:** в `CLUSTERS.md` существует строка с нашим primary kw, статус `brief-pending` или `backlog`, и `url_slug` свободен.

---

### ШАГ 1 — ИССЛЕДОВАНИЕ

**Цель:** собрать первичные факты из официальных источников. Не из конкурентов, не из обзоров, не из памяти. Только первоисточники.

> **Готовые исследовательские источники в shared knowledge-base** (использовать как стартовые справочники, затем верифицировать первоисточниками):
>
> Путь: `~/seomachine/universal-rules-pbn/knowledge-base\raw\<topic>\`
>
> Проверить наличие готовых материалов по теме проекта: `olw query "<concept>" --vault ~/seomachine/universal-rules-pbn/knowledge-base` или прочитать wiki-статьи напрямую. Если тема новая — собрать источники через WebFetch и опционально добавить в knowledge-base для будущих проектов. См. [RULE-KNOWLEDGE-BASE.md](RULE-KNOWLEDGE-BASE.md).

**Действия:**

0. **Сначала проверить shared knowledge-base** (см. [RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md)) на наличие готовых концепт-статей по теме:
   - `olw query "<concept>" --vault ~/seomachine/universal-rules-pbn/knowledge-base`, или
   - прочитать `~/seomachine/universal-rules-pbn/knowledge-base\wiki\<Concept>.md` напрямую.

   Если wiki покрывает тему — использовать как первичный кеш research (с обязательной проверкой актуальности через регулятора на шаге 1). Если тема новая — продолжить с шага 1 как обычно, а после получения материалов — опционально закинуть их в `knowledge-base/raw/<тема>/` для будущих проектов.

   **Fast-path для совершенно новых тем / доменов / клиентов:** если wiki пустая по теме и нужен быстрый первичный проход по внешнему миру — использовать **Deep Research agent** (DeerFlow) — см. [RULE-DEEP-RESEARCH](RULE-DEEP-RESEARCH.md). Отчёт агента сохраняется в `knowledge-base/raw/<client|topic>/` и дальше идёт через обычный olw-pipeline. Первоисточники (регулятор, закон) всё равно верифицируются через WebFetch на шагах 1.1–1.2 ниже — DeerFlow их НЕ заменяет, только ускоряет scoping.

   **Batch research pipeline (10+ страниц в проекте — SEO reboot, site launch):** вместо того чтобы делать Шаг 1 вручную page-by-page, использовать готовый shared-pipeline в `universal-rules-pbn/scripts/deep-research/` (шаблоны в `universal-rules-pbn/templates/`). Workflow:
   - `python3 scripts/stage-a-manifest.py > /tmp/briefs-manifest.tsv` — строит TSV из `research/briefs/*.md`
   - `python3 scripts/stage-a-meta-pages.py` — meta-pages (brand/about/contact/team/legal) без DeerFlow
   - `bash scripts/stage-a-batch.sh slug1 slug2 …` — **v1 open-SERP** (для узких коммерческих queries)
   - Собрать failed из `rc=3` и прогнать через `bash scripts/stage-a-batch-v2.sh failed1 failed2 …` — **v2 prescribed-peer** (для hub/broad queries)
   - Выход: `research/deep/{slug}.md` на каждую страницу (сводка SERP + PAA + entities + numbers + FAQ candidates + content gaps + sources).
   - Эти docs = input для Шага 3 (Структура). Они НЕ заменяют Gate 1 (первоисточники через WebFetch) — цифры всё равно верифицируются против regulator/gov portal.
   - Полный recipe + known DeerFlow bugs + обязательный `DELETE /api/memory` перед каждым call — в [RULE-DEEP-RESEARCH §KNOWN BUGS / §BATCH SEO RESEARCH](RULE-DEEP-RESEARCH.md).

1. Определить главного регулятора/источник права для темы страницы:
   - Отраслевой регулятор (финансовый, строительный, медицинский, и т.д.) — по юрисдикции проекта
   - Министерство / агентство / официальный законодательный портал
   - Налоговая служба (если тема касается налогообложения)
   - Профессиональная ассоциация (если тема — стандарты отрасли)
2. Получить содержимое через `WebFetch` / `web_fetch` каждого источника. Выписать:
   - Точный URL + дата доступа (для цитируемости)
   - Конкретные статьи/параграфы, на которые ссылаемся
3. Для SEO-данных — запрос в **DataForSEO Keywords-Data API** (модуль `data_sources/modules/dataforseo.py` или через `/research-topics`). Минимум:
   - Primary keyword страницы + SV + CPC + competition
   - 3–5 secondary keywords
4. Проверить Known unknowns — что не удалось вытянуть из первоисточника (блокированные порталы, бинарные PDF, локальные языки). Задокументировать с меткой «Best available estimate — PRIMARY SOURCE NOT ACCESSIBLE».

**Запрещено на шаге 1:**
- Писать HTML или контент
- Использовать данные с аггрегаторов/конкурентов (можно только как cross-ref, не как первоисточник)
- Выдумывать цифры, даты, статьи закона

**Gate 1:** список URL первоисточников + список обнаруженных фактов с цитатами.

---

### ШАГ 2 — БРИФ

**Цель:** зафиксировать все факты в одном структурированном файле, который будет единственным источником правды при написании страницы.

**Путь:** `drafts/briefs/{slug}.md`

**Обязательные разделы брифа:**

```markdown
# Brief — {slug}
**Created:** YYYY-MM-DD · **Source keyword:** {primary keyword}

## Regulator
- Имя: {full name}
- URL: {official URL}
- Полномочия: {scope в одном абзаце}

## Statute / Regulation
- Имя: {full legal name}
- Дата принятия/вступления: YYYY-MM-DD
- Номер документа: {e.g. Act 2022 No. 4, POJK 27/2024}
- URL на первоисточник: {link}
- Ключевые статьи: {article numbers with one-line summary}

## Licence / Service class
- {Type A / Type B / SPI / MPI / etc.}
- Минимальный капитал / paid-up: {amount + currency}
- Security deposit: {if any}
- Substance requirements: {FTE, OPEX, office, resident director и т.д.}

## Timeline
- Pre-application: {days/months}
- Regulator review: {days/months}
- Post-licensing ramp: {days/months}
- Total realistic end-to-end: {range}

## Tax
- Corporate tax rate: {%}
- Special concessions: {if any}
- Crypto/sector-specific rules: {VAT, withholding, gains tax}

## Compliance
- AML/CFT regime: {framework name}
- Travel Rule threshold: {amount + currency}
- STR/SAR reporting deadlines: {days}
- MLRO/Compliance Officer requirements: {qualifications, residency}

## Key events / timeline
- YYYY-MM-DD — event (source URL)
- YYYY-MM-DD — event
- …

## Recent market data
- Number of active licensees / registrants (дата снимка)
- Notable approvals / rejections (анонимизированно)

## Sources (URLs used)
1. {regulator URL} — accessed YYYY-MM-DD
2. {statute URL}
3. {tax authority URL}
4. {DataForSEO keyword snapshot URL/timestamp}

## Known unknowns / to verify before publishing
- {fact} — primary source {URL} returned 403, currently using {secondary URL best estimate}
```

**Golden rule:** при генерации HTML страницы ВСЕ цифры, даты, законы, капитал берутся ИСКЛЮЧИТЕЛЬНО из брифа. Не из памяти, не из universal knowledge, не из других брифов без cross-ref.

**Запрещено на шаге 2:**
- Писать HTML
- Использовать в брифе любые фразы, которые не подкреплены ссылкой в `## Sources`

**Gate 2:** `drafts/briefs/{slug}.md` сохранён и утверждён (все «Known unknowns» помечены).

---

### ШАГ 2.5 — DESIGN RECONNAISSANCE (если клиент дал список конкурентов)

**Цель:** извлечь design language конкурентов (tokens, component patterns, layout architecture) ДО проектирования структуры, чтобы Шаг 3 и Шаг 4 потребляли единый утверждённый `DESIGN.md`.

**Источник URL — `{client-project}/master.md §Competitors`, tag `[design-reference]`.** URL зафиксированы клиентом при kickoff проекта (см. [NEW-SITE-CHECKLIST §4.1](NEW-SITE-CHECKLIST.md)). В этом Шаге URL **не запрашиваются у пользователя** — читаются из master.md. Если список неполный (1 hostname / 1-2 URL на конкурента) — сначала расширить master.md с коммитом, потом запускать cloner.

**Применять:** когда `master.md §Competitors` имеет ≥ 2 hostname с тегом `[design-reference]`. Если пуст / нет design-reference — пропустить Шаг 2.5, дизайн строится от `awesome-design-md/` inspiration только. Полный workflow, guardrails, checklist — в [RULE-WEBSITE-CLONER.md](RULE-WEBSITE-CLONER.md).

**Краткая последовательность:**
1. Прочитать `master.md §Competitors`, отфильтровать `[design-reference]`, сгруппировать по hostname.
2. Валидация: ≥ 2 hostname, на каждый 3–5 URL. При нехватке — expand в master.md + git commit, потом продолжать.
3. Клиент письменно подтвердил scope: «design language, not brand assets» (IP guardrail).
4. Sequential по одному конкуренту за раз (не parallel — см. RULE-WEBSITE-CLONER §Workflow объяснение).
5. `/clone-website` запускается из scratch-копии template'а в `seomachine/projects/{client}-design-harvest-{competitor}/`. Source template — `seomachine/universal-rules-pbn/ai-website-cloner/` (shared, не копируется в клиентский проект).
6. Phase 1–3 only — в prompt'е явно: «Execute Phase 1–3. Do not proceed to Phase 4 (React builders) or Phase 5». Phase 4–5 производят Next.js-код — применимо только если проект задекларировал `nextjs` в `CLAUDE.md §Framework`. Для статических и Astro-проектов Phase 4–5 пропускаются.
7. QA extraction артефактов после Phase 3 (токены ≥8 цветов, typography ≥6 tier, компонентов ≥8).
8. Harvest в `{client-project}/drafts/design-harvest/competitor{X}/`. НЕ копировать `public/images/` (brand assets конкурента = IP violation).
9. Synthesis (single-pass, не parallel) — merge всех competitor profiles + 2–3 inspiration DESIGN.md из `seomachine/universal-rules-pbn/awesome-design-md/` (по [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md)) → единый `{client-project}/DESIGN.md` в oklch tokens.

**Временные ориентиры:** 5 URL × 1 конкурент ≈ 15–25 минут до конца Phase 3. Три конкурента sequential ≈ 1–1.5 часа. Synthesis ≈ 10–15 минут. Итого 1.5–2 часа reconnaissance для среднего проекта — ОК, делаем один раз, потребляется всеми страницами.

**Запрещено на шаге 2.5:**
- Full end-to-end run (Phase 4/5)
- 1 URL на конкурента (неполный profile)
- Копирование logo/фото/оригинального текста конкурента
- Pixel-perfect копия одного конкурента ([RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md))
- Parallel runs 3+ конкурентов без QA-прогонов между ними

**Параллельно с Шагом 2:** design reconnaissance и brief collection — независимые потоки (дизайн не зависит от цифр регулятора, бриф не зависит от дизайна). Можно работать в две параллельные сессии.

**Gate 2.5:** `{client-project}/DESIGN.md` существует; tokens в oklch; component catalogue описывает откуда взят каждый паттерн (≥3 источника с указанием); отвергнутые антипаттерны конкурентов зафиксированы; клиент просмотрел и утвердил (или явный waiver — клиент брендбука не даёт, Claude решает по awesome-design-md только).

**Если клиент не дал конкурентов:** Шаг 2.5 упрощается до pick 2–3 inspiration из `seomachine/universal-rules-pbn/awesome-design-md/` → synthesis в DESIGN.md без cloner'а. См. [RULE-DESIGN-MD.md](RULE-DESIGN-MD.md).

---

### ШАГ 3 — СТРУКТУРА

**Цель:** спроектировать страницу так, чтобы она полностью покрывала интент запроса, закрывала EEAT и имела микроразметку — ДО написания единой строки текста.

**Входные данные:**
- Бриф из шага 2 (факты)
- `DESIGN.md` из шага 2.5 (design system — tokens, components, layout) — см. [RULE-WEBSITE-CLONER.md](RULE-WEBSITE-CLONER.md), [RULE-DESIGN-MD.md](RULE-DESIGN-MD.md)
- `TAXONOMY.md` проекта (URL-структура, родительские/дочерние страницы)
- `INTERLINKING.md` проекта (исходящие/входящие ссылки, anchor texts)
- Конкурентный анализ топ-10 SERP (см. [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) шаги 1–5)
- `PERSONAS.md` проекта (автор страницы для EEAT)

**Обязательные элементы структуры:**

1. **Search intent coverage.**
   Определить, какой интент у primary keyword (informational / navigational / transactional / commercial). Страница должна покрыть ВСЕ подинтенты топ-5 SERP + PAA.

   **Детерминированная классификация типа страницы (правило по умолчанию при создании сайта):**
   - **Информационный контент = блог и гайды.** Страницы блога, статьи, глоссарий, how-to, гайды, сравнения, FAQ-хабы → информационный интент. Тип schema — `Article` / `BlogPosting`. Путь — `/blog/*`, `/guides/*`.
   - **Коммерческий контент = услуги.** Лендинги услуг, продуктовые страницы, страницы юрисдикций/тарифов → коммерческий/транзакционный интент. Тип schema — `Service` / `Product` (+ подтипы). Путь — `/services/*` или `/[service]/`.
   - **Исключение — служебные страницы.** «О компании», «Контакты», команда, Privacy/Terms, карьера и т.п. НЕ классифицируются как коммерция или инфо-контент. Это служебные (utility) страницы: тип schema `AboutPage`/`ContactPage`/`WebPage`, отдельная зона навигации, не попадают в кластеры блога/услуг.

   Этот мэппинг фиксируется на этапе таксономии (см. [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md)) и определяет путь, тип schema, набор EEAT-блоков и расположение inline-CTA.

2. **H2-карта.**
   Список H2 в порядке появления, с 1-строчным описанием каждого. Минимум 8 H2 для коммерческой страницы; YMYL-темы от 10. Последняя H2 — FAQ. **Question-form H2** для info-кластеров — см. [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md).

3. **FAQ — обязательно 10–15 Q/A.**
   Вопросы берутся из PAA + SERP featured snippets + типичные вопросы клиента. Ответы — 2–4 предложения (40–60 слов для snippet capture), строго по фактам из брифа. Каждая FAQ должна быть продублирована в JSON-LD `FAQPage.mainEntity`.

4. **Микроразметка** (по [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md)).
   Спроектировать JSON-LD структуру для страницы **до написания HTML**:
   - Обязательные на КАЖДОЙ странице: type-specific schema (Article / Service / Product / LocalBusiness / CollectionPage / ProfilePage) + `WebPage` + `BreadcrumbList`
   - Если есть FAQ: `FAQPage`
   - Если автор назначен: `Person` → `author` через `@id`
   - Если услуга: `Service` (или `LegalService`/`AccountingService` подтип) с `serviceType`, `provider`, `areaServed`
   - Если видео: `VideoObject` (см. [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md))
   - Если local-страница: `LocalBusiness` (см. [RULE-LOCAL-SEO.md](RULE-LOCAL-SEO.md))
   - Ссылка на `Organization.@id` проекта через `@graph` массив

5. **EEAT closure** (полностью по [RULE-EEAT.md](RULE-EEAT.md)):
   - **Experience:** «From our practice» блок с кумулятивными числами (не персональными)
   - **Expertise:** visible byline + reviewed-by + Person schema (см. [RULE-AUTHORS.md](RULE-AUTHORS.md))
   - **Authoritativeness:** 6–12 outbound auth-links из whitelist (см. [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md))
   - **Trust:** footer (legal entity, NAP, links к Privacy/Terms), canonical, HTTPS, last-updated visible

6. **Internal linking plan** (по [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md)).
   Из `INTERLINKING.md`: inbound (откуда + anchor texts) и outbound (target + anchors). Минимум 5 inline internal links. Anchor diversity по таблице rule (exact 10–20% / partial 30–40% / branded / generic / long-tail).

7. **Images plan** (Pexels-сорсинг по [RULE-IMAGES.md](RULE-IMAGES.md), брифы для персон/иконок по [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md)).
   Инвентарь: **hero + 2 inline тематических фото — скачиваются с Pexels** (тематичные запросы + страна, negative-constraints); portrait (380×480 для персон, генерируется); OG image (1200×630); video poster (16:9 1280×720) если video. Для каждого фото — query + alt + filename. Персоны/иконки — 6 слотов брифа.

7a. **Infographics plan** ([RULE-INFOGRAPHICS.md](RULE-INFOGRAPHICS.md)).
   **Ровно 2 инфографики** (HTML/SVG) на странице услуги и на статье: для каждой — тип (process/comparison/data/timeline/structure), какой раздел/абзац визуализирует, какие числа из брифа использует, позиция в outline. Размещение тематическое (внутри соответствующего раздела, не в hero/подвале).

8. **Title + meta + OG** (по [RULE-TITLE-META.md](RULE-TITLE-META.md)).
   - Title 50–60 символов, primary kw front-loaded, brand в конце
   - Meta description 140–160 символов с конкретикой + soft CTA
   - OG title / description (default = title/meta, override при необходимости)
   - OG image 1200×630 — отдельный бриф

9. **AI extraction patterns** (по [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md)).
   Минимум 3 из 6: definition block, comparison table, step list, data points с inline citations, FAQ, source attribution. Цитирование AI-движков (Perplexity / ChatGPT / AI Overviews) растёт пропорционально extraction-friendly формату.

10. **Featured snippet targets** (по [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md)).
    Если в SERP top-10 есть snippet — спроектировать формат под захват: paragraph (40–60 слов), list (4–8), table (2–6×3–10).

11. **Accessibility plan** (по [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md)).
    Один `<h1>`, иерархия H2/H3, semantic landmarks, `<label>` для форм, alt планируется на этапе image-брифа, focus-visible на интерактивных элементах. Lighthouse Accessibility ≥ 95.

12. **Word count target.**
    Среднее топ-3 SERP + 10–20%. Не ниже 1500 слов для коммерческой страницы; 2500+ для YMYL.

13. **Special-case checks** (применять при наличии):
    - Pagination → [RULE-PAGINATION.md](RULE-PAGINATION.md) (если listing > 10 items)
    - On-site search → [RULE-SITE-SEARCH.md](RULE-SITE-SEARCH.md) (если есть search)
    - Multilang → [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) (hreflang plan)
    - Local presence → [RULE-LOCAL-SEO.md](RULE-LOCAL-SEO.md) (NAP в schema)

14. **Mid-content discovery CTA block ("перебивка").**
    На странице услуги или гайда обязательно присутствует один inline CTA-блок, встроенный в середину основного контента. Это не section-level CTA внизу страницы — это блок внутри тела текста, дающий читателю возможность задать вопрос в момент, когда у него возникает потребность, без необходимости долистывать до конца.

    **Правила размещения:**
    | Тип страницы | Обязательно | Где именно |
    |---|---|---|
    | Коммерческая страница услуги (`/services/*`, `/[service]/`) | Да | После блока «Как это работает» / process steps, перед детальным контентом или FAQ |
    | Гайд / статья (`/guides/*`, `/blog/*`) | Да | После раздела на позиции `floor((N-1)/2)` — середина массива секций |
    | Подстраница hub-раздела (visa sub-pages, location sub-pages) | Да | Середина content-секций, аналогично гайду |
    | Hub/category страница (grid карточек) | Нет | Нет тела текста — не применимо |
    | Служебные страницы (Contact, About, Privacy, Terms, Cookie, Sitemap, Thanks, Team) | Нет | Исключены |

    **Стандартный текст блока (вербатим или близкий парафраз):**
    > «Have questions about your specific situation? Book a free 15-minute discovery call with our licensed lawyers — no commitment.» + кнопка «Book a Call» → `/contact`

    **Ключевые требования к реализации:**
    - Один блок на страницу, не более.
    - Визуально отличается от основного контента (золотая рамка / акцентный фон), но не выбивается из стиля страницы.
    - Анимируется при появлении в viewport (`whileInView` / IntersectionObserver), не блокирует SSG.
    - Тон — ненавязчивый. Запрещено: «Купите сейчас», «Не упустите», счётчики срочности.
    - Если проект использует компонентный фреймворк (React/Astro/Vue) — выносить в переиспользуемый компонент (`DiscoveryCTA`, `MidCTA`, аналог). Не копировать HTML вручную на каждой странице.

**Результат шага 3:** файл `drafts/structure/{slug}.md` со всем вышеперечисленным. Альтернативно раздел «Structure plan» внутри `drafts/serp-research/{slug}.md` если SERP-research уже есть.

**Production tool для массового шага 3 — `superpowers:dispatching-parallel-agents` (ОБЯЗАТЕЛЬНО для проектов 10+ страниц).**

Правило: **один subagent = одна страница**. Запрет на "сжатые" многостраничные структуры в одном потоке — это приводит к потере H3-детализации, срезанной Schema/JSON-LD, опущенному микроразметочному плану. Каждая страница получает собственный изолированный контекст.

Workflow:
1. Для каждой страницы dispatch'ится subagent с **полным неурезанным текстом** промта [`universal-rules-pbn/promts/Промт для разработки структуры страницы.md`](promts/Промт%20для%20разработки%20структуры%20страницы.md). Не пересказ, не саммари — литерально.
2. Subagent дополнительно получает на вход:
   - Project context pack (`research/_subagent-context.md`, заполненный из [`templates/subagent-context-template.md`](templates/subagent-context-template.md))
   - V1 бриф страницы (`research/briefs/{slug}.md`)
   - Deep-research doc (`research/deep/{slug}.md` — результат Шага 1 в batch-режиме)
   - Relevant rows из `research/clusters.md` + skim `research/facts-{jurisdiction}.md`
3. Subagent применяет промт литерально, выдавая **все 7 шагов** (Шаг 1 семантический анализ с 4 подсекциями + Шаг 2 applied recommendations с 5 подсекциями + полный H1→H2→H3 outline + Schema JSON-LD + meta + internal-link plan + image slots + open questions).
4. Выход — `research/structures/{slug}.md`, 400–900 строк. Меньше = subagent урезал, пересмотреть.
5. Готовый template инструкции subagent'у в [`universal-rules-pbn/templates/structure-subagent-prompt.md`](templates/structure-subagent-prompt.md).
6. Батчи 4–6 параллельных subagent'ов безопасны — Stage B не бьёт в DeerFlow, только в LLM backend. См. [RULE-SUPERPOWERS §Массовое content production](RULE-SUPERPOWERS.md).

Антипаттерн (ЗАПРЕЩЕНО):
- "Давай я выдам тебе все N структур сразу в одном ответе" → структуры гарантированно обрежутся.
- Сокращать текст промта под context limit → subagent не выполнит все 7 шагов.
- Пересказывать промт вместо передачи литерально → рассинхронизация с авторским методом SEO-стратега.
- Один subagent на несколько страниц → смешение контекстов, обрезание деталей.

**Запрещено на шаге 3:**
- Писать содержимое абзацев (только заголовки + 1-строчные описания)
- Начинать HTML

**Gate 3:** структурный план утверждён — H2-карта (с question-form где применимо), FAQ-темы (40–60 слов на ответ), schema-карта (по SCHEMA-DECISION), internal links (по INTERLINKING.md), images plan (Pexels hero + 2 inline тематичных, по IMAGES; персоны/иконки — IMAGE-BRIEFS), **2 инфографики запланированы** (HTML/SVG, тип + позиция, по INFOGRAPHICS), title+meta+OG (по TITLE-META), AI extraction patterns (≥3 из 6, по AI-CITABILITY), featured snippet targets (если в SERP есть), accessibility plan, word count target, **mid-content discovery CTA запланирован** (позиция в структуре указана). Special-case: pagination / search / multilang / local — если применимо.

---

### ШАГ 4 — ВЁРСТКА И КОНТЕНТ

**Цель:** собрать страницу по утверждённой структуре, используя фреймворк, задекларированный в `CLAUDE.md §Framework`. Опираться строго на факты из брифа.

> **Перед началом:** прочитать `CLAUDE.md §Framework` проекта. Все паттерны ниже — требования к контенту (мета-теги, schema, semantic HTML, EEAT-блоки). Синтаксис реализации зависит от фреймворка — см. [RULE-FRAMEWORK-SELECTION.md](RULE-FRAMEWORK-SELECTION.md) § Per-Framework Implementation Guide.

**Правила вёрстки:**

1. Следовать [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) (head requirements, meta, viewport, body skeleton, semantic landmarks) — требования универсальны для всех фреймворков; реализация адаптируется к декларированному фреймворку.
2. JSON-LD блоки — из плана шага 3, в @graph массиве (см. [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md)).
3. Каждый факт в тексте — трассируется к строке брифа. Если в процессе обнаружен gap в брифе — вернуться к шагу 1, дополнить бриф, только потом дописывать.
4. FAQ HTML (`<details>`/`<summary>` или H3/P в гайдах) и JSON-LD `FAQPage.mainEntity` — **синхронизированы слово-в-слово** (summary = name, p = answer text).
5. Outbound links — с `rel="nofollow noopener" target="_blank"`, deep-link на источник (см. [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md)). Internal links — БЕЗ nofollow.
6. **Inline citations к Tier-1 источникам** в каждом factual claim (см. [RULE-AI-CITABILITY.md §6](RULE-AI-CITABILITY.md)).
7. Images — по плану шага 3: **hero + 2 inline скачать с Pexels** (тематично, по [RULE-IMAGES.md §Pexels](RULE-IMAGES.md)), оптимизировать, теги с `alt`/`width`/`height`/`loading`/`decoding`. Персоны — генерируемый портрет.
7a. Infographics — собрать **2 инфографики в HTML/SVG** в тематических абзацах ([RULE-INFOGRAPHICS.md](RULE-INFOGRAPHICS.md)); числа — из брифа; стиль — из `DESIGN.md`; адаптив desktop row → mobile column.
8. Title / meta / OG / Twitter теги — по [RULE-TITLE-META.md](RULE-TITLE-META.md). **Длинное тире `—` в title и meta-тегах запрещено** (separator только `|`). **Title в JSON-LD (`name`/`headline`) = `<title>` слово-в-слово** — правишь одно, синхронизируй второе в той же правке (см. RULE-TITLE-META § Синхронизация TITLE ↔ JSON-LD).
9. Canonical, hreflang (если multilang), meta robots — по [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md), [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md), [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md).
10. Accessibility — semantic landmarks, `<label>` для форм, focus-visible, contrast (по [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md)).
11. Em-dashes (`—`) **не использовать** — они палят AI-генерацию. Применять запятые, точки, двоеточия, скобки. En-dash (`–`) допустим только для числовых диапазонов (`5–10 months`).
12. Featured snippet форматы (paragraph 40–60 слов / list 4–8 / table 2–6×3–10) — точно по [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md).
13. Если есть видео — `VideoObject` schema + transcript + captions по [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md).

**Доработка за рамками брифа** разрешена ТОЛЬКО если:
- Это ваш профессиональный опыт, применимый к теме (EEAT Experience), И
- Вы добавляете это как «From our practice» маркер (не как «Согласно регулятору»)

**Production tool для массовой вёрстки — `superpowers:dispatching-parallel-agents` (ОБЯЗАТЕЛЬНО для проектов 10+ страниц).**

Правило: **один subagent = одна страница**. Запрет на "сжатые" многостраничные HTML-батчи в одном потоке — это приводит к обрезанному JSON-LD @graph, потерянным FAQ в конце, пропущенным `<img>` слотам, дропнутым inline citations и последней H2 без содержания.

Workflow (Stage C):
1. Для каждой страницы dispatch'ится subagent с **полным неурезанным текстом** промта [`universal-rules-pbn/templates/content-subagent-prompt.md`](templates/content-subagent-prompt.md). Не пересказ, не саммари — литерально.
2. Subagent дополнительно получает на вход:
   - Project context pack (`research/_subagent-context.md`, заполненный из [`templates/subagent-context-template.md`](templates/subagent-context-template.md))
   - Бриф страницы (`research/briefs/{slug}.md` или `drafts/briefs/{slug}.md`) — единственный источник правды по цифрам
   - Утверждённая структура (`research/structures/{slug}.md` — выход Шага 3)
   - Deep-research doc (`research/deep/{slug}.md`) — для SERP-matched формулировок и PAA
   - Project partials / design tokens / CSS paths — из CLAUDE.md проекта
3. Subagent рендерит финальный HTML по структуре: H1 / H2 / H3 строго как в `structures/{slug}.md`, все факты из брифа с inline citations, FAQ 10–15 слово-в-слово с FAQPage JSON-LD, все schema-объекты из плана, все image slots, 5+ internal links, 6–12 outbound auth-links с `rel="nofollow noopener"`, без em-dash.
4. Выход — production-ready HTML-файл по project-конвенции (обычно `public/{slug}/index.html` или `/{locale}/{slug}/index.html`). Word count — не ниже target из структуры (1500+ для commercial, 2500+ для YMYL).
5. **Батч 2–3 параллельных subagent'ов** (МЕНЬШЕ чем 4–6 у Stage B — HTML-страницы тяжелее по токенам, 800–1500 строк с JSON-LD). Больше 3 → риск поздней обрезки (schema / FAQ / последняя H2). См. [RULE-SUPERPOWERS §Three-stage SEO pipeline](RULE-SUPERPOWERS.md).
6. Parent после сбора всех N страниц батча запускает deploy-pipeline (см. ниже) — subagent'ы сами deploy НЕ делают.

Антипаттерн (ЗАПРЕЩЕНО):
- "Давай я выдам тебе N HTML-страниц сразу в одном ответе" → гарантированная обрезка schema / FAQ / последних блоков.
- Один subagent на несколько страниц → смешение брифов, путаница в фактах между юрисдикциями, FAQ одной страницы в JSON-LD другой.
- Сокращать текст промта под context limit → subagent пропустит блоки (EEAT, image slots, inline citations).
- Subagent додумывает цифры/даты, которых нет в брифе → молчаливые hallucinations в проде.
- Batch size 4+ для content → поздняя truncation в последних 2 субагентах.

**После вёрстки (parent orchestrator после сбора батча):**
- Проверить по [SEO-CHECKLIST.md](SEO-CHECKLIST.md) все блоки на каждой странице батча.
- Запустить pipeline из [RULE-AUTOMATION.md](RULE-AUTOMATION.md): `add_schema.js → generate_sitemap.js → generate_redirects.js → wrangler deploy`.

**Gate 4:** страница задеплоена, canonical отвечает 200, schema валидна (Rich Results Test), FAQ HTML = JSON-LD байт-в-байт, em-dash count = 0, внесено в `MASTER.md` статус-трекер.

---

## АНТИПАТТЕРНЫ (ЧТО НЕ ДЕЛАТЬ)

1. **Писать HTML без брифа.** Приводит к выдуманным цифрам и дорогому рерайту.
2. **Писать HTML без структурного плана.** Приводит к тонкому контенту и пропущенным подинтентам SERP.
3. **Копировать у конкурентов.** Заголовки/темы можно, предложения — нет.
4. **Читать бриф и писать «по памяти».** Каждое число должно быть открыто в брифе в момент написания абзаца.
5. **Собирать бриф из Википедии.** Только первоисточники — регулятор, статут, gazette, tax authority.
6. **Пропускать FAQ.** 10–15 пар Q/A из PAA обязательны для коммерческой страницы.
7. **Разрешать HTML ≠ JSON-LD FAQ.** Rich snippet Google перестанет показываться.
8. **Оставлять em-dashes.** Отбивает доверие — читается как AI.
9. **Публиковать страницу без deploy-pipeline.** Sitemap и схема должны регенерироваться каждый раз.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

### Bootstrap (one-time, до первого PIPELINE-прохода)
| Rule | Роль |
|---|---|
| [RULE-PROJECT-INIT.md](RULE-PROJECT-INIT.md) | Структура каталогов |
| [RULE-CLAUDE-MD.md](RULE-CLAUDE-MD.md) | `CLAUDE.md` фиксирует: «следовать RULE-PAGE-CREATION-PIPELINE» |
| [RULE-URL-STRUCTURE.md](RULE-URL-STRUCTURE.md) | URL-policy + trailing slash до первой публикации |
| [RULE-INDEXING-CONTROL.md](RULE-INDEXING-CONTROL.md) | robots.txt + index policy |
| [RULE-INTERNATIONAL-SEO.md](RULE-INTERNATIONAL-SEO.md) | Архитектура локалей (если multilang) |
| [RULE-LOCAL-SEO.md](RULE-LOCAL-SEO.md) | NAP + GBP (если physical biz) |
| [RULE-ACCESSIBILITY.md](RULE-ACCESSIBILITY.md) | WCAG-стандарты для дизайн-системы |

### Strategic foundation (после raw keyword research)
| Rule | Роль |
|---|---|
| [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) | **Gate 0** — `CLUSTERS.md` |
| [RULE-COMPETITOR-ANALYSIS.md](RULE-COMPETITOR-ANALYSIS.md) | `COMPETITORS.md` + differentiation |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Whitelist для inline citations + outbound |
| [RULE-PERSONAS.md](RULE-PERSONAS.md) | `PERSONAS.md` |
| [RULE-AUTHORS.md](RULE-AUTHORS.md) | `AUTHORS-MAP.md` |
| [RULE-INTERNAL-LINKING.md](RULE-INTERNAL-LINKING.md) | `INTERLINKING.md` silos |
| [RULE-CONTENT-CALENDAR.md](RULE-CONTENT-CALENDAR.md) | Очередь публикаций |

### Per-page (Шаг 3 структуры — обязательные ингредиенты)
| Rule | Роль на Шаге 3 |
|---|---|
| [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) | SERP top-10 + competitor scrape + PAA + gap |
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | Type → schema-тип, @graph план |
| [RULE-TITLE-META.md](RULE-TITLE-META.md) | Title (50–60ch) / meta (140–160ch) / OG / Twitter |
| [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md) | Paragraph / list / table snippet форматы |
| [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md) | ≥3 extraction patterns + inline citations |
| [RULE-EEAT.md](RULE-EEAT.md) | E¹/E²/A/T блоки |
| [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) | Брифы для каждого изображения |
| [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md) | VideoObject + transcript (если видео) |
| [RULE-PAGINATION.md](RULE-PAGINATION.md) | Self-canonical + view-all (если listing) |
| [RULE-SITE-SEARCH.md](RULE-SITE-SEARCH.md) | SearchAction (если on-site search) |

### Implementation (Шаг 4)
| Rule | Роль |
|---|---|
| [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) | HTML skeleton + semantic landmarks |
| [RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md) | Стили + focus + contrast |
| [RULE-JAVASCRIPT.md](RULE-JAVASCRIPT.md) | Vanilla JS + keyboard handlers |
| [RULE-IMAGES.md](RULE-IMAGES.md) | Тех specs после получения файлов |
| [RULE-FORMS.md](RULE-FORMS.md) | Resend (Pages Function) + Turnstile + accessibility |
| [RULE-SEO.md](RULE-SEO.md) | Базовая SEO разметка |

### Deploy & Post-deploy
| Rule | Роль |
|---|---|
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | Schema/sitemap/redirects pipeline |
| [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md) | CF Pages + GitHub Actions |
| [RULE-404-REDIRECTS.md](RULE-404-REDIRECTS.md) | `_redirects` |
| [RULE-REDIRECT-TESTING.md](RULE-REDIRECT-TESTING.md) | Smoke test после deploy |

### Cross-cutting
| Rule | Роль |
|---|---|
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy QA |
| [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md) | Monthly audit |
| [RULE-NEVER-DO.md](RULE-NEVER-DO.md) | Антипаттерны |
| [RULE-COMMON-PITFALLS.md](RULE-COMMON-PITFALLS.md) | Известные баги |

---

## ДЛЯ РУКОВОДИТЕЛЯ / РЕВЬЮЕРА

При проверке страницы перед публикацией:

**Foundation артефакты существуют:**
- [ ] Есть запись в `research/clusters/CLUSTERS.md` с уникальным `cluster_id`, primary kw, intent, page_type, url_slug
- [ ] Есть `drafts/briefs/{slug}.md` с заполненными разделами и `## Sources` ссылается только на whitelist
- [ ] Есть `drafts/serp-research/{slug}.md` если страница коммерческая
- [ ] Есть `drafts/structure/{slug}.md` со всеми 13 элементами Шага 3
- [ ] Запись в `INTERLINKING.md` (inbound + outbound с anchor texts)
- [ ] Author + reviewer назначены в `AUTHORS-MAP.md`, оба существуют в `PERSONAS.md`
- [ ] Image briefs созданы; файлы получены от клиента

**Страница содержит:**
- [ ] H2 совпадают с планом; question-form для info-страниц
- [ ] FAQ 10–15 синхронизированы слово-в-слово с FAQPage schema
- [ ] Минимум 3 из 6 AI-extraction patterns (definition / table / list / data points / FAQ / inline citations)
- [ ] Featured snippet target в первой трети страницы (если SERP имеет snippet)
- [ ] Visible byline + reviewed-by (для YMYL)
- [ ] «From our practice» блок (E¹) или явный waiver
- [ ] ≥ 6 outbound auth-links с `nofollow noopener target="_blank"` + deep-links + из whitelist
- [ ] ≥ 5 inline internal links с anchor diversity
- [ ] Title 50–60ch + meta 140–160ch + OG image 1200×630
- [ ] Title и meta-теги БЕЗ длинного тире `—` (separator только `|`)
- [ ] Title в JSON-LD (`name`/`headline`) совпадает с `<title>` слово-в-слово
- [ ] Хедер: каждый пункт меню с подстраницами оформлен как дропдаун (plain link только для childless-страниц типа Contact)
- [ ] Canonical self + правильный trailing slash
- [ ] Lighthouse Accessibility ≥ 95
- [ ] Schema валидна (Rich Results Test); type-specific (не просто WebPage)
- [ ] No em-dashes (`—`); en-dash (`–`) только для числовых диапазонов
- [ ] hreflang reciprocal (если multilang)

**После deploy:**
- [ ] Smoke test пройден ([RULE-REDIRECT-TESTING.md §1](RULE-REDIRECT-TESTING.md))
- [ ] Запись в `MASTER.md` / `CLUSTERS.md` статус-трекере обновлена (`brief-pending → live`)

Отсутствие любого из артефактов = блокировка публикации.

---

*Этот файл — обязательный элемент pipeline для всех проектов на SEO Machine. Не дублировать на уровне проекта — ссылаться на этот путь.*
