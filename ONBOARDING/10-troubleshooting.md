# 10. Troubleshooting — известные баги и проверенные фиксы

Каноническое правило — `RULE-COMMON-PITFALLS.md`. Здесь — самое важное в упрощённом виде для нового сотрудника.

Если столкнулись с чем-то, чего нет в этом списке — добавьте запись после решения.

---

## Windows-специфичные

### 1. `git add` падает: "Filename too long"

Симптом:
```
error: open("...long filename..."): Filename too long
fatal: adding files failed
```

Причина: Windows MAX_PATH = 260. Длинные пути в сохранённых HTML-архивах или node_modules вылезают за лимит.

Фикс — выполнить один раз глобально:
```bash
git config --global core.longpaths true
```

Также: **не коммитим браузерные "Save as" архивы** (`*_files/` директории и .html с 200+ символов в имени).

### 2. `git init` создал branch `master`, а GitHub ждёт `main`

Симптом:
```
error: src refspec main does not match any
```

Фикс в этом репо:
```bash
git branch -m master main
git push -u origin main
```

Предотвратить на будущее:
```bash
git config --global init.defaultBranch main
```

### 3. Куча warnings `LF will be replaced by CRLF`

Не падает — это предупреждения. Но скрывают реальные `fatal` ошибки. Проверяйте:
```bash
git add -A 2>&1 | tail -5
git status --short | wc -l
```

Настроить один раз:
```bash
git config --global core.autocrlf true
```

### 4. `/tmp` путь у bash и Python разный

Git Bash: `/tmp` → `C:\Users\<user>\AppData\Local\Temp`.
Python-for-Windows: `/tmp` — буквально (не маппится).

Симптом: `ls /tmp/df-*.json` работает, а `open('/tmp/df-*.json')` из Python — FileNotFoundError.

Фикс: в скриптах использовать **hard-coded Windows path**:
```bash
TEMP_DIR_FWD="C:/Users/{user}/AppData/Local/Temp/deerflow"
```

Оба shell это разруливают одинаково.

---

## Cloudflare

### 5. API token "недостаточно прав"

Симптом: токен создаётся, но `wrangler pages create` или `email-routing` API возвращает "Authorization error".

Причина: токен c только `Account — Cloudflare Pages — Edit` **НЕ может**:
- создавать зоны
- управлять Email Routing Addresses
- менять DNS

