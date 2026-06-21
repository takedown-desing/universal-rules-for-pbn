# Design: Deep Research — Firecrawl + Claude, сниженный расход кредитов

**Дата:** 2026-05-30
**Статус:** утверждён дизайн, ожидает review спеки
**Автор:** Claude (brainstorming с пользователем)

---

## Проблема

Глубокие исследования в проекте `italy-formation.example` делались скриптом
`research/direct_research.py` по схеме **Firecrawl + Claude Sonnet** (DeerFlow к тому
моменту уже был заброшен). Подход рабочий и его сохраняем. Проблема одна: **расход
Firecrawl-кредитов** — один прогон на 26 брифов сжёг **2284 кредита** из месячного
лимита 3000.

### Откуда взялись 2284 кредита

| Параметр | Значение |
|---|---|
| Страниц для исследования | 26 |
| Запросов на страницу | 2 (почти-дубликата) |
| `limit` результатов на запрос | 5 |
| Firecrawl-вызовов | 26 × 2 = 52 |
| Полных скрапов страниц | 52 × 5 = 260 |

260 скрапов × ~8–9 кредитов ≈ 2200–2340 → совпадает с 2284.

### Три причины перерасхода (root cause)

1. **`scrapeOptions` внутри `/v1/search`** — самый дорогой режим Firecrawl: не
   «найди URL», а «найди URL И сразу скачай полный markdown каждой найденной
   страницы». Главный пожиратель.
2. **Два запроса на страницу** — второй (`Italy {pkw} legal requirements process
   cost foreigners`) почти дублировал первый, давал те же URL, но кредиты на их
   scrape уже списаны.
3. **`limit=5`** — скрапилось 5 страниц на запрос, а Claude реально синтезировал
   из 2–3 (вход обрезался по `total_chars >= 25000`). 2–3 источника скрапились
   впустую.

---

## Решение

**Архитектуру НЕ меняем.** Остаётся Firecrawl + Claude Sonnet, тот же per-page
loop, тот же промт на 9 секций, та же progress/resume логика, тот же refresh
OAuth-токена, тот же формат вывода. Меняется **только способ обращения к
Firecrawl** — split search → scrape.

### Новая логика на одну страницу

```
для каждой страницы:
  1. Firecrawl /v1/search  — 1 запрос, limit=3, БЕЗ scrapeOptions
                              → дёшево: только URL + короткие сниппеты
  2. Отбор URL (Вариант A): берём первые 3 URL выдачи как есть
                              (Firecrawl уже ранжирует по релевантности; 0 лишних вызовов)
  3. Firecrawl /v1/scrape  — скрапим ТОЛЬКО эти ≤3 URL в markdown
  4. Claude Sonnet         — синтез отчёта (9 секций, как сейчас)
  5. сохраняем             — research/deerflow-results/{slug}.md (без изменений)
```

### Что меняется в цифрах

| Параметр | Было | Станет |
|---|---|---|
| Запросов на страницу | 2 | **1** |
| `scrapeOptions` в search | да (скрап всех 5) | **убран** (search только URL+сниппеты) |
| Скрапов на страницу | до 10 | **≤3** (только отобранные URL) |
| `limit` | 5 | **3** |
| Кредитов на 26 страниц | ~2284 | **~680 (−70%)** |

Качество отчёта почти не страдает: Claude и раньше синтезировал из первых 2–3
источников.

### Решения, зафиксированные с пользователем

- **Движок:** только Firecrawl + Claude. Никаких WebSearch/WebFetch, никакого
  серверного `web_search`, никакого DeerFlow. (Подтверждено: «хочу как было, только
  меньше расход».)
- **Отбор URL:** Вариант A — первые 3 URL выдачи как есть, без доп. вызова Claude
  на ранжирование.
- **Кеш-gate:** нет. Каждый бриф исследуется независимо (без общего пула источников
  и без обязательной проверки wiki). Проще логика.
- **DeerFlow:** в `RULE-DEEP-RESEARCH.md` убирается из активной части, остаётся
  короткий блок «Deprecated — почему отказались» как сохранённый урок.
- **Объём работы:** правило + эталонный скрипт + шаблоны.

---

## Затрагиваемые артефакты

