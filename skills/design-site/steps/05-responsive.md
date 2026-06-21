# Шаг 5 — Адаптивная вёрстка

**Источник:** `RULE-SITE-BUILD-PIPELINE.md §ЭТАП 8` + `RULE-CSS-DESIGN.md`, `RULE-LAYOUT-DISCIPLINE.md`, `RULE-ACCESSIBILITY.md`.

Точки: **320 / 375 / 414 / 768 / 1024 / 1280 / 1440 / 1920px**.

## Критические NEVER

- `width: Npx` на контентных блоках (только `max-width` + `%`/`rem`/`clamp()`).
- Горизонтальный скролл на мобиле. «Дырка» справа от контента.
- Забыть `<meta name="viewport">`. Одинаковые padding/margin desktop=mobile.
- Текст < 16px на мобиле (iOS зумит формы). Touch-цели < 44×44px.

## Чек-лист

Нет h-scroll · контент на полную ширину · viewport есть · `img{max-width:100%;height:auto}` ·
таблицы в scroll-контейнере · touch ≥44px · текст ≥16px · отступы через clamp/breakpoints ·
hero не режется на 667px · слайдеры свайпом.

Прогон по всем точкам чисто → Шаг 6 (QA), без СТОП (фаза автономная).
