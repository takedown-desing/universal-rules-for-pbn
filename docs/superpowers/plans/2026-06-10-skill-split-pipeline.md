# Дробление пайплайна на 7 этапных скиллов — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Заменить монолитные скиллы `build-site` и `create-page` цепочкой из 7 этапных скиллов (`collect-queries` → `plan-site` → `page-research` → `page-brief` → `page-structure` → `page-content` → `design-site`) с трекингом статусов в `master.md`.

**Architecture:** Каждый скилл — папка в `universal-rules-pbn/skills/<name>/` с `SKILL.md` (+ `steps/*.md` у `plan-site` и `design-site`), симлинк в `~/.claude/skills/`. Скиллы — тонкие оркестраторы: ссылаются на RULE-файлы и промпты из `promts/`, не дублируют их. Прогресс цепочки — таблица страниц в `master.md` проекта со статусами `queries → researched → brief → structure → content → built → live`.

**Tech Stack:** Markdown-скиллы Claude Code, симлинки macOS, git. Спека: `docs/superpowers/specs/2026-06-10-skill-split-pipeline-design.md`.

**Контекст для исполнителя:**
- Репозиторий: `~/seomachine/universal-rules-pbn` (далее — корень; все пути относительные).
- Скиллы подключаются симлинками: `~/.claude/skills/<name>` → `<корень>/skills/<name>`.
- Старые скиллы НЕ удалять до Task 11 — их steps-файлы нужны как источник при проверках.
- Не трогать: `skills/seo-audit/`, `skills/finalize-site/` (кроме 2 строк ссылок в Task 9), `skills/launch-site/` (кроме ссылок), `skills/deploy/` (кроме ссылки), `skills/interlink/` (кроме ссылки), `skills/page-qa/`, `skills/quarterly-audit/`, папку `promts/`.
- В репозитории есть незакоммиченные правки пользователя (`NEW-SITE-CHECKLIST.md`, `RULE-AUTOMATION.md`, `RULE-COMMON-PITFALLS.md`, `skills/seo-audit/`) — в коммиты добавлять ТОЛЬКО файлы своей задачи (`git add <конкретные пути>`, никогда `git add -A`).

---

### Task 1: Общие ограничения `skills/_shared/constraints.md`

**Files:**
- Create: `skills/_shared/constraints.md`

- [ ] **Step 1: Создать файл с содержимым**

Это генерализованная версия `skills/create-page/constraints.md` (термины «шаги create-page» заменены на этапные скиллы, добавлен §8 о черновиках контента):

```markdown
# Жёсткие ограничения для всех этапных скиллов пайплайна

Подмешивать в каждый этап цепочки (`/page-research`, `/page-brief`, `/page-structure`,
`/page-content`, `/design-site`). Нарушение = брак страницы и дорогой рерайт после публикации.

## 1. Golden rule брифа

ВСЕ цифры, даты, номера законов, размеры капитала, сроки, ставки — берутся **ИСКЛЮЧИТЕЛЬНО из брифа**
(`drafts/briefs/{slug}.md`), не из памяти модели, не из «общих знаний», не из других брифов без cross-ref.
Каждое число должно быть открыто в брифе в момент написания абзаца. Если в брифе gap — **вернуться
к `/page-research`**, дополнить бриф, только потом продолжать.

## 2. Только первоисточники на этапе research

Факты — от регулятора, статута, gazette, налоговой, профассоциации. Не из Википедии, не от конкурентов,
не из обзоров (их можно только как cross-ref, не как первоисточник). Каждый факт — с точным URL + датой доступа.
Что не удалось вытянуть — пометить «Best available estimate — PRIMARY SOURCE NOT ACCESSIBLE».

## 3. Порядок этапов — жёсткий

Нельзя писать текст без брифа (`/page-brief`) и без структурного плана (`/page-structure`).
Нельзя запускать этап N+1 без артефакта этапа N — статус страницы в `master.md` это фиксирует.
HTML появляется ТОЛЬКО в `/design-site` после утверждённого `DESIGN.md`.

## 4. Запрещено выдумывать

- Цифры/даты/статьи закона, которых нет в брифе → молчаливые галлюцинации в проде.
- «Целевые ключи» страницы без кластера в `research/clusters/CLUSTERS.md`.
- Копировать предложения конкурентов (заголовки/темы можно, текст — нет).

## 5. Синхронизация и анти-AI-следы

- FAQ HTML и `FAQPage.mainEntity` JSON-LD — **слово-в-слово** (summary=name, p=answer).
- Title в `<title>` и в JSON-LD (`name`/`headline`) — **слово-в-слово** (правишь одно — синхронизируй второе).
- Длинное тире `—` в title/meta **запрещено** (separator только `|`). Em-dash в тексте не использовать
  (палит AI-генерацию); en-dash `–` только для числовых диапазонов (`5–10 months`).

## 6. Источник для каждого утверждения

Каждый факт в тексте трассируется к строке брифа. Каждый outbound-линк — из whitelist
`AUTHORITY-SOURCES.md`, с `rel="nofollow noopener" target="_blank"`, deep-link на источник.

## 7. Батч-режим

Один субагент = одна страница. Промт субагенту передаётся **литерально** (не пересказ).
Запрет на «сжатые» многостраничные ответы в одном потоке — гарантированная обрезка schema/FAQ/последних блоков.
Batch size: research/брифы/структуры 4–6 параллельно, текст контента 3–4, вёрстка HTML 2–3 (тяжелее).

## 8. Черновики контента — без HTML

`/page-content` выдаёт текст в `drafts/content/{slug}.md` (markdown): заголовки, абзацы, FAQ Q/A,
данные таблиц, alt-тексты. Никакого HTML/CSS/JS — вёрстка только в `/design-site`.
Текст черновика при вёрстке переносится без сокращений (вёрстка не «пересказывает» контент).
```

- [ ] **Step 2: Проверить**

Run: `head -5 skills/_shared/constraints.md`
Expected: заголовок `# Жёсткие ограничения для всех этапных скиллов пайплайна`

- [ ] **Step 3: Commit**

```bash
git add skills/_shared/constraints.md
git commit -m "feat(skills): общий constraints.md для этапных скиллов цепочки"
```

