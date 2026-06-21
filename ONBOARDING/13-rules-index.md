# 13. Индекс всех правил

Полный список `RULE-*.md` + служебных файлов из `universal-rules-pbn\`. Для каждого — краткое описание и "когда открыть".

Основной master-файл — `RULE-PAGE-CREATION-PIPELINE.md`. В нём есть "ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ" table, которая раскидывает все правила по фазам. Этот файл — упрощённая карта для нового сотрудника.

---

## Группа 1 — Bootstrap (при создании нового проекта)

| Правило | Что описывает | Когда читать |
|---|---|---|
| [RULE-PROJECT-INIT.md](../RULE-PROJECT-INIT.md) | Структура каталогов нового проекта, `package.json`, deploy dir | Самый старт |
| [RULE-CLAUDE-MD.md](../RULE-CLAUDE-MD.md) | Как писать `CLAUDE.md` per-project (terse, <2500 tokens, @imports canonical rules) | При создании `CLAUDE.md` |
| [RULE-DESIGN-MD.md](../RULE-DESIGN-MD.md) | Как создавать `DESIGN.md` per-project, Step 0 inspiration + harvest | Когда делаете дизайн-систему |
| [RULE-DESIGN-DIVERSITY.md](../RULE-DESIGN-DIVERSITY.md) | Escape templated look: custom SVG logo, 5+ section types, hero variation, ≥3 sources для synthesis | Одновременно с DESIGN.md |
| [RULE-THEMATIC-DESIGN.md](../RULE-THEMATIC-DESIGN.md) | Flag palette + country-themed imagery для geo-anchored проектов | Если проект привязан к стране |
| [RULE-URL-STRUCTURE.md](../RULE-URL-STRUCTURE.md) | Canonical URL strategy: depth ≤3, kebab-case, trailing slash policy | До первой публикации |
| [RULE-INDEXING-CONTROL.md](../RULE-INDEXING-CONTROL.md) | noindex strategy, X-Robots-Tag, robots.txt patterns, crawl budget | robots.txt / staging setup |
| [RULE-INTERNATIONAL-SEO.md](../RULE-INTERNATIONAL-SEO.md) | hreflang, ccTLD vs subdir vs subdomain, language switcher | Только multilang проекты |
| [RULE-LOCAL-SEO.md](../RULE-LOCAL-SEO.md) | NAP consistency, Google Business Profile, local citations | Только physical biz проекты |
| [RULE-ACCESSIBILITY.md](../RULE-ACCESSIBILITY.md) | WCAG 2.2 AA: semantic landmarks, ARIA, focus, contrast | Пишете компоненты |
| [NEW-SITE-CHECKLIST.md](../NEW-SITE-CHECKLIST.md) | Step-by-step CF + GitHub + Secrets + Actions setup | Bootstrap нового сайта |

---

## Группа 2 — Strategic foundation (после raw keyword research)

| Правило | Что описывает | Когда читать |
|---|---|---|
| [RULE-KEYWORD-CLUSTERING.md](../RULE-KEYWORD-CLUSTERING.md) | **Gate 0**. SERP-overlap clustering → CLUSTERS.md | Gate 0 |
| [RULE-COMPETITOR-ANALYSIS.md](../RULE-COMPETITOR-ANALYSIS.md) | COMPETITORS.md из SERP top-10, differentiation map | После cluster'ов |
| [RULE-AUTHORITY-SOURCES.md](../RULE-AUTHORITY-SOURCES.md) | Whitelist outbound (`AUTHORITY-SOURCES.md`), 4-tier vetting | До Gate 1 research |
| [RULE-PERSONAS.md](../RULE-PERSONAS.md) | `PERSONAS.md` template + universal-forbidden credentials | При создании авторов |
| [RULE-AUTHORS.md](../RULE-AUTHORS.md) | `AUTHORS-MAP.md` topic↔author↔reviewer matrix, byline routing | Вместе с PERSONAS |
| [RULE-INTERNAL-LINKING.md](../RULE-INTERNAL-LINKING.md) | `INTERLINKING.md`: pillar-supporting silos, anchor diversity | При проектировании sitemap |
| [RULE-CONTENT-CALENDAR.md](../RULE-CONTENT-CALENDAR.md) | Staggered launch, refresh queue, freshness triggers | Большой контент-план |

---

## Группа 3 — Per-page (каждая страница)

| Правило | Что описывает | Когда читать |
|---|---|---|
| [RULE-PAGE-CREATION-PIPELINE.md](../RULE-PAGE-CREATION-PIPELINE.md) | **MANDATORY**. 4 gate: research → brief → structure → page | При любой новой странице |
| [RULE-SERP-DRIVEN-CONTENT.md](../RULE-SERP-DRIVEN-CONTENT.md) | SERP top-10 + competitor scrape + PAA + gap report | Gate 1 и Gate 3 |
| [RULE-SCHEMA-DECISION.md](../RULE-SCHEMA-DECISION.md) | Page type → schema type, @graph attribution | Gate 3 при проектировании JSON-LD |
| [RULE-TITLE-META.md](../RULE-TITLE-META.md) | Title 50–60ch, meta 140–160ch, OG 1200×630, Twitter cards | Gate 3 |
| [RULE-FEATURED-SNIPPETS.md](../RULE-FEATURED-SNIPPETS.md) | Definition / list / table / steps форматы для snippet capture | Gate 3 |
| [RULE-AI-CITABILITY.md](../RULE-AI-CITABILITY.md) | GEO: definition blocks, comparison tables, inline citations, llms.txt | Gate 3 |
| [RULE-EEAT.md](../RULE-EEAT.md) | Experience/Expertise/Authority/Trust как on-page HTML+schema | Gate 3 |
| [RULE-IMAGE-BRIEFS.md](../RULE-IMAGE-BRIEFS.md) | AI пишет briefs (subject/composition/mood/palette/style/negatives) | Gate 3 |
| [RULE-VIDEO-SEO.md](../RULE-VIDEO-SEO.md) | VideoObject schema, embed, transcripts | Только если есть видео |
| [RULE-PAGINATION.md](../RULE-PAGINATION.md) | Self-canonical pagination, view-all, infinite scroll | Только если есть listing |
| [RULE-SITE-SEARCH.md](../RULE-SITE-SEARCH.md) | SearchAction schema, noindex search results | Только если есть search |

---

## Группа 4 — Implementation (Gate 4 вёрстка)

| Правило | Что описывает | Когда читать |
|---|---|---|
| [RULE-HTML-STRUCTURE.md](../RULE-HTML-STRUCTURE.md) | Head, meta, semantic landmarks, nav, footer | При вёрстке |
| [RULE-PARTIALS.md](../RULE-PARTIALS.md) | Shared HTML fragments, `build-partials.js` marker pairs | При настройке partials |
| [RULE-CSS-DESIGN.md](../RULE-CSS-DESIGN.md) | CSS variables, typography, responsive, external-only delivery | Вёрстка стилей |
| [RULE-JAVASCRIPT.md](../RULE-JAVASCRIPT.md) | Vanilla JS patterns, external files only | JS-компоненты |
| [RULE-FORMS.md](../RULE-FORMS.md) | Form + email + Telegram (hidden) + Turnstile + honeypot | Когда делаете /contact/ |
| [RULE-IMAGES.md](../RULE-IMAGES.md) | Tech specs после получения файлов: formats, dimensions, alt, lazy/eager | Вёрстка с картинками |
| [RULE-SEO.md](../RULE-SEO.md) | Базовая SEO разметка: canonical, sitemap, robots, OG core | Первая страница |

---

## Группа 5 — Deploy & Post-deploy

| Правило | Что описывает | Когда читать |
|---|---|---|
| [RULE-AUTOMATION.md](../RULE-AUTOMATION.md) | `build-partials → add_schema → generate_sitemap → generate_redirects → seo-audit → wrangler` | Настройка scripts/ |
| [RULE-DEPLOYMENT.md](../RULE-DEPLOYMENT.md) | Cloudflare Pages + GitHub Actions | Первый deploy |
| [RULE-404-REDIRECTS.md](../RULE-404-REDIRECTS.md) | Error pages, `_redirects` structure | Настройка URL миграций |
| [RULE-REDIRECT-TESTING.md](../RULE-REDIRECT-TESTING.md) | Smoke test (per deploy) + weekly link checker + quarterly audit | После каждого deploy |

---

## Группа 6 — Cross-cutting (всегда активны)

| Правило | Что описывает |
|---|---|
| [RULE-NEVER-DO.md](../RULE-NEVER-DO.md) | Anti-patterns, forbidden practices |
| [RULE-COMMON-PITFALLS.md](../RULE-COMMON-PITFALLS.md) | Known bugs + working fixes |
| [RULE-KNOWLEDGE-BASE.md](../RULE-KNOWLEDGE-BASE.md) | Shared domain wiki (olw) |
| [RULE-DEEP-RESEARCH.md](../RULE-DEEP-RESEARCH.md) | DeerFlow: autonomous research agent |
| [RULE-WEBSITE-CLONER.md](../RULE-WEBSITE-CLONER.md) | ai-website-cloner: design reconnaissance |
| [RULE-SUPERPOWERS.md](../RULE-SUPERPOWERS.md) | Superpowers plugin: 14 скиллов дисциплины |
| [RULE-PAPERCLIP.md](../RULE-PAPERCLIP.md) | Paperclip оркестратор (не установлен по умолчанию) |

---

## Audit / Checklist файлы

| Файл | Purpose | Частота |
|---|---|---|
| [SEO-CHECKLIST.md](../SEO-CHECKLIST.md) | Per-page pre-deploy QA (11 critical blockers) | Перед каждым deploy страницы |
| [seo_audit_checklist_drmax_2026.md](../seo_audit_checklist_drmax_2026.md) | Full-site T.E.E.A. аудит (автоматизируемый) | Раз в месяц |
| [seo_audit_checklist_drmax_2026_v1_manual.md](../seo_audit_checklist_drmax_2026_v1_manual.md) | Full-site T.E.E.A. аудит (ручной) | Вручную специалистом |
| [seo_competitor_analysis.py](../seo_competitor_analysis.py) | Competitor keyword ranking / BOFU+MOFU gap | Раз в квартал |
| [Чек лист на технический, SEO аудит сайта и аудит индексации.md](../Чек%20лист%20на%20технический,%20SEO%20аудит%20сайта%20и%20аудит%20индексации.md) | Технический SEO + индексация (RU) | Раз в квартал |

---

## Templates (`universal-rules-pbn\templates\`)

| Файл | Что |
|---|---|
| [CLAUDE-template.md](../templates/CLAUDE-template.md) | Шаблон `CLAUDE.md` для нового проекта |
| [master-template.md](../templates/master-template.md) | Шаблон `master.md` для нового проекта |
| [subagent-context-template.md](../templates/subagent-context-template.md) | Skeleton для `research/_subagent-context.md` проекта |
| [deep-research-subagent-prompt.md](../templates/deep-research-subagent-prompt.md) | Инструкция subagent'у для Stage A (research) |
| [structure-subagent-prompt.md](../templates/structure-subagent-prompt.md) | Инструкция subagent'у для Stage B (структура страницы) |
| [content-subagent-prompt.md](../templates/content-subagent-prompt.md) | Инструкция subagent'у для Stage C (финальный HTML) |
| [audit-subagent-prompt.md](../templates/audit-subagent-prompt.md) | Инструкция для site-wide SEO аудита (Track 1) |
| [author-bio-subagent-prompt.md](../templates/author-bio-subagent-prompt.md) | Инструкция для author bios (Track 4) |
| [translation-subagent-prompt.md](../templates/translation-subagent-prompt.md) | Инструкция для multilang translation (Track 3) |

---

## Scripts (`universal-rules-pbn\scripts\`)

| Файл | Что |
|---|---|
| `scripts/deep-research/README.md` | Обзор batch research pipeline |
| `scripts/deep-research/stage-a-manifest.py` | Строит TSV manifest из `research/briefs/` |
| `scripts/deep-research/stage-a-run.sh` | Одна страница, v1 open-SERP prompt |
| `scripts/deep-research/stage-a-run-v2.sh` | Одна страница, v2 prescribed-peer prompt |
| `scripts/deep-research/stage-a-batch.sh` | Sequential orchestrator (v1) |
| `scripts/deep-research/stage-a-batch-v2.sh` | Sequential orchestrator (v2) |
| `scripts/deep-research/stage-a-meta-pages.py` | Meta-pages (brand/about/contact/legal/team) без DeerFlow |

---

## Promts (`universal-rules-pbn\promts\`)

| Файл | Что |
|---|---|
| [Промт для разработки структуры страницы.md](../promts/Промт%20для%20разработки%20структуры%20страницы.md) | Авторский промт SEO-стратега для Gate 3 — **передаётся subagent'у литерально, не пересказом** |
| `Базис таксономии сайта.md` | Промт для построения TAXONOMY.md с нуля |
| `Базис таксономии и дерево сайта в один промт.md` | Расширенный вариант |
| `Структура сайта aka Дерево сайта.md` | Детали архитектуры sitemap |
| `prompt-01-gsc-yandex-data-analysis.md` | Анализ GSC / Яндекс-данных для ранжирования |
| `prompt-02-semantic-html-audit.md` | Семантический HTML аудит |
| `prompt-03-product-led-content.md` | Product-led content копирайтинг |
| `prompt-04-city-page-localization.md` | Локализация city-pages |
| `prompt-05-ai-price-content-correction.md` | Корректировка AI-генерированного прайсинг-контента |
| `prompt-06-eeat-factual-accuracy.md` | EEAT / factual accuracy проверка |
| `prompt-07-serm-reviews-analysis.md` | SERM / отзывов analysis |
| `Чиста запросов отдельными словами и ИИ шлифовка.md` | Word-level keyword cleaning |
| `Asessor-Spam-Scaled-Content-Audit.md` | Аудит спамного scaled content |

---

## Справочные материалы (методологические, не правила)

| Файл | Что |
|---|---|
| [DESIGN.md — дизайн-система в одном файле для AI-кодинга.html](../DESIGN.md%20%E2%80%94%20%D0%B4%D0%B8%D0%B7%D0%B0%D0%B9%D0%BD-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%20%D0%B2%20%D0%BE%D0%B4%D0%BD%D0%BE%D0%BC%20%D1%84%D0%B0%D0%B9%D0%BB%D0%B5%20%D0%B4%D0%BB%D1%8F%20AI-%D0%BA%D0%BE%D0%B4%D0%B8%D0%BD%D0%B3%D0%B0.html) | Гайд по AI-дизайн-системам в одном файле |
| [Что вы не знали о Claude Code_ архитектура, управление и инженерные практики _ Хабр.html](../Что%20вы%20не%20знали%20о%20Claude%20Code_%20архитектура,%20управление%20и%20инженерные%20практики%20_%20Хабр.html) | Хабр — архитектура Claude Code + engineering practices |
| [dataforseo доступы.txt](../dataforseo%20%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%D1%8B.txt) | DataForSEO credentials (login + password + Base64) |

---

## Как использовать этот индекс

**При старте новой задачи:**
1. Определите, в какой группе вопрос (Bootstrap / Strategic / Per-page / Implementation / Deploy / Cross-cutting).
2. Откройте соответствующее правило.
3. Если из правила идут cross-refs на другие — откройте нужные по ссылкам.

**Master-правило:** `RULE-PAGE-CREATION-PIPELINE.md` — у него внутри есть табличка "ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ", которая раскидывает всё по фазам.

**Master-checklist:** `SEO-CHECKLIST.md` — пройти перед каждым deploy.

**Master-NEVER list:** `RULE-NEVER-DO.md` — всегда держите в уме.

---

## Дальше

- [README.md](README.md) — обратно в индекс онбординга.
- Официальная HTML-версия всей онбординг-папки: [index.html](index.html).
