# 01. Подготовка компьютера

Этот файл описывает, что нужно установить на рабочем Windows-компьютере **с нуля**, чтобы вы могли начать работать. Если у вас уже стоит часть пунктов — пропустите их.

Поддерживаемая ОС: **Windows 10 / 11 x64** (другие ОС возможны, но скрипты настроены под Windows, пути и команды ниже — для Windows).

Время на полную установку — 1–3 часа, большую часть занимают загрузки.

---

## 1. Аккаунты, которые нужны

Перед установкой софта заведите или получите доступ к этим сервисам. Без них работать нельзя.

| Сервис | Зачем | Как получить |
|---|---|---|
| **GitHub** | Хранение кода, CI/CD через Actions | https://github.com/signup — создайте личный аккаунт + договоритесь со студией, чтобы вас добавили в организацию студии с правами на создание приватных репозиториев |
| **Cloudflare** | Hosting (CF Pages), DNS, Email Routing | https://dash.cloudflare.com/sign-up — личный аккаунт. В проектах клиента используется **аккаунт клиента**, не ваш — студия выдаст токен |
| **Anthropic API / Claude Pro** | Для Claude Code. Нужна подписка Claude Max или ключ API | https://claude.ai — регистрация, потом оплата плана |
| **Google аккаунт** | Для DataForSEO dashboard, Google Search Console при работе с готовым сайтом | https://accounts.google.com |
| **Resend** | Транзакционные письма (формы обратной связи) | https://resend.com/signup — при работе над конкретным проектом студия выдаст API ключ проекта |
| **Telegram** | Получение заявок с форм | https://telegram.org — просто аккаунт; студия настроит бота под проект |
| **DataForSEO** (опционально) | SERP-data, keyword research | https://dataforseo.com — студия выдаст общий login/password |

---

## 2. Софт для установки

### 2.1. Git для Windows — обязательно

1. Скачать: https://git-scm.com/download/win
2. Установить с дефолтными настройками, **КРОМЕ**:
   - "Default editor used by Git" → выбрать Notepad++ или VS Code (не Vim).
   - "Adjusting the name of the initial branch" → выбрать **"Override the default branch name"** и вписать `main`.
   - "Configure line ending conversions" → **"Checkout Windows-style, commit Unix-style"** (autocrlf=true).
3. После установки открыть Git Bash и настроить:
   ```bash
   git config --global user.name "Ваше Имя"
   git config --global user.email "your.email@example.com"
   git config --global init.defaultBranch main
   git config --global core.autocrlf true
   git config --global core.longpaths true
   ```
   Последний пункт (`core.longpaths`) критичен на Windows — без него `git add` падает на длинных путях (см. [10-troubleshooting.md](10-troubleshooting.md)).

### 2.2. Node.js LTS — обязательно

1. Скачать LTS-версию (не "Current"): https://nodejs.org/en/download/
2. Ставить с галочкой "Automatically install the necessary tools" (установит Chocolatey + инструменты сборки).
3. Проверить в новом терминале:
   ```bash
   node --version    # должно быть v20.x.x или выше
   npm --version     # 10.x.x или выше
   ```

### 2.3. Python 3.11+ — обязательно

1. Скачать: https://www.python.org/downloads/windows/
2. **На первом экране обязательно поставить галочку "Add python.exe to PATH"**.
3. Выбрать Customize → включить pip, py launcher, Tcl/Tk.
4. Install.
5. Проверить:
   ```bash
   python --version   # 3.11.x или выше
   pip --version
   ```

### 2.4. GitHub CLI (gh) — обязательно

1. Скачать MSI: https://github.com/cli/cli/releases/latest (файл `gh_*_windows_amd64.msi`).
2. Установить.
3. Авторизоваться:
   ```bash
   gh auth login
   ```
   Выбрать: GitHub.com → HTTPS → Login with web browser → скопировать код → вставить в браузере.
4. Проверить: `gh auth status`.

### 2.5. Cloudflare Wrangler — устанавливается глобально через npm

```bash
npm install -g wrangler
wrangler --version
```