---

### Task 2: Скилл `/collect-queries`

**Files:**
- Create: `skills/collect-queries/SKILL.md`

- [ ] **Step 1: Создать `skills/collect-queries/SKILL.md`**

```markdown
---
name: collect-queries
description: Этап 1 цепочки сборки сайта — сбор запросов (DataForSEO) → чистка и минус-слова (промпт S01) → кластеризация → research/clusters/CLUSTERS.md. Триггеры — «собери семантику», «собери запросы», «создай сайт с нуля» (старт цепочки), «/collect-queries». Дальше по цепочке — /plan-site (проектирование).
---

# Skill: collect-queries

Этап 1/7 цепочки сборки сайта. Собирает и чистит семантику, кластеризует запросы.
Без этого этапа нельзя проектировать структуру (`/plan-site`) — промпты S02/S03 требуют
почищенную семантику на входе.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правила-источники:** `RULE-KEYWORD-CLUSTERING.md` · `promts/00-INDEX.md §Блок 0`.

## Цепочка

`/collect-queries` → `/plan-site` → `/page-research` → `/page-brief` → `/page-structure` → `/page-content` → `/design-site` → `/launch-site` → `/deploy` → `/seo-audit` → `/finalize-site`

## Входы

- **Тематика/ниша + юрисдикция/язык** — от пользователя. Неизвестно → спросить, не угадывать.
- **Рабочий каталог проекта** — `cwd`; если нет `CLAUDE.md`/`master.md` — спросить пользователя.

## Порядок

1. **Сбор запросов** — DataForSEO (ключи + подсказки + PAA):
   `data_sources/modules/dataforseo.py` или Keywords-Data API. Seed-ключи — от пользователя
   или из тематики. Выход: `research/semantics/queries-raw.csv` (kw, SV, CPC, competition).
2. **Чистка** — промпт **S01 литерально** из
   `$UNIVERSAL_RULES/promts/Чиста запросов отдельными словами и ИИ шлифовка.md` (не пересказ).
   Режим (conservative/balanced/aggressive) — спросить пользователя, default balanced.
   Выход: `research/semantics/queries-clean.csv` + `research/semantics/stop-words.md`.
3. **Кластеризация** — по `RULE-KEYWORD-CLUSTERING.md`: один кластер = одна страница,
   primary kw + intent + page_type + черновой url_slug (уточнится в `/plan-site`).
   Выход: `research/clusters/CLUSTERS.md` (cluster_id, kw, SV, intent, page_type, url_slug, status=`backlog`).

## Запрещено

- Кластеризовать нечищеную семантику. Выдумывать SV/CPC без DataForSEO.
- Проектировать структуру сайта (это `/plan-site`). Писать контент.

## Gate (pass)

`research/semantics/queries-clean.csv` + `research/semantics/stop-words.md` + `research/clusters/CLUSTERS.md`
(каждый кластер: cluster_id, kw, intent, page_type, url_slug).

## СТОП

Показать: сколько собрано → сколько после чистки → сколько кластеров (+ топ-10 по SV).
Подтверждение пользователя → подсказать следующий шаг: **`/plan-site`**.
```

- [ ] **Step 2: Проверить frontmatter**

Run: `head -4 skills/collect-queries/SKILL.md`
Expected: `---`, `name: collect-queries`, строка description, `---`

- [ ] **Step 3: Commit**

```bash
git add skills/collect-queries/SKILL.md
git commit -m "feat(skills): /collect-queries — этап 1, сбор/чистка/кластеризация запросов"
```

---

### Task 3: Скилл `/plan-site` (проектирование)

**Files:**
- Create: `skills/plan-site/SKILL.md`
- Create: `skills/plan-site/steps/01-structure.md`
- Create: `skills/plan-site/steps/02-interlink.md`
- Create: `skills/plan-site/steps/03-master.md`

- [ ] **Step 1: Создать `skills/plan-site/SKILL.md`**

```markdown
---
name: plan-site
description: Этап 2 цепочки сборки сайта — проектирование. Тематика → таксономия + дерево сайта (промпты S02+S03) → URL-структура → распределение кластеров по страницам → план перелинковки (зовёт /interlink) → таблица страниц в master.md. Триггеры — «спроектируй сайт», «сделай структуру сайта», «дерево сайта», «/plan-site». Требует готовый CLUSTERS.md (→ /collect-queries). Дальше по цепочке — /page-research.
---

# Skill: plan-site

Этап 2/7 цепочки. Проектирование сайта: структура, URL, распределение запросов по страницам,
перелинковка, мастер-файл. Дизайн здесь НЕ делается (→ `/design-site`).

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правила-источники:** `RULE-URL-STRUCTURE.md` · `RULE-INTERNAL-LINKING.md` ·
`RULE-KEYWORD-CLUSTERING.md` · `promts/00-INDEX.md §Блок 0`.

## Предусловие

`research/clusters/CLUSTERS.md` существует и непуст. Нет → СТОП: «сначала запусти `/collect-queries`».

## Workflow

| # | Шаг | Модуль | Артефакт |
|---|---|---|---|
| 1 | Тематика + таксономия + дерево (S02+S03) + URL | `steps/01-structure.md` | `research/structure/SITE-TREE.md` + CSV |
| 2 | План перелинковки | `steps/02-interlink.md` | `INTERLINKING.md` (через `/interlink`) |
| 3 | Мастер-файл + статусы | `steps/03-master.md` | таблица страниц в `master.md`, кластеры → `queries` |

## СТОП-дисциплина

Промежуточный СТОП — после шага 1 (дерево сайта показано, пользователь утвердил) и только потом
шаги 2–3. Финальный СТОП — показать `master.md` таблицу → подсказать следующий шаг: **`/page-research`**.

## Запрещено

- Дерево без семантики («из головы»). URL, расходящиеся с `url_slug` в `CLUSTERS.md`
  (расхождение → править CLUSTERS.md, зафиксировать в нём).
- Дизайн-решения, выбор стека, вёрстка (→ `/design-site`). Контент (→ `/page-content`).
```

- [ ] **Step 2: Создать `skills/plan-site/steps/01-structure.md`**

