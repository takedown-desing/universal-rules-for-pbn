# RULE: Superpowers — методология полного цикла разработки

**Что это:** Plugin-пакет из 14 composable skills, превращающий Claude Code из «code-writer» в «disciplined engineer». Скиллы срабатывают **автоматически** по триггерам из их description — ничего вызывать вручную не нужно.

**Автор:** Jesse Vincent (obra). Official Anthropic marketplace.
**Источник:** `https://claude.com/plugins/superpowers` → `superpowers@claude-plugins-official`

---

## СТАТУС УСТАНОВКИ

**На 2026-05-09 — НЕ УСТАНОВЛЕН на macOS.** Миграция с Windows. Нужно переустановить.

- macOS путь после установки: `~/.claude/plugins/cache/claude-plugins-official/superpowers/`
- Manifest: `~/.claude/plugins/installed_plugins.json`
- Install command:
  ```
  /plugin install superpowers@claude-plugins-official
  ```

После установки все 14 скиллов активны и появляются в available-skills каждой сессии через префикс `superpowers:`.

---

## ЗАЧЕМ В SEO-БИЗНЕСЕ

Типичный workflow full-cycle-разработчика SEO-сайтов:

| Этап | Боль без Superpowers | Решение |
|------|---------------------|---------|
| **1. Research / keywords** | Claude сразу пишет код без уточнений | `brainstorming` вытягивает spec (audience, tone, структура кластера) |
| **2. Планирование** | 1 большая задача «сделай сайт» — Claude теряется | `writing-plans` разбивает на task-листы по 2-5 мин |
| **3. Массовое content production** | Последовательная генерация 30 страниц = медленно | `dispatching-parallel-agents` + `subagent-driven-development` запускают 5-10 параллельно |
| **4. Динамика (формы, API, JS)** | Баги находятся в проде | `test-driven-development` — тесты перед кодом |
| **5. Эксперименты** | Риск сломать main | `using-git-worktrees` — изолированная ветка |
| **6. Перед деплоем** | «Compile passed» ≠ «работает» | `verification-before-completion` — реальная проверка |
| **7. Деплой** | Мерж без review → critical issues в проде | `requesting-code-review` + `finishing-a-development-branch` |
| **8. Post-deploy баги** | Фикс симптома, не причины | `systematic-debugging` — 4-фазный root-cause (reproduce → isolate → root cause → fix) |
| **9. Review feedback** | Слепое «ok, исправлю» | `receiving-code-review` — verify before agreeing |
| **10. Свои паттерны** | Повторяющиеся инструкции в каждой сессии | `writing-skills` — кодифицировать в skill |

---

## КАТАЛОГ 14 СКИЛЛОВ

### Process (как работать)

