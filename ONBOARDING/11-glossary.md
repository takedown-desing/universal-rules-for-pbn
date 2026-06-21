# 11. Словарь терминов

Словарь кратких определений для терминов, которые встречаются в правилах и в ежедневной работе.

---

## A–B

**`@import` (CLAUDE.md)** — абсолютный путь к правилу из `universal-rules-pbn\`, который Claude Code автоматически подгружает в контекст при старте сессии. Позволяет обновлять правила в canonical месте, не копируя их в каждый проект.

**Anchor diversity** — разнообразие anchor text'ов во внутренних ссылках: exact match 10–20%, partial 30–40%, branded, generic, long-tail. Защищает от over-optimization penalty и делает ссылки естественными.

**Anchor query** — якорный запрос, от которого стартует keyword research. Обычно 4–6 штук, самые типовые для ниши. По ним собирается SERP top-20, которая даёт seed-ключи для дальнейшей кластеризации.

**Batch research pipeline** — shared скрипты в `universal-rules-pbn\scripts\deep-research\`, позволяющие прогнать Gate 1 research по 10–30 страницам последовательно через DeerFlow. Используется на новом проекте / SEO reboot.

**Bleed-band** — единственная секция, которая может выходить за `.wrap` (max-width 1280px). Полноэкранное фото-overlay с inner max-width для текста. Все остальные секции обязаны сидеть в `.section > .wrap`.

**Brainstorming (skill)** — `superpowers:brainstorming`. Автоматически активируется при любой creative-задаче ("давай сделаем X", "add feature Y"). Вытягивает spec до того, как Claude начнёт писать код.

**Brief** — файл `drafts/briefs/{slug}.md`, единственный источник правды по фактам для страницы. Все цифры, даты, статьи закона при вёрстке берутся отсюда, не из памяти.

---

## C

**Canonical** — `<link rel="canonical">` в `<head>`, указывающий на сам URL страницы (self-canonical). Защищает от дублей. Обязателен на каждой странице.

**Canonical universal-rules-pbn** — master-копия правил, живёт в одном месте: `C:\...\seomachine\universal-rules-pbn\`. В проекты **не копируется**, ссылается через `@import`.

**Checklist (SEO)** — `SEO-CHECKLIST.md`, 11 critical blockers на каждую страницу перед deploy. Проверяется pre-deploy через `seo-checklist-audit.js`.

**Cluster** — запись в `research/clusters/CLUSTERS.md`. Один кластер = одна страница. Содержит `[cluster_id, primary_kw, intent, page_type, url_slug, status]`.

**Cluster_id** — уникальный идентификатор кластера, в дальнейшем используется как namespace для всех артефактов страницы (brief, structure, content, JSON-LD `@id`).

**Cloner (ai-website-cloner)** — template Next.js + скилл `/clone-website`, который делает reconnaissance дизайна конкурентов через browser MCP. Мы используем только Phase 1–3 (token + component extraction), Phase 4–5 (React build) не запускаем.

**Compounding effect (в wiki)** — свойство shared wiki: каждый новый raw-материал делает wiki умнее. Rejection feedback сохраняется в state.db. Следующий проект в нише получает готовый контекст.

**Content subagent** — один из параллельных subagents на Stage C. Получает brief + structure + deep-research + design-system, выдаёт production-ready HTML страницы.

---

## D

**DataForSEO** — API для SERP-data, keyword volumes, CPC, related keywords, ranked keywords. Используется на Gate 0 / Gate 1.

**Deep-research (skill / tool)** — DeerFlow — локальный автономный research agent, делает web-search + scrape + synthesis, пишет structured markdown отчёт.

**DeerFlow** — open-source super agent harness от ByteDance. Работает как Docker-сервис на localhost:2026. Основной use-case у нас — batch research для нового проекта.

**DESIGN.md** — проектный визуальный контракт. Tokens (colors/fonts/spacing) + components + breakpoints + "Что NOT делать". 3000–8000 токенов. Синтезируется из `awesome-design-md` + (опц.) cloner harvest + (опц.) thematic palette.

**Design-reference (tag)** — в `master.md §Competitors` — тег `[design-reference]` у URL означает, что его читает клонер на Gate 2.5 как источник дизайн-языка.

**Dispatching-parallel-agents (skill)** — `superpowers:dispatching-parallel-agents`. Запускает 2+ independent subagent'ов параллельно. Используется на Stage B (batch 4–6) и Stage C (batch 2–3).

---

## E

**EEAT** — Experience / Expertise / Authority / Trust. Google-framework для ranking-signals. У нас реализуется как конкретные HTML + schema блоки: "From our practice", visible byline, reviewed-by, 6–12 outbound auth-links из whitelist, footer с legal entity.

**En-dash (`–`, U+2013)** — разрешён **ТОЛЬКО** для числовых диапазонов (`3–6 months`). Отличается от em-dash (`—`, U+2014), который запрещён в визуальном тексте.

---

## F

**Facts pack** — `research/facts-<jurisdiction>.md`, сводный файл всех цифр / дат / статей закона по юрисдикции, используется как вторичный источник фактов для подагентов на Stage C.

**FAQPage (schema)** — JSON-LD для FAQ-секции, каждый вопрос = `mainEntity[i]`. HTML FAQ и этот JSON-LD **синхронизированы слово-в-слово**.

**Featured snippet** — блок Google, который отображается выше органических результатов. Форматы: paragraph (40–60 слов), list (4–8 пунктов), table (2–6 cols × 3–10 rows). Захватывается через структуру страницы.

**First-party source** — первоисточник: регулятор, статут, gov-портал, gazette, налоговая служба. НЕ блоги конкурентов.

**Flag palette** — палитра, производная от официального Pantone флага страны, применяется на geo-anchored проектах (см. thematic design).

---

## G

**Gate** — пропускной пункт в pipeline. Gate 0 (clusters) → Gate 1 (research) → Gate 2 (brief) → Gate 2.5 (design reconnaissance) → Gate 3 (structure) → Gate 4 (content/HTML). Каждый Gate имеет артефакт-выход, следующий не стартует без артефакта предыдущего.

**Gate 2.5** — Design reconnaissance. Параллельно Gate 2, обязательна если в `master.md §Competitors` есть ≥2 `[design-reference]`. Выход — единый `DESIGN.md`.

**Geo-anchored project** — проект, привязанный к конкретной стране/региону/юрисдикции. Для таких включается `RULE-THEMATIC-DESIGN` — flag palette + country-themed imagery.

**GitHub Actions workflow** — YAML-файл в `.github/workflows/`, определяющий что запускается на какой git event. У нас — `deploy.yml` на push в main.

**Golden rule** — при написании страницы все цифры/даты/статьи берутся **исключительно из брифа**. Не из памяти, не из universal knowledge.

---

## H

**Harvest** — процесс копирования design artefacts из scratch-папки клонера в клиентский проект: `{client}/drafts/design-harvest/competitorX/{tokens,components,layout,screenshots}`.

**Heartbeat** — механизм мониторинга агентов в Paperclip: регулярный "я жив" сигнал от агента в оркестратор. Не установлен у нас по умолчанию.

**Honeypot** — скрытое поле формы (`display:none`), заполненное ботом. Если заполнено — тихий 200 OK, заявка игнорируется. Вместе с Turnstile — anti-bot защита формы.

---

## I

**@id (JSON-LD)** — уникальный идентификатор node в `@graph`. Сохраняется стабильным между refresh'ами страницы. При редиректе URL меняем `dateModified`, но не `@id`.

**In-flight QA** — проверка на ходу, между подзадачами. На клонере конкурентов: QA extraction после каждого Phase 3 до harvest'а, на Stage B: QA структуры до Stage C.

**Inspiration system** — готовый `DESIGN.md` из `awesome-design-md\design-md\<name>\`. Pick 2–3 → blend свойства → синтез в свой DESIGN.md.

**Intent** — search intent: informational / navigational / commercial / transactional. Определяется на Gate 0 для каждого кластера.

**Interlinking** — внутренние ссылки сайта. Файл `INTERLINKING.md` описывает inbound + outbound для каждой страницы с anchor text'ами.

---

## J

**JSON-LD `@graph`** — массив Schema.org объектов в одном `<script type="application/ld+json">`. Включает Organization + WebPage + BreadcrumbList + page-specific (Article / Service / FAQPage / Person) + ссылки через `@id`.

---

## K

**KB** — knowledge-base, общий wiki vault в `seomachine\universal-rules-pbn\knowledge-base\`.

**Keyword clustering (Gate 0)** — группировка keywords по SERP-overlap (обычно ≥5 общих URL в top-10 = один кластер).

---

## M

**Master.md** — единый источник правды по проекту: `§Client Brief`, `§Competitors`, `§Deployment`. Читается cloner'ом, content subagents, Claude Code при старте сессии.

**Microdata / microrazметка** — устаревший синоним schema.org. Мы используем JSON-LD, не microdata.

**Multilang track** — Track 3 параллельной работы: перевод готового сайта на другую locale через subagent'ов, батч 2–3.

---

## O

**olw** — obsidian-llm-wiki, CLI-инструмент для компиляции raw-материалов в wiki. См. [08-knowledge-base.md](08-knowledge-base.md).

**Org chart (Paperclip)** — виртуальная структура компании агентов с ролями, бюджетами, task-ticket'ами. Не установлен у нас.

**Outbound auth-links** — внешние ссылки на Tier-1 источники (регулятор / gov). Минимум 6–12 на YMYL-страницу, с `rel="nofollow noopener"` и deep-link (не на root).

---

## P

**Paperclip** — open-source оркестратор AI-компаний. Source лежит в `seomachine\universal-rules-pbn\paperclip-master\`, **не установлен**. Будет нужен при 5+ активных клиентах или множестве recurring tasks.

**Partial** — shared HTML-фрагмент (header / footer / SVG sprite / head-assets). Живёт в `partials/*.html`, inline'ится в production HTML через `scripts/build-partials.js` по marker-парам `<!-- partial:NAME --> ... <!-- /partial:NAME -->`.

**PERSONAS.md** — проектный файл с описанием авторов/reviewer'ов для EEAT. Используется при генерации author bios (Track 4).

**Pre-deploy gate** — `scripts/seo-checklist-audit.js`. Проверяет 11 blockers + drift. Exit !=0 — деплой не происходит.

**Prescribed-peer strategy** — v2 промт для DeerFlow. Вместо "найди SERP top-10 и scrape top-3" — передаём список 3–5 конкретных peer-доменов. Избегает recursion loop на broad queries.

---

## R

**Refresh mode** — режим content-subagent'a для Track 2 (обновление старых страниц). Preserves `@id`, canonical, `datePublished`; обновляет `dateModified` + измененные блоки.

**Resend** — SaaS для транзакционных e-mail. Используется в форме обратной связи как основной канал отправки.

**Rich Results** — расширенные snippets Google (FAQ, Breadcrumbs, How-To, Recipes, Products). Активируются через корректный JSON-LD + валидацию через Google Rich Results Test.

---

## S

**Schema decision** — процесс выбора типа Schema.org для страницы по `RULE-SCHEMA-DECISION.md`. Page type → schema type, всегда в `@graph`.

**Scratch-copy** — временная рабочая копия template'а (обычно клонера) для работы в изоляции от клиентского проекта. После harvest'а удаляется.

**SERP-overlap** — мера похожести двух keywords: сколько URL в топ-10 совпадает. ≥5 = один кластер.

**Slug** — URL-безопасный идентификатор страницы: `company-formation-x`, используется везде (filename, URL path, cluster_id namespace).

**Stage A / B / C** — три стадии трёх-стадийного pipeline для массовых проектов:
- Stage A = Gate 1 Research через DeerFlow, sequential
- Stage B = Gate 3 Structure через dispatching-parallel-agents, batch 4–6
- Stage C = Gate 4 Content/HTML через dispatching-parallel-agents, batch 2–3

**Structure subagent** — один из subagent'ов на Stage B. Получает полный промт SEO-стратега + бриф + deep-research + context, выдаёт `research/structures/{slug}.md`.

**Subagent** — временный изолированный Claude-instance, запускаемый через `dispatching-parallel-agents`. Получает свою задачу + свой контекст, возвращает результат. Не видит контекст parent'а и других subagent'ов.

**Superpowers** — plugin из 14 скиллов (obra, Anthropic marketplace), срабатывает автоматически по триггерам. См. `RULE-SUPERPOWERS.md`.

---

## T

**Template (в universal-rules-pbn\templates\)** — готовые шаблоны: `CLAUDE-template.md`, `master-template.md`, `*-subagent-prompt.md`. Копируются / загружаются при bootstrap или при dispatch subagent'ов.

**Thematic design** — `RULE-THEMATIC-DESIGN.md`. Для geo-anchored проектов: flag palette + country-themed imagery + anti-pattern list.

**Three-stage pipeline** — see Stage A/B/C.

**Tier-1 source** — первичный авторитетный источник: регулятор, закон, gov-портал. Используется для outbound auth-links и inline citations.

**Token (design)** — CSS custom property в `DESIGN.md` / `tokens.css`: `--color-accent`, `--space-fluid-md`, `--font-sans`. Единица измерения визуального языка.

**Token (Cloudflare API)** — scoped API-токен Cloudflare для конкретного проекта. Не переиспользуется между клиентами.

**Track 1/2/3/4** — дополнительные parallelization workflows:
- Track 1 Site-wide SEO audit (batch 4–6)
- Track 2 Content refresh (batch 2–3)
- Track 3 Multilang translation (batch 2–3)
- Track 4 Author bios (batch 4–6)

**Turnstile** — Cloudflare anti-bot (замена reCAPTCHA). Интегрируется в форму через `<div data-sitekey="...">` + server-side verify.

---

## V

**Vault (в olw)** — корневая папка wiki: `raw/` + `wiki/` + `wiki.toml` + `.olw/state.db`. У нас shared vault в `seomachine\universal-rules-pbn\knowledge-base\`.

**Verification (skill)** — `superpowers:verification-before-completion`. Автоматически при "готово". Требует реальной проверки (run + confirm output), не "compile passed".

**VERIFY (marker)** — флаг в контенте, означающий "факт не верифицирован". Каждый `[VERIFY]` в финальной prose — провал discipline. Content subagent обязан проверить KB/raw перед soft-phrase.

**v1 / v2 prompt (DeerFlow)** — две версии шаблона: v1 open-SERP (для commercial narrow queries), v2 prescribed-peer (для hub/broad queries).

---

## W

**Whitelist (outbound)** — `AUTHORITY-SOURCES.md` проекта — список доменов, которые разрешено ставить как outbound auth-link. Не-whitelist = не ссылаемся.

**Wiki** — компилированные статьи в `knowledge-base/wiki/*.md`, cross-linked через `[[wikilinks]]`. Один concept = одна статья.

**Wikilinks (`[[Concept]]`)** — связи между wiki-статьями в Obsidian-синтаксисе. Резолвятся через alias map; `olw maintain --fix` чинит broken.

---

## Дальше

- [12-daily-checklist.md](12-daily-checklist.md) — ежедневные рутины.
- [13-rules-index.md](13-rules-index.md) — индекс всех `RULE-*.md`.
