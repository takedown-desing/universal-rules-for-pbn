# План миграции universal-rules-pbn в Skills + Rules + References

> **⚠️ Частично устарело (2026-06-10):** `/create-page` и `/build-site` заменены цепочкой из 7 этапных
> скиллов — см. `docs/superpowers/specs/2026-06-10-skill-split-pipeline-design.md`. Упоминания этих
> двух скиллов ниже — историческая справка о Фазах 0–2 миграции.

> Статус: ЧЕРНОВИК-ПЛАН (код ещё не писали). Цель — превратить ~60 плоских `RULE-*.md` и большие чеклисты
> в модульные Claude Code skills, **сохранив все существующие правила**. Эталон уже есть в репозитории:
> `что можно улучшить/1.5-student-archive/seo-audit/` — разобранный по фазам skill.

---

## 0. Главная гарантия

**Ни одно правило не удаляется и не теряется.** Skill — это НЕ замена правил, а оркестратор поверх них.
Скилл по `Read` обращается к существующим `RULE-*.md`. Мы добавляем два слоя доступа, а не переписываем контент:

1. **Слой запуска по команде** (`/seo-audit`, `/create-page`) — тело грузится только при вызове (~50 токенов в покое).
2. **Слой модульной подгрузки** — большой аудит разбит на фазы (`checks/02-robots.md`, `checks/08-schema.md`…),
   читается по одной фазе, а не весь файл сразу.

Существующие правила при этом продолжают работать как memory (`@import` в мастер-файле) или как references (читаются по требованию).

---

## 1. Как это работает технически (под твой workflow)

Ты держишь `universal-rules-pbn/` в одной папке, проекты создаёшь в **других** папках и линкуешь мастер-файл через `@import`.
Важные факты (подтверждены документацией Claude Code):

| Факт | Следствие для нас |
|---|---|
| Skills ищутся в `~/.claude/skills/` (глобально, **все проекты**) и в `.claude/skills/` (только этот проект). | Чтобы `/seo-audit` работал из любой папки проекта — скилл должен быть **глобальным**. |
| Авто-поиск идёт также вверх по родительским папкам. Но твои проекты **не дочерние** к `universal-rules-pbn`. | На авто-поиск по родителю рассчитывать нельзя → только глобальная установка или симлинк. |
| `@import` в CLAUDE.md тянет **только текст** (правила/memory), **не** skills. | Skill нельзя «заимпортить» из чужой папки. Он обязан физически лежать в `~/.claude/skills/` или `.claude/skills/`. |
| Skills в `~/.claude/` — **локальные файлы** на машине, не в облаке. | На другую машину — через git + симлинк или plugin. В cloud-сессии (web) локальные скиллы не видны. |
| `.claude/`-механизмы корректно резолвят **симлинки**. | Можно держать исходник в git-репо и симлинкать в `~/.claude/skills/`. |
| Skill вызывается `/<имя>` или авто по полю `description` (триггеры). | Можно и руками, и «сделай SEO-аудит» — модель сама подхватит. |

### Выбранная схема дистрибуции

```
universal-rules-pbn/                      ← git source of truth (как сейчас)
├── skills/                           ← НОВОЕ: канонические исходники скиллов (версионируются)
│   ├── seo-audit/
│   │   ├── SKILL.md
│   │   ├── constraints.md
│   │   ├── checks/ profiles/ scripts/ templates/
│   ├── create-page/
│   └── …
├── rules/                            ← НОВОЕ: поведенческие правила (всегда-активные)
├── references/                       ← НОВОЕ: справочники (читаются по требованию)
├── RULE-*.md                         ← пока остаются на месте (переезд по фазам, без потерь)
└── scripts/install-skills.sh         ← НОВОЕ: делает симлинки в ~/.claude/skills/

~/.claude/skills/                     ← симлинки на universal-rules-pbn/skills/* (глобально, во всех проектах)
├── seo-audit -> …/universal-rules-pbn/skills/seo-audit
└── …
```

**Запуск из любого проекта:** после `install-skills.sh` команда `/seo-audit example.com` работает в любой папке.
Симлинк = и версионирование в git, и глобальная доступность. Никакого копирования в каждый проект.

> Альтернатива на будущее: оформить набор как **plugin** (`.claude-plugin/`) и ставить `/plugin install`.
> Нужно, только если захочешь раздавать на несколько машин/команду. Для одного аккаунта симлинки проще.