Авторизация происходит через env-переменные `CLOUDFLARE_API_TOKEN` и `CLOUDFLARE_ACCOUNT_ID`, которые выдаст студия под каждый проект. Не запускайте `wrangler login` — в наших проектах это не используется.

### 2.6. Docker Desktop — обязательно

Нужен для DeerFlow (локальный research-сервис).

1. Скачать: https://www.docker.com/products/docker-desktop/
2. Установить, **включить WSL 2 backend** (если спросит).
3. Запустить Docker Desktop, подождать, пока в трее "кит" станет зелёным.
4. Проверить:
   ```bash
   docker --version
   docker ps
   ```

### 2.7. VS Code (редактор кода) — рекомендуется

1. https://code.visualstudio.com/
2. Установить расширения:
   - `ms-vscode.vscode-typescript-next` (TS/JS)
   - `yzhang.markdown-all-in-one` (Markdown редактирование)
   - `bierner.markdown-mermaid` (рендер Mermaid диаграмм прямо в preview)
   - `astro-build.astro-vscode` (если будете делать Astro-проекты)
   - `dbaeumer.vscode-eslint` (линтер)
   - `EditorConfig.EditorConfig`

### 2.8. Claude Code (главный инструмент)

1. Документация: https://docs.anthropic.com/en/docs/claude-code
2. Установка:
   ```bash
   npm install -g @anthropic-ai/claude-code
   ```
3. Первый запуск:
   ```bash
   cd C:\путь\к\любой\папке
   claude
   ```
4. Авторизоваться через браузер (подписка Claude Max или ключ API).
5. Проверить, что плагин Superpowers установлен (см. следующий шаг).

### 2.9. Superpowers plugin (обязательно)

Это **14 скиллов дисциплины** от obra (Jesse Vincent), которые превращают Claude Code из "code-writer" в дисциплинированного инженера.

Установка **внутри сессии Claude Code**:
```
/plugin install superpowers@claude-plugins-official
```

Проверка: начните новую сессию, напишите "давай начнём новый проект" — Claude должен автоматически активировать скилл `superpowers:brainstorming`.

Официальный сайт: https://claude.com/plugins/superpowers

### 2.10. Ollama (опционально — для локальной LLM и olw)

Нужен, если будете работать с базой знаний `olw` в офлайн-режиме.

1. Скачать: https://ollama.com/download/windows
2. Установить.
3. Загрузить модели (~19 GB):
   ```bash
   ollama pull gemma3:4b
   ollama pull qwen2.5:14b
   ```
4. Проверить: `ollama list` — должны быть 2 модели.

**Альтернатива Ollama:** использовать облачный API Groq (бесплатный tier). Тогда Ollama не нужен, но нужен ключ Groq. См. [08-knowledge-base.md](08-knowledge-base.md).

### 2.11. `olw` (obsidian-llm-wiki)

```bash
pip install obsidian-llm-wiki
```

Проверить:
```bash
olw --version
```

Если команда `olw` не находится, путь к ней:
```
~/.local/bin/olw
```

Добавьте эту папку в PATH через System Properties → Environment Variables → Path → Edit → New.

### 2.12. jq, curl — обычно уже есть

Проверить в Git Bash:
```bash
jq --version
curl --version
```

Если `jq` нет — скачать: https://jqlang.github.io/jq/download/ — переименовать exe в `jq.exe` и положить в `C:\Program Files\Git\usr\bin\`.

### 2.13. Browser MCP (для ai-website-cloner)

Чтобы клонер конкурентов работал, Claude Code нужен доступ к браузеру. Варианты:

**Вариант A — Playwright MCP (рекомендуется):**
```bash
npm install -g @modelcontextprotocol/server-playwright
```
Затем добавить в `C:\Users\<user>\.claude\config.json`:
```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-playwright"]
    }
  }
}
```

**Вариант B — `claude --chrome`:** запускать Claude Code с флагом `--chrome` (если сборка поддерживает).

**Вариант C — Puppeteer MCP:** `npm install -g @modelcontextprotocol/server-puppeteer` и аналогичный блок в config.

После установки проверить в сессии Claude Code — в списке доступных tools должны появиться `mcp__playwright*` или `mcp__chrome*` или `mcp__puppeteer*`.

---

## 3. Расположение рабочей папки