- **`superpowers:brainstorming`** — *триггер:* любая creative-задача («let's build X», «add feature Y»). Вытягивает spec до того как писать код.
- **`superpowers:writing-plans`** — *триггер:* многошаговая задача с требованиями. Разбивает на task-листы 2-5 мин.
- **`superpowers:executing-plans`** — *триггер:* есть написанный plan → исполнение с review-чекпоинтами (отдельная сессия).
- **`superpowers:subagent-driven-development`** — *триггер:* исполнение плана с независимыми задачами **в текущей** сессии (в отличие от executing-plans).
- **`superpowers:dispatching-parallel-agents`** — *триггер:* ≥2 независимых задач без shared state.

### Engineering (как кодить)

- **`superpowers:test-driven-development`** — *триггер:* любая feature/bugfix. Red→Green→Refactor дисциплина.
- **`superpowers:systematic-debugging`** — *триггер:* любой баг / test failure / unexpected behavior. 4 фазы до proposed fix.
- **`superpowers:verification-before-completion`** — *триггер:* готов объявить «done», «fixed», «passing». Требует run + confirm output.

### Git / Delivery

- **`superpowers:using-git-worktrees`** — *триггер:* начинается feature-работа, нужна изоляция от main.
- **`superpowers:finishing-a-development-branch`** — *триггер:* implementation complete, tests pass. Решает merge/PR/cleanup.
- **`superpowers:requesting-code-review`** — *триггер:* завершение задач / major features / перед merge.
- **`superpowers:receiving-code-review`** — *триггер:* пришёл feedback на review. Verify before implement, не performative agreement.

### Мета

- **`superpowers:using-superpowers`** — *триггер:* начало любой сессии. Устанавливает правила «как находить и использовать скиллы» (Skill-tool-first, even 1% chance → invoke).
- **`superpowers:writing-skills`** — *триггер:* создание/редактирование собственных скиллов под SEO-специфику.

---

## ПРИОРИТЕТЫ (из самого плагина)

1. **User instructions** (CLAUDE.md, AGENTS.md, direct requests) — высший приоритет
2. **Superpowers skills** — переопределяют дефолтное поведение system prompt где конфликт
3. **Default system prompt** — низший

Если в CLAUDE.md проекта написано «no TDD» и скилл говорит «always TDD» — следуй CLAUDE.md.

**Rigid vs Flexible:** TDD и debugging — rigid (следовать точно, не адаптировать). Patterns — flexible (принципы под контекст). Скилл сам говорит какой он.

---

## МАППИНГ НА SEO-WORKFLOW

### Новый сайт клиента (полный цикл)

```
1. brainstorming          → «что за клиент, какой offer, какая структура?»
2. writing-plans          → task-лист: research → keywords → cluster map → content briefs → templates → build → deploy
3. dispatching-parallel   → N subagents пишут pages параллельно
4. test-driven-development→ formы/API — тесты первыми
5. using-git-worktrees    → эксперимент с layout в отдельной ветке
6. requesting-code-review → перед деплоем — review
7. verification-before-   → реально открыть в браузере, проверить critical flows
   completion
8. finishing-a-dev-branch → merge/PR правильно
```

### Баг на рабочем сайте

```
1. systematic-debugging   → reproduce → isolate → root cause → fix
2. test-driven-development→ тест на регресс ПЕРЕД фиксом
3. verification-before-   → подтвердить что симптом + причина ушли
   completion
```

### Three-stage SEO pipeline (Research → Structure → Content/HTML) — обязательный для 10+ страниц

**Stage A — Research (DeerFlow, sequential).** Для каждой страницы собирается `research/deep/{slug}.md` через `lead_agent` на `localhost:2026`. Инструментарий: shared pipeline scripts в `universal-rules-pbn/scripts/deep-research/`. Sequential, не параллельно (DeerFlow dev-mode falls over при 2+ concurrent). Известные баги + обязательный `DELETE /api/memory` перед каждым call + workspace recovery — в [RULE-DEEP-RESEARCH §KNOWN BUGS / §BATCH SEO RESEARCH](RULE-DEEP-RESEARCH.md).

**Stage B — Structure (superpowers:dispatching-parallel-agents, батч 4–6).** Для каждой страницы dispatch'ится один subagent с **полным неурезанным** текстом промта [`universal-rules-pbn/promts/Промт для разработки структуры страницы.md`](promts/Промт%20для%20разработки%20структуры%20страницы.md) + project context + v1 бриф + Stage A deep-research. Выход: `research/structures/{slug}.md` уровня 400–900 строк (все 7 шагов промта). Template инструкции: [`universal-rules-pbn/templates/structure-subagent-prompt.md`](templates/structure-subagent-prompt.md).

**Stage C — Content + HTML build (superpowers:dispatching-parallel-agents, батч 2–3).** Для каждой страницы dispatch'ится один subagent с **полным неурезанным** текстом промта [`universal-rules-pbn/templates/content-subagent-prompt.md`](templates/content-subagent-prompt.md) + project context + бриф + утверждённая структура из Stage B + deep-research + партиалы проекта. Выход: production-ready HTML-файл (обычно `public/{slug}/index.html`), 1500+ слов для commercial / 2500+ для YMYL, с полным JSON-LD @graph, FAQ слово-в-слово с FAQPage, inline citations, без em-dash.

**Почему батчи Stage C меньше (2–3, не 4–6):** HTML-страница 800–1500 строк с JSON-LD тяжелее структуры, 4+ subagent'ов одновременно → поздняя truncation (обрезанная schema / FAQ / последняя H2 в конце генерации). Stage B и Stage C НЕ бьют в DeerFlow — concurrency-бага там нет, лимитирует только output budget.

**Правило через все три стадии:** один subagent = одна страница. Запрет на многостраничные структуры/HTML в одном потоке — это корень проблемы "сжатых v1-структур" (обрезанные schema, пропущенные H2, урезанный JSON-LD). Каждая страница — изолированный контекст субагента.

Full recipe + antipatterns — [RULE-PAGE-CREATION-PIPELINE §ШАГ 3](RULE-PAGE-CREATION-PIPELINE.md) (Stage B) и [§ШАГ 4](RULE-PAGE-CREATION-PIPELINE.md) (Stage C).

### Дополнительные parallelization tracks (вне three-stage pipeline)

Кроме Stage B/C (structures/content генерация новых страниц), `dispatching-parallel-agents` используется в четырёх самостоятельных workflow'ах. У каждого свой шаблон subagent'а и свой batch size.

#### Track 1 — Site-wide SEO audit (батч 4–6)

**Когда:** аудит существующего сайта клиента по [`seo_audit_checklist_drmax_2026.md`](seo_audit_checklist_drmax_2026.md) + [техническому чек-листу](Чек%20лист%20на%20технический,%20SEO%20аудит%20сайта%20и%20аудит%20индексации.md). 30+ URL — сиквенциальный аудит занимает часы, параллельный — минуты.

**Правило:** один subagent = один URL. Каждый subagent фетчит live page, применяет секции T → E¹ → E² → A, пишет `audit/findings/{slug}.md` с severity (P0/P1/P2), evidence (HTML snippets), remediation. Template: [`universal-rules-pbn/templates/audit-subagent-prompt.md`](templates/audit-subagent-prompt.md).

**Батч 4–6 safe:** per-URL audit = read + compare, не heavy generation; output ≈150–400 строк findings; только WebFetch, без DeerFlow → без concurrency-бага. При включении Lighthouse CLI снижать до 3.

**Parent после сбора:** consolidate findings в `audit/SUMMARY.md`, дедуплицировать site-wide паттерны (если 20 страниц без hreflang — это один site-wide finding, не 20 page-level).

#### Track 2 — Content refresh (батч 2–3)

**Когда:** закон изменился / данные устарели / major SERP shift → 20+ старых страниц надо переписать без перестройки архитектуры.

**Правило:** один subagent = одна страница. **Reuse существующего template** [`universal-rules-pbn/templates/content-subagent-prompt.md`](templates/content-subagent-prompt.md) в §Refresh mode. Parent передаёт `REFRESH=true` + путь к существующему HTML. Subagent preserves stable `@id`, canonical, `datePublished`; обновляет `dateModified`; переписывает только изменившиеся блоки (не churn ради churn).

**Батч 2–3:** те же ограничения что и у Stage C (HTML + JSON-LD тяжело по токенам).

**Guardrail:** если @id URL или URL slug меняется — subagent флагит громко, parent должен добавить 301-redirect до deploy. FAQ удалённые вопросы — anchor redirects или флаг на parent.

#### Track 3 — Multilang translation (батч 2–3)

**Когда:** готовый сайт на source-locale (обычно EN) переводится на DE/RU/ES/FR и т.д.

**Правило:** один subagent = одна пара (page × locale). Template: [`universal-rules-pbn/templates/translation-subagent-prompt.md`](templates/translation-subagent-prompt.md). Требует на вход `locales/_glossary-{locale}.md` + `locales/_locale-rules-{locale}.md` (если нет — subagent возвращает `NEEDS LOCALE SETUP`, не гадает).

**Трансформации:** `<html lang>`, title/meta, H1/H2/H3/prose, FAQ HTML + JSON-LD parity в target language, hreflang cluster reciprocal, `inLanguage` в schema, internal links в locale path, alt texts. НЕ меняет: числа, даты, статьи закона, regulator names (если нет в glossary), global `@id`, outbound citation URLs.

**Батч 2–3:** full HTML per locale = тяжело, как Stage C.

#### Track 4 — Author bios / персоны (батч 4–6)

**Когда:** новый клиент, нужны 10+ author/reviewer pages одновременно.

**Правило:** один subagent = один автор. Template: [`universal-rules-pbn/templates/author-bio-subagent-prompt.md`](templates/author-bio-subagent-prompt.md). Выход: bio HTML на `/authors/{author_id}/` + Person/ProfilePage schema + связь с `AUTHORS-MAP.md`.

**Guardrail: NO fabrication.** Subagent не выдумывает credentials, employers, years, memberships, social links. Если `PERSONAS.md` entry DRAFT или пустой — return `NEEDS PERSONA DATA`, parent заполняет вручную с клиентом. Headshot = placeholder до реального файла от клиента.

**Батч 4–6 safe:** bio = 300–800 words + легкая Person schema, 200–400 строк HTML. Нет тяжёлого @graph.

#### Сводная таблица batch sizes

| Track | Batch | Почему такой batch |
|---|---|---|
| Stage A Research (DeerFlow) | 1 (sequential) | DeerFlow dev-mode concurrency-баг |
| Stage B Structure | 4–6 | Структура 400–900 строк, no deep JSON-LD |
| Stage C Content / Refresh / Translation | 2–3 | HTML + full @graph = 800–1500 строк, late-truncation risk |
| Site-wide audit | 4–6 | Read + compare, findings 150–400 строк |
| Author bios | 4–6 | Лёгкий bio + Person schema |

### Массовое content production (кластер на 50 страниц)

```
1. brainstorming          → утвердить структуру, tone, partials
2. writing-plans          → 50 задач по 2-5 мин каждая
3. Three-stage pipeline (см. выше):
   Stage A — Research   → DeerFlow sequential (1 page at a time)
   Stage B — Structure  → dispatching-parallel-agents, батч 4–6
   Stage C — Content    → dispatching-parallel-agents, батч 2–3
```

Для dev/infra задач (формы, JS-логика, API) — `subagent-driven-development` автономно часами без deviation. Для contents pages — Three-stage выше, НЕ «dispatching-parallel 5-10 сразу» (этот подход давал сжатые страницы).

---

## ВЗАИМОДЕЙСТВИЕ С ДРУГИМИ RULES

- **RULE-PAGE-CREATION-PIPELINE.md** — конкретный SEO-pipeline; Superpowers даёт process-дисциплину поверх него
- **RULE-DEEP-RESEARCH.md** — research-этап; `brainstorming` срабатывает ДО research чтобы уточнить что именно искать
- **RULE-DEPLOYMENT.md** — deployment checklist; `verification-before-completion` + `finishing-a-development-branch` обязательны перед пушем
- **RULE-NEVER-DO.md** — чёрный список; Superpowers усиливает через `receiving-code-review` (verify feedback, not blind agreement)
- **RULE-COMMON-PITFALLS.md** — `systematic-debugging` помогает ловить pitfalls через root-cause анализ
- **RULE-AUTOMATION.md** — `writing-skills` позволяет кодифицировать SEO-паттерны в собственные скиллы

---

## TRIGGER-ПРИМЕРЫ (что автоматически активирует скиллы)

- «давай сделаем посадочную для X» → `brainstorming` (creative work)
- «запусти весь сайт по плану X» → `writing-plans` → `executing-plans`
- «есть баг с формой» → `systematic-debugging`
- «всё готово, пушим» → `verification-before-completion` → `finishing-a-development-branch`
- «сделай 30 страниц по кластеру» → Three-stage pipeline: Stage A DeerFlow sequential → Stage B `dispatching-parallel-agents` батч 4–6 (structures) → Stage C `dispatching-parallel-agents` батч 2–3 (HTML)
- «нужно тест-драйв для формы» → `test-driven-development`
- «ревью от Gemini пришло — вот» → `receiving-code-review`

---

## ВАЖНО

1. **Скиллы срабатывают сами.** Не нужно вызывать `Skill superpowers:brainstorming` руками — Claude видит триггер в сообщении и активирует.
2. **Override через CLAUDE.md проекта.** Если для конкретного клиента не нужен TDD (например, чистый static-контент без динамики) — пропиши в CLAUDE.md этого проекта.
3. **Skill-тool-first.** Даже на «простой» вопрос Claude должен проверять скиллы ПЕРЕД ответом (правило из `using-superpowers`).
4. **Не дублировать source.** После установки через `/plugin install` source-папки `superpowers-main` не нужно — Claude Code читает только `~/.claude/plugins/cache/`.

---

## ОБНОВЛЕНИЕ

```
/plugin update superpowers@claude-plugins-official
```

Актуальную версию можно смотреть: `cat ~/.claude/plugins/installed_plugins.json | grep version`