Фикс: для **bootstrap** нужен **расширенный токен** с шестью scope (см. [09-deployment.md §Cloudflare Secrets](09-deployment.md#cloudflare-secrets)).

После bootstrap — **ротировать на минимальный** Pages-only токен для CI.

### 6. Custom domain завис в `initializing`

Симптом: Pages custom domain прикреплён, но статус не меняется неделями.

Причина: NS у registrar не указывают на CF nameservers этой зоны, либо зона не `active`.

Правильный порядок (нельзя нарушать):
1. Создать зону в CF.
2. **Прочитать** 2 nameserver, которые CF выдал (уникальны per-zone).
3. **Клиент меняет NS** у своего registrar на эти два значения.
4. Ждать propagation (минуты → 24 часа).
5. Зона `pending` → `active`.
6. Pages custom domain → `active` + TLS.

### 7. `wrangler pages deploy` возвращает "Project not found"

Симптом: деплой сразу падает, "project X does not exist".

Причина: `project-name` в workflow не совпадает с именем в Cloudflare Pages Dashboard.

Фикс: копировать project-name из Dashboard в workflow yml. Имена чувствительны к регистру и дефисам.

### 8. GitHub Actions падает через 30–40 сек без внятной ошибки

Типовые причины:
- Неверный `CLOUDFLARE_API_TOKEN` в Secrets → пересоздать secret
- Secrets от другого проекта → проверить значения
- `project-name` в workflow не существует в CF → выровнять имена
- Неверная ветка — `BRANCH_NAME` в workflow ≠ реальная ветка repo

```bash
gh run list --repo <org>/<repo> --limit 3
gh run view <run-id> --log
```

---

## DeerFlow

### 9. `lead_agent` продолжает старую тему вместо новой (cross-run memory leak)

Симптом: запускаешь новый research про тему B, agent пишет отчёт про тему A (предыдущий run).

Причина: DeerFlow автоматически сохраняет `topOfMind` + `workContext` в global memory между run'ами. Новый запрос воспринимается как продолжение.

Фикс — **обязательно перед КАЖДЫМ call**:
```bash
curl -s -X DELETE http://localhost:2026/api/memory
# ожидаем HTTP 200 + все summary = ""
```

В shared pipeline скриптах (`stage-a-run*.sh`) этот вызов уже встроен.

### 10. Recursion loop на broad queries

Симптом:
```json
{"__error__":{"error":"GraphRecursionError","message":"Recursion limit of 100 reached..."}}
```

Причина: для hub-страниц / 1–2 словных queries SERP top-10 слишком разнородный — агент не может решить, "собрал ли достаточно" и крутится.

Наблюдаемые паттерны:
- hub pages
- 1–2 слова в query
- generic corporate-form queries
- specialised niche с heterogeneous SERP (crypto, family-office)

Фикс — **prescribed-peer strategy** (v2). Вместо "найди top-10 SERP и scrape top-3" — передаём агенту список 3–5 конкретных peer доменов и "возьми 3 URL, которые лучше подходят, scrape, напиши audit".

В shared pipeline — `scripts/deep-research/stage-a-run-v2.sh` использует v2 промт.

Наблюдаемая performance на 18-страничном батче: v1 open-SERP — 7/18 success (39%). v2 prescribed-peer на 11 failed — 11/11 (100%).

### 11. Parallel overload — зависают запросы

Симптом: 3+ concurrent calls к `/api/chat` — один зависает (HTTP 200 header + пустой body ≥900s).

Причина: dev-mode Docker Compose = один langgraph worker, serialise'ет, но под scrape-heavy нагрузкой теряет connections.

Фикс: **строго sequential**. Даже 2–3 concurrent вызывает проблемы. Shared pipeline (`stage-a-batch*.sh`) sequential by design.

### 12. curl упал, но output всё равно есть

Симптом: curl вернул с timeout или пустым body, но вы видите, что agent что-то писал.

**Хорошая новость:** agent пишет в workspace через `write_file` **во время** run'а (не в конце). Файл уже на диске контейнера.

Recovery:
```bash
NEWEST=$(docker exec deer-flow-langgraph sh -c 'ls -t /app/backend/.deer-flow/threads/ | head -1')
NEWEST_FILE=$(docker exec deer-flow-langgraph sh -c "ls /app/backend/.deer-flow/threads/${NEWEST}/user-data/outputs/ | head -1")
docker cp "deer-flow-langgraph:/app/backend/.deer-flow/threads/${NEWEST}/user-data/outputs/${NEWEST_FILE}" "/tmp/${NEWEST_FILE}"
```

Shared pipeline скрипты делают это автоматически (с mtime-filter, чтобы не прихватить файл из предыдущего run'а).

### 13. DeerFlow не поднялся после reboot

```bash
cd "C:\Users\{user}\.claude\seomachine\deer-flow-main"
docker ps --filter name=deer-flow-    # должны быть 4 контейнера Up
make docker-start
curl http://localhost:2026/api/health # {"status":"ok"}
```

Если Docker Desktop не запущен — открыть из меню Пуск, ждать зелёного кита в трее.

---

## Таблицы не помещаются на мобильных

### 14. Данные-таблица overflow'ит viewport на tablet

Симптом: на 768–1024px `.data-table` вылезает за `.wrap`, page получает horizontal scroll.

Причина: один из двух сценариев:
1. Нет wrapper'а вообще.
2. Есть wrapper с `overflow-x: auto`, но у таблицы нет `min-width` — она сжимается, скролл не триггерится, колонки становятся нечитаемыми.

**Правило (в каждом проекте):**
```html
<div class="table-scroll">
  <table class="data-table">...</table>
</div>
```

CSS в `components.css` — универсальный baseline:
```css
.table-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.data-table {
  width: 100%;
  min-width: 640px;    /* КЛЮЧЕВОЕ — без этого таблица не триггерит скролл */
  /* ... */
}
```

Автоматизация: `scripts/wrap-tables.js` — idempotent скрипт, оборачивает все `<table class="data-table">` в `.table-scroll`. Пропускает уже обёрнутые.

Детали и полный CSS — `RULE-COMMON-PITFALLS.md §2`.

### 15. Длинные слова (немецкий / финский / голландский) overflow'ят на tablet

Симптом: слова типа `haftungsbeschränkt` (18 символов), `Aktiengesellschaft` (18) при hero-display 56–72px в 7/12 column 411–525px — не помещаются.

Фикс в `base.css`:
```css
h1, h2, h3, h4, .hero-display {
  overflow-wrap: break-word;
  word-break: break-word;
  hyphens: auto;
}
.prose, .step-desc, .faq-answer, .card p, .card h3 {
  overflow-wrap: break-word;
  word-break: break-word;
}
@media (max-width: 1024px) {
  .hero-grid, .grid-7-5 { grid-template-columns: 1fr; }
  .statute { white-space: normal; }
}
```

### 16. Big-number blocks overflow'ят на узких телефонах

Симптом: `.bignum-row` с 4 значениями в 2 колонки на ≤400px — `€25,000` 36px клипается.

Правило: на ≤768px collapse к **single vertical stack**, не 2 columns. Лучше вертикаль, чем клиппинг цифр (числа несут семантический вес).

```css
@media (max-width: 768px) {
  .bignum-row, .bignum-row--3 { grid-template-columns: 1fr; }
}
```

### 17. Новая секция стала full-bleed (не в `.wrap`)

Симптом: добавили новый section component (типа `.editorial-split`) → секция вылезла за край viewport'а, не совпадает по ширине с соседними.

Правило: **каждая секция** оборачивается в `.section > .wrap`:
```html
<section class="section">
  <div class="wrap">
    <!-- контент -->
  </div>
</section>
```

Единственное исключение — `.bleed-band` (полноэкранное фото-overlay), и у него свой inner max-width.

Детали — `RULE-COMMON-PITFALLS.md §2d` и `RULE-DESIGN-DIVERSITY.md §1.5`.

---

## Контент

### 18. Em-dashes `—` просочились в production

Симптом: live page содержит em-dash — главный AI-signal.

Проверка:
```bash
grep -rn '—' output/**/*.html
# должен быть пустой вывод
```

Авто-фикс: `output/../remove_emdashes.js` — контекстная замена em-dash → запятая/точка/двоеточие. Референс в старых проектах студии.

Предотвращение: `seo-checklist-audit.js` блокирует deploy если находит em-dash в body.

### 19. FAQ HTML ≠ FAQPage JSON-LD

Симптом: Google Rich Results Test показывает, что `question[2]` в JSON-LD не находится на странице.

Причина: отредактировали только `<details>` или только JSON-LD.

Фикс: изменения вносятся **одновременно** в HTML и JSON-LD, слово-в-слово. summary === name, p === answer text.

Автоматизация: в идеале FAQ hosting-data (JSON) генерит обе части из одного источника. В нашем pipeline это делает `add_schema.js`.

### 20. Blog articles показываются в sitemap, хотя не опубликованы

Симптом: Google начал индексировать статьи, которых не видно в blog-hub.

Причина: есть **4 места**, где должен быть отфильтрован URL неопубликованной статьи:
1. `output/blog/index.html` (hub card grid)
2. `output/sitemap.xml`
3. `output/sitemap/index.html` (HTML sitemap)
4. `<meta name="robots">` в самой статье (`noindex,nofollow` до publish date)

Любой пропуск → Google найдёт URL через sitemap / HTML sitemap и проиндексирует.

Фикс: единый `scripts/publish-blog.js` + `blog-schedule.json`. Скрипт меняет все 4 места на каждом cron run.

Детали — `RULE-COMMON-PITFALLS.md §1`.

---

## Немецкие города — orphography collision

### 21. `/assets/photos/office-dusseldorf.jpg` → 404, хотя файл есть

Причина: HTML ссылается на `office-dusseldorf.jpg`, а файл лежит как `office-duesseldorf.jpg` (или наоборот). Mix английской и немецкой транслитерации.

Правило: **одно написание на весь проект**. Предпочитаем английское (без umlauts):
- Düsseldorf → `dusseldorf`
- München → `munich`
- Köln → `cologne`

Проверка перед deploy:
```bash
grep -rln 'duesseldorf\|muenchen\|koeln' output/ --include="*.html"
# должно быть пусто
```

Применимо к любым странам с диакритикой (не только немецкий).

---

## Browser MCP не найден (при запуске клонера)

### 22. `/clone-website` падает: "Browser automation is required"

Симптом: cloner SKILL.md говорит "cannot work without browser automation".

Причина: в сессии нет browser MCP (Chrome / Playwright / Puppeteer / Browserbase).

Проверка в сессии Claude Code — в списке available tools искать `mcp__chrome-*`, `mcp__playwright*`, `mcp__puppeteer*`. Если нет — настроить.

Варианты:
- `claude --chrome` (если сборка Claude Code поддерживает)
- Playwright MCP: `npm install -g @modelcontextprotocol/server-playwright` + блок в `~/.claude/config.json`
- Puppeteer MCP: `npm install -g @modelcontextprotocol/server-puppeteer`

Fallback (**временная мера**): text-based extraction через curl + grep. Выход ложится в `drafts/design-harvest/{hostname}/audit.md` с пометкой `[curl-fallback]` в §1–4 и секцией "Extraction limitations" в §10. На следующей итерации — полноценный MCP-клонер.

Детально — `RULE-WEBSITE-CLONER.md §BROWSER MCP SETUP`.

---

## Общий принцип

Когда что-то сломалось:

1. **Не игнорируйте warnings.** В Git, в `seo-checklist-audit.js`, в Actions runs.
2. **Проверьте `RULE-COMMON-PITFALLS.md`** — возможно, уже известно.
3. **Воспроизведите локально.** "Systematic debugging": reproduce → isolate → root cause → fix.
4. **Добавьте запись сюда** после решения — следующий сотрудник не будет мучиться так же.

Для новых багов используйте триггер-скилл `superpowers:systematic-debugging` — он автоматически активируется при любом "help, broken" и ведёт через 4 фазы.

---

## Дальше

- [11-glossary.md](11-glossary.md) — словарь терминов.
- [12-daily-checklist.md](12-daily-checklist.md) — ежедневные рутины.
- [13-rules-index.md](13-rules-index.md) — индекс всех `RULE-*.md`.
