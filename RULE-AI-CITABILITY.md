# RULE: AI CITABILITY (GEO — Generative Engine Optimization)
# Универсальное правило: структурирование контента под цитирование AI-ассистентами (Perplexity, ChatGPT search, Google AI Overviews, Claude search, Gemini).
# Применять при структурировании каждой коммерческой/информационной страницы (Шаг 3 PIPELINE).

> **Принцип:** AI-search engines не «читают всю страницу и пересказывают». Они **извлекают** дискретные блоки: определения, числа, сравнения, citations. Контент, оптимизированный под extraction, цитируется в 3–5x чаще «обычного хорошего текста».
>
> **Связанные правила:** [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md) (overlap: snippet-форматы тоже AI-citable) · [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) (source attribution) · [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) (structured data — primary AI signal) · [RULE-EEAT.md](RULE-EEAT.md) (Authority + Expertise — почему нас цитируют) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md)

---

## КОНТЕКСТ — ПОЧЕМУ ЭТО ВАЖНО

В 2026 заметная часть «traditional Google» search-traffic уходит в:
- **Google AI Overviews** (SGE generally available)
- **Perplexity** — особенно для research-queries
- **ChatGPT с web-search**
- **Claude с web-search**
- **Gemini**
- **Bing Copilot**

Эти движки выдают 1 ответ + cited sources (3–10 ссылок). Кого они цитируют, тот получает clicks. Кого нет — тот невидим, даже если ранжируется в classical SERP.

**Цель этого rule:** максимизировать вероятность попасть в cited sources.

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Pillar / hub guide | **ДА — обязательно** |
| Service / commercial landing | **ДА** |
| Supporting guide | **ДА** |
| Comparison / vs страница | **ДА — критично** (vs queries — топ AI use case) |
| FAQ-секция | **ДА** |
| Privacy / Terms / 404 | НЕТ |

---

## ШЕСТЬ EXTRACTION-PATTERNS

AI-движки цитируют контент по этим паттернам. Все коммерческие страницы должны иметь минимум 3 из 6.

### 1. DEFINITION BLOCK (definition extraction)

Identical с paragraph snippet (см. [RULE-FEATURED-SNIPPETS.md §Paragraph](RULE-FEATURED-SNIPPETS.md)), но с дополнительными требованиями для AI:

- **Self-contained:** не ссылается на «above», «below», «as we mentioned».
- **Subject-Verb-Object pattern в первом предложении:**
  - `[Term] is [category] that [does X]`
  - `[Term] refers to [...]`
- **Cited fact в втором предложении** с inline-citation (см. §6 ниже).
- **40–60 слов оптимально.** Длиннее — AI извлекает только начало.

```html
<h2>What is [Term]?</h2>
<p>[Term] ([Full Name if acronym]) is [category] that [does X] in [jurisdiction/context]. Established under [law/act] of [date], [Term] [key fact with number] (<a href="[official-source-url]" rel="nofollow noopener" target="_blank">[Source Name], [Year]</a>).</p>
```

### 2. COMPARISON TABLES (vs / between extraction)

Identical с table snippet (см. RULE-FEATURED-SNIPPETS), но AI extraction требует:

- **Семантический `<table>` с `<thead>`** (CSS-grid не парсится).
- **Метрика-первая column** (Feature / Aspect / Property).
- **2–4 варианта** в остальных columns.
- **Короткие cell values** (1–5 слов).
- **Quantitative > qualitative** где возможно (числа, не «high/low»).

AI запросы типа «X vs Y», «which is better X or Y», «differences between X and Y» — table = top-cited format.

### 3. STEP-BY-STEP LISTS (process extraction)

Identical с ordered list snippet:

- `<ol>` semantic.
- 4–8 шагов.
- Каждый шаг начинается с глагола.
- `<strong>` на ключевом действии.

### 4. DATA POINTS (number extraction)

AI-движки активно извлекают числа: цены, сроки, статистику, регуляторные thresholds.

**Формат:**

```html
<p>The minimum [requirement, e.g. share capital / licence fee] for a [Entity Type] is <strong>[amount + unit]</strong>, of which <strong>[partial amount]</strong> must be [condition, e.g. paid in at incorporation] ([Act Name], Art. [X]).</p>
```

**Правила:**
- **Конкретное число + единица + контекст** в одном предложении.
- **`<strong>` на числе** — улучшает extraction-приоритет.
- **Source citation после числа** (см. §6).
- **Дата релевантности** если число time-sensitive: «As of January 2026, ...».
- **Не округляем до маркетинговых** («about 100,000» — AI не процитирует).

