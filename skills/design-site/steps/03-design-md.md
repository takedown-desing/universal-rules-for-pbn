# Шаг 3 — DESIGN.md + tokens.css → СТОП

**Источник:** `RULE-DESIGN-MD.md` + `RULE-DESIGN-DIVERSITY.md` + `RULE-CSS-DESIGN.md`.

Дизайн не рисуется в коде. Сначала токены, потом вёрстка.

## Синтез (single-pass)

Merge источников Шага 1 (шаблон / competitor harvest / design intelligence) по гейту
`RULE-DESIGN-DIVERSITY.md` → единый `DESIGN.md`:

- **oklch-токены**: цвета / шрифты / отступы / радиусы / тени / breakpoints;
- 3-слойная token-модель (primitive → semantic → component) на наши слои CSS;
- компонентная схема (header, footer, hero, cards, CTA, FAQ, таблицы, инфографика-стиль)
  с указанием источника каждого паттерна (≥2–3 источника);
- отвергнутые анти-паттерны зафиксированы.

Выход: `DESIGN.md` + `tokens.css` (источник правды стилей).

## СТОП (единственный в скилле — обязательный)

Показать пользователю: палитру, типографику, component catalogue, при необходимости HTML-превью
1–2 ключевых секций (hero + card). Пользователь утверждает или правит.
**Только после утверждения** → `/clear` → Фаза 2 (вёрстка, автономно).