```markdown
# Шаг 1 — Тематика, таксономия, дерево сайта, URL

**Источник:** `promts/00-INDEX.md §Блок 0` + `RULE-URL-STRUCTURE.md`.

## Порядок

1. **Тематика.** Зафиксировать одним абзацем: что продаём, кому, где (страна/язык), за 3 секунды
   считывается с главной. Источник — пользователь + `research/clusters/CLUSTERS.md` (доминирующие интенты).
2. **Таксономия + дерево** — промпт **S02+S03 литерально** из
   `$UNIVERSAL_RULES/promts/Базис таксономии и дерево сайта в один промт.md` (не пересказ).
   На вход — почищенная семантика (`research/semantics/queries-clean.csv`) + кластеры.
   Альтернатива по запросу пользователя — два прохода: S02 (`Базис таксономии сайта.md`) → S03
   (`Структура сайта aka Дерево сайта.md`).
3. **URL-структура** — по `RULE-URL-STRUCTURE.md`: финализировать url_slug каждой страницы,
   обновить `CLUSTERS.md` (черновые slug → финальные).
4. **Распределение** — каждый кластер закреплён ровно за одной страницей дерева;
   кластеры без страницы → backlog-раздел дерева; страницы без кластера → пометить `no-search-intent`
   (служебные) или убрать.

## Артефакты

`research/structure/SITE-TREE.md` (визуальное дерево + таблица: url, page_type, cluster_id, priority)
+ CSV из промпта S03.

## СТОП

Показать дерево (Markdown) + статистику распределения → утверждение пользователя → Шаг 2.
```

- [ ] **Step 3: Создать `skills/plan-site/steps/02-interlink.md`**

```markdown
# Шаг 2 — План перелинковки

**Источник:** `RULE-INTERNAL-LINKING.md` + скилл `/interlink`.

Логика перелинковки НЕ дублируется здесь — вызвать стандалон-скилл **`/interlink`** в режиме
планирования: силоизация кластеров (pillar → supporting) по `research/structure/SITE-TREE.md`,
per-page план входящих/исходящих ссылок с anchor-диверсификацией.

## Артефакт

`INTERLINKING.md` в корне проекта (артефакт `/interlink`): silo-карта, для каждой страницы —
план inbound/outbound, pillar ≥8 inbound, нет orphan-страниц.

## Без СТОП

Промежуточного СТОП нет — план перелинковки показывается вместе с master.md на финальном СТОП.
```

- [ ] **Step 4: Создать `skills/plan-site/steps/03-master.md`**

```markdown
# Шаг 3 — Мастер-файл и статусы

**Источник:** `RULE-CLAUDE-MD.md` (структура master.md проекта).

## Таблица страниц (источник правды для всей цепочки)

Добавить/обновить в `master.md` проекта секцию `## Pages pipeline`:

```
| slug | cluster_id | page_type | priority | status |
|---|---|---|---|---|
| /services/x | C03 | service | P1 | queries |
```

- Одна строка = одна страница из `SITE-TREE.md`. Начальный статус всех страниц — `queries`.
- Жизненный цикл статуса: `queries → researched → brief → structure → content → built → live`.
- Каждый следующий скилл цепочки двигает статус ТОЛЬКО своих страниц и только на одну ступень.
- Служебные страницы (`no-search-intent`: Privacy/Terms/Contact/About/404) — в таблицу включить
  со статусом `queries`, но пометить `service-page`: они пропускают research/brief
  (`/page-structure` берёт их сразу).

Также записать в `master.md`: тематику (из Шага 1), ссылку на `SITE-TREE.md` и `INTERLINKING.md`.

## Финальный СТОП скилла

Показать: таблицу Pages pipeline + silo-карту из INTERLINKING.md → подтверждение →
подсказать следующий шаг: **`/page-research`**.
```

- [ ] **Step 5: Проверить**

Run: `ls skills/plan-site/steps/`
Expected: `01-structure.md  02-interlink.md  03-master.md`

- [ ] **Step 6: Commit**

```bash
git add skills/plan-site/
git commit -m "feat(skills): /plan-site — этап 2, проектирование (дерево, URL, перелинковка, master.md)"
```

---

### Task 4: Скилл `/page-research`

**Files:**
- Create: `skills/page-research/SKILL.md`

Источник содержимого — `skills/create-page/steps/01-research.md` (порядок исследования сохранён дословно) + батч-механика из спеки.

- [ ] **Step 1: Создать `skills/page-research/SKILL.md`**

```markdown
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

## Запрещено

Писать HTML или контент. Аггрегаторы/конкуренты как первоисточник. Выдумывать цифры/даты/статьи.

## Gate (pass) + статус

На страницу: список URL первоисточников + факты с цитатами (+ `research/deep/{slug}.md` в батче).
`master.md`: статус обработанных страниц `queries → researched`.

## СТОП

Один на батч, в конце: сводка по страницам (источники, ключевые факты, known unknowns) →
подтверждение → подсказать следующий шаг: **`/page-brief`**.
```

- [ ] **Step 2: Commit**

```bash
git add skills/page-research/SKILL.md
git commit -m "feat(skills): /page-research — этап 3, deep research по страницам"
```

---

### Task 5: Скилл `/page-brief`

**Files:**
- Create: `skills/page-brief/SKILL.md`

Источник — `skills/create-page/steps/02-brief.md`.

- [ ] **Step 1: Создать `skills/page-brief/SKILL.md`**

```markdown
---
name: page-brief
description: Этап 4 цепочки — бриф каждой страницы (батч или выборочно по slug): все факты с источниками в drafts/briefs/{slug}.md — единственный источник правды для контента. Триггеры — «напиши брифы», «бриф страницы», «/page-brief [slug…]». Требует статус researched (→ /page-research). Дальше — /page-structure.
---

# Skill: page-brief

Этап 4/7 цепочки. Фиксирует все факты страницы в одном структурированном файле.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Правило-источник:** `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 2` (полный шаблон брифа там).
**Ограничения:** `$UNIVERSAL_RULES/skills/_shared/constraints.md` — подмешивать всегда.

## Выбор страниц (батч + выборочно)

