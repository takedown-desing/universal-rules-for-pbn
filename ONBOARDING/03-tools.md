# 03. Инструменты: что за что отвечает

Этот файл — справочник всех инструментов нашего конвейера. Читайте по диагонали, возвращайтесь сюда когда нужно вспомнить "а чем вообще это делается?".

---

## Полная таблица

| Инструмент | Роль | Git / источник | Где живёт | Как обновлять |
|---|---|---|---|---|
| **Claude Code** | Главный AI-CLI, выполняет всю работу | https://docs.anthropic.com/en/docs/claude-code | глобально (npm -g) | `npm update -g @anthropic-ai/claude-code` |
| **Superpowers plugin** | 14 скиллов дисциплины поверх Claude Code | https://claude.com/plugins/superpowers | внутри Claude Code | `/plugin update superpowers@claude-plugins-official` |
| **DeerFlow** | Autonomous research agent (deep web research) | https://github.com/bytedance/deer-flow | `seomachine\deer-flow-main\` | `git pull` в source + `make docker-init` |
| **ai-website-cloner** | Extract design language с сайтов конкурентов | https://github.com/JCodesMore/ai-website-cloner-template | `seomachine\universal-rules-pbn\ai-website-cloner\` | `git pull` |
| **awesome-design-md** | Библиотека 66+ inspiration DESIGN.md | https://github.com/VoltAgent/awesome-design-md | `seomachine\universal-rules-pbn\awesome-design-md\` | `git pull` |
| **obsidian-llm-wiki (olw)** | Компилирует raw-заметки в cross-linked wiki | https://github.com/kytmanov/obsidian-llm-wiki-local | pip install | `pip install -U obsidian-llm-wiki` |
| **Ollama** | Локальная LLM (для olw, без интернета) | https://ollama.com/download/windows | как Windows-приложение | через сам Ollama |
| **Paperclip** (не установлен) | Оркестратор AI-команд (tickets, budgets, heartbeats) | https://github.com/paperclipai/paperclip | `seomachine\universal-rules-pbn\paperclip-master\` | `pnpm install` когда нужен |
| **Cloudflare Pages** | Hosting production-сайтов | https://pages.cloudflare.com/ | облако | — |
| **Wrangler CLI** | Client для Cloudflare Pages / Workers | https://developers.cloudflare.com/workers/wrangler/ | глобально (npm -g) | `npm update -g wrangler` |
| **GitHub** | Хранение кода, CI/CD через Actions | https://github.com/ | облако | — |
| **GitHub CLI (gh)** | CLI для GitHub (secrets, repos, PRs) | https://cli.github.com/ | Windows MSI | `gh --version` → сайт |
| **DataForSEO** | SERP-data, keywords API | https://dataforseo.com/ | облако | — |
| **Resend** | Транзакционные e-mail из форм | https://resend.com/ | облако | — |
| **Cloudflare Turnstile** | Anti-bot для форм (замена reCAPTCHA) | https://www.cloudflare.com/products/turnstile/ | облако | — |
| **Docker Desktop** | Контейнеризация (для DeerFlow) | https://www.docker.com/products/docker-desktop/ | Windows MSI | через сам Docker |
| **Node.js** | Runtime для wrangler, cheerio, scripts | https://nodejs.org/ | Windows MSI | LTS через сайт |
| **Python** | Runtime для olw, SEO-scripts, data_sources | https://www.python.org/downloads/windows/ | Windows installer | новый installer |
| **Git** | VCS | https://git-scm.com/download/win | Windows installer | через сам Git |
| **VS Code** | IDE | https://code.visualstudio.com/ | Windows installer | авто-обновление |

---

## Что делает каждый слой

### Ядро: Claude Code

