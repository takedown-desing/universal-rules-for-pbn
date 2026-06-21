# RULE: COMPETITOR ANALYSIS
# Универсальное правило: систематический анализ конкурентов и поиск дифференциации.
# Применять при старте проекта (один раз) и при квартальном пересмотре.

> **Принцип:** конкурент — это **тот, кто стоит между нами и кликом пользователя в SERP**, а не «тот, кого мы считаем конкурентом по бизнес-модели». Анализируем выдачу, не корпоративную карту рынка.
>
> **Связанные правила:** [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) (SERP top-10 — источник списка) · [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) (per-page competitor scrape) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) · [RULE-WEBSITE-CLONER.md](RULE-WEBSITE-CLONER.md) (design-reference конкуренты — отдельный тег `[design-reference]` в `master.md §Competitors`, не путать с SERP)
>
> **Два типа конкурентов, оба живут в `master.md §Competitors`, различаются тегом:**
> - `[design-reference]` — **design references клиента** (клиент сказал: «хочу как у них»). Harvest через `/clone-website` → `drafts/design-harvest/`. См. [RULE-WEBSITE-CLONER](RULE-WEBSITE-CLONER.md).
> - `[serp-competitor]` — **реальные SERP-конкуренты** (кто ранжируется по нашим ключам). Источник — SERP top-10, не клиентское мнение. Анализируются этим правилом в `COMPETITORS.md`.
> Часто пересекаются (один домен — оба тега), но теги разные и workflows разные.

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Старт проекта — построение `COMPETITORS.md` | **ДА** |
| Квартальный пересмотр (новые конкуренты в SERP, ушедшие старые) | **ДА** |
| Перед созданием pillar / hub страницы | **ДА** — focused per-cluster |
| Per-page (на этапе шага 3.4 PIPELINE) | **частично** — это уже SERP-DRIVEN-CONTENT |
| Servir для блога / supporting | НЕТ — индивидуально не нужен |

---

## ИСТОЧНИК СПИСКА КОНКУРЕНТОВ

**НЕ** «кого нам клиент назвал». **НЕ** «кто продаёт похожее».

**Источник:** домены, которые встречаются в SERP top-10 по нашим primary kw из `CLUSTERS.md`.

**Алгоритм:**
1. Из всех `research/serp/{kw}.json` собрать домены с count появлений в top-10.
2. Сортировать по count.
3. Top-10 доменов по частоте = наш реальный конкурентный набор.
4. Опционально + 2–3 «business competitors» которых клиент явно назвал, **только если они появляются в SERP** хотя бы по 1 нашему ключу. Если не появляются — это не SEO-конкуренты, отдельная задача.

---

## АРТЕФАКТ: `COMPETITORS.md`

```markdown
# Competitors — {project}
**Updated:** YYYY-MM-DD · **SERP-derived:** {N} · **Business-list:** {M}

## Competitive set

| domain | tier | serp_appearances | overlap_clusters | DR / DA | est_traffic | last_audit |
|---|---|---|---|---|---|---|
| competitorA.com | T1 (direct, head-to-head) | 12 | C01, C03, C05 | 45 | 3.5K/mo | 2026-04-15 |
| competitorB.com | T1 | 8 | C01, C02 | 38 | 1.8K/mo | 2026-04-15 |
| aggregatorX.com | T2 (aggregator, harder) | 5 | C03, C07 | 65 | 50K/mo | 2026-04-15 |
| myownclient.com | T0 (own ecosystem — handle per project) | 6 | C02, C04 | 30 | — | 2026-04-15 |

## Tier definitions
- T0: own ecosystem (если клиент имеет другой сайт в той же нише — обрабатывается отдельно, см. master.md проекта)
- T1: direct, head-to-head (наш профиль аудитории, наш формат страниц)
- T2: indirect (aggregator, marketplace, big publisher с side-coverage темы)
- T3: lateral (упоминаются по теме, но не наш bucket — игнорируем для SEO, могут быть relevance для PR/links)

## Per-competitor profile

### competitorA.com — T1
**Type:** law firm / consultancy / SaaS / ecommerce / etc.
**Geography served:** {primary jurisdictions}
**Languages:** {EN, DE, ...}
**Pages clustered with us (overlap):** {cluster_ids}
**Top ranking pages:**
| their_url | rank | our_kw | their_word_count | their_h2_count | observation |
|---|---|---|---|---|---|
| .../company-formation | 1 | register company switzerland | 2400 | 14 | strong EEAT, weak FAQ |

**Content patterns:**
- Word count avg (top-3 their pages): {N}
- FAQ presence: {Y/N, avg count}
- Author byline: {Y/N, named or generic}
- Outbound auth-links: {avg count}
- Schema: {types observed}
- Image style: {photography / illustration / icons}

**Pricing (if visible):** {transparent / on-request / free trial}
**Lead capture:** {form / chat / phone / email / calendar}
**UVP / messaging hook:** {one sentence — what they emphasize}

**Strengths (for us to learn from):**
- {bullet}
- {bullet}

**Weaknesses (for us to exploit):**
- {bullet}
- {bullet}

### competitorB.com — T1
...

## Differentiation map

| dimension | competitorA | competitorB | aggregatorX | OUR ANGLE |
|---|---|---|---|---|
| Content depth | 2400 wd | 1800 wd | 1200 wd | 2800+ wd with practice numbers |
| Author EEAT | named, no review | generic | none | named + reviewed-by |
| Pricing transparency | none | tiered table | none | indicative ranges + form |
| Outbound auth-links | 4 | 2 | 8 | 8+ to Tier-1 regulators |
| Visual differentiation | stock photos | flat illustration | minimal | editorial illustration + custom icons |
| FAQ count | 6 | 0 | 12 | 12–15 from PAA |

## Gaps we exploit (cross-reference SERP-DRIVEN-CONTENT gap reports)
- {gap from collective gap reports}
- {gap}

## Risks (where we lag)
- {dimension where competitors outperform us — action plan}
```