- Без аргументов → все страницы `master.md §Pages pipeline` со статусом `researched`.
- С аргументами → только указанные slug.
- `drafts/briefs/{slug}.md` уже есть → спросить: «перепройти или засчитать?».
- Статус страницы `queries` → пропустить с подсказкой «сначала /page-research».

## Содержимое брифа

**Путь:** `drafts/briefs/{slug}.md`. Заполнить по шаблону правила (§ШАГ 2): Regulator ·
Statute/Regulation · Licence/Service class · Timeline · Tax · Compliance · Key events ·
Recent market data · **Sources (URLs)** · **Known unknowns / to verify before publishing**.

## Golden rule

При написании контента ВСЕ цифры/даты/законы/капитал берутся **только из этого брифа**.
Любая фраза в брифе — подкреплена ссылкой в `## Sources`. Нет ссылки → нет фразы.

Батч: параллельные субагенты, один субагент = одна страница, 4–6 параллельно.

## Запрещено

Писать HTML/контент. Включать в бриф что-либо без источника в `## Sources`.

## Gate (pass) + статус

`drafts/briefs/{slug}.md` сохранён, «Known unknowns» помечены, `## Sources` — только whitelist
(`RULE-AUTHORITY-SOURCES.md`). `master.md`: статус `researched → brief`.

## СТОП

Один на батч: сводка (пути брифов + ключевые поля по каждой странице) → подтверждение →
подсказать следующий шаг: **`/page-structure`**.
```

- [ ] **Step 2: Commit**

```bash
git add skills/page-brief/SKILL.md
git commit -m "feat(skills): /page-brief — этап 4, брифы страниц"
```

---

### Task 6: Скилл `/page-structure`

**Files:**
- Create: `skills/page-structure/SKILL.md`

Источник — `skills/create-page/steps/03-structure.md`. Изменение против оригинала: `DESIGN.md` исключён из входов (дизайн теперь ПОСЛЕ контента — стиль изображений/инфографик возьмёт `/design-site` при вёрстке).

- [ ] **Step 1: Создать `skills/page-structure/SKILL.md`**

```markdown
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
```

- [ ] **Step 2: Commit**

```bash
git add skills/page-structure/SKILL.md
git commit -m "feat(skills): /page-structure — этап 5, структура страниц по промпту P01"
```

---

### Task 7: Скилл `/page-content`

**Files:**
- Create: `skills/page-content/SKILL.md`

Источник — текстовая часть `skills/create-page/steps/04-content.md`. Ключевое отличие: НИКАКОГО HTML — выход в `drafts/content/{slug}.md` (markdown), вёрстка позже в `/design-site`.

- [ ] **Step 1: Создать `skills/page-content/SKILL.md`**

```markdown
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

## Запрещено

HTML/CSS/JS (это `/design-site`). Текст без брифа/структуры. Субагент додумывает цифры.
Многостраничные ответы в одном потоке.

## Gate (pass) + статус

`drafts/content/{slug}.md`: все секции структуры покрыты, word count ≥ target, em-dash count = 0,
FAQ финализирован. `master.md`: статус `structure → content`.

## СТОП

Один на батч: сводка (пути черновиков, word count по страницам, выборочная вычитка 1–2 секций) →
подтверждение → подсказать следующий шаг: **`/design-site`**.
```

- [ ] **Step 2: Commit**

```bash
git add skills/page-content/SKILL.md
git commit -m "feat(skills): /page-content — этап 6, тексты страниц без HTML"
```

---

### Task 8: Скилл `/design-site` (дизайн + автономная вёрстка)

**Files:**
- Create: `skills/design-site/SKILL.md`
- Create: `skills/design-site/steps/01-direction.md`
- Create: `skills/design-site/steps/02-stack.md`
- Create: `skills/design-site/steps/03-design-md.md`
- Create: `skills/design-site/steps/04-build.md`
- Create: `skills/design-site/steps/05-responsive.md`
- Create: `skills/design-site/steps/06-qa.md`

Источники: `skills/build-site/steps/02-design.md` (референсы/стек/токены), `03-architecture.md`, `04-implementation.md`, `05-responsive.md`, `06-qa.md`, `skills/create-page/steps/02.5-design-recon.md` (harvest конкурентов) и HTML-правила из `skills/create-page/steps/04-content.md`.

- [ ] **Step 1: Создать `skills/design-site/SKILL.md`**

```markdown
---
name: design-site
description: Этап 7 цепочки — дизайн и вёрстка. Фаза 1 (интерактивная) — направление от пользователя (шаблон / референсы / на усмотрение Claude) → выбор стека → DESIGN.md + tokens.css → СТОП на утверждение. Фаза 2 (автономная) — вёрстка всех страниц из drafts/content + структур, адаптив, QA-loop до 0 CRITICAL. Триггеры — «сверстай сайт», «сделай дизайн», «/design-site». Требует статус content (→ /page-content). Дальше — /launch-site.
---

# Skill: design-site

Этап 7/7 цепочки. Две фазы с одним обязательным СТОП между ними:
**Фаза 1 — направление** (интерактив с пользователем) → `DESIGN.md` → **СТОП (утверждение)** →
**Фаза 2 — вёрстка** (полностью автономно, без вопросов до конца).

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

**Ограничения:** `$UNIVERSAL_RULES/skills/_shared/constraints.md` — подмешивать в фазу 2.

## Предусловие

Страницы в `master.md §Pages pipeline` со статусом `content` (хотя бы P1-приоритеты).
Нет → СТОП: «сначала /page-content». Частичная готовность (часть страниц `content`, часть раньше) →
спросить пользователя: верстать готовые или ждать.

## Workflow

| Фаза | # | Шаг | Модуль | Артефакт / gate |
|---|---|---|---|---|
| 1 | 1 | Направление дизайна (интервью) | `steps/01-direction.md` | источники дизайна определены |
| 1 | 2 | Выбор стека (2–3 варианта) | `steps/02-stack.md` | стек в `CLAUDE.md` проекта |
| 1 | 3 | DESIGN.md + tokens.css | `steps/03-design-md.md` | **СТОП — утверждение пользователем** |
| 2 | 4 | Архитектура + вёрстка всех страниц | `steps/04-build.md` | HTML всех страниц, partials, schema |
| 2 | 5 | Адаптив | `steps/05-responsive.md` | 8 breakpoints чисто, нет h-scroll |
| 2 | 6 | QA-loop | `steps/06-qa.md` | `qa-report.md`: 0 CRITICAL |

