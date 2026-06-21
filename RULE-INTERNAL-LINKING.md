# RULE: INTERNAL LINKING
# Универсальное правило: pillar → supporting silo, anchor-стратегия, минимальные нормы ссылок на страницу.
# Применять при проектировании структуры сайта и для каждой новой страницы.

> **Принцип:** ссылки внутри сайта — это голоса. Распределяем их так, чтобы каждый pillar получал максимум, а supporting усиливали друг друга в рамках silo. Ссылка ради ссылки — мусор.
>
> **Связанные правила:** [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) (silo = pillar+supporting cluster_id) · [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 3.6 — план линковки) · [RULE-SEO.md](RULE-SEO.md) · [SEO-CHECKLIST.md](SEO-CHECKLIST.md)

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| Старт проекта — построение `INTERLINKING.md` | **ДА** |
| Создание новой страницы (план inbound + outbound на шаге 3.6 PIPELINE) | **ДА** |
| Добавление нового кластера в `CLUSTERS.md` | **ДА** — обновить silo-карту |
| Перепланировка после ре-кластеризации | **ДА** |
| Service / Privacy / Terms / 404 | частично — линкуются как target, не как source |

---

## АРТЕФАКТ: `INTERLINKING.md`

Единый источник правды по внутренним ссылкам. Лежит в корне проекта (или `research/interlinking/INTERLINKING.md`).

```markdown
# Internal linking map — {project}
**Generated:** YYYY-MM-DD · **Clusters:** {N} · **Silos:** {M}

## Silo index

| silo_id | pillar_cluster_id | pillar_url | supporting_cluster_ids | topic |
|---|---|---|---|---|
| S01 | C01 | /company-formation/ | C03, C04, C05 | company registration |
| S02 | C02 | /licenses/ | C06, C07 | licensing |

## Per-page link plan

### /company-formation/ (pillar of S01)
**Inbound (links pointing TO this page):**
| from_url | anchor_text | placement | rationale |
|---|---|---|---|
| / (homepage) | register company in switzerland | nav + hero CTA | primary money page |
| /shelf-companies/ | full company formation | inline para 2 | upsell from sibling service |
| /guides/swiss-ag-registration/ | AG / GmbH registration service | conclusion CTA | guide → service |

**Outbound (links FROM this page):**
| to_url | anchor_text | placement | rel |
|---|---|---|---|
| /shelf-companies/ | ready-made Swiss companies | services-grid card | — |
| /accounting/ | Swiss accounting | services-grid card | — |
| /guides/swiss-ag-registration/ | step-by-step AG guide | inline para 5 | — |
| /about/experts/{slug}/ | {Expert name} | author byline | author |

### /shelf-companies/
...
```

---

## ЖЁСТКИЕ НОРМЫ НА СТРАНИЦУ

| Тип страницы | Min inbound | Min outbound (internal) | Notes |
|---|---|---|---|
| Pillar | 8+ | 5–8 (в supporting + sibling pillars) | Получает максимум голосов внутри silo |
| Supporting | 3+ (минимум один с pillar) | 3–5 (1 на pillar обязательно, 2+ на siblings) | Sibling cross-linking внутри silo обязателен |
| Service standalone (не silo) | 3+ | 3+ | Хотя бы из homepage и из 2 контентных |
| Pillar guide / hub | 5+ | 8+ (по supporting) | Hub-страница раскрывает темы |
| Supporting guide | 2+ | 3+ (на pillar + 2 siblings) | |
| Homepage | — | по 1 на каждый pillar + ключевые service-страницы | Homepage — главный распределитель |
| Privacy / Terms / Cookie / 404 | минимум 1 (footer) | 0–1 | Только footer |

**Правило 5 inline:** на коммерческой странице — минимум 5 inline internal links **в теле**, не в nav/footer/services-grid. Inline = в `<p>` или `<li>` основного контента.

---

## ANCHOR TEXT — СТРАТЕГИЯ

Распределение типов анкоров на одну target-страницу (по всем inbound):

| Тип | Доля | Пример (target = `/[service-slug]/`) |
|---|---|---|
| **Exact match** | 10–20% | «[primary keyword for target page]» |
| **Partial match** | 30–40% | «[primary keyword] in [location]», «[adjective] [service]» |
| **Branded / URL** | 10–20% | «[Brand Name]», «[domain].com» |
| **Generic / contextual** | 20–30% | «our [service] offering», «here», «full guide» |
| **Long-tail / question** | 10–20% | «how to [do X] step-by-step» |

**Запрещено:** одинаковый exact-match anchor на > 2 inbound — выглядит как ручная over-optimization.

**Запрещено:** «click here», «read more», «learn more» как единственный anchor — они дают ноль контекстного сигнала. Допустимо только в дополнение к контентному анкору в той же ссылке (e.g. «...detailed in our [step-by-step guide to AG registration](url)»).

---

## SILO PRINCIPLE (pillar → supporting)

1. **Один silo = один pillar + 3–7 supporting.** Меньше 3 supporting — это не silo, это standalone. Больше 7 — дробить на под-silos.
2. **Линковка внутри silo:**
   - Pillar линкуется на ВСЕ свои supporting (с разнообразными anchor texts).
   - Каждый supporting линкуется на pillar + минимум 2 sibling supporting (НЕ на все, иначе anchor inflation).
   - Cross-silo линковка — точечно, только когда тематически оправдано (через hub/index страницы или контекстуально в теле).
