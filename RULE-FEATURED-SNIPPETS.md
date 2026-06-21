# RULE: FEATURED SNIPPETS (POSITION ZERO)
# Универсальное правило: форматирование контента под захват featured snippet в Google.
# Применять при структурировании каждой коммерческой страницы (Шаг 3.3 PIPELINE) — особенно для info-кластеров.

> **Принцип:** featured snippet — это не «как-то напишем хорошо». Это конкретные форматы под конкретные типы запросов: definition / list / table / steps. Используем шаблон под query type, и шансы capture растут с ~2% до 30–40%.
>
> **Связанные правила:** [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 3.3 — структура, FAQ) · [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) (детект snippet в SERP top-10) · [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md) (тот же контент даёт LLM citations) · [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) (FAQPage)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Кластер с информационным интентом + featured snippet в SERP top-10 | **ДА** — обязательно |
| Кластер с question-based primary kw («what is», «how to», «vs», «cost») | **ДА** |
| Pillar / hub guide | **ДА** — несколько snippets per-page |
| Service / commercial landing | **частично** — для FAQ-секции |
| Privacy / Terms / About / Contact | НЕТ |

**Сигнал в SERP-research:** на этапе SERP-DRIVEN-CONTENT шага 1 фиксируется наличие featured snippet и его тип. Если он есть — применяем эти форматы для capture/replace.

---

## ТИПЫ FEATURED SNIPPETS

| Type | Триггер запроса | Формат |
|---|---|---|
| **Paragraph** (definition) | «what is X», «X meaning», «why X», «who is X» | 40–60 слов параграф под H2-вопросом |
| **Numbered list** (steps) | «how to X», «steps to X», «X process» | Ordered list 4–8 пунктов под H2 |
| **Bulleted list** (items) | «X examples», «types of X», «list of X», «benefits of X» | Unordered list 4–10 пунктов |
| **Table** | «X vs Y», «X comparison», «X by Y», «X price by country» | HTML table с 2–6 columns × 3–10 rows |
| **Video** | «how to X» с активной video search | YouTube embed + transcript (см. [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md)) |

**85%+ snippets — paragraph или list.** Эти два формата — основной приоритет.

---

## PARAGRAPH SNIPPET (DEFINITION BLOCK)

**Триггеры:** «what is X», «X definition», «why X important», «who needs X», «X meaning».

**Формат на странице:**

```html
<h2>What is [Term]?</h2>
<p>[Term] ([Full Name if acronym]) is a [legal form / licence / product type] established under [Act/Regulation, Art. X]. It requires [key requirement, e.g. minimum capital of X / approval from Y regulator]. [Term] is the most common [category] for [target businesses], offering [key benefit 1] and [key benefit 2].</p>
```

**Правила:**
1. **Question form для H2** — точное совпадение с поисковым запросом или PAA.
2. **Параграф сразу под H2.** Не картинка, не заголовок-врезка, не цитата.
3. **40–60 слов.** Меньше 30 — Google ищет полнее. Больше 70 — обрезает middle.
4. **Definition pattern в первом предложении:**
   - `[Subject] is a [category] that [does X / has Y]`
   - `[Subject] refers to [...]`
   - `[Subject] means [...]`
5. **Конкретные факты в втором-третьем предложении** (числа, сроки, регуляторы).
6. **Не начинать с «We», «Our»** — snippet должен быть self-contained.
7. **Не использовать «this article», «here», «below»** — snippet вырывается из контекста.

**Запрещено:**
- Параграф длиннее 70 слов под H2-вопросом.
- Прерывание параграфа bold/italic в первой строке (snippet-парсер режется).
- «Continue reading to learn...» в начале — Google не вытянет.

---

## ORDERED LIST SNIPPET (STEPS)

**Триггеры:** «how to X», «steps to X», «X process», «X tutorial», «X guide step by step».

**Формат:**

