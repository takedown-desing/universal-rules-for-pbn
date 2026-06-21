# RULE: DEEP RESEARCH — Autonomous Web Research Agent

Use when: нужно автономное исследование внешнего мира (новый домен клиента, конкурентный пульс, deep-topic research), когда прямого `WebFetch` + знаний модели + shared wiki недостаточно или слишком медленно.

Related rules: [RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md) (output Deep Research → input olw) · [RULE-COMPETITOR-ANALYSIS](RULE-COMPETITOR-ANALYSIS.md) (построение per-competitor profile) · [RULE-PAGE-CREATION-PIPELINE §Шаг 1](RULE-PAGE-CREATION-PIPELINE.md) (research-шаг) · [RULE-SERP-DRIVEN-CONTENT](RULE-SERP-DRIVEN-CONTENT.md) (per-page SERP scrape) · [RULE-SUPERPOWERS](RULE-SUPERPOWERS.md) (`brainstorming` срабатывает ДО research — уточнить что именно искать, прежде чем жечь DeerFlow/Firecrawl credits)

---

## TL;DR

Установлено **один раз на всю студию** (как `knowledge-base/`, НЕ копируется в проекты):

```
~/seomachine/deer-flow-main\
```

Это [DeerFlow 2.0](https://github.com/bytedance/deer-flow) — open-source super agent harness от ByteDance. Оркестрирует sub-agents, web-search, long-term memory, sandbox.

**Use case для нашего пайплайна:** autonomous deep research — агент получает запрос ("исследуй домен clientX.com", "построй профиль конкурента Y"), делает web-search, читает сайты/PDF, собирает факты, пишет структурированный отчёт.

**Интерфейсы (после установки):**

| Режим | Gateway API | Health | Web UI |
|---|---|---|---|
| **Local dev** (текущий) | `http://localhost:8001/api/*` | `http://localhost:8001/health` | нет (нет nginx) |
| **Docker mode** | `http://localhost:2026/api/*` | `http://localhost:2026/health` | `http://localhost:2026` |

- **Local dev** — запущены uvicorn (gateway :8001) + langgraph (:2024) как локальные процессы macOS. Работают прямо сейчас.
- **Docker mode** — nginx на :2026 проксирует к gateway и langgraph в контейнерах. Авто-рестарт при перезагрузке.
- Embedded Python: `from deerflow.client import DeerFlowClient`

---

## СТАТУС УСТАНОВКИ

**✅ Установлен на 2026-05-09** (Docker Desktop dev-mode, `docker-compose-dev.yaml`). macOS, Apple Silicon.

- Source: `~/seomachine/deer-flow-main/`
- Services (4 контейнера): `deer-flow-nginx`, `deer-flow-gateway`, `deer-flow-langgraph`, `deer-flow-frontend`.
- UI: `http://localhost:2026`. Gateway API: `http://localhost:2026/api/*`.
- Health check: `curl -s http://localhost:2026/api/health` → `{"status":"ok"}`.
- Models: `claude-haiku-4.5`, `claude-sonnet-4.6` (Claude Code OAuth) + `ollama-qwen-14b` (Ollama `localhost:11434`).
- Web-search: Firecrawl (budget ≤ 2500 credits/мес из 3000).
- Sandbox mode: `local`.

**⚡ ON-DEMAND РЕЖИМ (экономия ресурсов):**
DeerFlow НЕ запускается постоянно. Claude запускает его перед research и останавливает после.

Старт (~30 сек до готовности):
```bash
cd ~/seomachine/deer-flow-main && bash scripts/docker.sh start
```
Стоп (после завершения research-сессии):
```bash
cd ~/seomachine/deer-flow-main && bash scripts/docker.sh stop
```

**Протокол для Claude (ОБЯЗАТЕЛЕН — нельзя пропускать):**

**⛔ ЗАПРЕЩЕНО:** говорить "исследование запущено / завершено" без показа реального ответа от API.
**⛔ ЗАПРЕЩЕНО:** вызывать `/api/chat` — этого endpoint НЕ СУЩЕСТВУЕТ.

**Шаг 1 — Health check:**
```bash
# Docker mode (основной, если контейнеры запущены)
curl -s --max-time 5 http://localhost:2026/health

# Local dev mode (fallback, если Docker не запущен)
curl -s --max-time 5 http://localhost:8001/health
```
Ожидаемый ответ: `{"status":"healthy","service":"deer-flow-gateway"}`. Пустой ответ = сервис не работает.

**Шаг 2 — Определить рабочий базовый URL:**
```bash
# Если порт 2026 отвечает → BASE_URL="http://localhost:2026"
# Если только 8001 отвечает → BASE_URL="http://localhost:8001"
```

**Шаг 3 — Правильный вызов API** (ОБЯЗАТЕЛЕН, показать реальный вывод):
```bash
# Создать thread
THREAD=$(curl -s --max-time 10 "${BASE_URL}/api/threads" -H "Content-Type: application/json" -d '{}')
THREAD_ID=$(echo "$THREAD" | python3 -c "import sys,json; print(json.load(sys.stdin)['thread_id'])")

# Сбросить память (Bug 1 workaround — ОБЯЗАТЕЛЬНО перед каждым запросом)
curl -s -X DELETE "${BASE_URL}/api/memory"

# Запустить research (таймаут >= 120s для Claude, >= 300s для Ollama)
curl -s --max-time 120 -X POST \
  "${BASE_URL}/api/threads/${THREAD_ID}/runs/wait" \
  -H "Content-Type: application/json" \
  -d "{\"assistant_id\": \"lead_agent\", \"input\": {\"messages\": [{\"role\": \"user\", \"content\": \"RESEARCH_PROMPT\"}]}, \"config\": {\"recursion_limit\": 50}}"

# ВАЖНО: runs/wait может вернуть пустое тело (streaming timing issue).
# Если так — получить результат через state endpoint:
curl -s "${BASE_URL}/api/threads/${THREAD_ID}/state" | python3 -c "
import sys,json
d = json.loads(sys.stdin.read())
msgs = d.get('values', {}).get('messages', [])
print(f'Messages: {len(msgs)}')
for m in msgs[-3:]:
    content = m.get('content', '')
    if isinstance(content, list):
        content = ' | '.join(str(x.get('text','')) for x in content if isinstance(x, dict))
    print(f'[{m.get(\"type\")}] {str(content)[:500]}')
"
```

**Шаг 4 — Если Docker не запущен, запустить:**
```bash
cd ~/seomachine/deer-flow-main && bash scripts/docker.sh start
```
Подождать 60 сек, повторить health check.

**Шаг 5 — DeerFlow работает постоянно** (`restart: unless-stopped` в Docker). Не останавливать без явной просьбы.

**Если сервис не стартует:**
1. `docker ps --filter name=deer-flow-` — проверить контейнеры.
2. Логи: `docker exec deer-flow-gateway sh -c "tail -30 /app/logs/gateway.log"`.
3. Убедиться что Docker Desktop запущен (иконка кита в menu bar).

**Fallback workflow (если сервис временно недоступен):**
- `WebFetch` официальных регуляторов (см. [RULE-PAGE-CREATION-PIPELINE §Шаг 1](RULE-PAGE-CREATION-PIPELINE.md))
- Чтение shared wiki (см. [RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md))
- Ручной синтез

---

## КОГДА ИСПОЛЬЗОВАТЬ DEEP RESEARCH (vs другие инструменты)

| Задача | Инструмент |
|---|---|
| "Всё что можно найти про `clientX.com` — кто они, что продают, аудитория, tone of voice" | **DeerFlow** |
| "Построй профиль T1-конкурента `competitor.com` — content patterns, pricing, UVP, strengths/weaknesses" | **DeerFlow** (быстрее чем ручной scrape) + верификация через [COMPETITOR-ANALYSIS](RULE-COMPETITOR-ANALYSIS.md) |
| "Новая юрисдикция / ниша — собери ключевую регуляторику и игроков" | **DeerFlow** (первый проход) → затем WebFetch первоисточников для цитируемости |
| Prime-source цитата из конкретного закона / статьи | **WebFetch** напрямую (не DeerFlow — он может упустить точную формулировку) |
| "Что у нас уже есть в wiki про [Concept]?" | **olw query** / прямое чтение `wiki/<Concept>.md` ([RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md)) |
| Точные rankings / SERP top-10 / volumes / CPC | **DataForSEO** (см. [RULE-SERP-DRIVEN-CONTENT](RULE-SERP-DRIVEN-CONTENT.md)) — DeerFlow это НЕ заменяет |
| Backlinks / DR / DA / referring domains | **Ahrefs/Semrush MCP** — DeerFlow это НЕ заменяет |
| Кратко о общеизвестном концепте | Прямой Claude (из памяти модели) |

**Правило оркестрации:** DeerFlow = быстрый первый проход. Точные данные (SERP rankings, backlinks, законодательство) = специализированные инструменты.

---

## КАК ВЫЗЫВАТЬ ИЗ ЛЮБОГО ПРОЕКТА

`universal-rules-pbn/` копируется в каждый проект, но **сам DeerFlow не копируется** — он слушает на известном локальном адресе. Из любого cwd работают одинаково:

### Вариант 1 — HTTP Gateway API (preferred для скриптов и для Claude)

```bash
# Шаг 1: Health check
# Docker mode:    curl -s http://localhost:2026/health → {"status":"healthy","service":"deer-flow-gateway"}
# Local dev mode: curl -s http://localhost:8001/health → {"status":"healthy","service":"deer-flow-gateway"}
# BASE_URL = "http://localhost:2026" (Docker) или "http://localhost:8001" (local dev)

# Шаг 2: Сбросить память (ОБЯЗАТЕЛЬНО — Bug 1 workaround)
curl -s -X DELETE "${BASE_URL}/api/memory"

# Шаг 3: Создать thread
THREAD=$(curl -s "${BASE_URL}/api/threads" -H "Content-Type: application/json" -d '{}')
THREAD_ID=$(echo "$THREAD" | python3 -c "import sys,json; print(json.load(sys.stdin)['thread_id'])")

# Шаг 4: Запустить research (таймаут 300s — ответ занимает 30-120s)
curl -s --max-time 300 -X POST \
  "${BASE_URL}/api/threads/${THREAD_ID}/runs/wait" \
  -H "Content-Type: application/json" \
  -d "{
    \"assistant_id\": \"lead_agent\",
    \"input\": {\"messages\": [{\"role\": \"user\", \"content\": \"Исследуй домен clientX.com...\"}]},
    \"config\": {\"recursion_limit\": 50}
  }"
```

**⚠ НЕ существующие endpoints (вернут 404):**
- `/api/chat` — НЕ СУЩЕСТВУЕТ
- `/api/health` — НЕ СУЩЕСТВУЕТ

FastAPI Swagger (только local dev): `http://localhost:8001/docs`

### Вариант 2 — Web UI (preferred для ручной работы)

Открыть `http://localhost:2026`, в чат:

> Исследуй домен `clientX.com` глубоко. Цель: подготовить CONTEXT.md для SEO-проекта. Нужно: (1) что продаёт компания, (2) 2–3 audience persona, (3) top-5 конкурентов в SERP по их primary keywords, (4) tone of voice + стилистика, (5) ссылки-источники. Формат: markdown с H2 секциями.

### Вариант 3 — Embedded Python Client (если из проектного скрипта)

```python
from deerflow.client import DeerFlowClient

client = DeerFlowClient()
response = client.chat(
    "Build competitor profile for competitor.com",
    thread_id=f"project-{slug}-competitor-{date}"
)
# response — тот же schema что у HTTP Gateway
```

Требует: `pip install -e ~/seomachine/deer-flow-main/backend/packages/harness` (один раз, в тот же Python где живёт olw — Python 3.14 scripts).

---

## WORKFLOW: DeerFlow → olw → wiki (канонический путь для нового клиента/домена)

```
 ┌──────────────┐
 │  USER brief  │  "новый клиент clientX.com — подготовь research"
 └──────┬───────┘
        ▼
 ┌──────────────────────┐
 │  Claude в проекте    │  читает RULE-DEEP-RESEARCH, этот workflow
 └──────┬───────────────┘
        ▼
 ┌──────────────────────┐
 │  DeerFlow agent      │  web-search, browse, synthesize
 │  (localhost:2026/api)│  output: markdown report
 └──────┬───────────────┘
        ▼ save to:
 C:\...\knowledge-base\raw\client-<slug>\deerflow-<YYYY-MM-DD>.md
        ▼
 ┌──────────────────────┐
 │  olw run --vault ... │  ingest + concept extraction + compile
 │  (см. RULE-KB)       │
 └──────┬───────────────┘
        ▼
 Claude approve/reject drafts (RULE-KNOWLEDGE-BASE)
        ▼
 knowledge-base\wiki\<Concepts>.md  ← доступно для всех будущих проектов
        ▼
 RULE-PAGE-CREATION-PIPELINE Шаг 1: research → факты оттуда + новый WebFetch
```

**Конкретные действия Claude:**

1. Убедиться что DeerFlow сервис поднят (health check). Если нет — попросить пользователя запустить `make docker-start` из source dir.
2. Сформулировать research prompt (см. варианты в секции "Prompt templates" ниже).
3. Отправить в DeerFlow через HTTP API.
4. Получить markdown-отчёт. Сохранить:
   ```
   ~/seomachine/universal-rules-pbn/knowledge-base\raw\client-<slug>\deerflow-research-YYYY-MM-DD.md
   ```
   Подпапка `client-<slug>/` — создать если нет.
5. Запустить olw pipeline (см. [RULE-KNOWLEDGE-BASE §Workflow](RULE-KNOWLEDGE-BASE.md)):
   ```
   "$OLW" run --vault "~/seomachine/universal-rules-pbn/knowledge-base"
   ```
6. После compile — reject/approve drafts.
7. Использовать готовые wiki-статьи как research-контекст в Шаге 1 [RULE-PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md).

---

## PROMPT TEMPLATES (что именно посылать агенту)

### T1 — Domain research (новый клиент)

```
Research the domain {clientX.com}. Produce a markdown report with these H2 sections:

## What the company does
Product/service lines, pricing model (if visible), geographic coverage, languages.

## Audience (2–3 personas)
For each: role, goals, pain points, channels where they live (as inferred from site copy & meta).

## Top-5 SERP competitors
For the top 3 primary keywords visible on the site, identify 5 domains that show up in Google top-10 for those queries. For each: one-sentence positioning.

## Tone of voice
3–5 sentences on style (formal/casual, technical depth, emotional register), with 2 quote examples from their site.

## Trust signals observed
Author bylines, reviewed-by, case studies, client logos, certifications, schema markup.

## Sources
List every URL visited, with date accessed.

Output format: plain markdown. No tables unless explicitly useful. No emoji.
```

### T2 — Competitor profile (per T1-конкурент из COMPETITORS.md)

```
Build a competitor profile for {competitor.com}. Produce markdown with H2 sections matching RULE-COMPETITOR-ANALYSIS.md "Per-competitor profile" template:

## {competitor.com} — T1

**Type / Geography / Languages:** ...
**Pages clustered with us:** (ask me — I'll provide)
**Top ranking pages:** find their top-3 traffic pages (use Ahrefs-like signals if search results suggest).
For each ranking page: URL, rank they hold for what keyword, word count, H2 count, unique observation.

## Content patterns
Word count avg, FAQ presence, author byline, outbound auth-links count, schema types, image style.

## Commercial / messaging
UVP, pricing transparency, lead capture, trust signals.

## Strengths (for us to learn from)
3–5 bullets.

## Weaknesses (for us to exploit)
3–5 bullets.

## Sources
Every URL with date.
```

### T3 — Topic / domain discovery (новая ниша, нет kb coverage)

```
Deep research topic: {topic, e.g., "legal status of tokenized securities in Switzerland 2026"}.

Goal: collect authoritative, current facts I'll use as the base layer for future client pages.

Return markdown with:

## Canonical definition
## Governing regulators + specific acts/articles
## Timeline (key events, 3–5 last years)
## Current requirements / thresholds / forms
## Recent changes (last 12 months) with dated sources
## Open questions / grey areas
## Sources
All URLs, preferring tier-1 (regulator, legislation portal) > tier-2 (industry association) > tier-3 (practitioner firms). Never cite competitors as source.
```

---

## ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ

| Rule | Связь |
|---|---|
| [RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md) | DeerFlow output → `knowledge-base/raw/` → olw → wiki. Зеркальные инструменты. |
| [RULE-PAGE-CREATION-PIPELINE §Шаг 1](RULE-PAGE-CREATION-PIPELINE.md) | Для новых тем DeerFlow ускоряет первоначальный сбор. Prime-sources всё равно нужны через WebFetch для цитируемости. |
| [RULE-COMPETITOR-ANALYSIS](RULE-COMPETITOR-ANALYSIS.md) | T1-профили можно драфтить через DeerFlow template T2. Финальная верификация вручную (SERP-evidence, differentiation map). |
| [RULE-SERP-DRIVEN-CONTENT](RULE-SERP-DRIVEN-CONTENT.md) | **Не заменяет** DataForSEO SERP API. Rankings, volumes, CPC — только через DataForSEO. |
| [RULE-AUTHORITY-SOURCES](RULE-AUTHORITY-SOURCES.md) | Источники из DeerFlow отчёта должны проходить 4-tier vetting перед использованием как outbound. |
| [RULE-KEYWORD-CLUSTERING](RULE-KEYWORD-CLUSTERING.md) | DeerFlow может подсказать раздельный язык ниши (термины-синонимы), но не заменяет SERP-overlap clustering. |
| [RULE-CLAUDE-MD](RULE-CLAUDE-MD.md) | CLAUDE.md проектов может ссылаться на абсолютный путь DeerFlow для активации deep-research по brief. |

---

## ЧТО DEEP RESEARCH НЕ ДЕЛАЕТ

- **Не заменяет DataForSEO** — rankings, SV, CPC нужны точные, из API.
- **Не заменяет Ahrefs/Semrush** — backlinks, DR, referring domains — отдельные инструменты/MCP.
- **Не заменяет первоисточники** — для цитируемости (EEAT, outbound auth-links) нужен WebFetch конкретного закона/регуляции.
- **Не заменяет human review** отчёта перед использованием в клиентском контенте. Агент может "галлюцинировать" — всегда проверять критичные факты.
- **Не заменяет шаги 2–4** [RULE-PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md) — он только research-фаза.
- **Не заменяет shared wiki** — wiki это наш compounding-ресурс домена, DeerFlow это single-shot web-research. Выход DeerFlow должен попасть в raw/ → wiki/, чтобы превратиться в compounding-ресурс.

---

## SECURITY / ОГРАНИЧЕНИЯ

0. **Firecrawl budget:** лимит **3000 credits/мес**, целевой расход **≤ 2500** (буфер 500 на ретраи). Перед batch-scraping оценивать бюджет. Мониторить на https://firecrawl.dev. Один простой scrape ≈ 1 credit, deep-crawl/JS-rendered — до 5-10. Для точечных URL предпочитать прямой `WebFetch` вместо Firecrawl через агента.
1. **API keys хранятся только в `deer-flow-main/.env`.** Никогда не копировать в проекты. `.env` в .gitignore.
2. **Для NDA-клиентов** — не отправлять их внутренние документы в DeerFlow (он делает web calls, возможны leaks). Использовать только публично-доступный контент клиента.
3. **Sandbox mode** (исполнение кода) — держать выключенным по умолчанию. Включать только для конкретной задачи, выключать после.
4. **Thread IDs** — включать slug проекта + дату в `thread_id` (`"project-{slug}-research-{YYYY-MM-DD}"`), чтобы можно было отследить в логах.
5. **Concurrent sessions** — DeerFlow в dev-режиме рассчитан на 1 developer / light load. Не запускать параллельно 5+ research-запросов на этой же машине.
6. Railway из GitHub README: "Improper Deployment May Introduce Security Risks" — не выставлять порт 2026/8001 на публичный IP без auth.

---

## QUICK REFERENCE

| Действие | Команда |
|---|---|
| CD в source | `cd "~/seomachine/deer-flow-main"` |
| Setup wizard | `make setup` |
| Docker init | `make docker-init` |
| Start (Docker dev) | `make docker-start` |
| Start (Local dev) | `make dev` |
| Stop | `make docker-stop` ИЛИ `make stop` |
| Doctor | `make doctor` |
| Health | `curl -s http://localhost:2026/health` → `{"status":"ok"}` (**правильный endpoint**; `/api/health` = 404) |
| UI | http://localhost:2026 |
| Gateway API docs | http://localhost:2026/api/docs (FastAPI Swagger) |
| Logs | `make logs` ИЛИ `docker compose logs -f` |
| Install.md (для агента) | `~/seomachine/deer-flow-main\Install.md` |

---

## FAQ

**Q: Почему не положить DeerFlow внутрь каждого проекта?**
A: Это сервис, привязан к портам 2026/8001 — только один инстанс на машине. После `make install` папка ≈ 1.5 GB (node_modules + Python venv). Копировать каждый раз = гигабайты диска на дубликаты одного state. Как и `knowledge-base/` — shared resource.

**Q: Как Claude в проекте узнаёт что DeerFlow сервис поднят?**
A: Health check перед вызовом: `curl -s http://localhost:2026/health` (НЕ `/api/health` — возвращает 404). Если не отвечает — запускает `bash scripts/docker.sh start` из source-dir самостоятельно.

**Q: Что если сервис упал посреди работы?**
A: `make docker-start` / `make dev` поднимает заново. Thread-IDs сохраняются в persistent storage (зависит от config), можно продолжить сессию. Для критичной работы — сохранять промежуточные ответы в `raw/` сразу.

**Q: Ollama у нас уже крутится для olw — можно использовать её же модели?**
A: Да. В `config.yaml` DeerFlow добавить модель с `base_url: http://localhost:11434/v1` (OpenAI-compatible endpoint Ollama). `qwen2.5:14b` уже скачан — можно использовать. Тогда не нужен облачный API-ключ для LLM (только для web-search).

**Q: Что заменяет DeerFlow?**
A: Точно НЕ olw (разные задачи). Частично — ручной WebFetch + синтез, когда нужно исследовать незнакомый домен/нишу. Ручной competitor scrape из [RULE-COMPETITOR-ANALYSIS](RULE-COMPETITOR-ANALYSIS.md) — DeerFlow драфтит, ты верифицируешь.

---

## KNOWN BUGS AND WORKAROUNDS

These are **mandatory** workarounds for the current DeerFlow dev-mode install. Without them, batch SEO research (`lead_agent` on 20+ pages) fails at ~50%.

### Bug 1 — `/api/memory` cross-run leak

**Symptom:** lead_agent's second run ignores the new prompt and continues the previous task — writes the wrong content brief, fetches URLs from the old topic.

**Root cause:** the built-in memory endpoint (`GET /api/memory`) stores `user.workContext`, `user.topOfMind`, `history.recentMonths` between runs. Even in stateless `/api/langgraph/runs/wait` calls (no thread_id reused), the agent reads global memory as "background context" and treats a fresh prompt as continuation.

**Fix — mandatory before EVERY call:**
```bash
curl -s -X DELETE http://localhost:2026/api/memory
# expect HTTP 200 and all summary fields = ""
```

Skipping this is the single biggest cause of bad outputs.

### Bug 2 — recursion loop on broad/hub queries

**Symptom:** `{"__error__":{"error":"GraphRecursionError","message":"Recursion limit of N reached..."}}` — the agent makes 25/100/150 planning steps without ever emitting a final AI message.

**Root cause:** lead_agent's stop-condition is "I have collected enough representative sources." For a narrow commercial query the top-10 SERP is homogeneous — agent stops after 3–5 fetches. For a broad/hub query the top-10 is heterogeneous (gov + news + directories + industry mix) — the heuristic never fires.

**Observed failure patterns:** hub pages, 1–2 word queries, generic broad queries, specialised-niche queries with diverse SERP.

**Fix — prescribed-peer strategy:** instead of "find top-10 SERP and scrape top-3", pass the agent a list of 3–5 peer domains and instruct "pick 3 URLs whose topic fits best, fetch them, report". Removes SERP discovery entirely. See `templates/deep-research-subagent-prompt.md` (v1 open-SERP) vs `scripts/deep-research/stage-a-run-v2.sh` (v2 prescribed).

**V1 vs V2 observed performance** (18-page batch):
- V1 open-SERP: ~39% success rate.
- V2 prescribed-peer on failed pages: ~100% success rate.

### Bug 3 — parallel overload in dev-mode

**Symptom:** 3+ concurrent `runs/wait` calls → at least one hangs with HTTP 200 header but empty body for 900 s (curl timeout hit).

**Root cause:** dev-mode Docker Compose is a single langgraph worker — it serialises but under scrape-heavy load it drops late connections.

**Fix:** run subagents strictly sequentially. The RULE-DEEP-RESEARCH warning "не 5+ параллельно" is too lenient for scrape-heavy; even 2–3 concurrent causes issues. Use `scripts/deep-research/stage-a-batch*.sh` (sequential by design).

### Bug 4 — curl timeout without output loss

**Symptom:** curl `-m 900` returns early (400–900 s) with empty or recursion-error body; the agent did NOT finish on the wire.

**Good news:** agent writes via `write_file` tool to its workspace **during** the run (not at the end). Even if the client connection drops, the file is on disk.

**Fix — workspace recovery:**
```bash
NEWEST=$(docker exec deer-flow-langgraph sh -c 'ls -t /app/backend/.deer-flow/threads/ | head -1')
NEWEST_FILE=$(docker exec deer-flow-langgraph sh -c "ls /app/backend/.deer-flow/threads/${NEWEST}/user-data/outputs/ | head -1")
docker cp "deer-flow-langgraph:/app/backend/.deer-flow/threads/${NEWEST}/user-data/outputs/${NEWEST_FILE}" "/tmp/${NEWEST_FILE}"
```

The `stage-a-run*.sh` scripts handle this automatically (mtime-filtered so they never grab a thread from an earlier unrelated run).

### Bug 5 — `/tmp` path divergence between Git-Bash and Python-for-Windows

**Symptom:** bash `ls /tmp/df-*.json` shows the file; Python `open('/tmp/df-*.json')` raises FileNotFoundError.

**Root cause:** Git-Bash mounts `/tmp` → `C:\Users\<user>\AppData\Local\Temp`, but Python-for-Windows interprets `/tmp` literally (not mapped).

**Fix:** scripts use hard-coded Windows path `/tmp/deerflow/` which both shells resolve identically. Edit the `TEMP_DIR_FWD=` line at the top of `stage-a-run*.sh` when moving to a different user / studio.

---

## BATCH SEO RESEARCH — READY-TO-USE RECIPE (2026-04-24+)

For any new project that needs deep-research docs for N SEO pages, use the pipeline in `scripts/deep-research/` (shipped with this universal-rules-pbn folder):

### One-time per project
1. Fill `templates/subagent-context-template.md` → save as `research/_subagent-context.md` in the project.
2. Ensure every page has a v1 brief at `research/briefs/<slug>.md` with a `**Primary:**` marker (the manifest script parses this).
3. Ensure `research/facts-<jurisdiction>.md` exists (consolidated numeric source pack).

### Each batch
```bash
# From project root
python3 scripts/stage-a-manifest.py > /tmp/briefs-manifest.tsv
python3 scripts/stage-a-meta-pages.py   # meta pages (brand/legal) without DeerFlow

# v1 attempt on all non-meta pages
cat /tmp/briefs-manifest.tsv | bash scripts/stage-a-batch.sh slug1 slug2 slug3 ...

# Collect failed (rc=3) slugs from stage-a-batch.log
# v2 retry
cat /tmp/briefs-manifest.tsv | bash scripts/stage-a-batch-v2.sh failed_slug1 failed_slug2 ...
```

Expected result: 100% coverage after v1+v2. Typical runtime: 5–10 min per page sequential. 25-page batch ≈ 2–3 h wall-clock.

### Full file inventory shipped in this universal-rules-pbn

```
scripts/deep-research/
├── README.md               # pipeline overview + recipe
├── stage-a-manifest.py     # builds TSV from research/briefs/
├── stage-a-run.sh          # single page, v1 open-SERP prompt
├── stage-a-run-v2.sh       # single page, v2 prescribed-peer prompt
├── stage-a-batch.sh        # sequential orchestrator (v1)
├── stage-a-batch-v2.sh     # sequential orchestrator (v2)
└── stage-a-meta-pages.py   # brand/legal pages without DeerFlow

templates/
├── deep-research-subagent-prompt.md     # Stage A prompt template
├── structure-subagent-prompt.md          # Stage B prompt template (for structures)
└── subagent-context-template.md          # per-project context pack skeleton
```

---

*Правило обязательное для применения при запросах deep-research. Статус установки проверяется перед каждым использованием.*
