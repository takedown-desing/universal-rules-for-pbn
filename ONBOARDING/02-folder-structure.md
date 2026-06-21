# 02. Карта папок `seomachine\`

Всё наше хозяйство живёт в одной корневой папке:

```
C:\Users\{user}\.claude\seomachine\
```

У вас на компе имя пользователя может отличаться. Но путь `.claude\seomachine\` **должен быть именно таким** — на него ссылается множество правил и скриптов.

---

## Корневая структура

```
seomachine\
│
├── universal-rules-pbn\         ← ★ правила + инструменты (не копируются в проекты)
│   ├── RULE-*.md            ← 40+ правил по всем аспектам
│   ├── NEW-SITE-CHECKLIST.md
│   ├── SEO-CHECKLIST.md
│   ├── promts\              ← авторские промты SEO-стратега
│   ├── templates\           ← шаблоны CLAUDE.md, master.md, subagent-prompts
│   ├── scripts\             ← shared Python/bash скрипты (DeerFlow pipeline)
│   ├── ONBOARDING\          ← ★ эта папка — онбординг нового сотрудника
│   ├── seo_audit_checklist_drmax_2026.md
│   └── README.md
│
├── knowledge-base\          ← общая wiki (один vault на всю студию)
│   ├── raw\                 ← исходники (PDF, брифы) клиентов и тем
│   ├── wiki\                ← auto-generated статьи + drafts
│   ├── .olw\state.db        ← SQLite состояние
│   └── wiki.toml            ← конфиг olw (какая модель, какой провайдер)
│
├── deer-flow-main\          ← DeerFlow 2.0 (research agent)
│   ├── Makefile             ← make docker-start / make docker-stop
│   ├── config.yaml          ← модели и настройки
│   ├── .env                 ← ключи (Firecrawl, OpenRouter и т.д.)
│   └── backend\ frontend\ docker\
│
├── ai-website-cloner\       ← template клонера (Next.js), не трогать напрямую
│   ├── .claude\             ← прописан скилл /clone-website
│   ├── CLAUDE.md AGENTS.md SKILL.md
│   └── src\ docs\ public\
│
├── awesome-design-md\       ← 66+ готовых DESIGN.md (Apple, BMW, Stripe и т.д.)
│   ├── README.md            ← индекс всех систем по категориям
│   └── design-md\<name>\    ← папка каждой системы
│
├── paperclip-master\        ← source оркестратора (НЕ УСТАНОВЛЕН по умолчанию)
│
├── obsidian-llm-wiki-local-master\  ← source olw (установлен через pip)
│
└── <client-project-X>\      ← папки клиентских проектов
    ├── CLAUDE.md            ← проектная инструкция для Claude (@imports universal-rules-pbn)
    ├── master.md            ← бриф клиента + конкуренты + deployment credentials
    ├── DESIGN.md            ← визуальная дизайн-система проекта
    ├── .env                 ← credentials (gitignored)
    ├── output\              ← production HTML (что деплоится)
    ├── research\            ← clusters, deep-research, structures, facts
    ├── drafts\              ← work-in-progress брифы, design-harvest
    ├── context\             ← brand voice, style guide
    ├── scripts\             ← локальная автоматизация (schema, sitemap, redirects)
    ├── partials\            ← shared HTML-фрагменты (header, footer, sprite)
    ├── .github\workflows\   ← GitHub Actions deploy.yml
    └── package.json
```

---

## Ключевые папки подробно

### `universal-rules-pbn\` — наш "закон"

40+ markdown-файлов, каждый описывает один аспект работы. Названия начинаются с `RULE-` (например `RULE-HTML-STRUCTURE.md`, `RULE-FORMS.md`, `RULE-SCHEMA-DECISION.md`).

**Мастер-правило — `RULE-PAGE-CREATION-PIPELINE.md`**. Оно описывает Gate 0 → Gate 4 и ссылается на все остальные. Начинайте чтение с него.

**Правила не копируются в проекты.** Клиентский проект ссылается на них через `@import` абсолютным путём в своём `CLAUDE.md`:

```markdown
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-PAGE-CREATION-PIPELINE.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-SUPERPOWERS.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\NEW-SITE-CHECKLIST.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-WEBSITE-CLONER.md
@C:\Users\{user}\.claude\seomachine\universal-rules-pbn\RULE-DEEP-RESEARCH.md
```

Это значит: обновили правило в `universal-rules-pbn\` — обновилось у всех активных проектов на следующей сессии.

### `universal-rules-pbn\templates\` — шаблоны

- `CLAUDE-template.md` — шаблон для `CLAUDE.md` нового проекта
- `master-template.md` — шаблон для `master.md` нового проекта
- `deep-research-subagent-prompt.md` — инструкция subagent'у для Stage A (research)
- `structure-subagent-prompt.md` — инструкция subagent'у для Stage B (структура страницы)
- `content-subagent-prompt.md` — инструкция subagent'у для Stage C (финальный HTML)
- `audit-subagent-prompt.md` — инструкция subagent'у для site-wide SEO аудита
- `author-bio-subagent-prompt.md` — инструкция для генерации страниц авторов
- `translation-subagent-prompt.md` — инструкция для перевода существующего сайта
- `subagent-context-template.md` — skeleton для project context pack

### `universal-rules-pbn\scripts\deep-research\` — pipeline для массового research

Набор bash/python скриптов для batch-запуска DeerFlow research по 20+ страницам последовательно:

- `stage-a-manifest.py` — строит TSV-manifest из `research/briefs/`
- `stage-a-run.sh` — одна страница, v1 open-SERP prompt
- `stage-a-run-v2.sh` — одна страница, v2 prescribed-peer prompt (для hub/broad queries)
- `stage-a-batch.sh` — sequential orchestrator (v1)
- `stage-a-batch-v2.sh` — sequential orchestrator (v2)
- `stage-a-meta-pages.py` — meta-pages (about/contact/legal) без DeerFlow

### `knowledge-base\` — общий wiki

Система: кладёте сырые PDF/брифы клиента в `raw/<topic>/`, запускаете `olw run`, получаете cross-linked wiki в `wiki/` с `[[wikilinks]]` между концептами.

Шаред для всей студии. Новый клиент в той же нише получает готовый контекст без повторного research. Подробнее в [08-knowledge-base.md](08-knowledge-base.md).

### `deer-flow-main\` — research agent

Docker-сервис, запускается командой `make docker-start`, слушает на `http://localhost:2026`. Один инстанс на всю машину (не копируется в проекты — привязан к портам 2026/8001 и к `.env` с ключами).

