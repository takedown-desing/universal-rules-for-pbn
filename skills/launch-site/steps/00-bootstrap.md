# Шаг 0 — Bootstrap + привязка к universal-rules-pbn

**Источник:** `NEW-SITE-CHECKLIST.md §ШАГ 0`.

> Это та самая «перелинковка» проекта с универсальными правилами (Проволока A из PLAN-skills-migration.md).

## Действия

1. Создать `CLAUDE.md` проекта (по `RULE-CLAUDE-MD.md`): стек, dir map, NEVER-list, compact-инструкции,
   размер 1500–5000 токенов project-specific.
2. Через `@import` подключить canonical universal-rules-pbn (PAGE-CREATION-PIPELINE, SUPERPOWERS, NEW-SITE-CHECKLIST,
   WEBSITE-CLONER, DEEP-RESEARCH и нужные правила). Абсолютные пути на `$UNIVERSAL_RULES/RULE-*.md`.
3. Создать `master.md` (статус-трекер проекта; блоки заполняются на Шаге 4).

> **Скиллы (/page-brief, /seo-audit, …) подключать НЕ нужно** — они глобальные (Проволока B),
> уже доступны во всех проектах. @import тянет только текст правил.

## Gate

`CLAUDE.md` + `master.md` существуют, @import на universal-rules-pbn работает (правила видны в контексте).

## СТОП

Показать `CLAUDE.md` (структура + @imports) → подтверждение → Шаг 1.
