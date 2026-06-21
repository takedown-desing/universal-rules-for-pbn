# RULE: KEYWORD CLUSTERING
# Универсальное правило: как из сырого keyword-пула получить карту страниц проекта.
# Применять ВСЕГДА до создания брифов и структур. Без кластеризации — внутренняя каннибализация и тонкие страницы гарантированы.

> **Принцип:** одна страница = один SERP-кластер.
> Если два запроса делят выдачу — это одна страница, как бы синонимично или антонимично они ни звучали. Если две страницы делят выдачу одного кластера — мы конкурируем сами с собой.
>
> **Связанные правила:** [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (этот rule — Gate 0, до Шага 1) · [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) (использует output этого rule) · [RULE-SEO.md](RULE-SEO.md) · [SEO-CHECKLIST.md](SEO-CHECKLIST.md)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Старт нового проекта (первый раз — после сбора сырого keyword-пула) | **ДА — обязательно** |
| Добавление нового сервиса / раздела в существующий проект | **ДА** |
| Квартальный пересмотр (SERP-волатильность, новые ключи в GSC) | **ДА** |
| Перед каждой новой страницей: сверка, что её primary kw уже привязан к существующему кластеру или открывает новый | **ДА** |
| Внутри одной страницы (микро-кластер H2) | НЕТ — это задача структурирования, не кластеризации |

---

## ВХОДНЫЕ ДАННЫЕ

1. **Сырой keyword-пул:** `research/keywords/{slug}.json` или `research/keywords_sorted.csv`. Минимальный набор полей на ключ:
   - `keyword`
   - `search_volume` (per locale)
   - `cpc` (USD)
   - `competition` (LOW / MEDIUM / HIGH или 0–1)
   - `locale` (UK 2826, US 2840, и т.д.)
2. **SERP top-10** для каждого primary-кандидата: `research/serp/{slug}.json` (см. [RULE-SERP-DRIVEN-CONTENT.md §Шаг 1](RULE-SERP-DRIVEN-CONTENT.md)).
3. **Список собственных URL уже в индексе** — если проект не нулевой. Нужен для проверки внутреннего пересечения.

> **Минимум для кластеризации:** SERP top-10 для каждого ключа, по которому SV ≥ порога окупаемости проекта (обычно ≥ 30–50 в месяц на коммерческой нише). Ключи ниже порога — в long-tail bucket, по ним SERP не тянем, кластеризация по интенту (см. §3.3).

---

## ПОРЯДОК ШАГОВ (СТРОГО ПОСЛЕДОВАТЕЛЬНО)

### Шаг 1 — Нормализация пула

Из всех файлов `research/keywords/*.json` собрать единый список:
- Удалить дубликаты (case-insensitive, нормализовать пробелы и пунктуацию).
- Объединить по `keyword`, суммировать SV по локалям (отдельные колонки `sv_uk`, `sv_us`, `sv_total`).
- Отбросить ключи, которые явно не наши: брендовые конкуренты, другие географии, нерелевантные интенты.
- Сохранить в `research/clusters/00_normalized_pool.csv` (колонки: `keyword, sv_total, sv_by_locale, cpc, competition, source_file`).

**Gate 1:** один CSV без дубликатов. Если в проекте < 50 ключей — кластеризация необязательна, переходим к §3.4 (intent-only) и отдаём как один список.

---

### Шаг 2 — SERP-overlap матрица (основной метод)

Это главный сигнал. Заголовок «два разных запроса» — мнение копирайтера. Совпадающие URL в топ-10 — мнение Google.

**Действия:**

1. Для каждого ключа из нормализованного пула с SV ≥ порога — вытащить топ-10 organic URL (`research/serp/{kw_slug}.json`). Если ещё нет — собрать через DataForSEO `serp/google/organic/live` или WebSearch.
2. Построить попарную матрицу пересечений: для пары ключей `(A, B)` посчитать число общих URL в top-10. Источник правды — homepage-уровень домена ИЛИ конкретный URL (выбрать один режим и зафиксировать).
3. **Правило слияния:**
   - **≥ 3 общих URL в топ-10** → один кластер (жёстко).
   - **2 общих URL** + одинаковый интент (см. §3.4) → один кластер.
   - **0–1 общий URL** → разные кластера, даже если запросы похожи.
4. Транзитивное замыкание: если A-B в одном кластере и B-C в одном, то A-B-C — один кластер.

**Gate 2:** список кластер-id → keywords. Сохранить в `research/clusters/01_serp_overlap.csv` (колонки: `cluster_id, keyword, sv_total, shared_urls_with_anchor`).

**Якорь кластера** — ключ с максимальным SV внутри кластера. На него считаются пересечения.

---

### Шаг 3 — Intent-классификация

Для каждого кластера определить доминирующий интент (по якорю + проверка SERP-features):

| Intent | Маркеры в SERP | Тип страницы |
|---|---|---|
| **Informational** | Featured snippet (paragraph), PAA > 4, Wikipedia в топе, гайды | guide / pillar article |
| **Commercial investigation** | «Best», «top», сравнения, отзывы, Aggregator-сайты в топе | comparison / listicle / pillar |
| **Transactional** | Local pack, sitelinks, цены в meta, корзина-страницы, форма-конкуренты | service / landing |
| **Navigational** | Brand-домен #1, knowledge panel | не делаем (если не наш бренд) |
| **Mixed** | SERP содержит 2+ из выше | разнести на отдельные страницы под подинтенты |

**Mixed intent — важный кейс.** Если SERP-features противоречат (например, top-3 — info-гайды, top-4–10 — service-pages), это **2 страницы**, а не одна. Кластер дробится.

Сохранить интент в колонку `intent` файла `research/clusters/01_serp_overlap.csv`.

---

### Шаг 4 — Long-tail bucket (без SERP)

Для ключей с SV ниже порога SERP-сборки:
- Кластеризовать по строковому сходству + intent-ключевым словам (regex / token-overlap, минимум 60% совпадение n-grams).
- Не выдавать им отдельные страницы. Распределить по существующим кластерам как **secondary keywords**. Если ни в один не попадают — **FAQ-кандидаты**.

Сохранить в `research/clusters/02_longtail_bucket.csv` (`keyword, sv_total, assigned_to_cluster_id, role: secondary|faq|drop`).

---

### Шаг 5 — Cluster-to-page карта

Финальный артефакт. Один кластер = одна страница = одна строка таблицы.

**Файл:** `research/clusters/CLUSTERS.md`

```markdown
# Cluster map — {project}
**Generated:** YYYY-MM-DD · **Source pool:** N keywords · **Clusters:** M

| cluster_id | primary_kw | sv_total | intent | page_type | url_slug | secondary_kw_count | status |
|---|---|---|---|---|---|---|---|
| C01 | register company switzerland | 1320 | transactional | service | /company-formation/ | 12 | brief-pending |
| C02 | swiss shelf company | 10 | transactional | service | /shelf-companies/ | 4 | brief-pending |
| C03 | how to register a swiss ag | 90 | informational | guide | /guides/swiss-ag-registration/ | 6 | backlog |
| ... |

## C01 — register company switzerland
- **Primary kw:** register company switzerland (sv 1000 UK + 320 US, CPC $X, comp MED)
- **Intent:** transactional (local pack + service-pages в топ-10)
- **Page type:** service · **URL:** `/company-formation/`
- **Secondary keywords:**
  - swiss company registration (sv 90)
  - register ag switzerland (sv 50)
  - ...
- **SERP anchors (top-10 при кластеризации):** 1. competitorA.com 2. competitorB.com ...
- **Pillar/supporting role:** pillar (если есть supporting — перечислить cluster_ids).

## C02 — ...
```

**Gate 5:** `CLUSTERS.md` утверждён. Только теперь начинается [RULE-PAGE-CREATION-PIPELINE Шаг 1](RULE-PAGE-CREATION-PIPELINE.md) для каждой строки таблицы.

---

### Шаг 6 — Pillar / supporting декомпозиция

Если в кластере с информационным интентом > 30 secondary keywords и > 1500 SV суммарно — рассмотреть как **topic cluster** (pillar + supporting).

**Правило разделения:**
- **Pillar:** широкий primary kw, охватывает родовое понятие. Длинный гайд, 2500+ слов.
- **Supporting (3–7 страниц):** под-интенты, которые в SERP родительского запроса представлены отдельными URL (а не секциями того же URL).
- Все supporting линкуются на pillar (anchor = primary kw pillar) и линкуются между собой (silo-структура).

Документировать в `CLUSTERS.md` через колонку `pillar_id` (для supporting заполняется ссылкой на родителя).

---

## ОБЯЗАТЕЛЬНЫЕ АРТЕФАКТЫ

| Файл | Содержание | Перегенерация |
|---|---|---|
| `research/clusters/00_normalized_pool.csv` | Сырой пул после нормализации | При каждом сборе ключей |
| `research/clusters/01_serp_overlap.csv` | Кластера на базе SERP top-10 + intent | Когда меняется пул или раз в квартал |
| `research/clusters/02_longtail_bucket.csv` | Long-tail распределение | Тогда же |
| `research/clusters/CLUSTERS.md` | Финальная cluster-to-page карта (источник правды) | После каждого пересмотра |

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Никаких страниц без записи в `CLUSTERS.md`.** Создание брифа без cluster_id блокируется.
2. **Один cluster_id → один URL.** Если нужны 2 URL — кластер дробится по подинтентам, обоим присваиваются новые cluster_id.
3. **SERP-overlap > интуиции.** Если редактор уверен, что «это разные темы», но SERP пересекается на ≥ 3 URL — это одна тема. Решение SERP перевешивает.
4. **Long-tail не получает страницу.** Только secondary kw на странице якоря ИЛИ FAQ.
5. **Mixed intent дробится.** Не пишем универсальную страницу «и про определение, и про регистрацию» — Google всё равно ранжирует только под один интент.
6. **Re-clustering обязателен** при: квартальном аудите, добавлении > 20 ключей, обнаружении SERP-волатильности (топ-10 сменился > 30%), запуске нового сервиса.

---

## ЧТО ЗАПРЕЩЕНО

- Строить структуру URL «по логике бизнеса» до построения `CLUSTERS.md` (приведёт к URL-структуре, не совпадающей с поисковыми кластерами).
- Создавать страницу под ключ, который в SERP-overlap-матрице принадлежит существующему кластеру.
- Объединять informational и transactional ключи в один кластер на основании синонимии без проверки SERP.
- Ранжировать пул только по SV, игнорируя пересечения SERP. Высокий SV без SERP-проверки ведёт к дублированию.
- Использовать вывод ChatGPT/Claude как кластеризацию без верификации SERP.

---

## АНТИПАТТЕРНЫ

1. **«Семантическая кластеризация»** через embeddings без сверки с SERP. Embeddings группируют по смыслу, а Google — по интенту searcher'а. Это разное.
2. **Кластеризация по совпадению одного слова.** Слово «license» встречается в 50 запросах с разным интентом — это не один кластер.
3. **Один URL на 5 кластеров «чтобы покрыть все».** Тонкая страница на каждый интент → ни один интент не закрыт.
4. **5 URL под один кластер «чтобы было больше страниц».** Внутренняя каннибализация: ни одна страница не доминирует.
5. **Слияние pillar и supporting в одну страницу.** Теряется длинный хвост и silo-структура.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Этот rule — Gate 0. Шаг 1 (research) PIPELINE начинается с cluster_id из `CLUSTERS.md`. |
| [RULE-SERP-DRIVEN-CONTENT.md](RULE-SERP-DRIVEN-CONTENT.md) | Использует SERP top-10, собранный на Шаге 2 этого rule. Не пересобираем, переиспользуем. |
| [RULE-SEO.md](RULE-SEO.md) | URL-структура и canonical-стратегия выводятся из cluster_id. |
| [RULE-PROJECT-INIT.md](RULE-PROJECT-INIT.md) | На bootstrap проекта — после сбора сырого пула первой запускается кластеризация, потом всё остальное. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy QA: страница ссылается на cluster_id, primary kw совпадает с якорем кластера. |

---

## ШАБЛОН CLUSTERS.md

```markdown
# Cluster map — {project}
**Generated:** YYYY-MM-DD
**Source pool:** {N} keywords from {sources}
**Threshold for SERP-clustering:** SV ≥ {N}/month
**SERP-overlap threshold:** {3} shared URLs in top-10 → one cluster
**Total clusters:** {M} ({M_pillar} pillar, {M_supporting} supporting, {M_standalone} standalone)

## Cluster index

| id | primary_kw | sv | intent | page_type | url_slug | pillar_of | supporting_of | status |
|---|---|---|---|---|---|---|---|---|
| C01 | ... | ... | ... | ... | ... | C03,C04 | — | live |
| C02 | ... | ... | ... | ... | ... | — | — | brief-pending |

## C01 — {primary_kw}
**Primary:** {kw} (sv {N})
**Intent:** {informational | commercial | transactional | mixed-split}
**Page type:** {service | guide | pillar | comparison | landing}
**URL:** `{slug}`
**SV total (cluster):** {N}
**Secondary keywords:** {count}
- {kw1} (sv {N})
- {kw2} (sv {N})
- ...
**FAQ-candidates from long-tail:** {count}
- {kw}
- ...
**SERP top-10 anchors at clustering time:**
1. {url}
2. {url}
...
**Linked clusters:** pillar of [C03, C04] · supporting of [—]
**Notes:** {edge cases, mixed-intent decisions, etc.}

## C02 — ...
```

---

*Этот файл — обязательный элемент SEO-pipeline для всех проектов на SEO Machine. Кластеризация всегда предшествует брифам и структуре. Не дублировать на уровне проекта — ссылаться на этот путь.*
