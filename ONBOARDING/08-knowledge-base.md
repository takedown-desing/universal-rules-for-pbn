# 08. База знаний: olw + wiki

В студии есть **общая база знаний** (shared vault), которая живёт в:

```
C:\Users\{user}\.claude\seomachine\universal-rules-pbn\knowledge-base\
```

Одна копия на всю студию. Не копируется в проекты. Используется всеми активными проектами для research-контекста.

Каноническое правило — `RULE-KNOWLEDGE-BASE.md`. Инструмент — `obsidian-llm-wiki` (olw).

---

## Зачем нужна общая wiki

Если мы ведём несколько проектов в одной нише (легал / fintech / crypto / locale-specific), **факты о предметной области одинаковы для всех клиентов**. Regulator — тот же. Законы — те же. Пороги — те же.

Без общей wiki каждый проект делает **тот же research заново**. С общей wiki:
- Один раз собираем факты (PDF, брифы, гос-порталы) → кладём в `raw/<topic>/`.
- `olw run` компилирует raw → cross-linked wiki-статьи в `wiki/<Concept>.md`.
- Следующий проект в той же нише получает готовый контекст: читает `wiki/FINMA.md`, `wiki/VAT.md`, `wiki/GmbH.md` вместо заново искать в Google.

**Compounding effect** — каждый новый raw-материал делает wiki умнее. Rejection feedback закрепляется в `.olw/state.db` — если один раз отклонили draft, в следующий раз модель учтёт это.

---

## Структура vault

```
knowledge-base/
├── raw/                       ← ИСХОДНИКИ (куда класть файлы)
│   ├── <topic-or-client>/     ← одна подпапка на тему или клиента
│   │   ├── regulator-handbook.md
│   │   ├── tax-authority-briefing.md
│   │   └── industry-report-2025.md
│   └── …
│
├── wiki/                      ← AUTO-GENERATED: готовые статьи
│   ├── <Concept>.md           ← финальные wiki-статьи с [[wikilinks]]
│   ├── .drafts/               ← черновики на review (approve/reject)
│   ├── sources/               ← summary-страницы каждого raw-исходника
│   └── queries/               ← сохранённые ответы olw query
│
├── .olw/
│   └── state.db               ← SQLite: трекинг, rejection feedback
│
├── wiki.toml                  ← конфиг (модель, провайдер, pipeline)
└── README.md                  ← текущий статус vault'а
```

---

## Подключение LLM (один раз при первом запуске)

olw нужна LLM для семантического анализа. Два пути:

### Путь A — Ollama (офлайн, локальная LLM)

1. Установить Ollama: https://ollama.com/download/windows.
2. Скачать модели (~19 GB):
   ```bash
   ollama pull gemma3:4b
   ollama pull qwen2.5:14b
   ```
3. В `wiki.toml` раскомментировать секцию `[ollama]`, закомментировать / удалить `[provider]`.

**Плюс:** нет зависимости от облачного API, работает без интернета.
**Минус:** 19 GB места, модели медленнее cloud.

### Путь B — Groq API (облако, бесплатный tier)

1. Регистрация: https://console.groq.com.
2. Получить API key.
3. Запустить `olw setup` и пройти визард, либо вручную в `%APPDATA%\olw\config.toml`:
   ```toml
   [groq]
   api_key = "gsk_..."
   ```
4. `wiki.toml` уже настроен на Groq — дополнительных правок не нужно.

**Плюс:** быстро, никаких локальных загрузок.
**Минус:** лимит free tier (60 req/min, достаточно для нашей нагрузки).

---

## Базовый workflow

### Когда клиент прислал PDF / бриф / research pack

1. **Создать подпапку** в `knowledge-base/raw/<topic-or-client>/` — по теме или по клиенту.
2. **Сконвертировать в markdown** если это PDF (olw читает только `.md`):
   - Маленькие — через `Read` tool прямо в Claude.
   - Большие — `pdftotext file.pdf file.md` или `pandoc file.pdf -o file.md`.
3. **Положить `.md` в подпапку.**
4. **Проверить, что модели настроены** (см. `wiki.toml`).
5. **Запустить pipeline:**
   ```bash
   olw run --vault "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/knowledge-base"
   ```
   Эта команда делает: ingest raw файлов → extract концепты → compile в `wiki/` (как draft в `wiki/.drafts/`) → lint.
6. **Ревью draft'ов:**
   ```bash
   olw review --vault "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/knowledge-base"
   ```
   Интерактивный просмотр: смотрите draft, принимаете/отклоняете.
7. **Approve:** `olw approve --all --vault <path>` или в review-режиме.
8. **Reject с feedback:** если draft плохой — `olw reject <file> --feedback "reason" --vault <path>`. Следующий `olw run` учтёт feedback.

### Когда нужен факт из wiki в процессе проекта

```bash
olw query "какой capital threshold для <licence type> в <jurisdiction>" \
  --vault "C:/Users/{user}/.claude/seomachine/universal-rules-pbn/knowledge-base"
```

Либо просто читать статью напрямую:
```bash
# В Claude Code
"Прочитай wiki/<Concept>.md из shared knowledge-base"
```

