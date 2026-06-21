# RULE: Paperclip — оркестрация AI-компаний

**Что это:** open-source self-hosted платформа (Node.js + React), которая управляет командой AI-агентов как сотрудниками компании — org charts, тикеты, бюджеты, heartbeats, governance. Не chatbot, не agent-framework. Поверх существующих агентов (Claude Code, DeerFlow, Codex, Cursor).

**Source (shared, вне universal-rules-pbn):** `~/seomachine/universal-rules-pbn/paperclip-master\`

**Зачем в SEO-бизнесе:**
- Multi-client setup: каждый клиент = "company" в Paperclip, изолированные данные, свои бюджеты
- Recurring jobs: daily rankings check, weekly content audit через heartbeats
- Cost control: per-agent monthly budgets — защита от runaway token-loops
- Координация: Paperclip планирует → DeerFlow исполняет research → Claude Code пишет код → всё в одном org-chart

---

## СТАТУС УСТАНОВКИ

**На 2026-04-22 — НЕ УСТАНОВЛЕН.** Только source лежит по пути выше.

Установка отложена до момента когда появится реальная потребность (5+ активных клиентов ИЛИ много повторяющихся daily-tasks). До этого текущий workflow (Claude Code + DeerFlow + ручной оркестр) достаточен.

**Когда пользователь скажет "установи paperclip" / "настрой оркестратор":**

```bash
cd "~/seomachine/universal-rules-pbn/paperclip-master"
pnpm install          # ~300 MB deps, 3-5 мин
pnpm dev              # поднимет API+UI на http://localhost:3100
                      # embedded PGlite создаётся автоматически
```

Или через npx-onboarder (рекомендован авторами):
```bash
npx paperclipai onboard --yes
```

Требования: Node.js 20+, pnpm 9.15+.

**После запуска:**
- UI: `http://localhost:3100`
- Health: `curl http://localhost:3100/api/health`
- Companies API: `curl http://localhost:3100/api/companies`
- Обновить этот блок статуса + memory (`paperclip_integration.md`).

---

## КОГДА ИСПОЛЬЗОВАТЬ (vs другие инструменты)

| Задача | Инструмент |
|---|---|
| "Запусти research для нового клиента" | **DeerFlow напрямую** (см. [RULE-DEEP-RESEARCH](RULE-DEEP-RESEARCH.md)) — Paperclip не нужен для one-shot research |
| "Каждый день в 9:00 проверяй rankings по 50 keywords у client X и шли мне отчёт" | **Paperclip** (heartbeat + scheduled routine) |
| "У меня 5 клиентов и теряю фокус — что где горит" | **Paperclip** (tickets + company isolation) |
| "Следи чтобы агенты не сожгли $100 API/мес" | **Paperclip** (per-agent budgets) |
| Одиночная задача из Claude Code сессии | **Claude Code напрямую** — Paperclip это overkill |
| Deep-research одного домена | **DeerFlow напрямую** |

**Правило:** Paperclip = orchestration layer. Используй когда **координация** становится дороже **исполнения**. Для solo-пользователя с 1-2 клиентами — избыточно.

---

## КАК ВЫЗЫВАТЬ ИЗ ЛЮБОГО ПРОЕКТА

`universal-rules-pbn/` копируется в каждый проект, но сам Paperclip — shared сервис (как DeerFlow). Из любого cwd:

```bash
# Health check (всегда первым)
curl -s http://localhost:3100/api/health

# List companies
curl -s http://localhost:3100/api/companies
```

Если сервис не отвечает:
1. `docker ps` (если Paperclip в Docker) или `ps aux | grep paperclip` (если `pnpm dev`)
2. Если мёртв — попросить пользователя поднять: `cd seomachine/universal-rules-pbn/paperclip-master && pnpm dev`

---

## ИНТЕГРАЦИЯ С DEERFLOW И KNOWLEDGE-BASE

Связка:
1. **Paperclip** (планирование) → создаёт ticket "исследуй клиента X"
2. **DeerFlow employee** (исполнитель) → принимает ticket → `POST /api/chat` с T1/T2/T3 prompt
3. **knowledge-base/raw/client-X/** → получает markdown-отчёт
4. **olw run** → индексирует в shared wiki
5. **Claude Code** → пишет контент на основе wiki в конкретном клиентском репо

Это схема на будущее — реализовать при установке.

---

## РИСКИ / ОГРАНИЧЕНИЯ

- **Node.js deps**: 300 MB, медленный `pnpm install` на первый раз
- **Embedded PGlite** пишет в `data/pglite/` внутри source-dir — не коммитить
- **Telemetry включён по умолчанию.** Отключить: `export PAPERCLIP_TELEMETRY_DISABLED=1` ИЛИ `telemetry.enabled: false` в конфиге
- **Auth mode**: `--bind lan` / `--bind tailnet` для не-loopback — не выставлять наружу без auth
- **Port conflict**: занимает `:3100` — проверить что не конфликтует с другими сервисами

---

## СВЯЗАННЫЕ ПРАВИЛА

- [RULE-DEEP-RESEARCH.md](RULE-DEEP-RESEARCH.md) — DeerFlow как "research employee" под Paperclip
- [RULE-KNOWLEDGE-BASE.md](RULE-KNOWLEDGE-BASE.md) — knowledge pipeline для всех компаний

---

*Правило применяется только если пользователь явно ссылается на Paperclip или запрашивает orchestration/scheduled tasks/multi-client budgeting. До установки — fallback на прямые вызовы DeerFlow и ручное ведение клиентов.*