**Anti-pattern:** число в картинке/инфографике — не извлекается.

### 5. STRUCTURED Q&A (FAQ extraction)

FAQ-блок (см. PAGE-CREATION-PIPELINE Шаг 3.6) — самый AI-friendly формат.

**Дополнительно для AI:**
- **Question = natural language**, как пользователь спросил бы (не «capital?», а «What is the minimum capital for a [Entity Type]?»).
- **Answer self-contained** + factual + ≤ 60 слов.
- **FAQPage schema mainEntity синхронизирован** слово-в-слово.

### 6. SOURCE ATTRIBUTION (inline citations)

**Главное отличие AI-citable контента от классического SEO** — inline citations к authority sources в каждом factual claim.

**Формат:**

```html
<p>[Jurisdiction]'s [tax / fee / rate] at the [federal / national] level is <strong>[X%]</strong> [qualifying context] ([Act Name], Art. [N], <a href="[official-legislation-url]" rel="nofollow noopener" target="_blank">[Official Portal Name]</a>). [Regional / municipal] rates vary, bringing total effective rates to between [low%] ([low-rate region]) and [high%] ([high-rate region]) (<a href="[official-tax-authority-url]" rel="nofollow noopener" target="_blank">[Tax Authority Name], [Year]</a>).</p>
```

**Правила:**
- **Каждый factual claim → inline citation** к Tier-1 источнику ([RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md)).
- **Citation format:** `(Source Name, Year)` либо bracketed link.
- **`rel="nofollow noopener" target="_blank"`** на outbound.
- **Deep link** — не на homepage source.

**Почему это работает:** AI-движки приоритизируют контент, который сам приоритизирует источники. Это сигнал «trustworthy».

---

## STRUCTURED DATA — ПЕРВЫЙ AI СИГНАЛ

AI-движки активно используют schema.org как extraction hint. Минимум на странице:

1. **`Article`** или type-specific (Service, LocalBusiness, ProfilePage) с полным `author` + `datePublished` + `dateModified`.
2. **`FAQPage`** с FAQ блоком.
3. **`HowTo`** для step-by-step контента (хоть и deprecated для Google rich results, AI-движки парсят).
4. **`Organization`** с `description`, `url`, `logo`, `sameAs`.
5. **`Person`** для author с `knowsAbout`, `worksFor`.

См. [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md).

**Дополнительно для AI:**
- **`Citation` schema** для упоминаний внешних works (опционально):
  ```json
  "citation": [
    { "@type": "Legislation", "name": "[Act or Regulation Name]", "url": "..." }
  ]
  ```
- **`mainEntity`** в `WebPage` указывает на основной объект страницы.

---

## llms.txt — НОВЫЙ STANDARD

Файл `/llms.txt` в корне домена (по аналогии с `robots.txt`). Спецификация: llmstxt.org (emerging standard 2024).

**Цель:** дать LLM-краулерам структурированную карту наиболее важного контента + meta о бизнесе.

**Минимальный шаблон:**

```markdown
# {Brand} — {one-sentence description}

> {2-3 sentences of expanded business description, including primary services and target audience}.

## Services
- [Service 1](https://example.com/service-1/): One-line description
- [Service 2](https://example.com/service-2/): One-line description

## Authoritative guides
- [Guide 1](https://example.com/guides/x/): One-line description
- [Guide 2](https://example.com/guides/y/): One-line description

## About
- [About us](https://example.com/about/)
- [Team](https://example.com/about/experts/)

## Contact
- Email: info@example.com
- Address: {full NAP}
- [Contact form](https://example.com/contact/)

## Optional: llms-full.txt
A detailed `/llms-full.txt` is available with full content of key pages for direct LLM ingestion.
```

**Размещение:**
- `https://example.com/llms.txt` — короткий index.
- `https://example.com/llms-full.txt` — опционально, развёрнутая версия с ключевым контентом (cap ≈ 1MB).

**Создавать на этапе bootstrap проекта**, обновлять при добавлении значимых страниц.

---

## CONVERSATIONAL FORMATTING

AI-движки оптимизируют responses для разговорной формы. Контент, который читается как «answer to a question» — цитируется чаще «promotional copy».