```html
<h2>How to [complete the main service / process]</h2>
<p>To [complete the main service], follow these steps:</p>
<ol>
  <li><strong>[Step 1 action verb + key action]</strong> — [brief detail of what is required and why].</li>
  <li><strong>[Step 2 action verb + key action]</strong> — [brief detail, e.g. submit X to Y authority; obtain Z certificate].</li>
  <li><strong>[Step 3 action verb + key action]</strong> — [brief detail with timeline if applicable].</li>
  <li><strong>[Step 4 action verb + key action]</strong> — [outcome; e.g. entity is legally formed upon X].</li>
  <li><strong>[Step 5 action verb + key action]</strong> — [post-registration or compliance step if applicable].</li>
</ol>
```

**Правила:**
1. **H2 в формате «How to X».**
2. **Короткое intro-параграф** 1 предложение перед списком («To do X, follow these steps:»).
3. **4–8 пунктов** оптимально. < 3 — Google не показывает как list. > 10 — обрезает.
4. **Каждый шаг начинается с глагола** (Notarize, Deposit, File, Receive, Register).
5. **`<strong>` на ключевых действиях** в начале каждого пункта — улучшает scanability.
6. **Каждый пункт self-contained** — понятен без чтения предыдущих.
7. **30–80 слов на пункт.**

---

## UNORDERED LIST SNIPPET (ITEMS / BENEFITS / TYPES)

**Триггеры:** «benefits of X», «types of X», «X examples», «list of X», «features of X».

**Формат:**

```html
<h2>Benefits of [main service / product / entity type]</h2>
<ul>
  <li><strong>[Benefit 1 label]:</strong> [one-sentence description of the benefit].</li>
  <li><strong>[Benefit 2 label]:</strong> [one-sentence description of the benefit].</li>
  <li><strong>[Benefit 3 label]:</strong> [one-sentence description of the benefit].</li>
  <li><strong>[Benefit 4 label]:</strong> [one-sentence description of the benefit].</li>
  <li><strong>[Benefit 5 label]:</strong> [one-sentence description of the benefit].</li>
</ul>
```

**Правила:** те же что ordered list, но без обязательного intro-параграфа и без нумерации (порядок не критичен).

---

## TABLE SNIPPET

**Триггеры:** «X vs Y», «X comparison», «X by [country/year/category]», «X price [comparison]».

**Формат:**

```html
<h2>[Option A] vs [Option B] comparison</h2>
<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>[Option A]</th>
      <th>[Option B]</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[Feature / metric 1]</td>
      <td>[Value for Option A]</td>
      <td>[Value for Option B]</td>
    </tr>
    <tr>
      <td>[Feature / metric 2]</td>
      <td>[Value for Option A]</td>
      <td>[Value for Option B]</td>
    </tr>
    <tr>
      <td>[Feature / metric 3]</td>
      <td>[Value for Option A]</td>
      <td>[Value for Option B]</td>
    </tr>
    <tr>
      <td>Suitable for</td>
      <td>[Target audience / use case A]</td>
      <td>[Target audience / use case B]</td>
    </tr>
  </tbody>
</table>
```

**Правила:**
1. **2–6 columns.** Больше — Google не показывает.
2. **3–10 rows.** Больше — обрезает.
3. **Header row обязательна** (`<thead>`).
4. **Первая column = метрика/feature**, остальные = варианты.
5. **Значения короткие** (1–5 слов на cell). Длинные значения — выносим в follow-up параграф.
6. **Без HTML внутри cells** (никаких `<a>`, `<strong>`, `<br>`) — снижает шансы capture.
7. **Семантический table**, не CSS-grid (Google нужен `<table>` парсинг).

---

## FAQ-СЕКЦИЯ И SNIPPETS

FAQ блок (10–15 Q/A — см. PAGE-CREATION-PIPELINE Шаг 3.6) — главный источник snippet-кандидатов.

**Структура каждой FAQ-пары:**

```html
<details>
  <summary><h3>How long does [main service process] take?</h3></summary>
  <p>[Service name] typically takes [X–Y working days / weeks] from [start trigger, e.g. KYC completion / application submission] to [completion milestone]. [Sub-step 1] requires [N days]; [sub-step 2] takes [N days]; [sub-step 3] takes [N–N working days]. [Express / standard / only one tier] option available.</p>
</details>
```

