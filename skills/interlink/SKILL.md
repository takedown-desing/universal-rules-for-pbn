---
name: interlink
description: Внутренняя перелинковка — силоизация кластеров (pillar→supporting), per-page план входящих/исходящих ссылок с anchor-диверсификацией, реализация, quarterly-аудит (pillar ≥8 inbound, нет orphans). Триггеры — «спланируй перелинковку», «построй silo-структуру», «проверь внутренние ссылки», «/interlink». Артефакт — INTERLINKING.md.
---

# Skill: interlink

Исполняемая форма `RULE-INTERNAL-LINKING.md`. 4 фазы; артефакт — `INTERLINKING.md`.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

Канонический текст (anchor-матрица, silo-принцип) — `$UNIVERSAL_RULES/RULE-INTERNAL-LINKING.md`. Вход — `CLUSTERS.md`.

## Когда вызывать

- Bootstrap: после кластеризации, до массового наполнения (силоизация).
- Per-page: при создании страницы (план ссылок) — также вызывается из `/plan-site` (Шаг 2) и учитывается в `/page-structure` (элемент 6).
- Quarterly: аудит здоровья ссылок.

## Фазы

| # | Фаза | Вход | Выход |
|---|---|---|---|
| 1 | Силоизация | `CLUSTERS.md` | silo index в `INTERLINKING.md` (pillar ↔ supporting) |
| 2 | Per-page план | новый slug | inbound (откуда+anchor) / outbound (target+anchor), ≥5 inline |
| 3 | Реализация | план | HTML с anchor-диверсификацией, internal без nofollow |
| 4 | Quarterly аудит | живой сайт | отчёт: pillar ≥8 inbound, нет orphans, silo-иерархия соблюдена |

## Anchor diversity (фаза 2–3)

По таблице правила: exact 10–20% · partial 30–40% · branded · generic · long-tail/question. Не переспамливать exact.

## Silo-принцип

Pillar получает максимум внутренних «голосов». Supporting ссылается на свой pillar в первых 300 словах (R1).
Cross-silo ссылки — осознанно, не размывать тематический вес.

## СТОП

После фазы 1 (silo index) и после фазы 4 (аудит) — показать результат, дождаться решения пользователя.
Quarterly-аудит можно запускать в составе `/quarterly-audit`.