---

## ЧТО АНАЛИЗИРУЕМ ПО КАЖДОМУ КОНКУРЕНТУ

### 1. Content patterns (на их топ-3 ranking pages)
- Word count / structure (H2 count + sequence)
- FAQ presence + count + scope
- Tables / lists / illustrative elements
- Author byline (named / generic / absent)
- Reviewed-by
- Outbound auth-links count + tiers
- Image style + density

### 2. Schema markup
- Какие types они используют (Service / Article / FAQPage / LocalBusiness)
- Качество разметки (через Rich Results Test или Schema.org validator)

### 3. Technical
- Page speed (PSI)
- Mobile rendering
- Structured navigation
- Internal linking depth (как глубоко линкуют между своими страницами)

### 4. Commercial / messaging
- UVP / messaging hook
- Pricing transparency
- Lead capture mechanics
- Trust signals (badges, testimonials, case studies)

### 5. Off-page signals (только если доступны через Ahrefs/Semrush)
- DR / DA
- Backlink count + quality
- Top referring domains

---

## DIFFERENTIATION MAP (главный вывод)

После анализа всех конкурентов — **матрица «измерение × конкурент → наш angle»**.

Цель: на каждое конкурентное измерение у нас есть либо:
- **Превосходство** (мы делаем лучше — конкретно как)
- **Дифференциация** (делаем иначе — конкретно как)
- **Признанная слабость** (отстаём — план как закрыть)

**Запрещено:** оставить хотя бы одно измерение без позиции. «We are also there» = invisible.

---

## QUARTERLY REFRESH

Раз в квартал:
1. Пересобрать SERP top-10 по primary kw из `CLUSTERS.md`.
2. Сравнить domain set с прошлым квартом.
3. **Новые домены:** добавить в `COMPETITORS.md`, провести profile.
4. **Ушедшие домены:** перевести в archive (могут вернуться).
5. **Выросшие domains:** проверить, что у них изменилось (контент, links).
6. Обновить differentiation map.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Список конкурентов = из SERP, не из бизнес-логики.** Кто появляется в топ-10 = наш конкурент.
2. **Каждый T1 конкурент имеет полный profile в `COMPETITORS.md`.**
3. **Differentiation map обязателен** — без него стратегия = «надо лучше».
4. **Quarterly refresh обязателен** — SERP меняется.
5. **Не копировать** ни тексты, ни структуру 1-в-1 (см. [RULE-NEVER-DO.md](RULE-NEVER-DO.md)).
6. **Не линковать на конкурентов** (см. [RULE-AUTHORITY-SOURCES.md §Forbidden](RULE-AUTHORITY-SOURCES.md)).
7. **Учитывать T0 (own ecosystem):** если клиент имеет другой сайт в той же нише — обработать каннибализацию через master.md проекта.

---

## ЧТО ЗАПРЕЩЕНО

- Использовать «кто-то нам нравится» как источник списка вместо SERP-evidence.
- Копировать структуру H2 1-в-1 у конкурента.
- Цитировать конкурента как источник.
- Линковать на конкурента в outbound.
- Хвалить конкурента в нашем контенте без необходимости (зачем).
- Атаковать конкурента поименно в негативном тоне (legal risk + outdated tactic).
- Делать «vs competitor» страницы под кей с упоминанием бренда конкурента, **без отдельного бизнес-решения** (это отдельный класс контента, не часть стандартного pipeline).

---

## АНТИПАТТЕРНЫ

1. **«Все конкуренты — тоже юристы»** — слишком широко. Нужны те, кто стоит в SERP.
2. **Profile = «у них хороший сайт»** без конкретных метрик.
3. **Differentiation map с пустыми клетками** — нет позиции = invisible.
4. **Plagiarism by paraphrase** — переписали их параграф своими словами и считаем работой.
5. **«Они большие, нам не выиграть»** — без gap-анализа это отговорка.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) | SERP top-10 от каждого ключа = источник domain set. |
| [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) | Per-page competitor scrape (top-3) — глубокий анализ конкретной выдачи. Этот rule — общая картина по всему сайту. |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Конкуренты — forbidden как outbound. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Differentiation map даёт angle для каждой страницы. |
| [seo_competitor_analysis.py](seo_competitor_analysis.py) | Питон-скрипт для автоматического keyword overlap analysis. |
| [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md) | Monthly audit включает competitor pulse. |
| [RULE-DEEP-RESEARCH.md](RULE-DEEP-RESEARCH.md) | Автономный research-агент (DeerFlow) может драфтить T1-профили по prompt-template T2. Финальная SERP-overlap верификация и differentiation map остаются ручными. |

---

*Этот файл — обязательный. Per-project `COMPETITORS.md` создаётся по этому правилу.*