Использование — из любого клиентского проекта через HTTP API:
```bash
curl -X POST http://localhost:2026/api/chat -d '{...}'
```

Подробнее в `RULE-DEEP-RESEARCH.md`.

### `ai-website-cloner\` — template клонера

Next.js template со скиллом `/clone-website`. **Не работаем в нём in-place** — при каждом прогоне создаём **scratch-копию** в папке `seomachine\projects\{client}-design-harvest-{competitor}\`, запускаем cloner там, после harvest — удаляем scratch.

Подробнее в `RULE-WEBSITE-CLONER.md` и [07-design-workflow.md](07-design-workflow.md).

### `awesome-design-md\` — библиотека вдохновения

Коллекция ~66 готовых `DESIGN.md` из реальных сайтов (Apple, BMW, Stripe, Linear, Notion, WIRED, Sanity, Ferrari, Lamborghini, Tesla и т.д.). Каждый проект **обязан** взять 1–3 из этой библиотеки как inspiration ПРИ создании своего `DESIGN.md`. Это предотвращает "одинаковый выглядящий Claude-template" эффект у 47 наших проектов.

### `<client-project-X>\` — клиентский проект

Каждый проект — отдельная папка, отдельный git-репозиторий, отдельный Cloudflare Pages project, отдельный `Cloudflare API Token`.

Обязательные файлы проекта:
- `CLAUDE.md` — точка входа для Claude Code, содержит `@import`-блок
- `master.md` — бриф клиента, список конкурентов, credentials для deployment
- `DESIGN.md` — визуальная система
- `output/` или `public/` — production HTML
- `package.json` + `.github/workflows/deploy.yml` — CI/CD

Детали — [05-new-site-walkthrough.md](05-new-site-walkthrough.md).

---

## Диаграмма связей

```
┌─────────────────────────────────────────────────────────────┐
│              C:\...\seomachine\universal-rules-pbn\              │
│   ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌────────────┐  │
│   │ RULE-*.md│  │templates\│  │ scripts\ │  │ ONBOARDING │  │
│   └──────────┘  └──────────┘  └──────────┘  └────────────┘  │
└──────────────────────────┬──────────────────────────────────┘
                           │ @import absolute path
                           ▼
        ┌──────────────────────────────────────────┐
        │          <client-project-X>\             │
        │  CLAUDE.md ─── DESIGN.md ─── master.md   │
        │  output\   research\   drafts\           │
        └─────────────┬────────────────────────────┘
                      │ HTTP API / olw / file read
                      ▼
  ┌──────────────────────────────────────────────────────┐
  │   Shared инструменты (одна копия на всю студию)       │
  │                                                       │
  │  knowledge-base\  ← olw run, olw query                │
  │  deer-flow-main\  ← make docker-start (localhost:2026)│
  │  ai-website-cloner\ ← scratch-copy, /clone-website    │
  │  awesome-design-md\ ← pick 1–3 как inspiration        │
  └──────────────────────────────────────────────────────┘
```

---

## Что КАТЕГОРИЧЕСКИ нельзя делать

1. **Копировать `universal-rules-pbn\` внутрь клиентского проекта.** Старая convention, отменена. Используем только `@import`.
2. **Править `universal-rules-pbn\` под конкретного клиента.** Правила одни на всех. Если нужна специфика клиента — она живёт в его `CLAUDE.md` / `master.md`.
3. **Работать в `ai-website-cloner\` in-place.** Артефакты разных клиентов перемешаются. Только scratch-копии.
4. **Коммитить `knowledge-base\` в публичный git.** Там могут быть материалы клиентов под NDA.
5. **Менять путь `C:\Users\<user>\.claude\seomachine\`.** Всё поломается.

---

## Дальше

[03-tools.md](03-tools.md) — какие инструменты за что отвечают, ссылки на git-источники, как обновлять.
