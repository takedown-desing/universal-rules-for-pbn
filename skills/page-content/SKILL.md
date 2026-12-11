---
name: page-content
description: Этап 6 цепочки — написание текста контента каждой страницы (батч или выборочно) в drafts/content/{slug}.md по утверждённой структуре, факты строго из брифа. БЕЗ HTML — вёрстка позже в /design-site. Триггеры — «напиши контент», «напиши тексты страниц», «/page-content [slug…]». Требует статус structure (→ /page-structure). Дальше — /design-site.
---

# Skill: page-content

Этап 6/7 цепочки. Пишет полный текст каждой страницы по утверждённой структуре.
**Выход — markdown-черновик, не HTML.** Вёрстка происходит в `/design-site` после утверждения дизайна.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правило-источник:** `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 4` (контентные требования; правила
HTML-вёрстки из §ШАГ 4 применяет `/design-site`).
**Ограничения:** `$UNIVERSAL_RULES/skills/_shared/constraints.md` — подмешивать всегда (особенно §1 golden rule и §8).

## Выбор страниц (батч + выборочно)

- Без аргументов → все страницы `master.md §Pages pipeline` со статусом `structure`.
- С аргументами → только указанные slug.
- `drafts/content/{slug}.md` уже есть → спросить: «перепройти или засчитать?».

## Что входит в черновик `drafts/content/{slug}.md`

По утверждённой структуре (`drafts/structure/{slug}.md`), без пропуска секций:

1. **Title + meta description + OG title/description** (тексты; `RULE-TITLE-META.md`: 50–60ch / 140–160ch,
   без длинного тире, separator `|`).
2. **H1 + полный текст всех секций H2/H3** — word count не ниже target из структуры (элемент 12).
3. **FAQ 10–15 Q/A** — финальные формулировки (они же слово-в-слово пойдут в `FAQPage.mainEntity`).
4. **Данные таблиц и списков** (markdown-таблицы; featured snippet форматы точно по `RULE-FEATURED-SNIPPETS.md`).
5. **Тексты для инфографик** — подписи, числа из брифа (стиль/SVG сделает `/design-site`).
6. **Alt-тексты** изображений (по Images plan структуры).
7. **Inline citations** — markdown-ссылки на Tier-1 источники в каждом factual claim
   (`RULE-AI-CITABILITY.md §6`); все URL — из `## Sources` брифа.
8. **Внутренние ссылки** — позиции и анкоры по Internal linking plan структуры (≥5 inline).
9. **Mid-content CTA** — текст перебивки в позиции из структуры.

## Жёсткие требования

- Каждый факт трассируется к строке брифа. Gap в брифе → вернуться к `/page-research`, дополнить
  бриф, потом дописывать. Доработка за рамками брифа — только профессиональный опыт (EEAT Experience),
  помечено «From our practice».
- **Em-dash `—` не использовать** (палит AI). En-dash `–` только для числовых диапазонов.
- Копировать предложения конкурентов нельзя (заголовки/темы можно, текст — нет).

## Батч — `superpowers:dispatching-parallel-agents`

Один субагент = одна страница, батч **3–4** параллельно. Субагенту на вход: context pack +
бриф + утверждённая структура + `research/deep/{slug}.md` + constraints.md.

## Контракт с вёрсткой: формат черновика

Если сайт собирается из черновиков автоматически (Astro/Eleventy + markdown), черновик пишется строго по
`templates/content-format.md`: YAML-шапка (title, description, h1, lede, highlights, faq, related, images, service/person/case)
+ markdown-тело с директивами `:::definition`, `:::steps`, `:::stats`, `:::compare`, `:::practice`, `:::cta`, `:::cases`.
Тогда несколько дизайнов собираются из одних и тех же текстов без ручного переноса, а FAQ и title в JSON-LD
совпадают с HTML побайтно по построению.

## Запрещено

HTML/CSS/JS (это `/design-site`). Текст без брифа/структуры. Субагент додумывает цифры.
Многостраничные ответы в одном потоке.

## Gate (pass) + статус

`drafts/content/{slug}.md`: все секции структуры покрыты, word count ≥ target, em-dash count = 0,
FAQ финализирован. `master.md`: статус `structure → content`.

## СТОП

Один на батч: сводка (пути черновиков, word count по страницам, выборочная вычитка 1–2 секций) →
подтверждение → подсказать следующий шаг: **`/design-site`**.
