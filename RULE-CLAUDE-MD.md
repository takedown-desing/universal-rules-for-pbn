# RULE: How to Write CLAUDE.md for Each Project

Use when: initializing a new project, setting up Claude Code workspace.

Related rules: [PROJECT-INIT](RULE-PROJECT-INIT.md), [DESIGN-MD](RULE-DESIGN-MD.md), [PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md), [KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md), [NEW-SITE-CHECKLIST](NEW-SITE-CHECKLIST.md)

> **Absolute-path reference convention (2026-04-24+).** `universal-rules-pbn/` живёт в **одном** canonical-месте — `~/seomachine/universal-rules-pbn\` — и ссылается абсолютным путём из каждого проекта через `@import` в CLAUDE.md. **НЕ копируется** в проекты. Правка в canonical автоматически подхватывается во всех активных проектах на следующей сессии (CLAUDE.md перечитывается). Это заменяет старую «copy-in convention» — больше нет drift'а между проектами.
>
> **MUST be in every CLAUDE.md:** короткий @imports блок канонических rules (минимум PAGE-CREATION-PIPELINE + SUPERPOWERS + NEW-SITE-CHECKLIST + WEBSITE-CLONER + DEEP-RESEARCH). Остальные RULE-*.md подгружаются Claude'ом по мере надобности через Read tool, не @import'ятся (иначе токены в контексте).
>
> **Template:** готовый шаблон в [`templates/CLAUDE-template.md`](templates/CLAUDE-template.md). При старте нового проекта — копируется в `{project}/CLAUDE.md` и кастомизируется (project-specific sections). @imports блок остаётся как есть — через него canonical updates и долетят.
>
> **Reference article (RU):** [Что вы не знали о Claude Code_ архитектура, управление и инженерные практики _ Хабр.html](%D0%A7%D1%82%D0%BE%20%D0%B2%D1%8B%20%D0%BD%D0%B5%20%D0%B7%D0%BD%D0%B0%D0%BB%D0%B8%20%D0%BE%20Claude%20Code_%20%D0%B0%D1%80%D1%85%D0%B8%D1%82%D0%B5%D0%BA%D1%82%D1%83%D1%80%D0%B0%2C%20%D1%83%D0%BF%D1%80%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%B8%20%D0%B8%D0%BD%D0%B6%D0%B5%D0%BD%D0%B5%D1%80%D0%BD%D1%8B%D0%B5%20%D0%BF%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%BA%D0%B8%20_%20%D0%A5%D0%B0%D0%B1%D1%80.html) — архитектура Claude Code, context management, engineering practices. Стоит просмотреть перед написанием CLAUDE.md для понимания как Claude работает с контекстом.

---

## Purpose

CLAUDE.md is the collaboration contract between Claude Code and you. Claude Code auto-reads it at session start + after every compact. Keep it SHORT (<2500 tokens for project-specific content; @imports don't count toward that budget as they're resolved at read-time), ACTIONABLE, EXECUTABLE.

## Structure (в этом порядке)

```
1. Title + one-line purpose
2. @imports block — canonical rules, fixed set
3. Project-specific sections:
   - Brief / Deployment → @master.md
   - Design system → project DESIGN.md
   - Build & Deploy commands
   - Directory Map
   - Architecture (stack + conventions)
   - Compact Instructions
   - NEVER list (project-specific hard constraints)
