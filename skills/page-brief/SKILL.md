---
name: page-brief
description: Этап 4 цепочки — бриф каждой страницы (батч или выборочно по slug): все факты с источниками в drafts/briefs/{slug}.md — единственный источник правды для контента. Триггеры — «напиши брифы», «бриф страницы», «/page-brief [slug…]». Требует статус researched (→ /page-research). Дальше — /page-structure.
---

# Skill: page-brief

Этап 4/7 цепочки. Фиксирует все факты страницы в одном структурированном файле.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правило-источник:** `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 2` (полный шаблон брифа там).
**Ограничения:** `$UNIVERSAL_RULES/skills/_shared/constraints.md` — подмешивать всегда.

## Выбор страниц (батч + выборочно)

- Без аргументов → все страницы `master.md §Pages pipeline` со статусом `researched`.
- С аргументами → только указанные slug.
- `drafts/briefs/{slug}.md` уже есть → спросить: «перепройти или засчитать?».
- Статус страницы `queries` → пропустить с подсказкой «сначала /page-research».

## Содержимое брифа

**Путь:** `drafts/briefs/{slug}.md`. Заполнить по шаблону правила (§ШАГ 2): Regulator ·
Statute/Regulation · Licence/Service class · Timeline · Tax · Compliance · Key events ·
Recent market data · **Sources (URLs)** · **Known unknowns / to verify before publishing**.

## Golden rule

При написании контента ВСЕ цифры/даты/законы/капитал берутся **только из этого брифа**.
Любая фраза в брифе — подкреплена ссылкой в `## Sources`. Нет ссылки → нет фразы.

Батч: параллельные субагенты, один субагент = одна страница, 4–6 параллельно.

## Бриф сервисной страницы (не YMYL)

Разделы шаблона правила (Regulator, Statute, Licence, Tax…) для услуг заменяются на: **Услуга и интент** ·
**Что входит / процесс** · **Кто делает** (F-id автора) · **Факты агентства** (F-/C-id) · **Внешние факты** (URL whitelist) ·
**Семантика** (primary, secondary, вопросы для FAQ) · **Что нельзя** (цены, гарантии, города — по решениям проекта) ·
**Sources** · **Known unknowns / VERIFY**. Golden rule тот же: строка брифа без F-id, C-id или URL не пишется.

## Запрещено

Писать HTML/контент. Включать в бриф что-либо без источника в `## Sources`.

## Gate (pass) + статус

`drafts/briefs/{slug}.md` сохранён, «Known unknowns» помечены, `## Sources` — только whitelist
(`RULE-AUTHORITY-SOURCES.md`). `master.md`: статус `researched → brief`.

## СТОП

Один на батч: сводка (пути брифов + ключевые поля по каждой странице) → подтверждение →
подсказать следующий шаг: **`/page-structure`**.
