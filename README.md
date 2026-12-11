# Universal Rules — SEO Machine Projects

System of rules for creating and managing static SEO-optimized websites.
Each project gets its own CLAUDE.md, DESIGN.md, git repository, and Cloudflare Pages deployment.

## Quick Start (после скачивания)

Это **самодостаточный комплект правил + скиллов** для сборки SEO-сайтов через Claude Code. Скачиваешь один раз, подключаешь к Claude Code — дальше работаешь из любого проекта. Папка **не копируется** в проекты: правка в этом репо автоматически подхватывается везде.

```bash
# 1. Склонировать (рекомендуемый путь — внутри ~/seomachine/)
git clone https://github.com/takedown-desing/universal-rules-for-pbn.git ~/seomachine/universal-rules-pbn
cd ~/seomachine/universal-rules-pbn

# 2. Подключить скиллы глобально (симлинки в ~/.claude/skills/)
bash scripts/install-skills.sh

# 3. Внутри сессии Claude Code — поставить методологический плагин Superpowers:
#    /plugin install superpowers@claude-plugins-official
```

Затем в каждом проекте создаёшь `CLAUDE.md`, который подключает правила абсолютным путём через `@import`:

```
@~/seomachine/universal-rules-pbn/RULE-PAGE-CREATION-PIPELINE.md
@~/seomachine/universal-rules-pbn/RULE-SUPERPOWERS.md
# … остальные нужные RULE-файлы (см. RULE-CLAUDE-MD.md)
```

Полная установка машины с нуля (Node, Python, gh, wrangler, MCP) — [ONBOARDING/01-machine-setup.md](ONBOARDING/01-machine-setup.md).

### Пайплайн сборки сайта — цепочка из 7 скиллов

| # | Скилл | Этап |
|---|---|---|
| 1 | `/collect-queries` | Сбор запросов → чистка → кластеризация → `CLUSTERS.md` |
| 2 | `/plan-site` | Таксономия, дерево сайта, URL, перелинковка → `master.md` |
| 3 | `/page-research` | Deep research по страницам (первоисточники) |
| 4 | `/page-brief` | Брифы страниц (`drafts/briefs/{slug}.md`) |
| 5 | `/page-structure` | Структура страниц (13 элементов, промпт P01) |
| 6 | `/page-content` | Тексты страниц (без HTML) |
| 7 | `/design-site` | Направление дизайна + автономная вёрстка с QA-loop |

Дальше: `/launch-site` (деплой-bootstrap на домен) → `/finalize-site` (формы, персонажи, post-launch) → периодически `/seo-audit` и `/quarterly-audit`. Подробный обзор — [ONBOARDING/04-pipeline-overview.md](ONBOARDING/04-pipeline-overview.md).

## Architecture

Rules are organized by concern. Each rule file is self-contained but references related rules.

## Rule Index — by pipeline phase

### Phase 0 — Bootstrap (one-time per project)

| Rule | Purpose |
|---|---|
| [SITE-BUILD-PIPELINE](RULE-SITE-BUILD-PIPELINE.md) | **MASTER.** Полный пайплайн сайта с нуля: бриф → cloner → стек → дизайн → план → код → QA → деплой. Распределение моделей (Opus/Sonnet/Haiku) по этапам |
| [ADVANCED-STACKS](RULE-ADVANCED-STACKS.md) | Stack-specific rules: GSAP, Three.js/R3F, React+Vite, Next.js, Eleventy, **Framer Motion**, **SPA SEO (React Router + client-side meta)**, Swiper.js |
| [PROJECT-INIT](RULE-PROJECT-INIT.md) | Directory structure, package.json, deploy dir |
| [CLAUDE-MD](RULE-CLAUDE-MD.md) | How to write `CLAUDE.md` per project (terse, <2500 tokens) |
| [DESIGN-MD](RULE-DESIGN-MD.md) | How to create `DESIGN.md` per project |
| [DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) | Escape templated SEO look: custom SVG logo, 5+ section types, hero variation |
| [URL-STRUCTURE](RULE-URL-STRUCTURE.md) | Canonical URL strategy: depth ≤3, kebab-case, trailing slash policy, params |
| [INDEXING-CONTROL](RULE-INDEXING-CONTROL.md) | noindex strategy, x-robots-tag, robots.txt patterns, crawl budget |
| [INTERNATIONAL-SEO](RULE-INTERNATIONAL-SEO.md) | hreflang, ccTLD vs subdir vs subdomain, language switcher (multilang only) |
| [LOCAL-SEO](RULE-LOCAL-SEO.md) | NAP consistency, Google Business Profile, local citations (physical biz only) |
| [ACCESSIBILITY](RULE-ACCESSIBILITY.md) | WCAG 2.2 AA: semantic landmarks, ARIA, focus, contrast, prefers-reduced-motion |
| [NEW-SITE-CHECKLIST](NEW-SITE-CHECKLIST.md) | Step-by-step CF + GitHub + Secrets + Actions setup (final phase) |

