---
name: seo-audit
description: Проводит структурированный SEO-аудит сайта по фазам — снапшот → robots → sitemaps → per-page meta/headings/content/schema → HTTP-headers → структура → cross-page → diff с предыдущим аудитом → verifier. Триггеры — пользователь пишет «проведи SEO-аудит», «сделай аудит сайта», «проверь сайт по SEO», «/seo-audit», или просит проверить robots.txt + sitemap + мета-теги в комплексе. НЕ запускай для одиночных вопросов вроде «проверь только title главной» — для них работай напрямую без скилла.
---

# Skill: seo-audit

Полный технический SEO-аудит сайта: реальный `curl`, парсинг HTML/XML, структурированный отчёт с приоритизацией P1/P2/P3, привязка каждого утверждения к источнику.

## Когда вызывать

Триггерные фразы пользователя:
- «проведи SEO-аудит / сделай аудит сайта / проверь сайт по SEO»
- «/seo-audit [домен]»
- «проверь robots.txt и sitemap и мета у [сайт]» (комплексная проверка ≥3 областей)

НЕ вызывать для:
- Одиночных вопросов: «проверь title главной», «есть ли у сайта robots.txt» — отвечай напрямую
- Анализа уже скачанного отчёта без новой проверки

## Входы

- **Домен** (обязателен): URL сайта, например `https://resultup.agency`
- **Профиль глубины** (опционально, по умолчанию `standard`): `quick` / `standard` / `deep` — см. `profiles/`
- **Рабочий каталог проекта** (опционально): где лежит `CLAUDE.md` проекта и куда писать `snapshots/` + `audits/`. По умолчанию — текущий `cwd`.

Если проект не определён — спросить пользователя, прежде чем что-то качать.

## Жёсткие ограничения

ВСЕГДА соблюдать правила из `constraints.md` — это критично для качества аудита. Подмешивай их в каждую фазу.

## Workflow — фазы (14 базовых + 2 deep-only)

