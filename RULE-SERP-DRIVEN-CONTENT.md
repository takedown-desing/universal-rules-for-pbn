# RULE: SERP-DRIVEN CONTENT WORKFLOW
# Универсальное правило: исследование выдачи → структура → контент → деплой
# Применять ВСЕГДА перед написанием новой страницы или редизайном существующей под SEO.

> **Принцип:** структура и длина контента выводятся ИЗ выдачи, а не из логики автора.
> Пишем то, что Google уже ранжирует в топ-5 по основному ключу + дополняем gap'ы конкурентов.
>
> **Источник методологии:** DrMax «Доказательное SEO 2026», раздел E²-Expertise (QBST + EntityAnnotations).
> **Связанные правила:** [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (parent — это правило есть шаг 3.4 там) · [RULE-SEO.md](RULE-SEO.md) · [SEO-CHECKLIST.md](SEO-CHECKLIST.md) · [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Создаётся новая страница под коммерческий запрос | **ДА — обязательно** |
| Существующая страница не ранжируется через 60+ дней после индексации | **ДА** |
| CTR < 2% при позиции 1–10 (ловушка bad-snippet) | **ДА** |
| Страница ранжируется, но < 5 позиции | **ДА — для роста** |
| Контактные / «О нас» / Privacy / Terms / Cookie / Sitemap / 404 | НЕТ — служебные, не под поиск |
| Страницы автора / эксперта (`/about/experts/{slug}/`) | НЕТ — навигационные |

---

## ПОРЯДОК ШАГОВ (СТРОГО ПОСЛЕДОВАТЕЛЬНО)

### Шаг 0 — Primary keyword

Из `research/keywords_sorted.csv` выбрать ОДИН primary keyword страницы. Метрики нужны:
- Search volume (минимум 50/мес, иначе страница не окупится)
- Competition (LOW/MEDIUM/HIGH)
- CPC (косвенно отражает коммерческую ценность)

Если ключа нет в CSV — добавить через DataForSEO Keywords-Data API ИЛИ через `/research-topics`, `/research-gaps`.

### Шаг 1 — SERP top-10 collection

**Канонический способ:** DataForSEO SERP API (live или task-based) — модуль `data_sources/modules/dataforseo.py`, эндпоинт `serp/google/organic/live`. Учётные данные — в `dataforseo доступы.txt` в этой же папке или в `CLAUDE.md §API Keys`.

**Fallback (если нет credentials):** инструмент `WebSearch` с тем же запросом + локацией.

Сохранить в `drafts/serp-research/{slug}.md`:

```markdown
## Primary keyword
{keyword} · SV {N} · CPC ${X} · {LOW/MEDIUM/HIGH}

## SERP top-10 (location: {country}, device: desktop, lang: en)
1. {url} — {title}
2. {url} — {title}
…

## SERP features observed
- [x] People Also Ask (4 questions)
- [x] Featured snippet (paragraph)
- [ ] Knowledge panel
- [ ] Image pack
- [ ] Local pack
- [x] Video carousel
```

### Шаг 2 — Competitor scrape (топ-3 минимум, лучше топ-5)

Для каждого из топ-3 URL:
- WebFetch HTML
- Извлечь H1, все H2, все H3 (порядок важен)
- Подсчёт слов основного текста (исключая nav/footer/sidebar)
- Список выходных ссылок (на регуляторов и т.п.)
- Наличие таблиц / списков / FAQ

Сохранить в том же `drafts/serp-research/{slug}.md`:

```markdown
## Top-3 competitors

### #1 {domain} — {url}
- Word count: {N}
- H1: {text}
- H2 sequence:
  1. ...
  2. ...
- Tables: {N} · Lists: {N} · FAQ: {Y/N, Q count}
- Outbound auth links: {N}

### #2 …
### #3 …
```

### Шаг 3 — People Also Ask mining

Из SERP вытащить ВСЕ PAA-вопросы. Это будущие FAQ страницы (минимум 10–15 пар Q/A).

```markdown
## PAA questions
1. {question}
2. ...
```

### Шаг 4 — Gap analysis

Сравнить ИХ с НАМИ (если страница уже есть) или с черновиком брифа (если новая):

```markdown
## Gap report

### Темы / H2, которых нет у нас, но есть у топ-3
- {h2 topic} (присутствует в #1, #3)
- ...

### Длина контента
- Топ-3 средняя: {N} слов
- У нас сейчас: {N} слов
- Целевая длина: max(топ-3 average, 1500)

### Сущности, которых нет
- {regulator name / statute / metric}
- ...

### PAA, которых нет в FAQ
- ...

### Outbound links
- Топ-3 в среднем: {N} auth-links
- У нас: {N}
```

### Шаг 5 — Структурный план страницы

На основе gap-отчёта составить **обязательную H2-карту** в порядке важности:

```markdown
## Final H2 structure for {slug}

1. {H2}  ← обязательный из топ-3
2. {H2}  ← обязательный из топ-3
3. {H2}  ← закрывает PAA-вопрос
4. {H2}  ← наш дифференциатор (E¹ — practice numbers)
5. ...
```

### Шаг 6 — Implementation

ТОЛЬКО ТЕПЕРЬ редактируем HTML страницы:
- Добавить недостающие H2-секции (с фактологией ИЗ брифа, не из конкурентов — копировать тексты конкурентов запрещено)
- Расширить FAQ из PAA (см. также [SEO-CHECKLIST.md](SEO-CHECKLIST.md) блок 7 — 10–15 Q/A)
- Добавить outbound auth-links с `rel="nofollow noopener" target="_blank"`
- Догнать word count до целевого (ТОЛЬКО фактологическим контентом — никакого фалла)
- Обновить Schema.org (Article/Service/Product/FAQPage) и BreadcrumbList

### Шаг 7 — Регенерация и деплой

Полная цепочка из [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md):
- `node add_schema.js` → `node generate_sitemap.js` → `node generate_redirects.js` → `wrangler pages deploy`

### Шаг 8 — Замер через 14–30 дней

Через GSC API (модуль `data_sources/modules/google_search_console.py`):
- Position до / после
- CTR до / после
- Impressions delta

Если позиция не выросла за 30 дней → запустить шаг 1 повторно (SERP мог измениться) + проверить технические сигналы по [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md).

---

## АРТЕФАКТЫ ХРАНЕНИЯ

| Папка | Что | Когда обновляется |
|---|---|---|
| `research/keywords_sorted.csv` | Все ключи проекта с SV/CPC/competition | При начале проекта + раз в квартал |
| `drafts/briefs/{slug}.md` | Фактологический бриф (закон, регулятор, цифры, источники) | Один раз при создании страницы |
| `drafts/serp-research/{slug}.md` | SERP top-10 + competitors + PAA + gap report + структурный план | Перед каждой имплементацией / редизайном |
| `output/{slug}/index.html` | Финальная страница | Шаг 6 |

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Не выводить структуру из брифа** — структура только из SERP. Бриф даёт ФАКТЫ, SERP даёт ФОРМУ.
2. **Не копировать тексты конкурентов** — берём только заголовки/темы. Каждое предложение — наше.
3. **PAA → FAQ обязательно** — все PAA-вопросы должны быть в FAQ-блоке страницы (если их > 15 — оставить топ-15).
4. **Word count не меньше топ-3 average** — иначе ловушка тонкого контента (`pandaDemotion`).
5. **Outbound auth-links обязательны** — каждый упомянутый регулятор/статут/метрика → ссылка на первоисточник с `rel="nofollow noopener" target="_blank"`. Внутренние ссылки на свои страницы — БЕЗ nofollow.
6. **Шаг 1 без шага 0 запрещён, шаг 6 без шага 5 запрещён** — порядок не нарушать.
7. **Не запускать шаг 6 для NON-SERP страниц** — Privacy/Terms/Contact/About/Author/404/Sitemap (см. таблицу «Когда применять»).

---

## ЧТО ЗАПРЕЩЕНО

- Писать страницу под ключ без проверки SERP top-10
- Дублировать заголовки и абзацы конкурентов дословно
- Полагаться только на брифы, игнорируя PAA / featured snippets
- Считать готовой страницу с FAQ < 10 элементов на коммерческом ключе
- Деплоить без записи `drafts/serp-research/{slug}.md` (доказательство шагов 1–5)

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Правило | Связь |
|---|---|
| [RULE-SEO.md](RULE-SEO.md) | Этот rule — источник для блоков «Структура контента» (#2), «Контент» (#6), «FAQ» (#7) в SEO-CHECKLIST. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy QA: убедиться, что у каждой коммерческой страницы есть `drafts/serp-research/{slug}.md`. |
| [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md) | Шаги 3.2.1 (QBST), 3.2.2 (Content gaps), 3.2.3 (Entity annotations), 1.4.1 (BadClicks) — этот rule является их операционализацией. |
| [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) | Шаг 6 — иерархия H1/H2/H3 + FAQ-блок. |
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | Шаг 7 — schema/sitemap/redirects pipeline. |
| [RULE-NEVER-DO.md](RULE-NEVER-DO.md) | Раздел «Что запрещено» этого правила — пополняется в NEVER-DO. |

---

## ШАБЛОН drafts/serp-research/{slug}.md

```markdown
# SERP research: {slug}
**Created:** YYYY-MM-DD · **Primary keyword:** {keyword}

## 0. Keyword metrics
SV: {N} · CPC: ${X} · Competition: {LOW/MED/HIGH} · Source: {DataForSEO / GKP / Ahrefs}

## 1. SERP top-10
| # | URL | Title | Meta description (truncated) |
|---|---|---|---|
| 1 | … | … | … |
…

### SERP features
- [ ] PAA — {N} questions
- [ ] Featured snippet — {paragraph/list/table}
- [ ] Other — …

## 2. Competitor scrape (top-3)
### #1 — {domain}
…

## 3. PAA questions
1. …

## 4. Gap report
### Missing H2 themes
- …
### Word count target
{N} (top-3 average) → our current: {M}
### Missing entities
- …
### Missing PAA
- …
### Outbound auth-links
top-3 avg: {N} · ours: {M}

## 5. Final H2 structure for implementation
1. …
2. …

## 6. Implementation notes
- {what changes are needed}
- {which sections to add}
- {which sections to rewrite}

## 7. Sources of facts (refer to brief)
→ `drafts/briefs/{slug}.md`
```

---

*Этот файл — обязательный элемент SEO-pipeline для всех проектов на SEO Machine. Не дублировать на уровне проекта — ссылаться на этот путь.*