### Phase 1 — Strategic foundation (after raw keyword research)

| Rule | Purpose |
|---|---|
| [KEYWORD-CLUSTERING](RULE-KEYWORD-CLUSTERING.md) | **Gate 0.** SERP-overlap clustering → `CLUSTERS.md` (cluster-to-page map) |
| [COMPETITOR-ANALYSIS](RULE-COMPETITOR-ANALYSIS.md) | `COMPETITORS.md` from SERP top-10; differentiation map |
| [AUTHORITY-SOURCES](RULE-AUTHORITY-SOURCES.md) | Outbound whitelist (`AUTHORITY-SOURCES.md`), 4-tier vetting, quarterly refresh |
| [PERSONAS](RULE-PERSONAS.md) | `PERSONAS.md` template + universal-forbidden credentials (Dr/bar/awards) |
| [AUTHORS](RULE-AUTHORS.md) | `AUTHORS-MAP.md` topic↔author↔reviewer matrix; byline routing |
| [INTERNAL-LINKING](RULE-INTERNAL-LINKING.md) | `INTERLINKING.md`: pillar-supporting silos over `CLUSTERS.md`, anchor diversity |
| [CONTENT-CALENDAR](RULE-CONTENT-CALENDAR.md) | Staggered launch, refresh queue, freshness triggers |

### Phase 2 — Per-page (each page from calendar)

| Rule | Purpose |
|---|---|
| [PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md) | **MANDATORY.** 4 gates: research → brief → structure → page |
| [ARTICLE-PIPELINE](RULE-ARTICLE-PIPELINE.md) | Article pipeline v2: research → structure+article in one context, token budget, source order (KB → official sites → Firecrawl → write back to KB) |
| [SERP-DRIVEN-CONTENT](RULE-SERP-DRIVEN-CONTENT.md) | SERP top-10 + competitor scrape + PAA + gap report (PIPELINE Step 3.4) |
| [SCHEMA-DECISION](RULE-SCHEMA-DECISION.md) | Decision tree: page-type → schema-type; @graph attribution |
| [TITLE-META](RULE-TITLE-META.md) | Title (50–60ch) / meta (140–160ch) / OG (1200×630) / Twitter cards |
| [FEATURED-SNIPPETS](RULE-FEATURED-SNIPPETS.md) | Definition / list / table / steps formats for snippet capture |
| [AI-CITABILITY](RULE-AI-CITABILITY.md) | GEO: definition blocks, comparison tables, inline citations, llms.txt |
| [EEAT](RULE-EEAT.md) | Experience/Expertise/Authority/Trust as on-page HTML+schema blocks |
| [IMAGE-BRIEFS](RULE-IMAGE-BRIEFS.md) | Briefs for personas/icons/illustrations (photos now sourced from Pexels — see IMAGES) |
| [INFOGRAPHICS](RULE-INFOGRAPHICS.md) | **2 HTML/SVG infographics** per article/service page, placed thematically in-paragraph (ref: swiss-foundation.example, italy-srl.example) |
| [VIDEO-SEO](RULE-VIDEO-SEO.md) | VideoObject schema, embed, transcripts, hosting decisions (when video) |
| [PAGINATION](RULE-PAGINATION.md) | Self-canonical pagination, view-all, infinite scroll + push-state |
| [SITE-SEARCH](RULE-SITE-SEARCH.md) | SearchAction schema, noindex search results, on-site search UX |