| # | Фаза | Файл-чеклист | Что производит |
|---|---|---|---|
| 0 | Контекст и детект CMS | `checks/00-context.md` | `parsed/00-context.json` (CMS, тех.стек, известные особенности из CLAUDE.md) |
| 1 | Снапшот сайта | `checks/01-snapshot.md` | `snapshots/YYYY-MM-DD/` (robots.txt + все sitemap'ы + HTML главной) |
| 2 | Анализ robots.txt | `checks/02-robots.md` | `parsed/02-robots.json` |
| 3 | Анализ sitemap'ов | `checks/03-sitemaps.md` | `parsed/03-sitemaps.json` |
| 4 | Выбор ключевых URL | `checks/04-url-selection.md` | `parsed/04-key-urls.json` |
| 5 | Per-page: head/мета | `checks/05-meta-head.md` | `parsed/05-meta-head.json` |
| 6 | Per-page: H1–H6 | `checks/06-headings.md` | `parsed/06-headings.json` |
| 7 | Per-page: контент | `checks/07-content.md` | `parsed/07-content.json` |
| 8 | Per-page: Schema.org / JSON-LD | `checks/08-schema.md` | `parsed/08-schema.json` |
| 9 | HTTP-заголовки и доступность | `checks/09-http-headers.md` | `parsed/09-http.json` |
| 10 | Структура сайта (дерево, сироты) | `checks/10-structure.md` | `parsed/10-structure.json` |
| 11 | Cross-page (дубли, title=H1) | `checks/11-cross-page.md` | `parsed/11-cross.json` |
| 12 | Diff с предыдущим аудитом | `checks/12-diff.md` | `parsed/12-diff.json` (если есть `audits/` ранее) |
| 13 | T.E.E.A. scoring (drmax) — **только `deep`** | `checks/13-trust-teea.md` | `parsed/13-teea.json` |
| 14 | Индексация и техаудит (RU) — **только `deep`** | `checks/14-indexing.md` | `parsed/14-indexing.json` |
| 15 | CI/cron-workflow'ы (auto-publish health) — **если есть репо + `.github/workflows/`** | `checks/15-ci-workflows.md` | `parsed/15-ci.json` |
| 99 | Verifier — каждое утверждение имеет источник | `checks/99-verify.md` | флаг готовности |

> Фазы 13–14 (консолидация drmax + RU-индексация) выполняются только в профиле `deep`. `quick`/`standard` их пропускают.
> Фаза 15 (здоровье cron auto-publish — ловит молча упавший `Weekly blog publish` / `git push` 403) выполняется в любом профиле, **только если** аудит идёт из репозитория проекта с `.github/workflows/*.yml`. Без доступа к репо — помечается «не проверено».

После всех фаз: собрать отчёт по шаблону `templates/audit-report.md`, сохранить в `audits/YYYY-MM-DD-audit.md`. Затем — фаза дополнений в `CLAUDE.md` проекта по шаблону `templates/claude-md-additions.md`.

## Скрипты (используются модулями)

Все Python-скрипты в `scripts/` — самодостаточные, принимают аргументы, печатают JSON в stdout. Вызывать через `python3 ~/.claude/skills/seo-audit/scripts/<name>.py <args>`.

- `parse_html.py URL_ИЛИ_ФАЙЛ` — извлекает title/meta/og/twitter/canonical/robots/H1-H6/img/links/JSON-LD
- `parse_sitemap.py URL_ИЛИ_ФАЙЛ [--recurse]` — URL+lastmod, по индексу рекурсивно
- `build_url_tree.py < URL_LIST.txt` — дерево, глубина, сироты, толстые узлы
- `check_robots_vs_sitemap.py ROBOTS.txt SITEMAP_JSON` — конфликты Disallow vs URL
- `compare_audits.py OLD.md NEW.md` — diff P1/P2/P3
- `url_picker.py SITEMAP_JSON --profile standard` — отбор ключевых URL

## Промежуточные артефакты

Каждая фаза пишет JSON в `snapshots/YYYY-MM-DD/parsed/<NN>-<topic>.json`. Это контракт между фазами: шаблон отчёта читает JSON-ы, а не висящий контекст. Безопасно при сжатии контекста.

## Профили глубины

См. `profiles/{quick,standard,deep}.md`. По умолчанию — `standard`.

| Профиль | URL для per-page | HTTP spot-check | Бюджет |
|---|---|---|---|
| quick | 1 (главная) | 5 случайных | ~5 мин |
| standard | 8–12 (главная + корни 1-го + представители толстых разделов + листинги) | 30 случайных | ~20 мин |
| deep | до 50 (sampling по картам) | 200 случайных + linking depth | ~60 мин |

## Кеш снапшота

Если `snapshots/YYYY-MM-DD/` уже существует — спросить:
- использовать существующий снапшот (только перепрогнать аудит)
- перевыкачать всё (затрёт)

Никогда не затирать без подтверждения.

## Формат вызова скрипта в коде модуля

Когда модуль `checks/NN-*.md` указывает «запусти `parse_html.py`», подразумевается:

```bash
python3 ~/.claude/skills/seo-audit/scripts/parse_html.py <args> > snapshots/YYYY-MM-DD/parsed/<NN>-<topic>.json
```

## Финальный отчёт

Шаблон: `templates/audit-report.md`. Структура:
1. Шапка (дата, домен, снапшот, профиль)
2. Динамика с прошлого аудита (если был)
3. Критичные проблемы (P1)
4. Важные замечания (P2)
5. Рекомендации (P3)
6. Детальные результаты (по фазам 0–11)
7. Что не проверено

## Что НЕ делает скилл

Явно сообщить пользователю в начале и в финальной секции отчёта:
- НЕТ Lighthouse / CLS / LCP / INP — нет headless-браузера
- НЕТ рендера JS — анализ статического HTML, отдаваемого сервером
- НЕТ данных индексации (Search Console, Я.Вебмастер)
- НЕТ трафика, позиций, частотностей — данных нет
- НЕТ обхода защищённого контента (auth, captcha)

## Этика

Если домен — не клиентский (нет упоминания в CLAUDE.md, нет договора), предупредить пользователя: «Это аудит чужого сайта. Убедитесь, что у вас есть согласие, и не повышайте rate выше дефолтного».