**Правила FAQ под snippet:**
1. **Question = full natural-language question** (как пользователь спросил бы).
2. **Answer 40–60 слов** — paragraph snippet формат.
3. **Если ответ — список → bullet/ordered list внутри `<details>`.**
4. **`<summary><h3>...</h3></summary>` структура** — Google парсит, accessibility сохраняется.
5. **Синхронизировано с FAQPage schema** слово-в-слово (см. [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md)).

---

## ПОЗИЦИЯ В КОНТЕНТЕ

- **Snippet target — в первой трети страницы.** Google предпочитает захватывать из верха.
- **Один snippet-target в primary H2** (главный вопрос страницы).
- **Дополнительные snippet-targets в FAQ** в конце страницы.
- **Не дублировать одну формулировку** в нескольких местах — Google показывает один из вариантов, остальные = thin variations.

---

## ОДНА СТРАНИЦА — НЕСКОЛЬКО SNIPPETS

Pillar-страница может ловить 5–10 snippets одновременно (по разным sub-queries). Стратегия:

1. **Главный H2 = primary kw question** → paragraph snippet.
2. **2–3 средних H2 = related questions** → list/table snippets.
3. **FAQ блок = 10–15 long-tail questions** → дополнительные paragraph snippets.

Это дополнительная причина писать pillar-страницы — multi-snippet capture.

---

## ВАЛИДАЦИЯ И МОНИТОРИНГ

1. **Detect snippets в SERP** через [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) Шаг 1 (SERP features observed).
2. **GSC → Performance → Search appearance** — фильтр «Featured snippet» — список наших captured snippets.
3. **Quarterly audit:** проверить, не потеряли ли мы snippet (конкурент перехватил). При потере — переписать секцию по этим правилам.
4. **AnswerThePublic / AlsoAsked.com** — источник дополнительных question-based queries для FAQ.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Question-form H2** — обязательно для info-cluster страниц.
2. **40–60 слов paragraph snippet** под H2-вопросом.
3. **4–8 items в ordered/bulleted list** под H2.
4. **2–6 columns × 3–10 rows в table snippets.**
5. **FAQ 10–15 пар Q/A** на коммерческой странице (PAGE-CREATION-PIPELINE).
6. **Snippet в первой трети страницы** для primary question.
7. **`<details><summary>` структура для FAQ** + sync с FAQPage schema.
8. **Не дублировать формулировки** между FAQ и body.

---

## ЧТО ЗАПРЕЩЕНО

- Параграф длиннее 70 слов под H2-вопросом (snippet не возьмёт).
- Картинка/iframe/код-блок между H2 и target-параграфом.
- Skipping H2 hierarchy — H3 без родителя H2.
- HTML внутри table cells (для snippet table).
- «Click here», «See below» в snippet target — обрывает self-contained.
- Один и тот же snippet-target на 5 страницах — split signals.
- FAQ скрыт через JS (Google может не отрендерить).

---

## АНТИПАТТЕРНЫ

1. **«Long elaborate intro»** перед definition — Google ищет 40–60 слов в начале, длинное intro = no snippet.
2. **Bullet list из 2 пунктов** — Google не интерпретирует как list snippet.
3. **Table 10 columns × 30 rows** — слишком крупно для display.
4. **FAQ дублирует body verbatim** — split signals.
5. **Question H2 без direct answer** — статья «о» теме, не «отвечает» на вопрос.
6. **Использование «I», «we», «our» в snippet target** — звучит как ad, snippet оптимален в neutral voice.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 3.3 (FAQ) + Шаг 3 (H2 plan) применяют snippet-форматы. |
| [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) | Detect snippet в SERP — сигнал применить эти правила. |
| [RULE-AI-CITABILITY.md](RULE-AI-CITABILITY.md) | Тот же контент даёт LLM citations (definition blocks особенно). |
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | FAQPage schema синхронизирован с FAQ HTML слово-в-слово. |
| [RULE-TITLE-META.md](RULE-TITLE-META.md) | Title в question-form для question-cluster pages. |
| [RULE-VIDEO-SEO.md](RULE-VIDEO-SEO.md) | Video snippet когда есть video alternative. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: на info-странице есть как минимум один snippet-format. |

---

*Этот файл — обязательный для info-кластеров. Featured snippet capture = ~2x CTR vs обычная position 1.*