### Phase 3 — Implementation

| Rule | Purpose |
|---|---|
| [HTML-STRUCTURE](RULE-HTML-STRUCTURE.md) | Head, meta, semantic landmarks, nav, footer |
| [PARTIALS](RULE-PARTIALS.md) | Shared HTML fragments (header/footer/svg-sprite/head-assets) — single source of truth via `build-partials.js` marker pairs |
| [CSS-DESIGN](RULE-CSS-DESIGN.md) | CSS variables, typography, responsive, delivery strategy (external files only), utility class naming |
| [JAVASCRIPT](RULE-JAVASCRIPT.md) | Vanilla JS patterns; external files only |
| [FORMS](RULE-FORMS.md) | Resend (via Cloudflare Pages Function) + Turnstile + KV rate-limit + Telegram (hidden) |
| [IMAGES](RULE-IMAGES.md) | **Pexels sourcing** (hero + 2 inline thematic photos/page after design) + technical specs: formats, dimensions, alt, lazy/eager |
| [SEO](RULE-SEO.md) | Schema.org base, sitemap, robots, OG core |

### Phase 4 — Deploy & post-deploy

| Rule | Purpose |
|---|---|
| [AUTOMATION](RULE-AUTOMATION.md) | `build-partials.js → add_schema.js → generate_sitemap.js → generate_redirects.js → seo-checklist-audit.js → wrangler deploy` |
| [DEPLOYMENT](RULE-DEPLOYMENT.md) | Cloudflare Pages + GitHub Actions |
| [404-REDIRECTS](RULE-404-REDIRECTS.md) | Error pages, `_redirects` structure |
| [REDIRECT-TESTING](RULE-REDIRECT-TESTING.md) | Smoke test (per deploy) + weekly link checker + quarterly full audit |
| [website-final-rules](website-final-rules.md) | **Post-launch checklist:** инфраструктура, формы (Resend+Turnstile), персонажи, SEO, автоматизация — выполнять после запуска на домен |

### Cross-cutting (always active)

| Rule | Purpose |
|---|---|
| [NEVER-DO](RULE-NEVER-DO.md) | Anti-patterns, forbidden practices |
| [COMMON-PITFALLS](RULE-COMMON-PITFALLS.md) | Known bugs + working fixes (staggered publishing, Windows git, CF token scopes, **§10 React+Vite+Tailwind+framer-motion pitfalls**, **§11 PowerShell vs bash**) |
| [KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md) | Shared domain wiki (`obsidian-llm-wiki`) at `seomachine/universal-rules-pbn/knowledge-base/` — single vault across all projects; drop client PDFs into `raw/<client>/` |
| [DEEP-RESEARCH](RULE-DEEP-RESEARCH.md) | Autonomous research agent (DeerFlow 2.0) at `seomachine/deer-flow-main/` — HTTP API on localhost for domain/competitor research; output feeds `knowledge-base/raw/` |
| [PAPERCLIP](RULE-PAPERCLIP.md) | Orchestration layer (Paperclip) at `seomachine/universal-rules-pbn/paperclip-master/` — управление командой AI-агентов (org chart, тикеты, бюджеты, heartbeats). **НЕ установлен** — ставить когда 5+ клиентов или много recurring tasks |
| [SUPERPOWERS](RULE-SUPERPOWERS.md) | Development methodology plugin (Superpowers v5.0.7) — 14 process/engineering/git skills активируются автоматически (brainstorming, writing-plans, TDD, systematic-debugging, verification-before-completion, dispatching-parallel-agents, using-git-worktrees и др.). **✅ установлен глобально** через `/plugin install superpowers@claude-plugins-official` |
| [WEBSITE-CLONER](RULE-WEBSITE-CLONER.md) | `ai-website-cloner` template at `seomachine/universal-rules-pbn/ai-website-cloner/` + глобальный скилл `/clone-website` — design reconnaissance конкурентов на Шаге 2.5 pipeline; harvest tokens/components (Phase 1–3 only, React build Phase 4–5 не запускаем); sequential по 1 конкуренту 3–5 URL; synthesis в DESIGN.md ≥3 источника |