## Распределение моделей (экономия токенов)

Планирование (шаги 1–3, архитектура в шаге 4) — `/model opus`. Шаблонная вёрстка — haiku.
Сложная логика/анимации и финальный QA — sonnet. `/clear` между фазами 1 и 2.
Запрет: не держать Opus всю сессию; не давать дешёвой модели весь репозиторий.

## Автономность фазы 2

После утверждения `DESIGN.md` — никаких вопросов пользователю до финального отчёта.
Решения внутри фазы 2 принимаются по DESIGN.md, структурам и правилам. Исключение —
блокер уровня «невозможно продолжить» (отсутствует контент страницы).

## Gate (pass) + статус

Все страницы свёрстаны, `qa-report.md` = 0 CRITICAL, `master.md`: статус `content → built`.

## Финальный отчёт

Сводка: страницы, qa-report, скриншоты ключевых страниц → подсказать следующий шаг:
**`/launch-site`** (если не на домене) → `/deploy` → `/seo-audit` → `/finalize-site`.
```

- [ ] **Step 2: Создать `skills/design-site/steps/01-direction.md`**

```markdown
# Шаг 1 — Направление дизайна (интервью)

**Источник:** `RULE-DESIGN-MD.md` + `RULE-DESIGN-DIVERSITY.md` + `RULE-THEMATIC-DESIGN.md` + `RULE-WEBSITE-CLONER.md`.

Первый вопрос пользователю — **из чего делаем дизайн?** Три пути (можно комбинировать):

## Путь A — Шаблон от пользователя

Пользователь даёт готовый шаблон/тему (папка, репозиторий, URL). Действия:
- извлечь из шаблона дизайн-токены (палитра, типографика, spacing, радиусы, тени) и компонентную схему;
- зафиксировать как основу `DESIGN.md`; брендинг (лого/цвета клиента) — поверх токенов шаблона.

## Путь B — Референсы (2–3 сайта)

- Прогнать через стандалон-скилл **`/clone-website`** (Phase 1–3, НЕ 4/5), sequential по одному.
- Выгрузка в `drafts/design-harvest/competitor{X}/`; в контекст — только выжимку
  (структура секций, палитра, типографика, spacing), не сырой HTML.
- Минимум 2–3 источника, не слепой клон одного. **НЕ копировать** logo/фото/тексты (IP guardrail).
- QA extraction: токены ≥8 цветов, typography ≥6 tier, компонентов ≥8.

## Путь C — На усмотрение Claude

Синтез направления из design intelligence:
- inspiration из `awesome-design-md/` (`RULE-DESIGN-MD §Step 0.A`);
- **ui-ux-pro-max** (`RULE-DESIGN-MD §Step 0.B`): industry-стиль/палитра/шрифты + анти-паттерны
  из `seomachine/ui-ux-pro-max-skill/` (shadcn/Tailwind-слой НЕ берём для статики);
- `RULE-THEMATIC-DESIGN.md`: палитра привязана к стране/индустрии; узнаваемость за 3 секунды;
  hero = что/для кого/где/CTA; закрой лого — тема читается.

## Выход

Зафиксированные источники дизайна (путь + материалы) → Шаг 2 (стек).
```

- [ ] **Step 3: Создать `skills/design-site/steps/02-stack.md`**

```markdown
# Шаг 2 — Выбор стека

**Источник:** `RULE-SITE-BUILD-PIPELINE.md §ЭТАП 3` + `RULE-FRAMEWORK-SELECTION.md` + `RULE-ADVANCED-STACKS.md`.

Claude **обязан** предложить 2–3 варианта стека под проект и обосновать (таблица стеков —
в правиле §ЭТАП 3). Учесть: объём страниц (из `master.md §Pages pipeline`), интерактивность,
хостинг (CF Pages по умолчанию), требования дизайн-направления из Шага 1.

Пользователь выбирает. Стек фиксируется в `CLAUDE.md` проекта и не меняется без явного решения.
```

- [ ] **Step 4: Создать `skills/design-site/steps/03-design-md.md`**

```markdown
# Шаг 3 — DESIGN.md + tokens.css → СТОП

**Источник:** `RULE-DESIGN-MD.md` + `RULE-DESIGN-DIVERSITY.md` + `RULE-CSS-DESIGN.md`.

Дизайн не рисуется в коде. Сначала токены, потом вёрстка.

## Синтез (single-pass)

Merge источников Шага 1 (шаблон / competitor harvest / design intelligence) по гейту
`RULE-DESIGN-DIVERSITY.md` → единый `DESIGN.md`:

- **oklch-токены**: цвета / шрифты / отступы / радиусы / тени / breakpoints;
- 3-слойная token-модель (primitive → semantic → component) на наши слои CSS;
- компонентная схема (header, footer, hero, cards, CTA, FAQ, таблицы, инфографика-стиль)
  с указанием источника каждого паттерна (≥2–3 источника);
- отвергнутые анти-паттерны зафиксированы.

Выход: `DESIGN.md` + `tokens.css` (источник правды стилей).

## СТОП (единственный в скилле — обязательный)

Показать пользователю: палитру, типографику, component catalogue, при необходимости HTML-превью
1–2 ключевых секций (hero + card). Пользователь утверждает или правит.
**Только после утверждения** → `/clear` → Фаза 2 (вёрстка, автономно).
```

- [ ] **Step 5: Создать `skills/design-site/steps/04-build.md`**

```markdown
# Шаг 4 — Архитектура + автономная вёрстка

**Источник:** `RULE-SITE-BUILD-PIPELINE.md §ЭТАП 5,6,7` + `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 4` +
`RULE-HTML-STRUCTURE.md`, `RULE-PARTIALS.md`, `RULE-CSS-DESIGN.md`, `RULE-JAVASCRIPT.md`.

## 4.1 Архитектура (внутренний план, opus)