Читает ваши запросы на обычном языке, применяет правила из `universal-rules-pbn\`, пишет код, создаёт файлы, запускает команды в shell, делает git commits, деплоит.

**Критично:** Claude Code не просто "chat + терминал", это **агент со многими tools**. Он может читать и писать файлы, запускать WebFetch, вызывать HTTP API (например, DeerFlow на localhost:2026), запускать subagents параллельно, делать deep research. Ваша задача — **правильно задавать задачу и правильно ревьюить результат**.

Документация: https://docs.anthropic.com/en/docs/claude-code.

### Дисциплина: Superpowers plugin

Набор **14 скиллов**, которые **автоматически** активируются по триггер-фразам:

| Скилл | Когда срабатывает |
|---|---|
| `superpowers:brainstorming` | любая creative-задача ("давай сделаем X", "add feature Y") |
| `superpowers:writing-plans` | многошаговая задача — Claude разбивает на task-листы 2–5 мин |
| `superpowers:executing-plans` | исполнение готового плана в отдельной сессии с чекпоинтами |
| `superpowers:subagent-driven-development` | исполнение плана с независимыми задачами в текущей сессии |
| `superpowers:dispatching-parallel-agents` | ≥2 независимых задач — запускаются параллельно |
| `superpowers:test-driven-development` | любая feature / bugfix — Red → Green → Refactor |
| `superpowers:systematic-debugging` | любой баг — 4 фазы: reproduce → isolate → root cause → fix |
| `superpowers:verification-before-completion` | "готово" — требует реальную проверку, не "compile passed" |
| `superpowers:using-git-worktrees` | feature-работа с изоляцией от main |
| `superpowers:finishing-a-development-branch` | implementation complete — решает merge/PR/cleanup |
| `superpowers:requesting-code-review` | перед merge — проверка работы |
| `superpowers:receiving-code-review` | пришёл review-feedback — verify before blind-agreeing |
| `superpowers:using-superpowers` | старт сессии — "как находить и использовать скиллы" |
| `superpowers:writing-skills` | создать собственный скилл |

Вам ничего не нужно делать руками — они сами активируются, когда видят триггер в вашем сообщении.

Полный список и логика — в `RULE-SUPERPOWERS.md`.

### Research: DeerFlow

Запускается один раз на компе, слушает на `http://localhost:2026`. Оркестрирует sub-agents, делает web-search, читает сайты и PDF, собирает факты, пишет структурированный отчёт.

**Use cases:**
- "Исследуй новый домен клиента — что продают, кто аудитория, tone of voice".
- "Собери 20 deep-research документов для 20 новых страниц проекта" (batch mode).
- "Построй профиль T1-конкурента" (быстрее, чем ручной scrape).

**Команды:**
```bash
cd "C:\Users\{user}\.claude\seomachine\deer-flow-main"
make docker-start    # запустить
make docker-stop     # остановить
make doctor          # диагностика
curl http://localhost:2026/api/health   # health check
```

Выход DeerFlow → `knowledge-base/raw/<topic>/deerflow-<date>.md` → olw ingest → wiki.

