# Фаза 15 — CI/CD и cron-workflow'ы (auto-publish health)

**Цель**: поймать «тихо упавшие» GitHub Actions, прежде всего scheduled **auto-publish** (`Weekly blog publish`, `Auto-Publish Blog Articles`, `Auto-Publish Scheduled Guides`). Эти workflow'ы падают молча: сайт уже задеплоен и выглядит живым, а cron-публикация неделями не проходит — уведомление «All jobs have failed» приходит на почту и теряется.

**Когда выполнять**: только если у проекта есть `.github/workflows/*.yml` И есть локальный доступ к репозиторию (`cwd` — это репозиторий проекта). Если аудит идёт только по живому домену без репозитория — пометить фазу как «не проверено» и сказать пользователю проверить Actions вручную.

**Связанные правила**: `RULE-AUTOMATION.md` (cron commit-back contract), `RULE-COMMON-PITFALLS.md §1`, `NEW-SITE-CHECKLIST.md §ШАГ 3`.

## Почему это P1

`git push` из cron-job'а — самая хрупкая точка пайплайна. Топ-причины падения (по убыванию частоты):

1. **Нет `permissions: contents: write`** в workflow → дефолтный `GITHUB_TOKEN` read-only → `git push` отдаёт `403 Permission denied` (job падает ~через минуту, уже ПОСЛЕ публикующего скрипта — ровно профиль «Failed in 1 minute and N seconds»). **Это причина №1 и её не видно из письма-уведомления — только в логах run'а.**
2. **Non-fast-forward push** — ветку кто-то/что-то двигало после checkout → `git push` rejected (`fetch first`). Нужен `git pull --rebase` перед push.
3. **Расхождение ветки** — `git push origin BRANCH` / `--branch=BRANCH` ≠ реальная ветка (`main` vs `master`).
4. **Пустая очередь не скипает job** — `exit 0` внутри шага завершает только шаг; следующий публикующий шаг всё равно бежит на пустой очереди и падает. Нужен `id: check` + `if: steps.check.outputs.skip == 'false'` на всех последующих шагах.
5. **Протухший/чужой secret** — `CLOUDFLARE_API_TOKEN` истёк или от другого проекта; `project-name` ≠ Cloudflare dashboard.
6. **Нет commit-back шага** — публикация проходит, но не коммитится → следующий run публикует то же самое / падает на дубле.

## Что проверять

### A. Статус последних прогонов (динамика — самое важное)

```bash
# Все workflow'ы и их последние run'ы
gh run list --limit 20

# Точечно по scheduled-публикации (подставить имя файла workflow'а)
gh run list --workflow=auto-publish.yml --limit 5
gh run list --workflow=auto-publish-guides.yml --limit 5
```

- Любой `failure` / `startup_failure` у scheduled workflow за последние прогоны → **P1**.
- Серия зелёных, но последний `failure` → P1 (свежая регрессия).
- Если в репо есть cron-workflow, но в `gh run list` по нему **0 прогонов** → P2 (cron не активировался / workflow никогда не тестировался через `workflow_dispatch`).

Достать причину упавшего run'а (те самые «2 annotations» из письма):

```bash
gh run view <run-id> --log-failed | tail -40
```

Классифицировать по таблице причин выше.

### B. Статический линт workflow-файлов (ловит причину ДО следующего cron)

Для каждого `.github/workflows/*.yml`, где есть `git push` / commit-back:

```bash
for f in .github/workflows/*.yml; do
  echo "=== $f ==="
  grep -nE 'permissions:|contents:\s*write|git push|pull --rebase|--branch=|origin ' "$f"
done
```

Чек-лист на каждый commit-back workflow:

- [ ] есть блок `permissions:` с `contents: write` (на уровне workflow или job) — **если нет → P1**
- [ ] перед `git push` есть `git pull --rebase origin <BRANCH>` — если нет → P2
- [ ] ветка в `git push origin <BRANCH>` == ветка в `wrangler ... --branch=<BRANCH>` == реальная ветка репо (`git branch --show-current`) — расхождение → P1
- [ ] присутствует шаг commit-back (`git add` + `git commit` + `git push`) — нет → P1
- [ ] пустая очередь скипает публикацию через `id: check` + `if: steps.check.outputs.skip == 'false'` (а не `exit 0` внутри шага) — нет → P2
- [ ] есть `workflow_dispatch:` (можно прогнать вручную для теста) — нет → P3

### C. Сверка secret'ов и project-name

```bash
gh secret list                       # должны быть CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID
grep -n 'project-name=' .github/workflows/*.yml
```

- Secret отсутствует → P1. `project-name` не совпадает с Cloudflare dashboard → P1 (проверить вручную, имя из dashboard).

## Каноничный «здоровый» commit-back workflow (эталон для сравнения)

```yaml
name: Auto-Publish Blog Articles
on:
  schedule:
    - cron: '0 9 * * 3'
  workflow_dispatch:

permissions:
  contents: write          # ← без этого git push = 403, job падает ~через минуту

jobs:
  publish-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Check queue
        id: check
        run: |
          if [ -z "$(ls -A blog/queue/ 2>/dev/null)" ]; then
            echo "skip=true" >> $GITHUB_OUTPUT
          else
            echo "skip=false" >> $GITHUB_OUTPUT
          fi

      - name: Publish next article
        if: steps.check.outputs.skip == 'false'
        run: python3 publish.py

      - name: Commit back to repo
        if: steps.check.outputs.skip == 'false'
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add -A
          git diff --cached --quiet || git commit -m "auto-publish: blog $(date +%Y-%m-%d)"
          git pull --rebase origin BRANCH_NAME      # ← избегаем non-fast-forward
          git push origin BRANCH_NAME

      - if: steps.check.outputs.skip == 'false'
        uses: cloudflare/wrangler-action@v3
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          command: pages deploy DEPLOY_DIR --project-name=PROJECT_NAME --branch=BRANCH_NAME --commit-dirty=true
```

## Выход

`snapshots/YYYY-MM-DD/parsed/15-ci.json`:

```json
{
  "has_repo_access": true,
  "workflows": [
    {
      "file": ".github/workflows/auto-publish.yml",
      "is_commit_back": true,
      "last_runs": [{"status": "failure", "started": "2026-06-09"}],
      "has_permissions_write": false,
      "has_rebase_before_push": false,
      "queue_skip_guard": false,
      "branch_aligned": true,
      "issues": [
        {"severity": "P1", "msg": "Нет permissions: contents: write → git push отдаёт 403; последний cron-run failure"},
        {"severity": "P2", "msg": "Нет git pull --rebase перед push"},
        {"severity": "P2", "msg": "Пустая очередь не скипает job (exit 0 вместо if-guard)"}
      ]
    }
  ]
}
```

## В отчёте

- Таблица: workflow → статус последнего run'а → найденные дефекты contract'а.
- Любой упавший scheduled-publish или отсутствие `permissions: contents: write` → в раздел P1 с конкретным fix-патчем YAML.
- Если репозитория нет под рукой — явно: «CI/cron-workflow'ы не проверены (нет доступа к репо); проверьте вкладку Actions вручную».
