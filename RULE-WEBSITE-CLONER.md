# RULE: Website Cloner — design reconnaissance конкурентов
# Универсальное правило: использование `ai-website-cloner` для извлечения design tokens + component specs конкурентов на этапе дизайна.
# Источник URL конкурентов — `master.md` §Competitors (tag `[design-reference]`), зафиксирован на старте проекта по [NEW-SITE-CHECKLIST §4.1](NEW-SITE-CHECKLIST.md).

> **Принцип:** harvest design language (tokens, spacing, patterns), NOT brand assets (logos, original copy, photos). Клиент хочет «look similar», не «pixel-perfect копия».
>
> **Stack mismatch (важно):** cloner производит **Next.js 16 + React 19 + shadcn/ui + Tailwind v4**. SEO Machine проекты — **статический HTML** на Cloudflare Pages (см. [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md), [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md)). Поэтому cloner запускается **только до Phase 3** (design extraction), Phase 4–5 (React-сборка) НЕ запускаются.
>
> **Связанные правила:** [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (Шаг 2.5 Design reconnaissance) · [RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md) (tokens → CSS) · [RULE-DESIGN-MD.md](RULE-DESIGN-MD.md) (merge в единый DESIGN.md) · [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md) (запрет 1-в-1 копии одного конкурента) · [RULE-SUPERPOWERS.md](RULE-SUPERPOWERS.md) (Stage C использует DESIGN.md на выходе)

---

## СТАТУС

Template расположен по абсолютному пути:

```
~/seomachine/universal-rules-pbn/ai-website-cloner\
```

Shared shared ресурс — **не копируется** в проекты, cloner'ская workspace создаётся per-project scratch-копированием (см. §Workflow).

Скилл `/clone-website` установлен **глобально** (через плагин-систему Claude Code) — доступен в любой сессии без дополнительной установки.

---

## ИСТОЧНИК URL КОНКУРЕНТОВ — `master.md` §Competitors

**Единый source of truth.** URL для design reconnaissance **не спрашиваются у пользователя каждый раз** — они зафиксированы клиентом в `master.md` на старте проекта по [NEW-SITE-CHECKLIST §4.1](NEW-SITE-CHECKLIST.md).

Формат в `master.md`:
```markdown
## Competitors

- https://competitor-one.com/ [design-reference] — client мнение: "like this hero and nav"
- https://competitor-one.com/services/ [design-reference]
- https://competitor-one.com/about/ [design-reference]
- https://competitor-two.com/ [design-reference, serp-competitor]
- https://competitor-three.com/ [serp-competitor] — SERP only
```

Cloner harvest'ит только строки с тегом `[design-reference]`. Строки с `[serp-competitor]` без `[design-reference]` идут в [RULE-COMPETITOR-ANALYSIS](RULE-COMPETITOR-ANALYSIS.md) для `COMPETITORS.md`, cloner их не трогает.

**Предусловия перед запуском:**
- `master.md` существует, `## Competitors` заполнена, минимум 2 `[design-reference]` URL (по [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md)).
- На каждого конкурента 3–5 URL (home + service + listing + contact + long-form). Если клиент указал только корневой URL — **расширить вручную в `master.md`** до запуска cloner'а, не додумывать silently.
- IP-scope подтверждён клиентом (см. §IP Guardrails ниже).

Если `## Competitors` пуста с комментарием `none provided by client` — cloner НЕ запускается, DESIGN.md строится только от `awesome-design-md/` inspiration (см. [RULE-DESIGN-MD §Step 0](RULE-DESIGN-MD.md)).

---

## КОГДА ПРИМЕНЯТЬ

| Сценарий | Применять? |
|---|---|
| `master.md §Competitors` имеет ≥2 `[design-reference]` URL-блока (2+ конкурента × 3–5 URL) | **ДА** — полный sequential pipeline ниже |
| `master.md §Competitors` имеет 1 `[design-reference]` конкурента × 3–5 URL | **ДА**, но запросить у клиента второй источник для synthesis diversity |
| `master.md §Competitors` пуст / только `[serp-competitor]` без `[design-reference]` | НЕТ — cloner не запускается, дизайн от awesome-design-md |
| У клиента уже есть brandbook / готовый DESIGN.md | НЕТ — cloner не нужен |
| Служебные страницы (Privacy, 404, Sitemap) | НЕТ — используется минималистичный design system проекта |
| «Скопируй сайт целиком» (pixel-perfect clone) | **ОТКАЗ** — см. §IP Guardrails |

---

## IP / LEGAL GUARDRAILS (читать перед каждым запуском)

Cloner-README прямо запрещает:
- Phishing / impersonation
- Passing off someone's design as your own
- ToS violations (многие сайты запрещают scraping)

**Что мы делаем (разрешено):**
- Harvesting design **language**: цвета в oklch, typography scale, spacing rhythm, border-radius, shadow patterns, interaction states, responsive breakpoints
- Reference screenshots для визуальной сверки «наш hero выглядит в том же семействе»
- Component structural patterns («карточка конкурента имеет: image + title + 2 meta + CTA; применим похожую структуру своей информационной иерархии»)

**Что мы НЕ делаем (запрещено):**
- Копирование logo, brand marks, photography
- Копирование оригинального текста (copy) — даже hero-фраз
- Копирование имён брендов, персон, case studies
- Published assets: иконки, illustrations, custom SVG характерные для бренда
- Pixel-perfect воспроизведение одного конкурента — см. [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md)

**Что сказать клиенту до запуска:** «Мы изучим design language конкурентов (палитра, типографика, ритм spacing, паттерны компонентов) и применим похожий визуальный tone к вашему сайту с вашим контентом и брендингом. Мы НЕ копируем их логотипы, текст, фотографии — это их intellectual property». Зафиксировать письменно (email, WhatsApp) прежде чем запускать.

---

## WORKFLOW (SEQUENTIAL, ПО ОДНОМУ КОНКУРЕНТУ)

### Обзор

```
Для каждого конкурента A, B, C последовательно:
  1. Scratch-clone template per-competitor
  2. Выбрать 3–5 ключевых URL (home + service + listing + contact + long-form)
  3. /clone-website <urlA1> <urlA2> <urlA3> <urlA4> <urlA5>
  4. Ждать Phase 1 → 2 → 3
  5. STOP после Phase 3 (component specs)
  6. QA extraction артефактов
  7. Harvest в {client-project}/drafts/design-harvest/competitorX/
  8. Clean scratch workspace

После всех конкурентов:
  9. Synthesis subagent: merge всех profiles + 2–3 awesome-design-md → единый DESIGN.md
```

### Шаг 1 — Scratch-clone template

Для каждого конкурента создаётся изолированная рабочая копия:

```bash
cp -r "~/seomachine/universal-rules-pbn/ai-website-cloner" \
      "~/seomachine/projects/{client}-design-harvest-competitorA"

cd "~/seomachine/projects/{client}-design-harvest-competitorA"
npm install
```

**Зачем scratch-копия, а не работа in-place:**
- Cloner пишет в `docs/research/` и `public/images/` — если работать в `seomachine/universal-rules-pbn/ai-website-cloner/` напрямую, артефакты разных клиентов перемешаются.
- Template `.claude/`, `CLAUDE.md`, `AGENTS.md` cloner'a могут конфликтовать с клиентским проектом. Scratch-папка вне клиентского проекта — это isolation.

### Шаг 2 — Прочитать URL из `master.md §Competitors`

**URL не спрашиваются у пользователя** — читаются из `{client-project}/master.md` секции `## Competitors`, tag `[design-reference]`. Сгруппировать по hostname → получить список конкурентов × их URL-набор.

**Валидация перед Шагом 3:**

| Проверка | Действие |
|---|---|
| Hostname X имеет 1–2 URL | Расширить до 3–5 — home + service + listing + contact + long-form. Новые URL **дописать в `master.md`** (не silently передать cloner'у) |
| Hostname X имеет ≥ 6 URL | Сохранить все, cloner обработает; лишние = диminishing returns, не проблема |
| Есть URL без `[design-reference]` | Игнорировать — это SERP-конкурент, идёт в COMPETITORS.md |
| `[design-reference]` содержит только 1 hostname | Запросить у клиента второй источник для synthesis diversity ([RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md)) |

**Целевой набор 5 URL на конкурента** — что даёт каждый тип:

| Тип страницы | Что даёт |
|---|---|
| Home | Hero, primary nav, footer, main CTA, above-fold palette |
| Service / product | Content cards, secondary CTA, content-block patterns |
| Listing (blog / pricing / team) | Table или repeated-card patterns, typography scale |
| Contact / форма | Form inputs, validation states, labels |
| Long-form article | Body typography, quote blocks, inline elements |

Если у конкурента нет одной из категорий (например, нет pricing) — пропускаем, берём replacement (FAQ page, case study).

**Не брать:** logged-in dashboards, admin pages, one-off landing pages вне основной навигации.

**После расширения списка в `master.md`** — git commit (если проект уже под git) с message `chore: expand competitor URLs for design reconnaissance`. Это не косметика — master.md единый контракт, его expand'ы фиксируются.

### Шаг 3 — Запуск `/clone-website`

Из scratch-папки:

```
/clone-website https://competitorA.com/ https://competitorA.com/services/ https://competitorA.com/blog/ https://competitorA.com/contact/ https://competitorA.com/blog/some-article/
```

**Важно сразу после запуска:** когда cloner закончит Phase 3 и начнёт Phase 4 (parallel builders в worktrees) — **явно сказать «stop, Phase 3 is enough, do not dispatch builders»**. Либо заранее в prompt'е: *«Execute Phase 1–3 only. Do not proceed to Phase 4 (parallel builders) or Phase 5 (assembly). Goal is design extraction, not React implementation.»*

### Шаг 4 — Дождаться Phase 1 → 2 → 3

- **Phase 1 (Reconnaissance):** screenshots desktop/tablet/mobile, design token extraction, interaction sweep (scroll, click, hover, responsive).
- **Phase 2 (Foundation):** fonts/colors/globals, download assets в `public/`.
- **Phase 3 (Component Specs):** подробные spec-файлы в `docs/research/components/`.

Ориентир времени: 5 URL конкурента ≈ 15–25 минут end-to-end до конца Phase 3. Если ушло >40 минут — проверить не упирается ли cloner в 429/503 от target-сайта (смотреть logs).

### Шаг 5 — STOP после Phase 3

Не запускать Phase 4–5. Причины:
- Phase 4 генерит Next.js React компоненты — неприменимо к нашему static-HTML stack.
- Phase 5 (visual diff) требует полной React-сборки.
- Лишние 30+ минут compute без полезного output.

### Шаг 6 — QA extraction артефактов

Перед harvest'ом проверить качество в scratch-папке:

**`docs/research/DESIGN_TOKENS.md`:**
- [ ] Colors: минимум 8 (bg/text/muted/accent/border/hover/success/error)
- [ ] Typography: font-family + размеры минимум 6 tier (h1-h3, body, caption, label) + weights + line-heights
- [ ] Spacing scale: минимум 6 значений (4/8/12/16/24/32+)
- [ ] Border radius: минимум 3 (button, card, input)
- [ ] Shadows: минимум 2 (card, modal)

**`docs/research/COMPONENT_INVENTORY.md`:**
- [ ] ≥ 8 компонентов задокументированы (nav, hero, card, button variants, form, footer, modal/dropdown, list)
- [ ] У каждого: structure + variants + states + responsive behavior

**`docs/research/LAYOUT_ARCHITECTURE.md`:**
- [ ] Grid system идентифицирован
- [ ] Max-width определён
- [ ] Breakpoints зафиксированы (≥ 3: mobile/tablet/desktop)

**`docs/design-references/*.png`:**
- [ ] Screenshots desktop + mobile на каждый URL
- [ ] Минимум один interaction state (hover/open)

**Если тонко — не harvest'ить пустышку.** Добавить URL (особенно long-form article / contact) и перезапустить `/clone-website` в том же scratch-worktree. Cloner не перезатирает существующие tokens, а обогащает.

### Шаг 7 — Harvest в клиентский проект

```bash
mkdir -p "{client-project}/drafts/design-harvest/competitorA/screenshots"

cp "scratch/docs/research/DESIGN_TOKENS.md"        "{client-project}/drafts/design-harvest/competitorA/tokens.md"
cp "scratch/docs/research/COMPONENT_INVENTORY.md"  "{client-project}/drafts/design-harvest/competitorA/components.md"
cp "scratch/docs/research/LAYOUT_ARCHITECTURE.md"  "{client-project}/drafts/design-harvest/competitorA/layout.md"
cp "scratch/docs/research/INTERACTION_PATTERNS.md" "{client-project}/drafts/design-harvest/competitorA/interactions.md"
cp -r "scratch/docs/design-references/"            "{client-project}/drafts/design-harvest/competitorA/screenshots/"
```

**НЕ копируем в клиентский проект:**
- `public/images/` (конкурентские фото/иллюстрации — IP конкурента)
- `src/` (Next.js React код — нам не нужен)
- `package.json` / `node_modules/` (React-stack)

### Шаг 8 — Clean scratch workspace

После harvest scratch-папку можно удалить (или оставить до deploy, если предполагается iteration — 2-й проход с новыми URL). Экономит disk для 1.5 GB node_modules × N клиентов.

```bash
rm -rf "seomachine/projects/{client}-design-harvest-competitorA"
```

### Шаг 9 — Synthesis (после всех конкурентов)

**Один synthesis subagent** (через [`superpowers:dispatching-parallel-agents`](RULE-SUPERPOWERS.md) НЕ нужен — это single-pass задача) делает merge всех harvested profiles + inspiration из `seomachine/universal-rules-pbn/awesome-design-md/`:

Inputs:
- `{client-project}/drafts/design-harvest/competitorA/tokens.md` + `components.md` + `layout.md`
- `{client-project}/drafts/design-harvest/competitorB/…`
- `{client-project}/drafts/design-harvest/competitorC/…`
- 2–3 inspiration DESIGN.md из `seomachine/universal-rules-pbn/awesome-design-md/` (pick по instruction в [RULE-DESIGN-MD.md](RULE-DESIGN-MD.md) и [RULE-DESIGN-DIVERSITY.md](RULE-DESIGN-DIVERSITY.md))

Output:
- `{client-project}/DESIGN.md` — единая design system файла с:
  - Tokens: merged palette (не копия одного конкурента, а синтез), typography scale, spacing, radii, shadows
  - Component catalogue: какие паттерны берём у кого (header по стилю A, cards по стилю B, form по C)
  - Rationale: почему такой выбор, что от awesome-design-md добавили, чего избегаем из конкурентов (anti-patterns observed)

**Guardrails synthesis:**
- Запрет pixel-perfect копии одного конкурента — по [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md). Минимум 3 источника (2 конкурента + 1 awesome-design-md), с указанием что откуда.
- Токены — в **oklch** (Tailwind v4 convention, унаследованная от cloner'а), не в hex. Если проект ещё на hex — конверсия при синтезе.
- Документировать **отвергнутое**: если конкурент A использует em-dash в прозе — явно отвергнуть, [RULE-NEVER-DO](RULE-NEVER-DO.md).

---

## ADVANCED MODE — PARALLEL WORKTREES (только если сроки критичны)

Если три конкурента надо прогнать за 30 минут вместо 1.5 часов, можно запустить parallel worktrees. **НЕ рекомендуется для первого раза** — теряется in-flight QA между конкурентами.

Если всё же нужно:
1. Три отдельные scratch-папки (copy template × 3).
2. Каждая в своём git worktree или просто separate directory.
3. Запуск трёх параллельных Claude Code sessions (или через `superpowers:dispatching-parallel-agents` с каждым subagent'ом работающим в своей scratch).
4. После завершения всех — manual QA каждого, только потом synthesis.

Риски:
- Chrome MCP rate limits — три параллельные browser sessions могут упираться друг в друга.
- Target-сайт может 429'ить на volume.
- Если один из run'ов упал тихо — заметишь только при harvest'е, вся экономия времени потерялась.

---

## АНТИПАТТЕРНЫ

1. **Запустить cloner full end-to-end (Phase 4/5).** Next.js React неприменим, трата compute.
2. **1 URL на конкурента.** Homepage даёт 30% design profile. Минимум 3, целевые 5.
3. **Скопировать логотип / hero-фото в клиентский проект.** IP violation. Только design language.
4. **Pixel-perfect копия одного конкурента.** См. [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md). Синтез минимум 3 источников.
5. **Parallel launch 3+ конкурентов без QA.** Тихие сбои, rate limits, нет iteration опции.
6. **Harvest без QA.** Пустые component specs = synthesis будет догадываться → неконсистентный DESIGN.md.
7. **Работа cloner'a in-place в `seomachine/universal-rules-pbn/ai-website-cloner/`.** Артефакты клиента A перемешаются с клиентом B. Всегда scratch-copy per client × competitor.
8. **Копирование cloner template в клиентский проект (`universal-rules-pbn` copy convention).** Template не копируется — только absolute-path reference.
9. **Спрашивать URL конкурентов у пользователя в каждой сессии.** URL живут в `master.md §Competitors` — читать оттуда, не задавать вопрос. Если master.md пуст / нет `[design-reference]` — НЕ запускать cloner, флагить клиенту что brief неполный.
10. **Silently добавлять URL не из master.md.** Все expand'ы списка (1 корневой → 5 страниц конкурента) вписываются в master.md с git commit, не передаются напрямую в `/clone-website`. Это сохраняет audit trail и консистентность master.md.

---

## ИНТЕГРАЦИЯ С PAGE-CREATION-PIPELINE

Встраивается как **Шаг 2.5 «Design reconnaissance»** между Шагом 2 (Brief — факты) и Шагом 3 (Structure):

```
Gate 0: Clusters
Gate 1: Research (DeerFlow Stage A + primary-source WebFetch)
Gate 2: Brief (drafts/briefs/{slug}.md) — факты, регуляторы, капитал, сроки
Gate 2.5: Design reconnaissance (эта RULE) — DESIGN.md с harvested tokens
Gate 3: Structure (structure-subagent-prompt.md) — потребляет DESIGN.md для layout decisions
Gate 4: Content / HTML build (content-subagent-prompt.md) — потребляет DESIGN.md для CSS
```

Design reconnaissance можно выполнять **параллельно Шагу 2** (факты и дизайн не зависят друг от друга), но **обязательно до Шага 3** — structure-subagent'ы потребляют `DESIGN.md` на входе.

---

## BROWSER MCP SETUP — PRE-FLIGHT (КРИТИЧНО, обновлено 2026-04-24)

**Без browser MCP клонер НЕ запустится** — см. cloner SKILL.md § Pre-Flight: «Browser automation is required. This skill cannot work without browser automation.» Перед стартом дизайн-фазы любого проекта проверить доступность MCP и настроить, если отсутствует.

### Проверка в текущей сессии

В системном prompt'е / списке доступных tools ищи префиксы:
- `mcp__chrome-*` / `mcp__chrome_devtools__*` — **предпочтительно**, лучшая поддержка `getComputedStyle`, screenshots
- `mcp__playwright*` — хорошая альтернатива, кроссбраузерная
- `mcp__puppeteer*` — минималистичная
- `mcp__browserbase*` / `mcp__browserless*` — SaaS-варианты

Если ничего не нашлось — MCP не установлен в этой сессии. НЕ запускай клонер, сперва настрой.

### Как настроить (один раз на машине клиента / студии)

1. **Вариант A — `claude --chrome` (embedded Chrome DevTools)**
   - Перезапустить Claude Code с флагом: `claude --chrome`
   - Работает, если клиентская Claude Code сборка включает Chrome-mode. Если флаг не распознан — используй вариант B или C.

2. **Вариант B — Playwright MCP (recommended для студии)**
   - Установить MCP-провайдер: `npm install -g @modelcontextprotocol/server-playwright` (или аналог из официального реестра MCP)
   - Добавить в `~/.claude/config.json`:
     ```jsonc
     {
       "mcpServers": {
         "playwright": {
           "command": "npx",
           "args": ["-y", "@modelcontextprotocol/server-playwright"]
         }
       }
     }
     ```
   - Перезапустить Claude Code → проверить `mcp__playwright*` в available tools

3. **Вариант C — Puppeteer MCP**
   - `npm install -g @modelcontextprotocol/server-puppeteer`
   - Аналогично, блок в `~/.claude/config.json` с `"puppeteer": { ... }`

Точные имена пакетов и команды сверяй с актуальным MCP registry — реестр эволюционирует, экземпляры устаревают. Ключ — получить в tool-list любой `mcp__*browser*` / `mcp__*chrome*` / `mcp__*playwright*` endpoint.

### Fallback — curl-first extraction (если MCP настроить не успели)

Валидный text-based compromise для одного проекта, НЕ замена полноценного клонера. Используется только как временная мера:

1. `curl -sL --compressed "<URL>" -o <tmp>/page.html` — raw HTML.
2. `grep -oE '<link[^>]*rel="stylesheet"[^>]*href="[^"]+"'` — extract CSS bundle URLs.
3. `curl` каждый bundle → raw CSS.
4. `grep -oE '#[0-9a-fA-F]{3,6}\b'` → HEX палитра (rank by frequency).
5. `grep -oE 'font-family:[^;}]+'` → font stacks.
6. `grep -oE '--[a-z-]+:[^;}]+'` → CSS custom properties (тоkens).
7. `grep -oE '@font-face[^}]+\}'` → фонтовые файлы + families.
8. `grep -oE 'theme-color[^>]+content="#[^"]+"'` → meta theme-color.

Что НЕ достаётся этим методом: screenshots, `getComputedStyle`, interaction timing (scroll/hover), JS-driven state transitions, carousel behavior, dark-mode variants.

После curl-extraction выход ложится в `drafts/design-harvest/{hostname}/audit.md` — структура как у полноценного harvest, но §1–4 помечены `[curl-fallback]` и §10 «Extraction limitations» раскрывает что НЕ взяли.

**Документировать в master.md change log, что использовался fallback** — при следующей итерации проекта с настроенным MCP делать refinement-pass для более точных токенов.

---

## CHECKLIST ПЕРЕД ЗАПУСКОМ

- [ ] **Browser MCP проверен и доступен** (Chrome / Playwright / Puppeteer / Browserbase — один из). Если нет — настроить ДО запуска клонера, ИЛИ принять решение об curl-fallback и задокументировать в master.md.
- [ ] `{client-project}/master.md` существует, секция `## Competitors` заполнена
- [ ] Минимум 2 hostname с тегом `[design-reference]` (для synthesis diversity)
- [ ] На каждого `[design-reference]` конкурента в master.md прописано 3–5 URL (если клиент дал только корневой — расширено вручную и закоммичено)
- [ ] Клиент письменно подтвердил scope: «design language, не brand assets» (email / WhatsApp)
- [ ] Подготовлена scratch-папка `seomachine/projects/{client}-design-harvest-competitor{X}/` на первого конкурента
- [ ] `npm install` в scratch'e отработал без ошибок
- [ ] В prompt'е `/clone-website` указано «Execute Phase 1–3 only. Do not dispatch Phase 4 React builders or Phase 5 assembly»
- [ ] Есть план QA после Phase 3 (знаешь что такое «тонкий extraction»)
- [ ] Путь для harvest создан: `{client-project}/drafts/design-harvest/competitor{X}/`

---

*Этот файл описывает интеграцию внешнего инструмента `ai-website-cloner` в SEO Machine. Не дублировать в клиентских проектах — ссылаться на absolute path `seomachine/universal-rules-pbn/ai-website-cloner/`.*
*Обновление 2026-04-24: добавлена секция «BROWSER MCP SETUP» — обязательная pre-flight-проверка; добавлен curl-fallback как временный compromise, когда MCP не настроен. MCP должен быть настроен до старта дизайн-фазы.*