**Правила:**
1. **Direct answer first**, обоснование — потом. Не «We have been operating for 20 years and are pleased to announce that the minimum [requirement] is [X]» — а «The [Entity Type] minimum [requirement] is [X]. (Continued context...)».
2. **Avoid marketing fluff:** «leading», «innovative», «best-in-class», «cutting-edge» — игнорируются AI как noise.
3. **First person plural минимизирован.** «We provide» → «The service includes». Это снимает ad-tone.
4. **Conditional / nuance явно:**
   - «Generally, X applies, except when Y, in which case Z.»
   - «In most cases ... however, ...»
   - AI ценит nuance в ответах.

---

## ALT-TEXT ДЛЯ AI

AI-движки парсят alt-тексты как extra content. См. [RULE-IMAGES.md](RULE-IMAGES.md) и [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md).

**Дополнительно для AI:**
- Описывать **семантику изображения**, не визуальный стиль.
- Если изображение содержит **данные** (диаграмма, таблица в картинке) — продублировать данные в `<figcaption>` или соседнем тексте, чтобы AI имел text-source.

---

## TESTING — ЦИТИРУЕТ ЛИ AI НАШИ СТРАНИЦЫ

Quarterly ручная проверка:

1. **Perplexity:** ввести 5–10 primary kw из `CLUSTERS.md`, проверить, появляемся ли мы в cited sources.
2. **ChatGPT с web-search:** аналогично, спросить «What is X?» — проверить, цитирует ли наш URL.
3. **Google AI Overviews:** ввести query, проверить sources в overview block.
4. **Bing Copilot / Claude search:** аналогично.

**Documenting в `audits/ai-citability-{YYYY-MM-DD}.md`:**

```markdown
| query | platform | our URL cited? | other sources cited |
|---|---|---|---|
| "[primary keyword from page]" | Perplexity | ✅ position 2 of 5 | [official-source.com], wikipedia |
| "[comparison query]" | ChatGPT | ❌ | competitorA.com, industry-portal.com |
| ... |
```

При отсутствии цитирования — проверить:
- Есть ли definition block / table?
- Есть ли inline citations к Tier-1 sources?
- Есть ли FAQPage schema?
- Authoritative ли наш домен (по DR / brand mentions)?

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Минимум 3 из 6 extraction-patterns** на каждой коммерческой странице (definition / table / list / data points / FAQ / citations).
2. **Каждый factual claim — inline citation** к Tier-1 source.
3. **`/llms.txt` обязателен** в корне домена.
4. **FAQPage schema sync с FAQ HTML** слово-в-слово.
5. **Schema.org structured data** на каждой странице (Article + FAQPage минимум).
6. **Conversational formatting** — direct answer first, без marketing fluff.
7. **Quarterly AI-citability аудит** для top-30 страниц по traffic.

---

## ЧТО ЗАПРЕЩЕНО

- Numerical claim без inline citation.
- «We are the leading X» — игнорируется AI, занимает space.
- «As mentioned above» / «See below» в snippet target — обрывает self-containment.
- Ключевые данные только в картинке.
- FAQ без FAQPage schema.
- llms.txt с marketing copy вместо direct factual map.
- Marketing-language в alt-текстах.
- Cherry-picking данных без context (AI извлекает в искажённом виде).

---

## АНТИПАТТЕРНЫ

1. **«SEO content для людей»** без extraction-форматирования — Google ранжирует, AI не цитирует.
2. **Long narrative paragraphs** без numbered/bulleted breakdown.
3. **Marketing intro** перед factual content — AI извлекает intro.
4. **Citations в footer** — AI требует inline.
5. **Schema без visible content** — AI cross-references, обнаруживает discrepancy → ignore.
6. **«Trust me, I'm an expert»** без verifiable sources — низкий AI-citation rate.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-FEATURED-SNIPPETS.md](RULE-FEATURED-SNIPPETS.md) | Snippet-форматы = AI extraction patterns. Один и тот же контент работает на оба. |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Inline citations берутся из whitelist. |
| [RULE-SCHEMA-DECISION.md](RULE-SCHEMA-DECISION.md) | Schema = primary AI signal. |
| [RULE-EEAT.md](RULE-EEAT.md) | Authority/Expertise = почему AI цитирует именно нас. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Extraction-patterns планируются на Шаге 3 структуры. |
| [RULE-IMAGES.md](RULE-IMAGES.md) / [RULE-IMAGE-BRIEFS.md](RULE-IMAGE-BRIEFS.md) | Alt-text для AI extraction. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy: 3+ extraction patterns, inline citations присутствуют, llms.txt up-to-date. |

---

*Этот файл — обязательный. AI-search trafic растёт, classical SEO без AI-optimization теряет долю.*