Критично: **все проекты лежат внутри одной папки `seomachine\`**. Путь у всех сотрудников студии одинаковый:

```
C:\Users\<имя-пользователя>\.claude\seomachine\
```

Внутри этой папки:

```
seomachine\
├── universal-rules-pbn\      ← canonical правила, не копируются в проекты
├── knowledge-base\       ← общая wiki, один на всю студию
├── deer-flow-main\       ← DeerFlow source, одна копия
├── ai-website-cloner\    ← template клонера, одна копия
├── awesome-design-md\    ← 66+ inspiration DESIGN.md
├── paperclip-master\     ← source оркестратора (не установлен по умолчанию)
├── obsidian-llm-wiki-local-master\  ← source olw
└── <client-project-1>\   ← папки клиентских проектов
    <client-project-2>\
    <client-project-3>\
```

Публичная редакция комплекта правил ставится через `git clone` (без архива от студии). В Git Bash:

```bash
git clone https://github.com/takedown-desing/universal-rules-for-pbn.git ~/seomachine/universal-rules-pbn
bash ~/seomachine/universal-rules-pbn/scripts/install-skills.sh
```

`install-skills.sh` создаёт симлинки `~/.claude/skills/* → universal-rules-pbn/skills/*` — все скиллы (`/collect-queries`, `/seo-audit` и др.) становятся доступны во всех проектах. Внешние инструменты (`knowledge-base`, `deer-flow-main`, `paperclip-master`) в публичную редакцию **не входят** и ставятся отдельно при необходимости.

**Почему именно такой путь?** Потому что все правила и скрипты ссылаются на absolute path с этим корнем. Если сменить путь, всё сломается (пути в `@imports` CLAUDE.md, пути в скриптах DeerFlow pipeline, пути в wiki.toml). Не меняйте.

Подробнее о том, что лежит в каждой папке — [02-folder-structure.md](02-folder-structure.md).

---

## 4. Проверка, что всё работает

После установки выполните в Git Bash один за другим:

```bash
git --version
node --version
npm --version
python --version
pip --version
gh auth status
wrangler --version
docker --version
claude --version
olw --version
ollama --version            # если устанавливали
```

Каждая команда должна вернуть версию без ошибок.

---

## 5. Запуск DeerFlow (первый раз)

После установки Docker Desktop поднимите DeerFlow (локальный research-сервис):

```bash
cd "C:\Users\{user}\.claude\seomachine\deer-flow-main"
make docker-start
```

Первый запуск займёт 5–10 минут (build images). После успешного старта:

```bash
curl http://localhost:2026/api/health
# ожидаем: {"status":"ok"}
```

UI доступен на http://localhost:2026.

Остановка: `make docker-stop`.

Подробнее — [08-knowledge-base.md](08-knowledge-base.md) и `RULE-DEEP-RESEARCH.md`.

---

## 6. Env-переменные

Никогда не кладите ключи в git. Они живут в `.env` (gitignored) внутри каждого клиентского проекта. Типовой `.env`:

```
CLOUDFLARE_API_TOKEN=<токен-этого-проекта>
CLOUDFLARE_ACCOUNT_ID=<id-клиентского-аккаунта>
GITHUB_TOKEN=<fine-grained-PAT>
RESEND_API_KEY=<ключ-от-студии-под-проект>
TELEGRAM_BOT_TOKEN=<токен-бота-проекта>
TELEGRAM_CHAT_ID=<id-чата-куда-падают-заявки>
TURNSTILE_SITE_KEY=<cloudflare-turnstile>
TURNSTILE_SECRET_KEY=<cloudflare-turnstile-server>
DATAFORSEO_LOGIN=<общий-студийный>
DATAFORSEO_PASSWORD=<общий-студийный>
```

Каждый проект получает **свои** токены и `Cloudflare API Token`. Никогда не переиспользуйте токены между клиентами.

---

## 7. Что делать, если что-то не встало

Типовые проблемы и фиксы — [10-troubleshooting.md](10-troubleshooting.md).

Если проблема не описана — спросите ментора.

---

Переход дальше: [02-folder-structure.md](02-folder-structure.md) — карта папок и что где лежит.