### 1. `RULE-DEEP-RESEARCH.md` (переписать)

Текущий файл (517 строк) почти весь про DeerFlow (установка, Docker, API,
5 багов, batch-recipe). Новая структура:

1. **TL;DR** — deep research = Firecrawl (split search→scrape) + Claude Sonnet.
   Экономный режим по умолчанию. DeerFlow retired.
2. **Когда что** — interactive (я в чате могу и просто WebFetch точечно) vs
   batch-скрипт (20+ страниц).
3. **Эталонный batch-pipeline** — описание split search→scrape + ссылка на скрипт.
4. **Железные правила экономии кредитов** (см. ниже).
5. **Prompt templates** T1/T2/T3 — сохранить, сделать engine-agnostic (убрать
   привязку к DeerFlow `lead_agent`).
6. **Что deep research НЕ заменяет** — DataForSEO, Ahrefs/Semrush, prime-source
   WebFetch (сохранить).
7. **Deprecated: DeerFlow** — короткий блок с уроками.

### Железные правила экономии (в рамку правила)

- **Запрещён** Firecrawl `/v1/search` со `scrapeOptions` (search+scrape-всё).
- Сначала дешёвый search (URL+сниппеты), потом scrape **только ≤3 отобранных URL**.
- **1** focused-запрос на тему, не 2 near-duplicate.
- `limit ≤ 3` на любой scrape.
- Вход синтеза ≤ ~25k символов (уже есть).
- Бюджет ≤ 2500/мес, мониторинг на firecrawl.dev (сохранить).

### 2. Эталонный скрипт `direct_research.py` (обновить)

Это файл проекта `italy-formation.example/research/direct_research.py`. Обновляем
его как живой эталон:

- **`firecrawl_search()`** — убрать `scrapeOptions`; вернуть только URL+сниппеты;
  `limit=3`.
- **Новая `firecrawl_scrape(url)`** — `/v1/scrape`, markdown, `onlyMainContent`.
- **`research_page()`** — 1 query вместо 2; взять первые 3 URL; заскрапить их;
  передать в синтез.
- **Безопасность ключей:** `TAVILY_KEY` и `FIRECRAWL_KEY` сейчас лежат в файле
  открытым текстом. Перевести на чтение из env/`.env` с fallback. (`TAVILY_KEY`
  по факту не используется в текущем коде — проверить и убрать, если мёртвый.)
- Сохранить без изменений: per-page loop, progress/resume (`saved_slugs`),
  refresh OAuth-токена, заголовок и формат `{slug}.md`, промт на 9 секций.

### 3. `universal-rules-pbn/scripts/deep-research/` + `templates/` (синхронизировать)

Текущие `stage-a-*.sh` / `stage-a-*.py` и `templates/deep-research-subagent-prompt.md`
завязаны на DeerFlow. Варианты (решить на этапе плана):

- пометить DeerFlow-скрипты deprecated и добавить новый engine-agnostic runner
  (копия обновлённого `direct_research.py`, обобщённая под любой проект), **или**
- заменить содержимое на новый pipeline.

Цель — чтобы новый проект мог запустить экономный research «из коробки».

---

## Что НЕ входит в задачу (YAGNI)

- Не трогаем DataForSEO / Ahrefs / Semrush интеграции.
- Не вводим shared-cache/wiki-gate между брифами.
- Не добавляем Claude-ранжирование URL (вариант B отклонён).
- Не переписываем DeerFlow — только архивируем как deprecated.
- Не трогаем `submit_research.py` / `autopilot.py` (DeerFlow-эра) кроме пометки
  deprecated — они не часть нового пути.

---

## Критерии готовности

1. `RULE-DEEP-RESEARCH.md` переписан: Firecrawl+Claude экономный режим — основной,
   DeerFlow — короткий deprecated-блок.
2. `direct_research.py` использует split search→scrape (1 query, limit=3, scrape
   ≤3 URL), ключи из env.
3. Правило содержит чёткие железные правила экономии кредитов.
4. Шаблоны/скрипты в `universal-rules-pbn/scripts/deep-research/` отражают новый путь.
5. Расчётный расход на 26-страничный batch — ~680 кредитов (−70%).