4. Optional: Knowledge Base reference (absolute path)
```

Полный пример — [`templates/CLAUDE-template.md`](templates/CLAUDE-template.md).

## @imports block — canonical set (минимум)

Эти 5 файлов всегда @import'ятся в CLAUDE.md проекта:

```markdown
@~/seomachine/universal-rules-pbn\RULE-PAGE-CREATION-PIPELINE.md
@~/seomachine/universal-rules-pbn\RULE-SUPERPOWERS.md
@~/seomachine/universal-rules-pbn\NEW-SITE-CHECKLIST.md
@~/seomachine/universal-rules-pbn\RULE-WEBSITE-CLONER.md
@~/seomachine/universal-rules-pbn\RULE-DEEP-RESEARCH.md
```

Почему эти 5:
- **RULE-PAGE-CREATION-PIPELINE.md** — master pipeline + cross-ref table ко всем остальным RULE-*.md
- **RULE-SUPERPOWERS.md** — process methodology (three-stage, четыре parallelization tracks)
- **NEW-SITE-CHECKLIST.md** — master.md convention (§Client Brief, §Competitors, §Deployment)
- **RULE-WEBSITE-CLONER.md** — Gate 2.5 design reconnaissance
- **RULE-DEEP-RESEARCH.md** — Stage A DeerFlow, known bugs, batch workflow

Остальные 40+ RULE-*.md — НЕ @import'ятся, подгружаются on-demand через ссылки из PAGE-CREATION-PIPELINE «ИНТЕГРАЦИЯ» table.

### Conditional @imports (по типу проекта)

Дополнительные @import-блоки для проектов определённого типа:

**Проекты со shelf-companies-страницей** (`swiss-company.example`, `german-company.example`, `business-formation.example`, future central-brand satellites):

```markdown
@~/seomachine/universal-rules-pbn\website-final-rules.md
@~/seomachine/universal-rules-pbn/knowledge-base\raw\swiss-shelf-companies\README.md
```

И **в теле проектного CLAUDE.md** зафиксировать differentiation strategy (см. [website-final-rules §10a Cross-site differentiation](website-final-rules.md)):

```markdown
## Shelf companies — differentiation strategy
Pattern: B (category-focus split)
Focus category: "Holding & financial services"
Subset rule: shelf-inventory.json items where category == focus + top-3 of other categories as cross-sells
Master site (canonical fallback): swiss-company.example/services/shelf-companies/
Sync: npm run sync:shelf  (scripts/sync-shelf-inventory.mjs reads KB)
```

**Проекты с heavy domain knowledge (Swiss legal/tax)** — добавить:
```markdown
@~/seomachine/universal-rules-pbn\RULE-KNOWLEDGE-BASE.md
```

## What MUST Be in CLAUDE.md (project-specific)

1. **@imports block** — canonical rules entry points
2. **Build & Deploy commands** — exact terminal commands с конкретным project-name
3. **Directory map** — где что лежит (3–5 ключевых папок)
4. **Architecture** — stack choice (static HTML, framework, deploy target)
5. **NEVER list** — project-specific hard constraints (5–10 items)
6. **Compact Instructions** — priority order при compact

## What MUST NOT Be in CLAUDE.md

- Содержимое canonical rules (dupe'ить нельзя — через @import)
- Long descriptions or project history (move to README.md)
- Full API documentation
- Content strategy or keyword lists (move to `context/` или `research/`)
- Competitor analysis (move to `master.md §Competitors` + `COMPETITORS.md`)
- Abstract principles («write quality code»)
- Information derivable from reading the repo

## Size Target

- **Ideal:** 1500–2500 tokens of **project-specific** content (~50–80 строк). @imports не считаются — они resolved at load и не раздувают файл.
- **Maximum:** 5000 tokens project-specific.
- Если раздувается → выносить в `context/` или `.claude/rules/`, либо pushing вверх в canonical universal-rules-pbn если это generic.

## CLAUDE.md vs Other Files

| Content | Where it goes |
|---------|--------------|
| Build/deploy commands | CLAUDE.md |
| Hard constraints (NEVER) | CLAUDE.md |
| @imports of canonical rules | CLAUDE.md |
| Client brief + competitors + deploy credentials | master.md |
| Visual design rules | DESIGN.md |
| Domain knowledge, workflows | canonical universal-rules-pbn (or .claude/skills/) |
| Brand voice, style guide | context/ |
| Keyword research, content strategy | context/ or research/ |

## Iteration

After every major session where Claude made a mistake it should have avoided:
> «Update CLAUDE.md so this mistake doesn't repeat».

If the mistake is **generic** (could happen on any project) — push fix up to canonical rules in `seomachine/universal-rules-pbn/`. Then every project picks it up on next session.
If the mistake is **project-specific** — update this project's CLAUDE.md NEVER list.

Review CLAUDE.md monthly — remove outdated rules, tighten unclear ones.

## NEVER (про сам CLAUDE.md)

- Never дублировать содержимое canonical universal-rules-pbn — используй @import
- Never копировать universal-rules-pbn/ внутрь проекта (старая convention, отменена 2026-04-24)
- Never make the project-specific section longer than 5000 tokens
- Never put content strategy / keyword lists in CLAUDE.md
- Never put visual design rules in CLAUDE.md (use DESIGN.md)
- Never duplicate information between CLAUDE.md and DESIGN.md or CLAUDE.md and master.md
- Never leave stale/outdated project-specific rules — review monthly
