# Шаг 3 — Мастер-файл и статусы

**Источник:** `RULE-CLAUDE-MD.md` (структура master.md проекта).

## Таблица страниц (источник правды для всей цепочки)

Добавить/обновить в `master.md` проекта секцию `## Pages pipeline`:

```
| slug | cluster_id | page_type | priority | status |
|---|---|---|---|---|
| /services/x | C03 | service | P1 | queries |
```

- Одна строка = одна страница из `SITE-TREE.md`. Начальный статус всех страниц — `queries`.
- Жизненный цикл статуса: `queries → researched → brief → structure → content → built → live`.
- Каждый следующий скилл цепочки двигает статус ТОЛЬКО своих страниц и только на одну ступень.
- Служебные страницы (`no-search-intent`: Privacy/Terms/Contact/About/404) — в таблицу включить
  со статусом `queries`, но пометить `service-page`: они пропускают research/brief
  (`/page-structure` берёт их сразу).

Также записать в `master.md`: тематику (из Шага 1), ссылку на `SITE-TREE.md` и `INTERLINKING.md`.

## Финальный СТОП скилла

Показать: таблицу Pages pipeline + silo-карту из INTERLINKING.md → подтверждение →
подсказать следующий шаг: **`/page-research`**.