> macOS-нюанс: при работе с кириллицей в git держать `git config core.precomposeunicode true` (см. memory `macos-nfd-git`).
> Поэтому имена скиллов и файлов внутри `skills/` — латиницей.

---

## 2. Классификация всех правил (что куда переезжает)

### Архитектурное решение: оркестратор-на-работу (подтверждено)

**Скилл = результат (job-to-be-done), а не отдельный шаг.** Пользователь выбирает скилл по тому, ЧТО хочет получить, не по фазе.

- **Фазы пайплайна (research / brief / structure / content) — внутренние модули оркестратора, НЕ отдельные команды.** Оркестратор ведёт по gate'ам со СТОП-паузами; частичный прогон — через авто-детект существующих артефактов и профили `quick/standard/deep`.
- **Отдельный скилл только для переиспользуемой/самостоятельной возможности.** Критерий: шаг всегда внутри одной цепочки и сам не нужен → внутренняя фаза. Возможность переиспользуется в разных местах или запускается сама → отдельный скилл.
- **~6 команд верхнего уровня** (вместо ~14 микро-скиллов): `/create-page`, `/build-site`, `/seo-audit`, `/launch-site`, `/deep-research`, `/clone-website`.

### A. SKILLS — многошаговые workflow (грузятся по команде, разбиты на фазы)

