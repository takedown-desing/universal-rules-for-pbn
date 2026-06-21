---
name: page-structure
description: Этап 5 цепочки — файл структуры каждой страницы (батч или выборочно) по промпту P01 (реверс-инжиниринг ИИ) — 13 обязательных элементов до единой строки текста. Триггеры — «спроектируй структуру страниц», «структура страницы», «/page-structure [slug…]». Требует статус brief (→ /page-brief). Дальше — /page-content.
---

# Skill: page-structure

Этап 5/7 цепочки. Проектирует страницу так, чтобы она полностью покрывала интент, закрывала EEAT
и имела микроразметку — **ДО написания единой строки текста**.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правило-источник:** `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 3` (полные 13 элементов + батч-workflow).
**Промпт:** **P01 литерально** из `$UNIVERSAL_RULES/promts/Промт для разработки структуры страницы.md` (не пересказ).
**Ограничения:** `$UNIVERSAL_RULES/skills/_shared/constraints.md` — подмешивать всегда.

## Выбор страниц (батч + выборочно)

- Без аргументов → все страницы `master.md §Pages pipeline` со статусом `brief`
  (+ `service-page` со статусом `queries` — они идут сюда напрямую, без research/брифа).
- С аргументами → только указанные slug.
- `drafts/structure/{slug}.md` уже есть → спросить: «перепройти или засчитать?».

## Входы (на страницу)

Бриф (`drafts/briefs/{slug}.md`) · `research/deep/{slug}.md` · `research/structure/SITE-TREE.md` ·
`INTERLINKING.md` · SERP top-10 (`RULE-SERP-DRIVEN-CONTENT.md`) · `PERSONAS.md`.
`DESIGN.md` на этом этапе НЕ нужен — дизайн будет позже (`/design-site`); структура планирует
позиции изображений/инфографик, а их стиль определится при вёрстке.

## 13 обязательных элементов (кратко; полный текст — правило §ШАГ 3)

1. **Search intent coverage** + классификация типа: инфо=блог (`Article`/`BlogPosting`, `/blog/*`),
   коммерция=услуги (`Service`/`Product`, `/services/*`), служебные=`AboutPage`/`ContactPage`.
2. **H2-карта** — ≥8 H2 (YMYL ≥10), последняя = FAQ; question-form для инфо (`RULE-FEATURED-SNIPPETS.md`).
3. **FAQ 10–15 Q/A** из PAA+SERP, ответы 40–60 слов, дублируются в `FAQPage.mainEntity`.
4. **Микроразметка** (`RULE-SCHEMA-DECISION.md`): type-specific + `WebPage` + `BreadcrumbList`, @graph, `Organization.@id`.
5. **EEAT closure** (`RULE-EEAT.md`): «From our practice» (E¹) · byline+reviewed-by+Person (E²) ·
   6–12 outbound auth-links (A) · footer/canonical/HTTPS/last-updated (T).
6. **Internal linking plan** (`RULE-INTERNAL-LINKING.md` + `INTERLINKING.md`): ≥5 inline links, anchor diversity.
7. **Images plan** (`RULE-IMAGES.md §Pexels` + `RULE-IMAGE-BRIEFS.md`): hero + 2 inline фото — с Pexels
   (query+alt+filename); персоны (генерируются) и иконки — брифы. OG/poster.
7a. **Infographics plan** (`RULE-INFOGRAPHICS.md`): ровно 2 инфографики (HTML/SVG) — тип + какой абзац
   визуализируют + числа из брифа + позиция в outline.
8. **Title+meta+OG** (`RULE-TITLE-META.md`): title 50–60ch front-loaded, meta 140–160ch, OG 1200×630.
9. **AI extraction patterns** (`RULE-AI-CITABILITY.md`): ≥3 из 6 (definition/table/list/data points/FAQ/citations).
10. **Featured snippet targets** (`RULE-FEATURED-SNIPPETS.md`): paragraph 40–60 / list 4–8 / table — если в SERP есть snippet.
11. **Accessibility plan** (`RULE-ACCESSIBILITY.md`): один H1, иерархия, landmarks, labels, focus-visible, Lighthouse ≥95.
12. **Word count target**: среднее топ-3 SERP +10–20%; ≥1500 commercial, ≥2500 YMYL.
13. **Special-case** (если применимо): pagination / site-search / multilang / local.
    **+ Mid-content discovery CTA** («перебивка») — обязательна для услуг и гайдов, позиция указана
    в структуре (правило §ШАГ 3 п.14).

**Результат:** `drafts/structure/{slug}.md`.

## Батч — ОБЯЗАТЕЛЬНО `superpowers:dispatching-parallel-agents`

Один субагент = одна страница, промпт P01 — литерально. Субагенту: context pack
(`templates/subagent-context-template.md`) + бриф + `research/deep/{slug}.md` + relevant rows из clusters.
Template — `templates/structure-subagent-prompt.md`. Выход 400–900 строк (меньше = обрезано).
Батчи **4–6** параллельно.

## Запрещено

Писать содержимое абзацев (только заголовки + 1-строчные описания). Начинать HTML.
Многостраничные «сжатые» структуры в одном потоке. Один субагент на несколько страниц.

## Gate (pass) + статус

Структурный план со всеми 13 элементами на каждую страницу. `master.md`: статус `brief → structure`.

## СТОП

Один на батч: сводка (H2-карты + schema-карты) → подтверждение →
подсказать следующий шаг: **`/page-content`**.
