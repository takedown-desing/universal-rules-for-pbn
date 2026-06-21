# RULE: CONTENT CALENDAR & PUBLISHING CADENCE
# Универсальное правило: ритм публикаций, staggered launch, freshness refresh.
# Применять при планировании после кластеризации и далее непрерывно.

> **Принцип:** взрывная публикация всего сайта в один день = выглядит как PBN. Бесконечный долг = сайт не растёт. Оба провальны. Нужен ритм.
>
> **Связанные правила:** [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) (источник очереди — `CLUSTERS.md`) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (одна страница = один проход) · [RULE-COMMON-PITFALLS.md](RULE-COMMON-PITFALLS.md) (staggered publishing pitfalls) · [RULE-AUTOMATION.md](RULE-AUTOMATION.md) (deploy-pipeline)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| После завершения `CLUSTERS.md` — построить `CONTENT-CALENDAR.md` | **ДА** |
| Запуск нового сайта (первая публикация) | **ДА** — staggered |
| Текущий ритм — еженедельный sync с календарём | **ДА** |
| Refresh старых страниц (freshness signal) | **ДА** — отдельная очередь |
| Реактивный hot-take под breaking news | **ДА** — но через очередь, не «всё бросаем» |

---

## АРТЕФАКТ: `CONTENT-CALENDAR.md`

Лежит в корне (или `research/CONTENT-CALENDAR.md`).

```markdown
# Content calendar — {project}
**Updated:** YYYY-MM-DD · **Active queue:** {N} · **Refresh queue:** {M}

## Cadence policy (per project)
- New site launch: staggered, {2–3} pages/week for first {6–8} weeks
- Steady state: {2–4} new pages / month + {2–4} refreshes / month
- Burst windows: never > 5 pages in 7 days (PBN-pattern signal)

## Publishing queue (new content)

| order | cluster_id | url_slug | type | author_slug | reviewer_slug | target_publish_date | status |
|---|---|---|---|---|---|---|---|
| 1 | C01 | /[slug-a]/ | service-pillar | [author-a-slug] | [author-b-slug] | YYYY-MM-DD | brief-pending |
| 2 | C02 | /[slug-b]/ | service | [author-a-slug] | [author-b-slug] | YYYY-MM-DD | brief-pending |
| 3 | C07 | /[slug-c]/ | service-pillar | [author-b-slug] | [author-a-slug] | YYYY-MM-DD | backlog |
| ... |

## Refresh queue (existing content)

| url_slug | last_updated | refresh_type | reason | target_date | status |
|---|---|---|---|---|---|
| /[service-a]/ | 2025-12-01 | minor | quarterly check | [target-date] | scheduled |
| /[service-b]/ | 2025-09-10 | major | new regulatory guidance | [target-date] | in-progress |
| ... |

## Refresh schedule (default cadence per page type)
| Type | Default refresh interval |
|---|---|
| Pillar / hub | every 6 months |
| Service / landing | every 6 months |
| YMYL guide | every 4 months |
| Supporting guide | every 9 months |
| Company-info pages (About / Contact) | every 12 months OR on change |
| Privacy / Terms / Cookie | on legal change |

## Triggers for unscheduled refresh
- Regulator publishes new guidance touching the topic
- New statute enacted
- Cluster SERP top-3 shifts > 30%
- GSC shows position drop > 5 over 30 days
- Cited outbound auth-link breaks (404)
```

---

## STAGGERED PUBLISHING (новый сайт)

**Зачем:** новый сайт публикует 50 страниц в один день → Google интерпретирует как auto-generated / PBN, indexation замедляется, ranking просадка.

**Правило:**
- **Первые 6–8 недель:** 2–3 страницы в неделю.
- **Распределение:** разные дни недели (вторник + четверг + воскресенье, не «все в пятницу»).
- **Распределение по типам:** в одну неделю не все pillar, не все supporting. Микс.
- **Sitemap.xml пересобирается** при каждой публикации (не «весь sitemap отдаём сразу с future-датами»).

**Анти-паттерн:** публикация с `<lastmod>` в будущем или прошлом — не «накручиваем» даты. `lastmod` = реальная дата deploy.

---

## STEADY STATE

После 6–8 недель:
- **2–4 новые страницы / месяц** (зависит от ниши и команды)
- **2–4 refresh старых / месяц**
- **Никогда не > 5 новых страниц за 7 дней** — даже если backlog пухнет.

---

## REFRESH (freshness signal)

**Что считается refresh:**
- **Minor:** quarterly check, обновление цифр, дат, мелкие правки. `dateModified` НЕ обновляется (см. ниже).
- **Major:** > 30% контента переписано, добавлены новые секции, удалены устаревшие. `dateModified` ОБНОВЛЯЕТСЯ.
- **Quote refresh / data refresh:** обновлены ключевые цифры (рыночные данные, лицензионные числа). `dateModified` ОБНОВЛЯЕТСЯ.

