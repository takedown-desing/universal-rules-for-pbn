---
name: quarterly-audit
description: Квартальный прогон периодических проверок сайта — refresh authority-sources (битые источники), AI-citability аудит (цитируемость в AI-движках), site-search zero-result queries (контент-гэпы), полный redirect/links аудит (цепочки, петли, orphans), interlink health (pillar inbound, orphans). Триггеры — «квартальный аудит», «периодические проверки», «прогони refresh-циклы», «/quarterly-audit». Дополняет /seo-audit (разовая инспекция).
---

# Skill: quarterly-audit

Оркестратор периодических (раз в квартал) проверок. Дёргает под-проверки из соответствующих правил.
Дополняет `/seo-audit` (технический разовый аудит) — здесь циклы поддержки/обновления.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

## Когда вызывать

Раз в квартал на живом проекте (можно поставить на расписание через `/schedule`).

## Под-проверки

| # | Проверка | Источник | Что находит / делает |
|---|---|---|---|
| 1 | Authority-sources refresh | `RULE-AUTHORITY-SOURCES.md` | прогон whitelist через link-checker, обновить URL, флагнуть страницы со ссылками на 404 |
| 2 | AI-citability аудит | `RULE-AI-CITABILITY.md` | тест-запросы на 5–10 AI-платформах, таблица цитируемости, фикс гэпов формата |
| 3 | Site-search zero-result | `RULE-SITE-SEARCH.md` | GA4 запросы без результатов → cross-check `CLUSTERS.md` → новые страницы/FAQ |
| 4 | Redirect/links full audit | `RULE-REDIRECT-TESTING.md` | цепочки, петли, orphans, soft-404, canonical consistency (Screaming Frog/lychee) |
| 5 | Interlink health | `RULE-INTERNAL-LINKING.md` (→ `/interlink` фаза 4) | pillar ≥8 inbound, нет orphans, silo-иерархия |
| 6 | Crawl budget | `RULE-INDEXING-CONTROL.md` | GSC Crawl Stats — лишние/дублирующие URL в обходе |

## Как выполнять

- Под-проверки независимы → можно распараллелить (`superpowers:dispatching-parallel-agents`, один субагент = одна проверка, файл-контракт).
- Каждая пишет результат в `audits/quarterly/YYYY-QN/<check>.md`.
- Финал — сводка `audits/quarterly/YYYY-QN/summary.md` (P1/P2/P3 + что обновлено).

## Природа

Часть проверок read-only (диагностика), часть DO (refresh URL, новые страницы). DO-действия — с подтверждением.
Запись итогов в `master.md`.
