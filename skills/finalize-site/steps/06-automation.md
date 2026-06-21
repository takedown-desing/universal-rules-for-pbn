# Фаза 6 — Автоматизация публикации

**Источник:** `website-final-rules.md §11` + чеклист «ПУБЛИКАЦИЯ».
**См. также:** `RULE-AUTOMATION.md` (`build-partials.js → add_schema.js → generate_sitemap.js → generate_redirects.js → seo-checklist-audit.js → wrangler deploy`; **§«commit-back contract»**), `RULE-CONTENT-CALENDAR.md`, `RULE-COMMON-PITFALLS.md §1` (4 места синхронизации scheduled-постов), `skills/seo-audit/checks/15-ci-workflows.md` (эталон здорового workflow + причины молчаливых падений).

## Настроить

- [ ] Блог и отложенные страницы — публикация **по cron из GitHub Actions**, без ручных команд.
- [ ] Половина страниц публикуется сразу при деплое, половина — по расписанию (раз в 2 дня).
- [ ] При каждой публикации/пересборке: проверка ссылок + обновление `sitemap.xml` + перелинковка со старыми.
- [ ] Новые страницы автоматически добавляются в sitemap.
- [ ] Синхронизация scheduled-поста в 4 местах (blog hub, sitemap.xml, html sitemap, снятие noindex) — см. `RULE-COMMON-PITFALLS.md §1`.

## Commit-back contract (ОБЯЗАТЕЛЬНО для любого workflow, который `git push`-ит в repo)

Касается auto-publish и heartbeat-шагов (всё, что коммитит/пушит обратно). Полный контракт — `RULE-AUTOMATION.md §«commit-back contract»`. Минимум до активации:

- [ ] **`permissions: contents: write`** на уровне workflow (или job). **Без него дефолтный `GITHUB_TOKEN` read-only → `git push` = `403`, job падает ~через минуту ПОСЛЕ успешного деплоя** («Failed in 1 minute and N seconds»). Причина №1 молчаливых падений — из письма-уведомления не видна.
- [ ] `git pull --rebase origin <BRANCH>` перед `git push` (иначе non-fast-forward).
- [ ] ветка в `push origin <BRANCH>` == `--branch=<BRANCH>` == `git branch --show-current`.
- [ ] пустая очередь скипает публикацию через `id: check` + `if: steps.check.outputs.skip == 'false'` (а не `exit 0` внутри шага).
- [ ] есть `workflow_dispatch:` — иначе обязательный прогон ниже невозможен.

## СТОП-точки

Включение cron/GitHub Actions workflow в прод — подтверждение.

## Обязательный прогон (verification — НЕ пропускать)

Деплой сайта мог пройти, а commit-back/heartbeat-шаг — упасть; **«сайт обновился» ≠ «job зелёный»**. Поэтому фаза НЕ закрыта, пока workflow не прогнан целиком через `workflow_dispatch` и **все** его шаги не `success`:

```bash
# 1. прогнать вручную (не ждать cron)
gh workflow run <publish-workflow>.yml --ref <BRANCH>

# 2. дождаться завершения последнего прогона
gh run list --workflow=<publish-workflow>.yml --limit 1
gh run watch <run-id>

# 3. проверить КАЖДЫЙ шаг, а не только деплой
gh run view <run-id> --json jobs \
  -q '.jobs[].steps[] | "\(.conclusion)\t\(.name)"'
#    → ни одного failure; commit-back/heartbeat-шаг тоже success
# при падении — причина:
gh run view <run-id> --log-failed | tail -40
```

Любой `failure` (особенно на commit-back/heartbeat) → починить по контракту выше и **прогнать заново**, пока не будет полностью зелёного прогона. (Без `gh` — то же через GitHub REST API: `POST .../workflows/<file>/dispatches`, затем `GET .../runs/<id>/jobs` и проверить `conclusion` каждого step.)

## Выход

Автопубликация настроена; **publish-workflow прогнан целиком через `workflow_dispatch`, все шаги (включая commit-back/heartbeat) — `success`**; запись в `master.md` (дата, run-id/ссылка на зелёный прогон).
