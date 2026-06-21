# Шаг 4 — Архитектура + автономная вёрстка

**Источник:** `RULE-SITE-BUILD-PIPELINE.md §ЭТАП 5,6,7` + `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 4` +
`RULE-HTML-STRUCTURE.md`, `RULE-PARTIALS.md`, `RULE-CSS-DESIGN.md`, `RULE-JAVASCRIPT.md`.

## 4.1 Архитектура (внутренний план, opus)

- Файловая структура: `pages/`, `components|partials/`, `styles/`, `assets/` — по стеку из `CLAUDE.md`.
- Список компонентов с приоритетами (один компонент = один файл). Shared первыми (header, footer, nav).
- Какие блоки шаблонные (→ haiku), какие требуют логики (→ sonnet).
- План показывается в финальном отчёте, НЕ на утверждение (фаза автономная).

## 4.2 Shared-компоненты

Header/footer/nav из одного partial на всех страницах. Глобальные стили в одном CSS,
токены из `tokens.css` везде, нет хардкода. Активный пункт меню подсвечен.

## 4.3 Вёрстка страниц (батч субагентами)

Один субагент = одна страница, батч **2–3** (HTML тяжёлый). Субагенту на вход: context pack +
`drafts/content/{slug}.md` (текст переносится БЕЗ сокращений) + `drafts/structure/{slug}.md` +
бриф + DESIGN.md/tokens/partials paths. Промпт — литерально из
`$UNIVERSAL_RULES/templates/content-subagent-prompt.md` (адаптация: контент уже написан — субагент верстает, не сочиняет).

Правила вёрстки (полный список — `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 4`):
1. `RULE-HTML-STRUCTURE.md` — head/meta/viewport/semantic landmarks.
2. JSON-LD из плана структуры, в @graph (`RULE-SCHEMA-DECISION.md`).
3. **FAQ HTML и `FAQPage.mainEntity` — слово-в-слово** (summary=name, p=answer) — из черновика контента.
4. Outbound — `rel="nofollow noopener" target="_blank"`, deep-link, whitelist. Internal — без nofollow,
   по `INTERLINKING.md`.
5. Images: hero + 2 inline скачать с Pexels (`RULE-IMAGES.md §Pexels`), оптимизировать,
   alt/width/height/loading/decoding. Персоны — генерируемый портрет.
6. **2 инфографики HTML/SVG** на страницу (`RULE-INFOGRAPHICS.md`): числа из брифа, стиль из `DESIGN.md`,
   адаптив desktop→mobile column.
7. **Title в `<title>` = JSON-LD `name`/`headline` слово-в-слово.** Длинное тире в title/meta запрещено.
8. Canonical/hreflang/meta-robots (`RULE-URL-STRUCTURE.md`, `RULE-INTERNATIONAL-SEO.md`, `RULE-INDEXING-CONTROL.md`).
9. Accessibility (`RULE-ACCESSIBILITY.md`). Em-dash в тексте = 0.
10. Видео → `VideoObject` + transcript + captions (`RULE-VIDEO-SEO.md`).

Гигиена: перед крупным блоком — только нужные файлы в контекст; diff-проверка перед коммитом;
после сложного блока — `/clear`. Субагенты деплой НЕ делают.

## Чек перед адаптивом

- [ ] Header/footer из одного partial (нет дублирования) · лого/цвета/шрифты/кнопки идентичны везде.
- [ ] Все ссылки nav/footer ведут на существующие страницы (нет 404).
- [ ] Каждый факт в HTML трассируется к черновику контента (= к брифу).