- Файловая структура: `pages/`, `components|partials/`, `styles/`, `assets/` — по стеку из `CLAUDE.md`.
- Список компонентов с приоритетами (один компонент = один файл). Shared первыми (header, footer, nav).
- Какие блоки шаблонные (→ haiku), какие требуют логики (→ sonnet).
- План показывается в финальном отчёте, НЕ на утверждение (фаза автономная).

## 4.2 Shared-компоненты

Header/footer/nav из одного partial на всех страницах. Глобальные стили в одном CSS,
токены из `tokens.css` везде, нет хардкода. Активный пункт меню подсвечен.

## 4.3 Вёрстка страниц (батч субагентами)

Один субагент = одна страница, батч **2–3** (HTML тяжёлый). Субагенту на вход: context pack +
`drafts/content/{slug}.md` (текст переносится БЕЗ сокращений) + `drafts/structure/{slug}.md` +
бриф + DESIGN.md/tokens/partials paths. Промпт — литерально из
`$UNIVERSAL_RULES/templates/content-subagent-prompt.md` (адаптация: контент уже написан — субагент верстает, не сочиняет).

Правила вёрстки (полный список — `RULE-PAGE-CREATION-PIPELINE.md §ШАГ 4`):
1. `RULE-HTML-STRUCTURE.md` — head/meta/viewport/semantic landmarks.
2. JSON-LD из плана структуры, в @graph (`RULE-SCHEMA-DECISION.md`).
3. **FAQ HTML и `FAQPage.mainEntity` — слово-в-слово** (summary=name, p=answer) — из черновика контента.
4. Outbound — `rel="nofollow noopener" target="_blank"`, deep-link, whitelist. Internal — без nofollow,
   по `INTERLINKING.md`.
5. Images: hero + 2 inline скачать с Pexels (`RULE-IMAGES.md §Pexels`), оптимизировать,
   alt/width/height/loading/decoding. Персоны — генерируемый портрет.
6. **2 инфографики HTML/SVG** на страницу (`RULE-INFOGRAPHICS.md`): числа из брифа, стиль из `DESIGN.md`,
   адаптив desktop→mobile column.
7. **Title в `<title>` = JSON-LD `name`/`headline` слово-в-слово.** Длинное тире в title/meta запрещено.
8. Canonical/hreflang/meta-robots (`RULE-URL-STRUCTURE.md`, `RULE-INTERNATIONAL-SEO.md`, `RULE-INDEXING-CONTROL.md`).
9. Accessibility (`RULE-ACCESSIBILITY.md`). Em-dash в тексте = 0.
10. Видео → `VideoObject` + transcript + captions (`RULE-VIDEO-SEO.md`).

Гигиена: перед крупным блоком — только нужные файлы в контекст; diff-проверка перед коммитом;
после сложного блока — `/clear`. Субагенты деплой НЕ делают.

## Чек перед адаптивом

- [ ] Header/footer из одного partial (нет дублирования) · лого/цвета/шрифты/кнопки идентичны везде.
- [ ] Все ссылки nav/footer ведут на существующие страницы (нет 404).
- [ ] Каждый факт в HTML трассируется к черновику контента (= к брифу).
```

- [ ] **Step 6: Создать `skills/design-site/steps/05-responsive.md`** (копия `build-site/steps/05-responsive.md` без финального СТОП-абзаца)

```markdown
# Шаг 5 — Адаптивная вёрстка

**Источник:** `RULE-SITE-BUILD-PIPELINE.md §ЭТАП 8` + `RULE-CSS-DESIGN.md`, `RULE-LAYOUT-DISCIPLINE.md`, `RULE-ACCESSIBILITY.md`.

Точки: **320 / 375 / 414 / 768 / 1024 / 1280 / 1440 / 1920px**.

## Критические NEVER

- `width: Npx` на контентных блоках (только `max-width` + `%`/`rem`/`clamp()`).
- Горизонтальный скролл на мобиле. «Дырка» справа от контента.
- Забыть `<meta name="viewport">`. Одинаковые padding/margin desktop=mobile.
- Текст < 16px на мобиле (iOS зумит формы). Touch-цели < 44×44px.

## Чек-лист

Нет h-scroll · контент на полную ширину · viewport есть · `img{max-width:100%;height:auto}` ·
таблицы в scroll-контейнере · touch ≥44px · текст ≥16px · отступы через clamp/breakpoints ·
hero не режется на 667px · слайдеры свайпом.

Прогон по всем точкам чисто → Шаг 6 (QA), без СТОП (фаза автономная).
```

- [ ] **Step 7: Создать `skills/design-site/steps/06-qa.md`** (из `build-site/steps/06-qa.md`, СТОП заменён на автономный переход к финальному отчёту)

```markdown
# Шаг 6 — QA-чеклист + QA-loop

**Источник:** `RULE-SITE-BUILD-PIPELINE.md §ЭТАП 9, 9.5` + `SEO-CHECKLIST.md`, `RULE-ACCESSIBILITY.md`,
`promts/layout-audit-agent-prompt.md`.

## QA (каждая страница)

- **SEO:** один H1, иерархия h2/h3 · уникальные title(50–60)/meta(140–160) · OG (og:image 1200×630) ·
  canonical · favicon (+180×180 iOS) · `lang` · robots.txt+sitemap.xml · alt · Schema.org где уместно ·
  FAQ HTML = JSON-LD байт-в-байт · em-dash = 0.
- **Performance:** WebP/AVIF + lazy ниже первого экрана · `font-display:swap`+preload · минификация ·
  нет блокирующего `<script>` без defer · Lighthouse ≥90 мобайл.
- **A11y:** контраст ≥4.5:1 · клавиатура + `:focus-visible` · `<label>`↔`<input>` · ARIA по делу.
- **Функционал:** формы валидируются · 404 в стиле сайта · нет битых ссылок · анимации не душат CPU ·
  слайдеры свайпом.

## QA-loop (до зелёного)

Не завершать скилл, пока в `qa-report.md` есть CRITICAL.
- Простой CSS-баг → haiku фикс. Логическая ошибка → sonnet. Непонятная причина → opus анализ → исполнение.
- Выход: 0 CRITICAL, ≤3 принятых WARNING, нет «дыры» справа на мобиле.
- **Максимум 3 итерации** → иначе opus на корневую причину.

## Завершение

