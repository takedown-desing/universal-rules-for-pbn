---
name: page-research
description: Этап 3 цепочки — deep research по страницам сайта (батч или выборочно по slug). Первоисточники через WebFetch, knowledge-base, /deep-research для новых тем, DataForSEO. Триггеры — «исследуй страницы», «собери факты для страниц», «/page-research [slug…]». Требует master.md со статусом queries (→ /plan-site). Дальше — /page-brief.
---

# Skill: page-research

Этап 3/7 цепочки. Собирает первичные факты для каждой страницы. Только первоисточники,
не конкуренты, не память.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правила-источники:** `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 1` + `RULE-KNOWLEDGE-BASE.md` +
`RULE-DEEP-RESEARCH.md`. **Ограничения:** `$UNIVERSAL_RULES/skills/_shared/constraints.md` — подмешивать всегда.

## Выбор страниц (батч + выборочно)

- Без аргументов → все страницы `master.md §Pages pipeline` со статусом `queries`
  (кроме `service-page` — они research пропускают).
- С аргументами (`/page-research slug1 slug2`) → только указанные.
- Артефакт уже есть (`research/deep/{slug}.md`), а статус `queries` → спросить: «перепройти или засчитать?».
- Предусловие на каждый slug: строка в `research/clusters/CLUSTERS.md` (cluster_id, kw, intent,
  page_type, url_slug). Нет строки → пропустить slug с предупреждением «сначала /collect-queries или /plan-site».

## Порядок (на страницу)

1. **Сначала — shared knowledge-base:**
   `olw query "<concept>" --vault ~/seomachine/universal-rules-pbn/knowledge-base`
   или `knowledge-base/wiki/<Concept>.md`. Wiki покрывает → использовать как первичный кеш
   (с обязательной проверкой актуальности у регулятора ниже).
2. **Fast-path для совершенно новых тем/доменов** → стандалон-скилл **`/deep-research`** (DeerFlow).
   Отчёт → `knowledge-base/raw/<client|topic>/`. DeerFlow не заменяет первоисточники — только scoping.
3. **Батч 10+ страниц** → shared-pipeline `$UNIVERSAL_RULES/scripts/deep-research/`:
   `stage-a-manifest.py` → `stage-a-batch.sh slug…` (v1) → собрать `rc=3` → `stage-a-batch-v2.sh` (v2).
   Выход: `research/deep/{slug}.md` (SERP+PAA+entities+numbers+FAQ candidates+gaps+sources).
   Обязательно `DELETE /api/memory` перед каждым call (`RULE-DEEP-RESEARCH.md §KNOWN BUGS`).
4. **Первоисточники (всегда, WebFetch):** регулятор / министерство / законодательный портал;
   налоговая (темы о налогах); профассоциация (стандарты). Выписать: точный URL + дата доступа + статьи/параграфы.
5. **SEO-данные** → DataForSEO (`data_sources/modules/dataforseo.py`): primary kw + SV + CPC + competition,
   3–5 secondary kw.
6. **Known unknowns** — что не вытянули (403, бинарные PDF, локальные языки) → пометить
   «Best available estimate — PRIMARY SOURCE NOT ACCESSIBLE».

Батч: параллельные субагенты (`superpowers:dispatching-parallel-agents`), один субагент = одна страница, 4–6 параллельно.

## Сервисный сайт (не YMYL): факт-пак вместо регулятора

Для сайтов агентств, студий и услуг регулятора и статута нет. Порядок (обкатан на проекте «проект-образец: сайт агентства», 2026-10-03):

1. **Факт-пак проекта** `drafts/_context/facts-agency.md` собирается ДО research: опыт людей, услуги, кейсы с цифрами,
   решения партнёров, каждый факт с id (F-xx, C-xx) и источником (резюме, пост канала, протокол штурма).
   Это первоисточник для всего, что сайт говорит о себе. Отдельный раздел «Чего у нас нет» (кейсы, цены, реквизиты).
2. **Whitelist официальных источников** по теме вместо регулятора: справка Яндекс.Вебмастера, Google Search Central,
   web.dev, schema.org, W3C WAI, llmstxt.org, справка площадки (Авито и т. п.), законы на pravo.gov.ru / consultant.ru.
3. **Конкуренты из топ-URL кластера** открываются только для структуры и пробелов, не для фактов.
4. ⚠️ Часть доменов недоступна WebFetch целиком (на 2026-10-03: `support.avito.ru`, `www.avito.ru`). Не подменять
   их пересказами: факты о площадке брать из практики (факт-пак), внешних ссылок на такой странице может быть 0.
5. Research, бриф, структура и текст одной страницы удобно делать одним субагентом подряд:
   шаблон `templates/page-agent-prompt-service-site.md` + контекст-пак + `templates/content-format.md`.

## Запрещено

Писать HTML или контент. Аггрегаторы/конкуренты как первоисточник. Выдумывать цифры/даты/статьи.

## Gate (pass) + статус

На страницу: список URL первоисточников + факты с цитатами (+ `research/deep/{slug}.md` в батче).
`master.md`: статус обработанных страниц `queries → researched`.

## СТОП

Один на батч, в конце: сводка по страницам (источники, ключевые факты, known unknowns) →
подтверждение → подсказать следующий шаг: **`/page-brief`**.
