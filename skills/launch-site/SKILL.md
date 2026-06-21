---
name: launch-site
description: Технический деплой-bootstrap нового сайта на домен — CLAUDE.md+master.md и привязка к universal-rules-pbn, Cloudflare Pages проект, GitHub репозиторий + secrets, GitHub Actions (deploy + auto-publish cron), блоки master.md, финальная проверка CI/CD. Триггеры — «разверни сайт на домен», «настрой деплой/CI», «подключи Cloudflare и GitHub Actions», «/launch-site». НЕ путать с post-launch доводкой форм/персонажей (→ /finalize-site).
---

# Skill: launch-site

Оркестратор технического запуска на домен. Исполняемая форма `NEW-SITE-CHECKLIST.md`: bootstrap → Cloudflare →
GitHub → Actions → master.md → проверка. Это инфраструктура и CI/CD; настройка форм/email/персонажей/SEO **после**
домена — отдельный `/finalize-site`.

```
UNIVERSAL_RULES = ~/seomachine/universal-rules-pbn
```

Канонический текст — `$UNIVERSAL_RULES/NEW-SITE-CHECKLIST.md` (+ `CHECKLIST-LAUNCH.md §1–2` по инфре/ключам).
Модули `steps/*.md` ссылаются на шаги, не дублируют.

## Когда вызывать / не вызывать

- **ДА:** сайт собран (цепочка до `/design-site` пройдена), нужно поставить на домен с CI/CD.
- **НЕТ:** post-launch конфигурация (формы/персонажи/автоматизация) → `/finalize-site`; сборка сайта → цепочка `/collect-queries` … `/design-site`.

## Природа работы и контроль

DO-работа с инфраструктурой и секретами. `constraints.md` обязателен. **СТОП перед каждым изменяющим действием**
(создание CF-проекта, привязка домена, добавление secrets, активация cron workflow).

## Workflow — шаги

| # | Шаг | Модуль | Артефакт / gate |
|---|---|---|---|
| 0 | Bootstrap + привязка к universal-rules-pbn | `steps/00-bootstrap.md` | `CLAUDE.md` + `master.md`, @import universal-rules-pbn |
| 1 | Cloudflare Pages проект | `steps/01-cloudflare.md` | проект создан, домен привязан, API token |
| 2 | GitHub репо + secrets | `steps/02-github.md` | приватный репо, secrets (CF token/account_id) |
| 3 | GitHub Actions (deploy + auto-publish) | `steps/03-actions.md` | `deploy.yml` + `auto-publish.yml` |
| 4 | master.md (Client Brief + Deployment) | `steps/04-master-md.md` | блоки заполнены |
| 5 | Финальная проверка CI/CD | `steps/05-verify.md` | первый успешный run, сайт открывается |

После запуска: post-launch доводка → `/finalize-site`; новые страницы → per-page цепочка (`/page-research` → … → `/design-site` выборочно по slug).

## Жёсткие ограничения

`constraints.md` — секреты только в `credentials.md` (gitignored) и env vars CF; один сайт = один CF+GitHub;
подтверждение перед инфра-изменениями; запись в `master.md` после каждого шага.
