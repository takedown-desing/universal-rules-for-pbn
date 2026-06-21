---
name: collect-queries
description: Этап 1 цепочки сборки сайта — сбор запросов (DataForSEO) → чистка и минус-слова (промпт S01) → кластеризация → research/clusters/CLUSTERS.md. Триггеры — «собери семантику», «собери запросы», «создай сайт с нуля» (старт цепочки), «/collect-queries». Дальше по цепочке — /plan-site (проектирование).
---

# Skill: collect-queries

Этап 1/7 цепочки сборки сайта. Собирает и чистит семантику, кластеризует запросы.
Без этого этапа нельзя проектировать структуру (`/plan-site`) — промпты S02/S03 требуют
почищенную семантику на входе.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правила-источники:** `RULE-KEYWORD-CLUSTERING.md` · `promts/00-INDEX.md §Блок 0`.

## Цепочка

`/collect-queries` → `/plan-site` → `/page-research` → `/page-brief` → `/page-structure` → `/page-content` → `/design-site` → `/launch-site` → `/deploy` → `/seo-audit` → `/finalize-site`

## Входы

- **Тематика/ниша + юрисдикция/язык** — от пользователя. Неизвестно → спросить, не угадывать.
- **Рабочий каталог проекта** — `cwd`; если нет `CLAUDE.md`/`master.md` — спросить пользователя.

## Порядок

1. **Сбор запросов** — DataForSEO (ключи + подсказки + PAA):
   `data_sources/modules/dataforseo.py` или Keywords-Data API. Seed-ключи — от пользователя
   или из тематики. Выход: `research/semantics/queries-raw.csv` (kw, SV, CPC, competition).
2. **Чистка** — промпт **S01 литерально** из
   `$UNIVERSAL_RULES/promts/Чиста запросов отдельными словами и ИИ шлифовка.md` (не пересказ).
   Режим (conservative/balanced/aggressive) — спросить пользователя, default balanced.
   Выход: `research/semantics/queries-clean.csv` + `research/semantics/stop-words.md`.
3. **Кластеризация** — по `RULE-KEYWORD-CLUSTERING.md`: один кластер = одна страница,
   primary kw + intent + page_type + черновой url_slug (уточнится в `/plan-site`).
   Выход: `research/clusters/CLUSTERS.md` (cluster_id, kw, SV, intent, page_type, url_slug, status=`backlog`).

## Запрещено

- Кластеризовать нечищеную семантику. Выдумывать SV/CPC без DataForSEO.
- Проектировать структуру сайта (это `/plan-site`). Писать контент.

## Gate (pass)

`research/semantics/queries-clean.csv` + `research/semantics/stop-words.md` + `research/clusters/CLUSTERS.md`
(каждый кластер: cluster_id, kw, intent, page_type, url_slug).

## СТОП

Показать: сколько собрано → сколько после чистки → сколько кластеров (+ топ-10 по SV).
Подтверждение пользователя → подсказать следующий шаг: **`/plan-site`**.