`qa-report.md` = 0 CRITICAL → статусы страниц в `master.md` → `built` → финальный отчёт пользователю
(сводка + подсказка `/launch-site` → `/deploy` → `/seo-audit` → `/finalize-site`).
```

- [ ] **Step 8: Проверить**

Run: `ls skills/design-site/steps/`
Expected: `01-direction.md  02-stack.md  03-design-md.md  04-build.md  05-responsive.md  06-qa.md`

- [ ] **Step 9: Commit**

```bash
git add skills/design-site/
git commit -m "feat(skills): /design-site — этап 7, направление дизайна + автономная вёрстка с QA-loop"
```

---

### Task 9: Обновить ссылки на `/create-page` и `/build-site` в других файлах

**Files:**
- Modify: `rules/_ALWAYS-ON.md:46`
- Modify: `skills/finalize-site/SKILL.md:13,28`
- Modify: `skills/deploy/SKILL.md:18`
- Modify: `skills/interlink/SKILL.md:19`
- Modify: `skills/launch-site/SKILL.md:21-22,40`
- Modify: `skills/launch-site/steps/00-bootstrap.md:15`
- Modify: `skills/launch-site/steps/04-master-md.md:8`
- Modify: `skills/launch-site/steps/05-verify.md:20`
- Modify: `PLAN-skills-migration.md` (примечание сверху)

- [ ] **Step 1: `rules/_ALWAYS-ON.md`** — заменить строку 46:

Old: `  исполняются скиллами (\`/create-page\`, \`/build-site\`, \`/launch-site\`, \`/clone-website\`).`
New: `  исполняются скиллами цепочки (\`/collect-queries\` → \`/plan-site\` → \`/page-research\` → \`/page-brief\` → \`/page-structure\` → \`/page-content\` → \`/design-site\`), а также \`/launch-site\`, \`/clone-website\`.`

- [ ] **Step 2: `skills/finalize-site/SKILL.md`** — две замены:

Old (строка 13): `/build-site → /launch-site (на домен) → /seo-audit (инспекция) → /finalize-site (эта доводка)`
New: `цепочка сборки (/collect-queries … /design-site) → /launch-site (на домен) → /seo-audit (инспекция) → /finalize-site (эта доводка)`

Old (строка 28): `- **НЕТ (это не сюда):** диагностика/отчёт → \`/seo-audit\`; создание страниц → \`/create-page\`;`
New: `- **НЕТ (это не сюда):** диагностика/отчёт → \`/seo-audit\`; создание страниц → per-page цепочка (\`/page-research\` → … → \`/design-site\`);`

- [ ] **Step 3: `skills/deploy/SKILL.md`** — заменить строку 18:

Old: `После наполнения страниц (\`/create-page\` Gate 4) или правок, перед выкладкой. Регулярно — каждый деплой.`
New: `После вёрстки страниц (\`/design-site\`) или правок, перед выкладкой. Регулярно — каждый деплой.`

- [ ] **Step 4: `skills/interlink/SKILL.md`** — заменить строку 19:

Old: `- Per-page: при создании страницы (план ссылок) — также вызывается из \`/create-page\` Gate 3.`
New: `- Per-page: при создании страницы (план ссылок) — также вызывается из \`/plan-site\` (Шаг 2) и учитывается в \`/page-structure\` (элемент 6).`

- [ ] **Step 5: `skills/launch-site/SKILL.md`** — три замены:

Old (строка 21): `- **ДА:** сайт собран (\`/build-site\`), нужно поставить на домен с CI/CD.`
New: `- **ДА:** сайт собран (цепочка до \`/design-site\` пройдена), нужно поставить на домен с CI/CD.`

Old (строка 22): `- **НЕТ:** post-launch конфигурация (формы/персонажи/автоматизация) → \`/finalize-site\`; сборка сайта → \`/build-site\`.`
New: `- **НЕТ:** post-launch конфигурация (формы/персонажи/автоматизация) → \`/finalize-site\`; сборка сайта → цепочка \`/collect-queries\` … \`/design-site\`.`

Old (строка 40): `После запуска: post-launch доводка → \`/finalize-site\`; наполнение → \`/create-page\`.`
New: `После запуска: post-launch доводка → \`/finalize-site\`; новые страницы → per-page цепочка (\`/page-research\` → … → \`/design-site\` выборочно по slug).`

- [ ] **Step 6: `skills/launch-site/steps/00-bootstrap.md`** — заменить строку 15:

Old: `> **Скиллы (/create-page, /seo-audit, …) подключать НЕ нужно** — они глобальные (Проволока B),`
New: `> **Скиллы (/page-brief, /seo-audit, …) подключать НЕ нужно** — они глобальные (Проволока B),`

- [ ] **Step 7: `skills/launch-site/steps/04-master-md.md`** — заменить строку 8:

Old: `      (теги \`[serp-competitor]\` / \`[design-reference]\` — используются \`/clone-website\` и \`/create-page §2.5\`).`
New: `      (теги \`[serp-competitor]\` / \`[design-reference]\` — используются \`/clone-website\` и \`/design-site\` Шаг 1, путь B).`

- [ ] **Step 8: `skills/launch-site/steps/05-verify.md`** — заменить строку 20:

Old: `Post-launch доводка → \`/finalize-site\`. Наполнение страниц → \`/create-page\`.`
New: `Post-launch доводка → \`/finalize-site\`. Новые страницы → per-page цепочка (\`/page-research\` → … → \`/design-site\`).`

- [ ] **Step 9: `PLAN-skills-migration.md`** — добавить примечание после заголовка (первой строки `#` файла), исторический текст ниже не править:

```markdown
> **⚠️ Частично устарело (2026-06-10):** `/create-page` и `/build-site` заменены цепочкой из 7 этапных
> скиллов — см. `docs/superpowers/specs/2026-06-10-skill-split-pipeline-design.md`. Упоминания этих
> двух скиллов ниже — историческая справка о Фазах 0–2 миграции.
```

- [ ] **Step 10: Проверить, что прямых ссылок не осталось**

Run: `grep -rn '/create-page\|/build-site' rules/ skills/ --include='*.md' | grep -v 'skills/create-page\|skills/build-site'`
Expected: пусто (0 строк).

- [ ] **Step 11: Commit**

```bash
git add rules/_ALWAYS-ON.md skills/finalize-site/SKILL.md skills/deploy/SKILL.md skills/interlink/SKILL.md skills/launch-site/ PLAN-skills-migration.md
git commit -m "docs(skills): ссылки create-page/build-site → новая цепочка этапных скиллов"
```

---

### Task 10: Карта «этап → скилл» в канонических RULE-файлах

**Files:**
- Modify: `RULE-SITE-BUILD-PIPELINE.md` (после блока «Общая схема (11 этапов)»)
- Modify: `RULE-PAGE-CREATION-PIPELINE.md` (после блока «Связанные правила» в шапке)

- [ ] **Step 1: `RULE-SITE-BUILD-PIPELINE.md`** — вставить после code-блока «Общая схема (11 этапов)» (перед `## ФАЗА −1`):

```markdown
## Исполняемая форма — цепочка скиллов (2026-06)

Этапы этого правила исполняются цепочкой этапных скиллов (вместо упразднённого монолита `build-site`):

| Этапы правила | Скилл |
|---|---|
| ФАЗА −1: сбор/чистка/кластеризация запросов | `/collect-queries` |
| ФАЗА −1: таксономия + дерево + URL + перелинковка + master.md | `/plan-site` |
| (per-page: исследование → бриф → структура → текст) | `/page-research` → `/page-brief` → `/page-structure` → `/page-content` |
| ЭТАП 1–4: бриф дизайна, референсы, стек, токены | `/design-site` (фаза 1, СТОП после DESIGN.md) |
| ЭТАП 5–9.5: архитектура, вёрстка, адаптив, QA-loop | `/design-site` (фаза 2, автономно) |
| ЭТАП 10–11: smoke + деплой-инфраструктура | `/launch-site` → `/deploy` |
| Аудит и post-launch доводка | `/seo-audit` → `/finalize-site` |

Прогресс — таблица `master.md §Pages pipeline`, статусы `queries → researched → brief → structure → content → built → live`.
```

- [ ] **Step 2: `RULE-PAGE-CREATION-PIPELINE.md`** — вставить после абзаца «Связанные правила» (перед `---` и `## КОГДА ПРИМЕНЯТЬ`):

```markdown
> **Исполняемая форма (2026-06):** шаги этого правила исполняются этапными скиллами —
> Шаг 0 → `/collect-queries`+`/plan-site` · Шаг 1 → `/page-research` · Шаг 2 → `/page-brief` ·
> Шаг 2.5 → `/design-site` (фаза 1) · Шаг 3 → `/page-structure` · Шаг 4 разделён: текст → `/page-content`,
> HTML-вёрстка → `/design-site` (фаза 2). Монолитный скилл `create-page` упразднён.
```

- [ ] **Step 3: Commit**

```bash
git add RULE-SITE-BUILD-PIPELINE.md RULE-PAGE-CREATION-PIPELINE.md
git commit -m "docs(rules): карта этапов пайплайна на новую цепочку скиллов"
```

---

### Task 11: Удалить старые скиллы и переключить симлинки

**Files:**
- Delete: `skills/build-site/`, `skills/create-page/`
- Symlinks: `~/.claude/skills/`

- [ ] **Step 1: Удалить старые симлинки и поставить новые**

```bash
rm ~/.claude/skills/build-site ~/.claude/skills/create-page
R=~/seomachine/universal-rules-pbn/skills
for s in collect-queries plan-site page-research page-brief page-structure page-content design-site; do
  ln -s "$R/$s" ~/.claude/skills/$s
done
ls -la ~/.claude/skills/
```

Expected: 14 симлинков, среди них 7 новых; `build-site`/`create-page` отсутствуют.

- [ ] **Step 2: Удалить старые папки скиллов из репозитория**

```bash
git rm -r skills/build-site skills/create-page
```

- [ ] **Step 3: Commit**

```bash
git commit -m "feat(skills)!: удалить монолиты build-site/create-page — заменены цепочкой 7 этапных скиллов"
```

---

### Task 12: Финальная верификация

- [ ] **Step 1: Структура скиллов на месте**

Run: `ls skills/`
Expected: `_shared collect-queries deploy design-site finalize-site interlink launch-site page-brief page-content page-qa page-research page-structure plan-site quarterly-audit seo-audit` (нет build-site/create-page).

- [ ] **Step 2: Симлинки целы**

Run: `for l in ~/.claude/skills/*; do [ -e "$l" ] || echo "BROKEN: $l"; done`
Expected: пусто.

- [ ] **Step 3: Нет осиротевших ссылок**

Run: `grep -rn '/create-page\|/build-site\|skills/create-page\|skills/build-site' --include='*.md' . | grep -v '.git\|что можно улучшить\|docs/superpowers\|PLAN-skills-migration\|Хабр'`
Expected: пусто (спека/план/исторический PLAN-skills-migration — допустимые упоминания).

- [ ] **Step 4: Frontmatter всех 7 новых скиллов валиден**

Run: `for s in collect-queries plan-site page-research page-brief page-structure page-content design-site; do head -1 skills/$s/SKILL.md; grep -c '^name:' skills/$s/SKILL.md; done`
Expected: для каждого — `---` и `1`.

- [ ] **Step 5: Сообщить пользователю**

Новые скиллы появятся в списке доступных после перезапуска сессии Claude Code. Проверка боем:
в новой сессии набрать `/collect-queries` — скилл должен подхватиться.

---

## Self-review (выполнен при написании плана)

- **Spec coverage:** все 7 скиллов (Tasks 2–8), constraints (Task 1), ссылки (Task 9), карта в RULE-файлах (Task 10), удаление + симлинки (Task 11), верификация (Task 12). Решения спеки — статусы master.md, батч+выборочно, СТОП после DESIGN.md, /interlink без дублирования, контент до дизайна — отражены в текстах скиллов.
- **Consistency:** статусы (`queries → researched → brief → structure → content → built → live`), пути артефактов (`research/deep/`, `drafts/briefs|structure|content/`, `research/structure/SITE-TREE.md`) и имена скиллов согласованы между всеми задачами.
- **Placeholders:** нет — полные тексты всех создаваемых файлов включены.
