# RULE: KNOWLEDGE BASE — Shared Domain Wiki

Use when: нужен доменный контекст (регуляторика, индустриальная экспертиза, предыдущие клиентские брифы), а также при получении новых исходников от клиента/начальника.

Related rules: [RULE-PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md) (research step), [RULE-AUTHORITY-SOURCES.md](RULE-AUTHORITY-SOURCES.md) (internal-source traceability), [RULE-DEEP-RESEARCH](RULE-DEEP-RESEARCH.md) (output DeerFlow → input olw: агент пишет отчёт в `raw/client-<slug>/` → olw компилирует в wiki), [RULE-ARTICLE-PIPELINE](RULE-ARTICLE-PIPELINE.md) (research source order: KB first, official sites next; найденное пишется обратно в `topics/`).

---

## TL;DR

Существует **общий shared vault** на всю студию, построенный на `obsidian-llm-wiki` (olw). Он НЕ копируется в проекты — все проекты читают один и тот же vault.

**Путь:**
```
~/seomachine/universal-rules-pbn/knowledge-base\
```

**Куда класть новые исходники:**
```
~/seomachine/universal-rules-pbn/knowledge-base\raw\<тема-или-клиент>\
```

---

## Зачем это нужно

Wiki-статьи компилируются из сырых материалов (PDF, брифы, скрейпы) в кросс-связанные markdown-страницы с `[[wikilinks]]`. Каждый концепт (регулятор, налоговая норма, юридическая форма, процедура и т.д.) — отдельная статья, обновляется только когда источник меняется.

**Эффект масштаба:** чем больше материалов добавляется, тем богаче сеть концептов. Новый клиент в той же нише получает готовый контекст без повторного research.

---

## Почему shared, а не копия-в-проект

- Факты про домен (отраслевые нормы, регуляторика, экспертиза) — одинаковые для всех клиентов в нише. Копия = потеря compounding-эффекта.
- Rejection feedback loop работает только при одной state.db: отклонил кривой draft в проекте A — больше не получишь его в проекте B.
- State/concept canonical names/aliases должны быть едины.
- Размер со временем растёт до сотен МБ — дублировать бессмысленно.

Правила (`universal-rules-pbn/`) копируются — это метод работы, может дрифтить. База знаний — факты, должна быть единой.

---

## Структура vault

```
knowledge-base/
├── raw/                      ← ИСХОДНИКИ (туда клади файлы)
│   ├── <topic-general>/      ← общие материалы по теме/юрисдикции
│   │                            примеры: swiss-general/, swiss-shelf-companies/
│   ├── industry-<niche>/     ← индустриальные материалы
│   ├── client-<name>/        ← материалы по клиенту
│   │                            примеры: business-formation/ (satellite pricing)
│   └── ...
├── wiki/                     ← auto-generated: готовые статьи
│   ├── .drafts/              ← черновики на review (approve/reject)
│   ├── sources/              ← summary-страницы исходников
│   └── queries/              ← сохранённые ответы olw query
├── .olw/state.db             ← SQLite state (трекинг, rejection feedback)
├── wiki.toml                 ← конфиг (модели, provider, pipeline)
└── README.md                 ← текущий статус + инструкция
```

### Sensitive / publication-restricted источники

Некоторые исходники в `raw/` имеют ограничения на публикацию (commercial inventory, satellite-only pricing, client-internal briefs). Помечать их в **первой строке файла** через блок `> ⚠️ PUBLICATION RULE — ...` с явным указанием что нельзя публиковать. Соответствующие правила публикации — в [RULE-NEVER-DO](RULE-NEVER-DO.md).

Примеры таких подпапок:
- `raw/swiss-shelf-companies/` — central-brand AG shelf inventory. Verbatim «Type of activity» per entry — **only internal**; на публичные surfaces — broad категории. См. [RULE-NEVER-DO § Shelf companies](RULE-NEVER-DO.md) и `swiss-shelf-companies/README.md`.
- `raw/business-formation/` — satellite-only dumping prices, не реальные ставки central-brand. Не использовать как pricing reference для других проектов.

---

## Workflow для Claude Code

### Когда пользователь говорит: "используй olw" / "обработай в wiki" / "закинь в knowledge-base"

1. **Определить подпапку** в `raw/`: по клиенту или по теме. Создать если нет.
2. **Конвертировать PDF → markdown** (pdftotext, pandoc, или встроенный Read для небольших). olw читает ТОЛЬКО `.md`.
3. **Положить `.md` в нужную подпапку.**
4. **Проверить модели настроены** (см. `knowledge-base/README.md` → статус). Если секция `[provider]` без API-ключа и секция `[ollama]` закомментирована — предупредить пользователя и попросить выбрать путь A (Ollama 19 GB) или путь B (Groq API).
5. **Запустить pipeline:**
   ```
   olw run --vault ~/seomachine/universal-rules-pbn/knowledge-base
   ```
6. **После approve** — читать `wiki/*.md` как research-контекст для [RULE-PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md) шаг 1 (research).

### Когда пользователь спрашивает про домен-специфичные факты