3. **Анти-каннибализация внутри silo:** primary kw pillar НЕ должен встречаться как anchor на supporting → supporting (только supporting → pillar). Иначе pillar теряет приоритет.

---

## BREADCRUMBS

Обязательны на ВСЕХ страницах (кроме homepage и 404). Microformat — `BreadcrumbList` JSON-LD + видимый visual breadcrumb.

Структура:
- Homepage → silo-pillar → текущая страница (для supporting)
- Homepage → текущая страница (для standalone)
- Homepage → /guides/ → текущий guide (для гайдов)

Anchor breadcrumb = navigational, не считается в counts inline-ссылок.

---

## ПОРЯДОК ШАГОВ

### Шаг 1 — Силоизация
По `CLUSTERS.md` сгруппировать кластера в silos:
- Один pillar (top SV в группе) + 3–7 supporting с подинтентами того же тематического домена.
- Зафиксировать в `INTERLINKING.md` секции `Silo index`.

### Шаг 2 — Per-page план (для каждой страницы)
До написания HTML, в `drafts/structure/{slug}.md` либо в `INTERLINKING.md` секции `Per-page link plan`:
- Список inbound с конкретными source-URL и anchor texts (распределение по типам).
- Список outbound с target-URL и anchor texts.
- Placement каждой ссылки (nav / hero / inline para N / services-grid / footer / byline).

### Шаг 3 — Реализация
При вёрстке (PIPELINE Шаг 4):
- Internal links — БЕЗ `nofollow`, БЕЗ `target="_blank"`.
- Outbound auth-links — С `rel="nofollow noopener" target="_blank"` (см. [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) если есть).
- Anchor text = из плана, не «придумываем по ходу».

### Шаг 4 — Аудит после деплоя
Раз в квартал прогнать:
- Все ли pillar-страницы получили ≥ 8 inbound? (Screaming Frog / Ahrefs / GSC Internal Links report)
- Нет ли orphan pages (0 inbound)?
- Не превышены ли 2 exact-match anchor на одну target?
- Sequel `silo` violation: supporting линкует на чужой pillar мимо своего? (только если осознанное cross-silo)

---

## ЖЁСТКИЕ ПРАВИЛА

1. **Каждая страница входит ровно в один silo либо помечена `standalone`.** Половинчатость = распыление link equity.
2. **Сначала план, потом ссылки.** Спонтанная линковка по ходу написания → один и тот же anchor 5 раз и orphan-страницы.
3. **Inline > nav > footer.** Контекстная inline-ссылка передаёт больше веса, чем nav-меню. Cluster критичных переходов делаем inline.
4. **Anchor diversity обязательна** (см. таблицу выше). Однотипные anchors = ручной over-optimization signal.
5. **Pillar — главный реципиент.** Если pillar получает меньше inbound, чем supporting — silo сломан.
6. **Cross-silo — точечно.** Не линкуем supporting одного silo в supporting другого, кроме очевидной тематической связки.
7. **Orphan pages = блокер деплоя.** Каждая страница должна иметь минимум 1 inbound из не-footer/не-sitemap.

---

## ЧТО ЗАПРЕЩЕНО

- Деплой страницы без записи в `INTERLINKING.md`.
- Anchor text = «click here», «read more», «learn more» как единственный текст ссылки.
- Использовать одинаковый exact-match anchor более чем на 2 inbound.
- Supporting линкуется на pillar чужого silo с экспресс-анкором этого чужого pillar.
- `nofollow` на внутренних ссылках (даже в footer).
- 100+ ссылок на странице (PageRank dilution + `<a>` overhead).
- Ссылка на самого себя (self-canonical через ссылку — баг).

---

## АНТИПАТТЕРНЫ

1. **«Linking все на все».** Каждая страница на каждую — равнораспределение, ноль приоритизации pillar.
2. **Massive sitemap-style footer.** 50 ссылок в footer на каждой странице — Google игнорирует, link equity размывается.
3. **Pillar без supporting.** Просто длинная страница без поддерживающих гайдов — не работает как hub.
4. **Supporting без линка на pillar.** Терятся silo-эффект.
5. **«Контентный» обмен ссылками с не-родственными страницами** ради counts.
6. **Anchor stuffing:** «Swiss company formation Zurich registration AG GmbH service» как один anchor.

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-KEYWORD-CLUSTERING.md](RULE-KEYWORD-CLUSTERING.md) | Pillar/supporting роли назначаются на этапе кластеризации; silos строятся поверх. |
| [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) | Шаг 3.6 — план линковки для каждой страницы. Шаг 4 — реализация. |
| [RULE-SEO.md](RULE-SEO.md) | BreadcrumbList JSON-LD генерируется по `INTERLINKING.md`. |
| [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) | Outbound external-ссылки регулируются отдельно; этот rule — только internal. |
| [SEO-CHECKLIST.md](SEO-CHECKLIST.md) | Pre-deploy QA: ≥ 5 inline internal links, ≥ 1 inbound из не-footer, breadcrumb присутствует. |

---

*Этот файл — обязательный элемент SEO-pipeline. Не дублировать на уровне проекта — ссылаться. Per-project `INTERLINKING.md` создаётся на основе этого правила.*