| Skill | Источники | Фазы / модули |
|---|---|---|
| **`/seo-audit`** ⭐ | `что можно улучшить/1.5-student-archive/seo-audit/` (готов на ~90%), `seo_audit_checklist_drmax_2026.md` | context → snapshot → robots → sitemaps → url-select → meta → headings → content → schema → http → structure → cross-page → diff → verify |
| **`/indexing-audit`** | `Чек лист…индексации.md` (434 КБ) | indexation → sitemap → robots → meta-robots → canonical → tech-health → CWV → duplicates → mobile → html |
| **`/create-page`** ⭐ | `RULE-PAGE-CREATION-PIPELINE.md` | research → brief → design-recon → structure → content (4 gate'а) |
| **`/build-site`** | `RULE-SITE-BUILD-PIPELINE.md` | brief → cloner → stack → design → plan → code → QA-loop → deploy |
| **`/launch-site`** | `CHECKLIST-LAUNCH.md` + `NEW-SITE-CHECKLIST.md` | infra → api-keys → forms/email → design → seo/semantics → publish |
| **`/page-qa`** | `SEO-CHECKLIST.md` | 11 блокеров + bash-проверки (canonical/h1/faq/overflow) |
| **`/clone-website`** | `RULE-WEBSITE-CLONER.md` (частично есть как глоб. скилл) | prep → extract → QA → harvest → synthesis |
| **`/interlink`** | `RULE-INTERNAL-LINKING.md` | силоизация → per-page план → реализация → quarterly-аудит |
| **`/deploy`** | `RULE-AUTOMATION.md` | build-partials → schema → sitemap → redirects → audit → wrangler |
| **`/quarterly-audit`** | refresh-части AI-CITABILITY / AUTHORITY-SOURCES / SITE-SEARCH / REDIRECT-TESTING / INTERLINK | оркестратор, дёргает под-проверки |

⭐ — приоритет №1 по частоте использования.

### B. RULES — поведенческие, всегда активны (переезжают в `rules/`, остаются в @import мастер-файла)

`TITLE-META`, `SCHEMA-DECISION`, `EEAT`, `HTML-STRUCTURE`, `CSS-DESIGN`, `JAVASCRIPT`, `FORMS`,
`ACCESSIBILITY`, `DESIGN-DIVERSITY`, `LAYOUT-DISCIPLINE`, `NEVER-DO`, `REDIRECT-TESTING`,
`URL-STRUCTURE`, `INDEXING-CONTROL`, `FEATURED-SNIPPETS`, `AI-CITABILITY`, `IMAGES`, `IMAGE-BRIEFS`.

➕ Новые глобальные правила из уроков (тексты готовы, не установлены): `no-hallucinations.md`, `report-format.md`, `subagent-patterns.md`.

### C. REFERENCES — справочники, читаются по необходимости (переезжают в `references/`)

`FRAMEWORK-SELECTION`, `ADVANCED-STACKS`, `PARTIALS`, `COMMON-PITFALLS`, `404-REDIRECTS`,
`VIDEO-SEO`, `PAGINATION`, `SITE-SEARCH`, `PERSONAS`, `AUTHORS`, `AUTHORITY-SOURCES`,
`COMPETITOR-ANALYSIS`, `CONTENT-CALENDAR`, `KEYWORD-CLUSTERING`, `SERP-DRIVEN-CONTENT`.

### D. META — статус-карточки инструментов (остаются как есть)

`SUPERPOWERS`, `KNOWLEDGE-BASE`, `DEEP-RESEARCH`, `PAPERCLIP`, `CLAUDE-MD`.

---

## 3. Что починить попутно (улучшения контента)

1. **Слить дубликаты:**
   - `seo_audit_checklist_drmax_2026.md` ↔ `seo_audit_checklist_drmax_2026_v1_manual.md` (компакт vs подробный — один аудит).
   - `website-final-rules.md` ↔ `CHECKLIST-LAUNCH.md` (почти 100% перекрытие).
2. **Выделить анти-галлюцинационный слой** в общий `constraints.md` (как в эталоне) + глобальное правило `no-hallucinations.md`.
3. **Мелкие перекрытия (низкий приоритет):** shelf-companies в `NEVER-DO` и `KNOWLEDGE-BASE`; bleed-band padding в `LAYOUT-DISCIPLINE` и `DESIGN-DIVERSITY`. Указать единый source of truth, второй — ссылкой.
4. **Конструктивные перекрытия НЕ трогаем:** `NEVER-DO`↔`COMMON-PITFALLS`, три DESIGN-правила — обоснованы.

---

## 4. Поэтапный план внедрения (с проверкой на каждом шаге)

> **Прогресс:** ✅ Фаза 0 (каркас + `install-skills.sh`). ✅ Установлены глобально **9 скиллов**: `/seo-audit` · `/create-page` · `/finalize-site` · `/build-site` · `/launch-site` · `/deploy` · `/page-qa` · `/interlink` · `/quarterly-audit`. Стандалоны `/deep-research` и `/clone-website` — существующие (не пересоздавались; проверить, что `/clone-website` установлен — `RULE-WEBSITE-CLONER` помечает его как глобальный).
>
> ✅ Консолидация аудитов: фазы 13 (T.E.E.A./drmax) + 14 (индексация/RU) добавлены в `/seo-audit` профиль `deep`.
> ✅ Фаза 3: `rules/_ALWAYS-ON.md` (агрегатор @import поведенческих правил) + `references/_INDEX.md` (каталог справочников); оригиналы `RULE-*.md` на месте.
> ✅ Дубликаты: канонические заголовки в `CHECKLIST-LAUNCH.md` (→ split на `/launch-site` + `/finalize-site`) и `website-final-rules.md`; README audit-workflow переведён на скиллы.
>
> ✅ Контент-правила (по запросу): FormSubmit → **Resend** (Pages Function + Turnstile + KV) везде; новое **RULE-INFOGRAPHICS** (2 HTML/SVG на статью/услугу); **Pexels-сорсинг** (hero + 2 inline/страница) в RULE-IMAGES + ключ в `pexels-credentials.txt` (gitignored). Всё прошито в pipeline / SEO-CHECKLIST / скилл `/create-page`.
>
> ⏳ Осталось: тест на рабочем проекте.
>
> **Принцип «аудит vs доводка» (зафиксировано):** `/seo-audit` = инспекция (read-only → отчёт P1/P2/P3), консолидирует ВСЕ аудит-чеклисты (technical + indexing + drmax TEEA) через профили/модули. `website-final-rules.md` = DO-доводка после домена → **отдельный скилл `/finalize-site`** (не часть аудита). Жизненный цикл: build → launch → **seo-audit** → **finalize-site**.

**Фаза 0 — Каркас (без риска).**
Создать `skills/`, `rules/`, `references/`, написать `scripts/install-skills.sh` (симлинки в `~/.claude/skills/`).
Существующие `RULE-*.md` пока не трогаем.

**Фаза 1 — Пилот `/seo-audit`** (быстрый видимый результат, ровно твой пример).
Перенести эталон из архива в `skills/seo-audit/`, дописать недостающее (`scripts/parse_robots.py`, проверка путей под macOS),
установить, протестировать на реальном домене. Робот/sitemap/мета/schema идут отдельными фазами с промежуточными JSON.

**Фаза 2 — `/create-page`** (главный production-workflow). Собрать из `PAGE-CREATION-PIPELINE`, фазы уже описаны.

**Фаза 3 — Разгрузка контекста.** Рассортировать группы B (rules) и C (references) по папкам; обновить `@import` в шаблоне мастер-файла.

**Фаза 4 — Остальные skills:** `/launch-site`, `/indexing-audit`, `/page-qa`, `/interlink`, `/deploy`, `/quarterly-audit`.

**Фаза 5 — Слияние дубликатов** (drmax-manual, website-final-rules).

**Фаза 6 (опционально) — Plugin-упаковка**, если понадобится раздавать на другие машины/команду.

---

## 5. Зафиксированные решения

- [x] **Глобальная установка через симлинки** `~/.claude/skills/` ← `universal-rules-pbn/skills/`. Скиллы видны во всех проектах, версионируются в git.
- [x] **Файлы правил остаются на месте.** `RULE-*.md` не двигаем; в `rules/`/`references/` кладём **тонкие обёртки-ссылки** (1–3 строки: назначение + `@import`/ссылка на оригинал). Источник истины — существующие `RULE-*.md`.
- [x] Имена скиллов и их файлов — **латиницей** (NFD-safe для git на macOS).
- [x] На старте — **симлинки**, не plugin. Plugin — опция на будущее для раздачи на другие машины.

---

## 5a. Сохранение рабочего процесса (workflow)

Скиллы **не вводят новый процесс** — они оформляют существующие пайплайны как исполняемые последовательности с контрольными точками.

- `/create-page` = `RULE-PAGE-CREATION-PIPELINE.md` дословно: gate'ы 0 → 1 → 2 → 2.5 → 3 → 4, те же артефакты (`CLUSTERS.md`, `drafts/briefs/{slug}.md`, `drafts/structure/{slug}.md`), те же антипаттерны и чек-лист ревьюера.
- `/build-site` = `RULE-SITE-BUILD-PIPELINE.md` (11 этапов + QA-loop).
- Каждый **Gate становится явной точкой СТОП**: скилл показывает произведённый артефакт и ждёт подтверждения, прежде чем идти дальше. Это и есть контроль процесса.
- Массовое производство (10+ страниц) сохраняет паттерн `один subagent = одна страница` через `superpowers:dispatching-parallel-agents` (как в текущем правиле, Шаги 3–4).

**Контроль:** встроенные gate-паузы + `Esc`/«стоп» в любой момент + профили глубины (`quick`/`standard`/`deep`) для частичного запуска.

---

## 5b. Цепочка запуска (две независимые «проволоки»)

Правила и скиллы подключаются разными механизмами — не путать:

| | Проволока A — ПРАВИЛА (текст-контекст) | Проволока B — СКИЛЛЫ (запуск по команде) |
|---|---|---|
| Подключение | `@import` в мастер-файле проекта → `universal-rules-pbn` | симлинк `~/.claude/skills/*` → `universal-rules-pbn/skills/*` |
| Когда настраивать | в **каждом** новом проекте (как сейчас) | **один раз** на машину (`install-skills.sh`) |
| Где живёт | мастер-файл проекта | глобально, видно во всех папках |

Поток при `/create-page` в новом проекте:
```
/create-page
  → скилл (глобальный, Проволока B) стартует
  → читает CLAUDE.md/master.md текущего проекта (Проволока A: @import → universal-rules-pbn)
  → подтягивает нужные RULE-*.md
  → идёт по gate'ам со СТОП-паузами на каждом
```

**Указания пользователю:**

*Один раз на машине:*
1. `bash universal-rules-pbn/scripts/install-skills.sh` — создаёт симлинки в `~/.claude/skills/`.
2. Перезапустить Claude Code (`Ctrl+Shift+P` → `Claude Code: Restart`), проверить `/` — скиллы в списке.

*В каждом новом проекте (без изменений к текущему):*
1. Создать мастер-файл, `@import` universal-rules-pbn (как сейчас).
2. Набрать `/create-page` / `/seo-audit` — работает, скилл уже глобальный.

---

## 6-pre. Открытых вопросов нет — можно стартовать Фазу 0 + Фазу 1.

---

## 6. Эталон для подражания (уже в репо)

`что можно улучшить/1.5-student-archive/seo-audit/`:
- `SKILL.md` — frontmatter (`name`, `description`-триггеры) + таблица фаз + входы + лимиты.
- `constraints.md` — жёсткие анти-галлюцинационные правила, подмешиваются в каждую фазу.
- `checks/NN-*.md` — одна проверка = один модуль (вход → что проверять → скрипт → выход-JSON → как в отчёт).
- `profiles/{quick,standard,deep}.md` — глубина = бюджет времени.
- `scripts/*.py` — самодостаточные парсеры, печатают JSON.
- `templates/audit-report.md` — отчёт P1/P2/P3.

Любой новый skill повторяет эту структуру.