Перед тем как отвечать или выдумывать — проверить wiki:

```
olw query "что такое [concept]?" --vault ~/seomachine/universal-rules-pbn/knowledge-base
```

Или просто прочитать `wiki/<Concept>.md` напрямую (это обычный markdown).

### Когда клиентский проект использует shared vault

В CLAUDE.md каждого проекта добавлять секцию:

```markdown
## Knowledge base

Shared vault: `~/seomachine/universal-rules-pbn/knowledge-base\`

Перед этапом research в RULE-PAGE-CREATION-PIPELINE — проверить `wiki/` на наличие релевантных концептов. Для этого проекта релевантные темы: <список>.
```

### ОБЯЗАТЕЛЬНО для content-writing подагентов (Phase 6 / Шаг З) — обновление 2026-04-24

**Каждый per-page content subagent ДОЛЖЕН получать knowledge-base как input** наряду со structure + facts + design system. Это не опционально.

- Subagent prompt template (`research/_subagent-prompt-content.md` в проекте) обязан включать `knowledge-base/wiki/` + `knowledge-base/raw/<topic>/` в список mandatory inputs.
- Content subagents в своей prose ссылаются на конкретные wiki-статьи через `[[Concept]]`-style markers в HTML-комментариях рядом с фактами: `<!-- KB: wiki/Financial Institutions Act (FinIA).md -->`.
- Любой `[VERIFY]` флаг в prose = **провал discipline**. Правильное поведение — сначала посмотреть в wiki/raw, и только если там правда нет, hedge-фразой. Soft-phrase БЕЗ предварительной проверки KB запрещён.
- Структурные подагенты (Phase 6 structure stage) тоже получают KB, но для них это для cross-reference и entity coverage, не для фактов в теле (тело в Phase 6 content — именно там KB load-bearing).

**Триггер обновления:** на практике выяснилось, что подагенты, не получавшие KB как input, оставляли сотни `[VERIFY]`-маркеров, которые закрывались через уже существующие wiki-статьи. Правило введено чтобы исключить этот паттерн.

**Применимость:** любой проект где facts-driven прозe. Для чисто-визуальных проектов (портфолио, визитки, small landing) KB не обязателен.

### Обязательно для structure-writing подагентов (Phase 6 structure stage)

Structure subagents читают `knowledge-base/wiki/` для уточнения entity ontology, NER и каноничных Concept-связей. Это обогащает §1.2 ontology и §2.5 internal-links. Не обязательно для каждого факта — но обязательный скан wiki-index перед H-структурой.

---

## Технические детали

**Бинарник `olw` (macOS):**
```
~/.local/bin/olw
```
Установлен через `uv tool install`. В PATH если добавлено `export PATH="$HOME/.local/bin:$PATH"` в `~/.zshrc`. Версия: 0.5.1.

**Модели:** ✅ Настроены на 2026-05-09 через Ollama (вариант A). `wiki.toml` использует `gemma3:4b` (fast) + `qwen2.5:14b` (heavy) через `http://localhost:11434`.

**Git:** vault уже git-инициализирован. olw автокоммитит с префиксом `[olw]`. Для отката — `olw undo`.

**Git-хранение vault:** локально только. В публичный git-репозиторий vault НЕ пушить (может содержать клиентские материалы).

---

## Когда НЕ использовать shared vault

**Для NDA-клиентов** с конфиденциальными документами (внутренние договоры, финотчёты, коммерческие тайны). В таких случаях — отдельный приватный vault внутри папки проекта:

```
<project-folder>/
├── universal-rules-pbn/          ← копия правил
└── knowledge-base/           ← приватный vault только для этого клиента
    └── raw/
```

Для 90%+ материалов (регуляторика, open research, публичные брифы) — shared vault нормально.

---

## Что shared vault НЕ решает

- **Не заменяет** research-шаг в RULE-PAGE-CREATION-PIPELINE. Wiki — это **кеш** для research, а не его замена. SERP top-10 + PAA + competitor scrape (шаг 3.4) всё равно нужны для актуального контекста.
- **Не заменяет** CLAUDE.md проекта. CLAUDE.md описывает проект; wiki описывает домен.
- **Не заменяет** auto-memory Claude Code. Memory — о пользователе и проекте; wiki — о фактах домена.

---

## Quick reference

| Действие | Команда |
|---|---|
| Полный прогон | `olw run --vault <path>` |
| Анализ одной заметки | `olw ingest <file> --vault <path>` |
| Компиляция драфтов | `olw compile --vault <path>` |
| Interactive review | `olw review --vault <path>` |
| Approve все | `olw approve --all --vault <path>` |
| Reject с фидбеком | `olw reject <file> --feedback "..." --vault <path>` |
| Запрос к wiki | `olw query "..." --vault <path>` |
| Health check | `olw lint --vault <path>` |
| Fix orphans/broken | `olw maintain --fix --vault <path>` |
| Watch-режим | `olw watch --vault <path>` |
| Откат последнего | `olw undo --vault <path>` |

Переменная окружения `OLW_VAULT` заменяет флаг `--vault`.