**Запрещено:**
- Менять `dateModified` без реальных правок (см. [RULE-AUTHORS.md §Updates](RULE-AUTHORS.md)).
- «Freshness gaming» — массово менять год в footer / pubdate без правок контента.

**Что обязательно при major refresh:**
- Обновить `dateModified` в HTML и в schema.
- Re-review (новый reviewed-by date).
- Обновить outbound auth-links (проверить, что не битые).
- Re-check FAQ (PAA мог измениться).
- Если SERP сдвинулся → пересобрать `drafts/serp-research/{slug}.md`.

---

## TRIGGERS ДЛЯ ВНЕОЧЕРЕДНОГО REFRESH

Каждый — повод поставить страницу в refresh queue вне расписания:

1. **Regulator update** — регулятор опубликовал новое руководство / Q&A / circular по теме страницы.
2. **Statute change** — принят / вступает в силу новый закон.
3. **SERP top-3 shift** — топ-3 в выдаче по нашему primary kw сменился > 30% за месяц (требует пересмотра контента).
4. **Position drop** — GSC показывает падение позиции > 5 пунктов за 30 дней.
5. **CTR drop** — CTR упал > 30% от baseline (snippet проблема, надо менять title/meta).
6. **Outbound link rot** — > 1 outbound auth-link битый (см. [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) quarterly refresh).
7. **Internal linking changes** — добавлен новый pillar/supporting в silo, обновить cross-links.

---

## ОЧЕРЕДЬ vs «ВСЕ БРОСАЕМ»

Никаких «всё бросаем и срочно публикуем под breaking news». Hot-take попадает в **очередь как P0** — публикуется в ближайший cadence-слот, но pipeline не нарушается.

**Исключение:** legal/compliance update, который делает текущую страницу содержательно ложной — фикс делается **немедленно** (даже если ломает cadence). Это не публикация, это патч.

---

## SITEMAP & INDEXATION

- При каждой публикации / refresh — регенерация `sitemap.xml` через [RULE-AUTOMATION.md](RULE-AUTOMATION.md) (`generate_sitemap.js`).
- `lastmod` = фактическая дата deploy.
- Не делаем submission всего sitemap при каждом мелком коммите — это нагрузка на GSC и шум.
- Crawl budget: для нового сайта — request indexing через GSC для каждой новой публикации первые 4 недели.

---

## ЖЁСТКИЕ ПРАВИЛА

1. **`CONTENT-CALENDAR.md` — единственный источник publishing-очереди.** Не «решим спонтанно».
2. **Staggered launch обязателен на новом сайте.** Не более 3 страниц в неделю первые 6–8 недель.
3. **Не более 5 новых страниц за 7 дней** ни в каком режиме.
4. **Refresh — отдельная очередь.** Не путать с new content.
5. **`dateModified` отражает реальные правки.** Никакой freshness-gaming.
6. **Regulator update = trigger refresh** в течение 14 дней от публикации update.
7. **Hot-take — в очередь, не в обход pipeline.** Кроме compliance-патчей.

---

## ЧТО ЗАПРЕЩЕНО

- Публиковать > 5 новых страниц за 7 дней (PBN-pattern signal).
- Заполнять `lastmod` будущей датой.
- Менять `dateModified` без реальных правок.
- Запускать сайт «всё в один день» без staggering.
- Бесконечно копить backlog без публикации (если cadence не выполняется > 1 месяца — пересмотр процесса).
- Дублировать страницу под «refresh» как новую (это manipulation).
- Публиковать старые URL с новой датой через redirect → новый URL (если URL не должен меняться, не меняем).

---

## АНТИПАТТЕРНЫ

1. **Big-bang launch:** 50 страниц / день 1 → indexation throttling.
2. **Burst-then-silence:** 10 страниц за неделю, потом 2 месяца ничего → выглядит как abandoned project.
3. **Refresh без правок:** меняем только дату → Google сравнивает версии и понимает.
4. **«Quarterly refresh» как ритуал** без триггеров — refreshim ради галочки, контент не улучшается.
5. **Hot-take ломает pipeline:** «срочно опубликовать» → нарушены EEAT / линковка / schema.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) | Источник очереди — `CLUSTERS.md` (status `brief-pending` / `backlog`). |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Каждая публикация = полный 0→4 проход. |
| [RULE-AUTHORS.md](RULE-AUTHORS.md) | Балансировка byline'ов проверяется через календарь. |
| [RULE-COMMON-PITFALLS.md](RULE-COMMON-PITFALLS.md) | Staggered publishing — раздел в pitfalls. |
| [RULE-AUTOMATION.md](RULE-AUTOMATION.md) | Sitemap regen на каждой публикации. |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Quarterly outbound link health check — встраивается в refresh queue. |

---

*Этот файл — обязательный. Per-project `CONTENT-CALENDAR.md` создаётся по этому правилу.*