### При старте каждой новой страницы в проекте

**Обязательно** перед WebFetch — проверяем wiki. Это экономит credits на DeerFlow / Firecrawl и ускоряет research.

В Claude Code при Gate 1:
```
Для страницы <slug>: сначала проверь knowledge-base/wiki/ на наличие:
- <Concept 1>
- <Concept 2>
- <Concept 3>

Если статьи есть — используй как первичный контекст.
Верифицируй ключевые цифры через WebFetch первоисточника.
Если статей нет — делай Gate 1 как обычно.
```

---

## Для контент-subagent'ов (Phase 6 / Stage C)

**Обновление 2026-04-24 (обязательное):** каждый content subagent **ДОЛЖЕН получать knowledge-base как input** наряду со structure + facts + design system.

Template `content-subagent-prompt.md` включает `knowledge-base/wiki/` и `knowledge-base/raw/<topic>/` в список mandatory inputs.

Content subagents в своей prose ссылаются на конкретные wiki-статьи через HTML-комментарии:
```html
<!-- KB: wiki/Financial Institutions Act (FinIA).md -->
<p>The minimum paid-up capital for a portfolio manager under FinIA is ...</p>
```

**Любой `[VERIFY]` флаг в prose = провал discipline.** Правильное поведение:
1. Сначала посмотреть в `wiki/` и `raw/`.
2. Только если факта реально нет — hedge-фразой ("estimated", "approximately") с явной пометкой в структуре.

**Never:** soft-phrase БЕЗ предварительной проверки KB. Это был prime cause, почему в одном из проектов осталось ~325 VERIFY-маркеров после Stage C — большинство закрывались через wiki, но subagent'ы их не получили на вход.

Подробно — `RULE-KNOWLEDGE-BASE.md` §ОБЯЗАТЕЛЬНО для content-writing подагентов.

---

## Output DeerFlow → olw pipeline

Когда DeerFlow сделал research-отчёт ([см. 03-tools.md §DeerFlow](03-tools.md)):

```
DeerFlow agent →
  C:\...\knowledge-base\raw\<topic>\deerflow-<YYYY-MM-DD>.md →
    olw run →
      wiki/.drafts/<Concept>.md →
        approve/reject →
          wiki/<Concept>.md → доступно всем будущим проектам
```

Это **канонический путь** для нового клиента / домена:
1. `brainstorming` (Claude) — уточнить what to research.
2. DeerFlow собирает raw-отчёт → сохраняет в `raw/client-<slug>/`.
3. `olw run` компилирует в wiki-drafts.
4. Вы апрувите drafts.
5. `Gate 1 Research` в проекте клиента использует wiki как первичный контекст.

---

## Quick reference (копировать-вставить)

| Действие | Команда |
|---|---|
| Полный прогон | `olw run --vault C:/Users/{user}/.claude/seomachine/universal-rules-pbn/knowledge-base` |
| Один файл | `olw ingest <file> --vault <path>` |
| Только compile | `olw compile --vault <path>` |
| Interactive review | `olw review --vault <path>` |
| Approve all | `olw approve --all --vault <path>` |
| Reject с feedback | `olw reject <file> --feedback "..." --vault <path>` |
| Query wiki | `olw query "..." --vault <path>` |
| Lint (orphans, broken) | `olw lint --vault <path>` |
| Auto-fix | `olw maintain --fix --vault <path>` |
| Watch-режим | `olw watch --vault <path>` |
| Undo последнего | `olw undo --vault <path>` |

Переменная `OLW_VAULT=<path>` заменяет флаг `--vault`.

---

## Когда НЕ использовать shared vault

Для **NDA-клиентов** с конфиденциальными документами (внутренние договоры, финотчёты, коммерческие тайны) — создаём **отдельный приватный vault** внутри клиентского проекта:

```
<client-project>/
├── CLAUDE.md
├── master.md
└── knowledge-base/         ← приватный vault этого клиента
    └── raw/
```

Shared vault локально (не пушим в публичный git). Приватный vault клиента — тоже локально (добавляем `knowledge-base/` в `.gitignore` или пушим только в приватный GitHub репо этого клиента, отдельно от основного).

---

## Что shared vault НЕ заменяет

- **Не заменяет research-шаг** в `RULE-PAGE-CREATION-PIPELINE`. Wiki — это **кеш** для research, а не его замена. SERP top-10 + PAA + competitor scrape на Gate 1 всё равно нужны.
- **Не заменяет `CLAUDE.md`.** CLAUDE.md описывает проект; wiki описывает домен.
- **Не заменяет auto-memory Claude Code.** Memory — о пользователе и проекте; wiki — о фактах домена.

---

## Дальше

- [09-deployment.md](09-deployment.md) — Cloudflare + GitHub Actions.
- [10-troubleshooting.md](10-troubleshooting.md) — типовые баги.
- Официальный репо olw: https://github.com/kytmanov/obsidian-llm-wiki-local.
- Концепт "LLM Wiki" от Karpathy: https://karpathy.ai/llmwiki.
