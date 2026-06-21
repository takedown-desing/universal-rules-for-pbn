# Инструкция: Подготовка сайта к работе с AI-агентами (Agent Readiness)

> Эта инструкция является частью процесса полноценного запуска сайта с нуля.
> Выполняется **после** базовой технической настройки сайта: домен подключён, SSL настроен, CMS/движок работает, robots.txt и sitemap.xml уже созданы.

---

## Зачем это нужно

Веб меняется: теперь сайты должны уметь «разговаривать» не только с браузерами и поисковыми роботами, но и с AI-агентами (Claude Code, Cursor, ChatGPT, OpenCode и др.). Агенты читают контент, выполняют задачи и даже совершают покупки — без участия человека. Если сайт не подготовлен, агенты либо не найдут нужный контент, либо потратят в разы больше токенов на его обработку.

Проверить готовность сайта: **[isitagentready.com](https://isitagentready.com)**

---

## Блок 1: Discoverability (Обнаруживаемость)

Агент должен уметь найти структуру сайта до того, как начнёт его читать.

### 1.1 robots.txt
- Файл **уже должен существовать** (базовая настройка), но проверь: он написан для поисковых роботов или для AI-агентов?
- Добавь ссылку на sitemap внутри robots.txt, если её нет:
  ```
  Sitemap: https://example.com/sitemap.xml
  ```
- Для каждого AI-бота, которого хочешь явно разрешить или заблокировать, добавь отдельный блок `User-agent`.

### 1.2 sitemap.xml
- Убедись, что sitemap актуален и перечисляет все важные страницы.
- Укажи путь к sitemap в robots.txt.

### 1.3 Link Headers (RFC 8288)
- Добавь HTTP-заголовок `Link` на главной странице, указывающий на API-каталог или другие машиночитаемые ресурсы:
  ```
  Link: </.well-known/api-catalog>; rel="api-catalog"
  ```
- Это позволяет агентам находить ресурсы без парсинга HTML.

---

## Блок 2: Content (Доступность контента)

Агент должен получать контент в удобном формате с минимальными токенами.

### 2.1 Markdown content negotiation
- Настрой сервер так, чтобы при запросе с заголовком `Accept: text/markdown` он возвращал Markdown-версию страницы вместо HTML.
- Это снижает расход токенов **до 80%** по сравнению с HTML.
- Пример реализации (Cloudflare Rules):
  - URL Rewrite Rule: запросы `*/index.md` → переписать путь, убрав `/index.md`
  - Request Header Transform Rule: для этих запросов автоматически добавлять `Accept: text/markdown`
- Итог: любая страница доступна как Markdown через `https://example.com/page/index.md`

### 2.2 llms.txt (опционально, но рекомендуется)
- Создай файл `/llms.txt` в корне сайта — это «путеводитель» по сайту для LLM.
- Структура:
  ```
  # Название сайта
  > Краткое описание того, что здесь находится.
  
  ## Раздел 1
  - [Страница 1](https://example.com/page1.md)
  - [Страница 2](https://example.com/page2.md)
  
  ## Раздел 2
  - [Changelog](https://example.com/changelog.md)
  ```
- **Важно для крупных сайтов:** не вали всё в один файл — создай отдельный `llms.txt` для каждого раздела верхнего уровня. Корневой `llms.txt` пусть ссылается на разделы.
- Ссылки в `llms.txt` должны указывать на `.md`-версии страниц, а не на HTML.
- Исключи из `llms.txt` страницы-каталоги без содержательного контента (списки ссылок и т.п.).

---

## Блок 3: Bot Access Control (Управление доступом ботов)

Ты должен явно указать, что AI-агентам разрешено делать с твоим контентом.

### 3.1 AI bot rules в robots.txt
- Добавь явные правила для AI-краулеров (GPTBot, ClaudeBot, Googlebot-Extended и др.):
  ```
  User-agent: GPTBot
  Allow: /
  
  User-agent: ClaudeBot
  Allow: /
  ```
- Или заблокируй тех, кому не доверяешь:
  ```
  User-agent: GPTBot
  Disallow: /
  ```

### 3.2 Content Signals (contentsignals.org)
- Добавь директиву `Content-Signal` в robots.txt, чтобы точно указать, что AI может делать с контентом:
  ```
  User-agent: *
  Content-Signal: ai-train=no, search=yes, ai-input=yes
  ```
- Три параметра:
  - `ai-train` — можно ли использовать контент для обучения моделей
  - `ai-input` — можно ли использовать как входные данные для инференса
  - `search` — появляться ли в результатах поиска

### 3.3 Web Bot Auth (опционально)
- Нужно только если сайт **сам делает запросы** к другим сайтам от имени ботов.
- Предполагает публикацию публичных ключей по адресу `/.well-known/http-message-signatures-directory`.

---

## Блок 4: Capabilities (Возможности для агентов)

Агент должен знать, какие инструменты и API предоставляет твой сайт.

### 4.1 API Catalog (RFC 9727)
- Если у сайта есть публичный API, создай файл по адресу `/.well-known/api-catalog`.
- Он перечисляет все API, ссылки на документацию, спецификации и статус-эндпоинты.
- Агенты найдут API без необходимости читать документацию вручную.

### 4.2 MCP Server Card (если есть MCP-сервер)
- Создай JSON-файл `/.well-known/mcp/server-card.json`:
  ```json
  {
    "$schema": "https://static.modelcontextprotocol.io/schemas/mcp-server-card/v1.json",
    "version": "1.0",
    "serverInfo": {
      "name": "my-mcp-server",
      "title": "My MCP Server",
      "version": "1.0.0"
    },
    "description": "Описание что умеет сервер",
    "transport": {
      "type": "streamable-http",
      "endpoint": "/mcp"
    },
    "authentication": {
      "required": false
    },
    "tools": [
      {
        "name": "search",
        "title": "Search",
        "description": "Поиск по сайту",
        "inputSchema": {
          "type": "object",
          "properties": {
            "query": { "type": "string" }
          },
          "required": ["query"]
        }
      }
    ]
  }
  ```

### 4.3 Agent Skills (опционально)
- Создай индекс навыков по адресу `/.well-known/agent-skills/index.json`.
- Описывает, что агент умеет делать на этом сайте и где найти инструкции.

### 4.4 OAuth / Авторизация для агентов
- Если сайт требует авторизации, поддержи обнаружение OAuth-сервера (RFC 9728).
- Это позволяет агентам провести пользователя через OAuth-флоу вместо небезопасной передачи сессии браузера.

---

## Блок 5: Проверка и мониторинг

### 5.1 Финальная проверка
- Зайди на **[isitagentready.com](https://isitagentready.com)** и введи URL сайта.
- Инструмент проверит все 4 категории и покажет конкретные проблемы.
- Для каждой проблемы — готовый промпт для AI-агента, который исправит её автоматически.

### 5.2 Мониторинг через Cloudflare
- Если сайт на Cloudflare, используй [URL Scanner](https://radar.cloudflare.com/scan) — там есть вкладка Agent Readiness.
- Cloudflare Radar отслеживает общую статистику принятия стандартов: [radar.cloudflare.com/ai-insights](https://radar.cloudflare.com/ai-insights#adoption-of-ai-agent-standards)

---

## Минимальный чеклист для запуска

| Пункт | Приоритет | Сложность |
|-------|-----------|-----------|
| robots.txt с AI-правилами | Высокий | Низкая |
| sitemap.xml актуален | Высокий | Низкая |
| Content-Signal в robots.txt | Высокий | Низкая |
| Markdown content negotiation | Высокий | Средняя |
| llms.txt в корне | Средний | Низкая |
| Link Headers (RFC 8288) | Средний | Низкая |
| API Catalog (если есть API) | Средний | Средняя |
| MCP Server Card (если есть MCP) | Низкий | Средняя |
| Agent Skills index | Низкий | Средняя |
| OAuth discovery (если нужна авторизация) | Низкий | Высокая |

---

## Полезные ссылки

### Инструменты
- [isitagentready.com](https://isitagentready.com) — проверка готовности сайта к работе с AI-агентами
- [Cloudflare Radar AI Insights](https://radar.cloudflare.com/ai-insights#adoption-of-ai-agent-standards) — статистика принятия стандартов
- [Cloudflare URL Scanner](https://radar.cloudflare.com/scan) — сканирование с вкладкой Agent Readiness

### Стандарты и спецификации
- [robots.txt (RFC 9309)](https://datatracker.ietf.org/doc/html/rfc9309)
- [Sitemaps Protocol](https://www.sitemaps.org/protocol.html)
- [Link Headers (RFC 8288)](https://www.rfc-editor.org/rfc/rfc8288)
- [Content Signals](https://contentsignals.org/)
- [API Catalog (RFC 9727)](https://www.rfc-editor.org/rfc/rfc9727)
- [OAuth Server Discovery (RFC 9728)](https://datatracker.ietf.org/doc/html/rfc9728)
- [OAuth Authorization Server Metadata (RFC 8414)](https://www.rfc-editor.org/rfc/rfc8414)
- [Well-Known URIs (RFC 8615)](https://datatracker.ietf.org/doc/html/rfc8615)
- [MCP Server Card Charter](https://modelcontextprotocol.io/community/server-card/charter)
- [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro)
- [llms.txt](https://llmstxt.org/)
- [Web Bot Auth (IETF Draft)](https://datatracker.ietf.org/doc/draft-meunier-web-bot-auth-architecture/)
- [WebMCP](https://developer.chrome.com/blog/webmcp-epp)

### Коммерческие стандарты для агентов
- [x402 (HTTP 402 Payment Required)](https://www.x402.org/)
- [Universal Commerce Protocol](https://ucp.dev/)
- [Agentic Commerce Protocol](https://www.agenticcommerce.dev/)

### Документация Cloudflare
- [Markdown for Agents](https://blog.cloudflare.com/markdown-for-agents/)
- [AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/)
- [Agent Skills Discovery RFC](https://github.com/cloudflare/agent-skills-discovery-rfc)
- [Cloudflare URL Rewrite Rules](https://developers.cloudflare.com/rules/transform/url-rewrite/)
- [Cloudflare Request Header Transform](https://developers.cloudflare.com/rules/transform/request-header-modification/)
- [Web Bot Auth (Cloudflare Blog)](https://blog.cloudflare.com/web-bot-auth/)
- [Redirects for AI Training](https://blog.cloudflare.com/ai-redirects)
- [Managed OAuth for Access](https://blog.cloudflare.com/managed-oauth-for-access/)

### Open Source
- [afdocs — спека agent-friendly документации](https://github.com/agent-ecosystem/afdocs)
- [Agent Skills](https://agentskills.io/home)

### Исходная статья
- [Introducing the Agent Readiness score (Cloudflare Blog)](https://blog.cloudflare.com/agent-readiness/)