## Prompts Library (`promts/`)

Коллекция рабочих промтов, организованных по этапам пайплайна. Каждый файл содержит навигацию к связанным правилам и соседним промтам.

**Центральный индекс:** [promts/00-INDEX.md](promts/00-INDEX.md)

| Блок | Промты | Этап пайплайна |
|------|--------|----------------|
| **Блок 0: Семантика** | S01 Чистка → S02 Таксономия → S03 Дерево сайта (или S02+S03 одним промтом) | Phase 1 |
| **Блок 1: Анализ данных** | A01 GSC/Яндекс.Вебмастер | Phase 0 (post-launch) |
| **Блок 2: Проектирование** | P01 Структура страницы (реверс-инжиниринг ИИ) | Phase 2 |
| **Блок 3: Контент** | C01 Product-Led · C02 Локализация под город · C03 AI-оптимизация | Phase 2–3 |
| **Блок 4: Аудиты** | AU01 HTML · AU02 E-E-A-T · AU03 SERM · AU04 Спам · AU05 Layout | Phase 2–4 |

---

## SEO Checklists & Audit Tools

| File | Purpose | When to use |
|------|---------|-------------|
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy page-level QA | Before publishing any page |
| Full-site SEO audit (T.E.E.A.) | Методология вшита в скилл `/seo-audit` (фаза 13) | Monthly site audit via Claude Code |
| [seo_competitor_analysis.py](seo_competitor_analysis.py) | Competitor keyword ranking analysis | Competitive analysis, keyword gaps |

### Audit Workflow (через скиллы)

> Чеклисты ниже — **методология**; точки запуска — скиллы (фазы со СТОП-паузами, отчёт P1/P2/P3).

1. **Per-page (before deploy):** скилл **`/page-qa`** (методология — [SEO-CHECKLIST.md](SEO-CHECKLIST.md), 11 блокеров).
2. **Full-site:** скилл **`/seo-audit <домен>`** — профили `quick`/`standard`/`deep`. Профиль **`deep`** консолидирует T.E.E.A. scoring (фаза 13) и индексацию/техаудит (фаза 14) — вся методология вшита в скилл и его `checks/`.
3. **Periodic (quarterly):** скилл **`/quarterly-audit`** — authority refresh, AI-citability, zero-result, redirect/links, interlink, crawl budget.
4. **Competitors:** [seo_competitor_analysis.py](seo_competitor_analysis.py) — BOFU/MOFU keyword gaps.

## External Reference Materials

> Внутренние справочные материалы студии (статья на Хабре про Claude Code, гайд по DESIGN.md, большие PDF-чеклисты, DataForSEO-доступы) **не входят** в публичную редакцию репозитория. Их методология уже вшита в соответствующие `RULE-*.md` и скиллы. DataForSEO login/password и любые ключи держите локально в `.env` проекта (см. [01-machine-setup.md](ONBOARDING/01-machine-setup.md) §6) — никогда не коммитьте credentials в git.

### Shared studio tools (установлены один раз, не копируются в проекты)

Инструменты, которые живут по абсолютным путям и доступны всем проектам через HTTP/CLI. Универсальные правила ссылаются на них через абсолютные пути:

| Инструмент | Путь | Назначение | Rule |
|---|---|---|---|
| `knowledge-base/` | `seomachine/universal-rules-pbn/knowledge-base/` | Shared wiki vault (olw) с кросс-связанными концепт-статьями | [RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md) |
| `deer-flow-main/` | `seomachine/deer-flow-main/` | DeerFlow 2.0 — autonomous research agent, web-search + sub-agents | [RULE-DEEP-RESEARCH](RULE-DEEP-RESEARCH.md) |
| `paperclip-master/` | `seomachine/universal-rules-pbn/paperclip-master/` | Paperclip — orchestration layer для AI-компаний (не установлен, source only) | [RULE-PAPERCLIP](RULE-PAPERCLIP.md) |
| `awesome-design-md/` | `seomachine/universal-rules-pbn/awesome-design-md/` | 59+ inspiration DESIGN.md (Apple, BMW, Stripe, Linear, WIRED, Ferrari...) — MANDATORY на Step 0 каждого проекта (pick 2–3, mix) | [RULE-DESIGN-MD](RULE-DESIGN-MD.md) · [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) |
| `ui-ux-pro-max-skill/` | `seomachine/ui-ux-pro-max-skill/` | Design-intelligence (67 стилей, 161 палитра, 57 пар шрифтов, 162 industry-правила, 99 UX-гайдов) + 3-слойные токены. **Input-вектор в DESIGN.md** (Step 0.B); shadcn/Tailwind-слой не берём для статики. Безопасность скриптов проверена (token-ген локальный) | [RULE-DESIGN-MD §Step 0.B](RULE-DESIGN-MD.md) |
| `olw` | `~/.local/bin/olw` (uv tool, macOS) | CLI для knowledge-base pipeline | [RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md) |

**Почему shared, а не копия-в-проект:** сервисы привязаны к локальным портам (DeerFlow 2026/8001, Ollama 11434), массивные dependencies (GB-размер), один state на всех. См. подробно в каждом RULE-файле.

> **Что входит в публичную редакцию:** вшиты `awesome-design-md/` и `ai-website-cloner/`. Инструменты `knowledge-base/` (клиентская wiki), `deer-flow-main/` (DeerFlow), `paperclip-master/`, `ui-ux-pro-max-skill/` **не входят** — это внешние сервисы и клиентские данные, ставятся отдельно при необходимости (инструкции в соответствующих RULE-файлах). Без них пайплайн работает: research-этапы используют `WebFetch` и `/deep-research` напрямую.

### Доменные материалы (Swiss, industry research) — в shared knowledge-base (не входят в публичную редакцию)

Всё что является **фактами о домене** (регуляторика, корпоративные формы, налоги) живёт в отдельном `knowledge-base` vault, который **не входит** в этот репозиторий (клиентские данные). Структура для справки:

```
~/seomachine/universal-rules-pbn/knowledge-base/raw/swiss-general/
├── Financial_Services_Regulation_2025_Switzerland.md      ← Chambers FSR guide
├── Financial Services Regulation 2025 - ... .mhtml        ← web archive
├── ihb_2020_5_ru.md / .pdf                                ← S-GE corporate forms
└── Руководство_по_ведению_бизнеса_..._русский.md / .pdf   ← Osec investor handbook
```

**Почему переехало:** universal-rules-pbn копируется в каждый проект (см. `RULE-CLAUDE-MD.md` → copy-in convention). Доменные факты одинаковы для всех Swiss-проектов и не должны дублироваться. Shared vault + olw = кросс-связанная wiki с compounding-эффектом. См. [RULE-KNOWLEDGE-BASE.md](RULE-KNOWLEDGE-BASE.md).

**Как использовать:** см. `RULE-PAGE-CREATION-PIPELINE.md` шаг 1 (research) или `RULE-KNOWLEDGE-BASE.md`.

## Defaults (All Projects)

- **Email:** info@example.com (Resend + Cloudflare Email Routing)
- **Telegram Bot:** @your_notify_bot
- **Hosting:** Cloudflare Pages
- **CI/CD:** GitHub Actions
- **Analytics:** Ahrefs Analytics (per-project key)
- **Font:** Inter (Google Fonts) — override in DESIGN.md if needed
- **Forms:** Resend (one account per site, via Cloudflare Pages Function + Turnstile + KV rate-limit)

## Per-Project Files (Created Individually)

These are NOT in universal rules — create per project:
- `CLAUDE.md` — project-specific agent instructions
- `DESIGN.md` — project-specific visual system
- Taxonomy / URL structure
- Internal linking map
- Keywords / content strategy
- Brand voice / context files
- Client-specific comments and requirements
