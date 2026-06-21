# rules/_ALWAYS-ON.md — поведенческие правила (всегда активны)

Это **обёртка-агрегатор**: оригиналы `RULE-*.md` остаются на месте в корне репозитория, здесь — единая точка
подключения. В мастер-файле проекта достаточно одной строки:

```
@import ~/seomachine/universal-rules-pbn/rules/_ALWAYS-ON.md
```

— и проект получает все поведенческие правила сразу. Справочники (читаются по требованию) сюда НЕ входят —
см. `references/_INDEX.md`.

> Если @import нескольких файлов из одной точки не разворачивается на твоей версии Claude Code —
> импортируй нужные строки ниже напрямую в `CLAUDE.md` проекта (это просто список путей).

## Поведенческие правила (always-on)

@import ../RULE-NEVER-DO.md
@import ../RULE-HTML-STRUCTURE.md
@import ../RULE-CSS-DESIGN.md
@import ../RULE-JAVASCRIPT.md
@import ../RULE-FORMS.md
@import ../RULE-ACCESSIBILITY.md
@import ../RULE-LAYOUT-DISCIPLINE.md
@import ../RULE-DESIGN-DIVERSITY.md
@import ../RULE-SEO.md
@import ../RULE-SCHEMA-DECISION.md
@import ../RULE-TITLE-META.md
@import ../RULE-URL-STRUCTURE.md
@import ../RULE-INDEXING-CONTROL.md
@import ../RULE-EEAT.md
@import ../RULE-FEATURED-SNIPPETS.md
@import ../RULE-AI-CITABILITY.md
@import ../RULE-IMAGES.md
@import ../RULE-IMAGE-BRIEFS.md
@import ../RULE-INFOGRAPHICS.md
@import ../RULE-REDIRECT-TESTING.md

## Что НЕ здесь

- **Справочники** (FRAMEWORK-SELECTION, ADVANCED-STACKS, PARTIALS, COMMON-PITFALLS, 404-REDIRECTS, VIDEO-SEO,
  PAGINATION, SITE-SEARCH, PERSONAS, AUTHORS, AUTHORITY-SOURCES, COMPETITOR-ANALYSIS, CONTENT-CALENDAR,
  KEYWORD-CLUSTERING, SERP-DRIVEN-CONTENT, THEMATIC-DESIGN, DESIGN-MD, PROJECT-INIT, DEPLOYMENT) →
  читаются по требованию, каталог в `references/_INDEX.md`.
- **Workflow-правила** (PAGE-CREATION-PIPELINE, SITE-BUILD-PIPELINE, NEW-SITE-CHECKLIST, WEBSITE-CLONER) →
  исполняются скиллами цепочки (`/collect-queries` → `/plan-site` → `/page-research` → `/page-brief` → `/page-structure` → `/page-content` → `/design-site`), а также `/launch-site`, `/clone-website`.
- **Мета-инфо об инструментах** (SUPERPOWERS, KNOWLEDGE-BASE, DEEP-RESEARCH, PAPERCLIP, CLAUDE-MD) → как есть.