**Важно:** у DeerFlow 2.0 dev-mode есть несколько багов (memory-leak между run'ами, recursion loop на broad queries, parallel overload). Фиксы обязательны — подробно в `RULE-DEEP-RESEARCH.md` §KNOWN BUGS.

### Design reconnaissance: ai-website-cloner

Скилл `/clone-website <urls>` — Claude идёт в Chrome (через MCP), делает screenshot каждого URL, извлекает design tokens (цвета в oklch, шрифты, spacing scale, shadows, radii), описывает компоненты.

**Не запускаем full end-to-end.** Останавливаем после Phase 3 — дальше cloner генерит Next.js React-код, который нам не нужен (наши сайты статические).

**Workflow:**
1. Scratch-копия `ai-website-cloner\` → `seomachine\projects\{client}-design-harvest-{competitor}\`
2. `npm install`
3. `/clone-website <url1> <url2> <url3> <url4> <url5>` (3–5 URL на конкурента)
4. Ждём Phase 1 → 2 → 3, **STOP**
5. Harvest артефактов (`tokens.md`, `components.md`, `layout.md`) в `{client-project}/drafts/design-harvest/competitorX/`
6. Удаляем scratch

Детально — [07-design-workflow.md](07-design-workflow.md) и `RULE-WEBSITE-CLONER.md`.

### База знаний: olw + Ollama (или Groq)

**olw** читает markdown-файлы из `knowledge-base/raw/`, извлекает концепты (например "VAT", "GmbH", "FINMA"), создаёт по каждому статью в `wiki/<Concept>.md` со ссылками `[[wikilinks]]` между ними.

Нужна LLM-модель для семантического анализа. Два пути:

**Путь A — Ollama (офлайн):**
```bash
ollama pull gemma3:4b qwen2.5:14b
# В wiki.toml раскомментировать [ollama], удалить [provider]
olw run --vault C:/Users/{user}/.claude/seomachine/universal-rules-pbn/knowledge-base
```

**Путь B — Groq API (облако, бесплатный tier):**
```bash
# Регистрация на https://console.groq.com → получить ключ
# wiki.toml уже настроен под Groq, нужен только ключ в %APPDATA%\olw\config.toml
olw setup   # визард
```

Основные команды:
```bash
olw run --vault <path>       # полный pipeline: ingest → compile → lint → review
olw review --vault <path>    # посмотреть drafts перед approve
olw query "..." --vault <path>  # ответ на вопрос по wiki
olw watch --vault <path>     # auto-pipeline на новые файлы
olw undo --vault <path>      # откат последнего
```

Подробнее — [08-knowledge-base.md](08-knowledge-base.md) и `RULE-KNOWLEDGE-BASE.md`.

### Деплой: Cloudflare Pages + GitHub Actions

Каждый клиентский сайт деплоится на Cloudflare Pages. GitHub Actions запускается на каждый push в `main`, собирает артефакты и вызывает wrangler для деплоя.

**Конвейер деплоя:**
```bash
node scripts/build-partials.js       # inline header/footer/sprite в HTML
node scripts/add_schema.js           # inject JSON-LD @graph
node scripts/generate_sitemap.js     # обновить sitemap.xml
node scripts/generate_redirects.js   # обновить _redirects
node scripts/seo-checklist-audit.js  # pre-deploy gate (0 issues)
npx wrangler pages deploy output --project-name=<name> --branch=main
```

Этот пайплайн запускается GitHub Actions — сам вручную обычно не запускаете.

Детали — [09-deployment.md](09-deployment.md) и `RULE-DEPLOYMENT.md`, `RULE-AUTOMATION.md`.

### SERP-data: DataForSEO

API для SERP top-10, keyword volumes, CPC, competition, ranked-keywords, related-keywords. Используется на Gate 0 (кластеризация) и Gate 1 (research).

Ключи — общие студийные, выдаёт старший. В `.env`:
```
DATAFORSEO_LOGIN=...
DATAFORSEO_PASSWORD=...
```

Документация: https://docs.dataforseo.com/v3/

Типовой вызов из Python-модуля `data_sources/modules/dataforseo.py` — есть в каждом клиентском проекте.

### Формы: Resend + Telegram + Cloudflare Turnstile

На странице `/contact/` — форма. При submit:
1. **Turnstile** server-side verify (anti-bot).
2. **Honeypot** field `website_secondary` — если заполнен, тихий 200.
3. **Resend API** — отправляет письмо `from: info@<client-domain>` → `to: info@<studio-email>`.
4. **Telegram Bot API** — параллельно шлёт в чат менеджера.
5. Ответ пользователю: 200 если хотя бы один канал сработал, 502 только если оба упали.

Код формы — в `functions/api/contact.ts` (Cloudflare Pages Function). Детали — `RULE-FORMS.md`.

### Оркестратор: Paperclip (пока не ставим)

Устанавливаем только когда: **5+ активных клиентов** ИЛИ **много recurring tasks** (daily rankings check, weekly content audit и т.д.). До этого — текущий workflow достаточен.

Когда будет нужно:
```bash
cd "C:\Users\{user}\.claude\seomachine\universal-rules-pbn\paperclip-master"
pnpm install    # 300 MB deps, 3–5 мин
pnpm dev        # API + UI на http://localhost:3100
```

Детали — `RULE-PAPERCLIP.md`.

---

## Как всё это стыкуется

```
                    ┌────────────┐
                    │   Claude   │
                    │    Code    │
                    │  (CLI)     │
                    └─────┬──────┘
                          │ активирует автоматически
                          ▼
           ┌────────────────────────────┐
           │     Superpowers (14)       │
           │  brainstorming · TDD ·     │
           │  dispatching-parallel ·    │
           │  verification-before-done  │
           └─────┬──────────────────────┘
                 │
   ┌─────────────┼──────────────┬─────────────┬─────────────┐
   ▼             ▼              ▼             ▼             ▼
 ┌─────┐    ┌───────┐     ┌─────────┐   ┌────────┐    ┌──────────┐
 │Deer │    │clone  │     │  olw    │   │wrangler│    │data-for- │
 │Flow │    │-website│    │ (wiki)  │   │ (CF)   │    │seo API   │
 └──┬──┘    └───┬───┘     └────┬────┘   └───┬────┘    └────┬─────┘
    │           │               │            │              │
    ▼           ▼               ▼            ▼              ▼
 research    design            knowledge   deploy         SERP
 docs        tokens            wiki        prod           data
```

Claude Code координирует всё. Остальные инструменты — его расширения.

---

## Что обновлять и как часто

| Инструмент | Частота | Как |
|---|---|---|
| Claude Code | 1–2 раза в неделю | `npm update -g @anthropic-ai/claude-code` |
| Superpowers plugin | как выйдет новая версия | `/plugin update superpowers@claude-plugins-official` |
| DeerFlow | раз в месяц или по необходимости | `git pull` в source + `make docker-init` |
| ai-website-cloner | при ломке / новая Next.js | `git pull` |
| awesome-design-md | редко, когда добавились новые системы | `git pull` |
| olw | раз в месяц | `pip install -U obsidian-llm-wiki` |
| wrangler | раз в неделю | `npm update -g wrangler` |
| Ollama + модели | модели — когда вышла новая | `ollama pull <name>:<tag>` |

**universal-rules-pbn** — обновляется постоянно студией, сотрудники просто делают `git pull` в этой папке раз в день.

---

## Дальше

[04-pipeline-overview.md](04-pipeline-overview.md) — основной конвейер Gate 0 → Gate 4.
