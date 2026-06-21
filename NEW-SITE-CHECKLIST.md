# NEW SITE CHECKLIST
# Выполнять при создании каждого нового сайта. Без исключений.

> Нарушение порядка ведёт к конфликтам между проектами, падению деплоев и потере времени.

---

## ШАГ 0 — BOOTSTRAP: создать CLAUDE.md + master.md, привязать к canonical universal-rules-pbn

**Convention (2026-04-24+):** universal-rules-pbn **не копируется** в новый проект. Вместо этого CLAUDE.md проекта ссылается на `~/seomachine/universal-rules-pbn\` абсолютным путём через `@import`. Правки canonical прилетают во все активные проекты автоматически на следующей сессии.

**Твой workflow (естественным языком в Claude Code):**

1. Создал папку нового проекта любым способом — File Explorer, распаковка архива из starter-template, `git clone`, неважно.
2. Открыл Claude Code в этой папке.
3. Сказал Claude Code одну из фраз:
   - «создай CLAUDE.md, перелинкуй с universal-rules-pbn»
   - «подключи универсальные правила»
   - «это новый проект, подтяни правила»
   - «создай мастер-файл»
4. Claude Code:
   - Копирует `~/seomachine/universal-rules-pbn\templates\CLAUDE-template.md` → `{new-project}/CLAUDE.md`, подменяя `{PROJECT_NAME}` на имя папки.
   - Копирует `~/seomachine/universal-rules-pbn\templates\master-template.md` → `{new-project}/master.md`.
   - Никаких других файлов из universal-rules-pbn не копирует.
5. Ты открываешь `master.md` и заполняешь §Client Brief + §Competitors по brief'у клиента. §Deployment оставляешь пустой — заполнишь в Шаге 1–4 ниже после создания CF project + GH repo.
6. Дальше работаешь как обычно — Claude Code при старте каждой сессии читает CLAUDE.md → видит @imports → подтягивает все канонические rules в контекст.

**Что НЕ делать:**
- ❌ Копировать `universal-rules-pbn/` целиком в папку проекта (старая convention, отменена)
- ❌ Дублировать содержимое RULE-*.md внутрь project-specific CLAUDE.md
- ❌ Пропускать заполнение `master.md §Competitors` если клиент дал дизайн-референсы — cloner (Gate 2.5) читает оттуда

**Gate 0:** `CLAUDE.md` + `master.md` существуют, CLAUDE.md содержит @imports блок канонических rules, master.md §Client Brief заполнен.

---

## ШАГ 1 — CLOUDFLARE: создать отдельный проект

Каждый сайт = отдельный Cloudflare Pages project с уникальным именем и токеном.

- [ ] Создать Pages project:
```bash
wrangler pages project create [project-name]
```

- [ ] Записать данные проекта в `master.md` (все 4 поля обязательны):

| Параметр | Значение / Примечание |
|---|---|
| Account ID | из Cloudflare dashboard → переписать в `master.md §Deployment` каждого проекта |
| project-name | уникальное имя — точно как в Cloudflare Dashboard |
| API Token | создать отдельный токен с scope: Edit Cloudflare Pages |
| Pages.dev URL | автоматически: `[project-name].pages.dev` |

- [ ] Создать отдельный API Token для этого проекта (не переиспользовать токены других проектов):
```
Cloudflare Dashboard → My Profile → API Tokens → Create Token
Template: Edit Cloudflare Pages
Permissions: Account - Cloudflare Pages - Edit
Account Resources: [этот аккаунт]
```

- [ ] Проверить деплой вручную перед настройкой Actions:
```bash
CLOUDFLARE_API_TOKEN=[новый-токен] \
CLOUDFLARE_ACCOUNT_ID=[account-id-из-master.md] \
npx wrangler pages deploy [папка] \
  --project-name=[project-name] \
  --branch=[ветка]
```

---

## ШАГ 2 — GITHUB: создать отдельный репозиторий

Каждый проект = отдельный приватный repo (один сайт = один репозиторий). Secrets настраиваются только для конкретного repo, не на уровне org/user.

- [ ] Создать новый приватный репозиторий:
```bash
gh repo create [owner]/[repo-name] --private --clone
```

> `[owner]` — твой GitHub user или org, в котором держишь сайты проекта. Указано в `master.md §Deployment` каждого проекта.

> ⚠️ **НИКОГДА** не копировать `.github/workflows/` из другого проекта без замены всех значений. Унаследованный workflow с чужим `project-name` или токеном — главная причина конфликтов.

- [ ] Авторизоваться в gh CLI:
```bash
echo 'ghp_[ваш-PAT]' | gh auth login --with-token
```

- [ ] Установить GitHub Secrets для этого repo:
```bash
# CLOUDFLARE_API_TOKEN — уникальный токен созданный в Шаге 1
gh secret set CLOUDFLARE_API_TOKEN \
  --body '[токен-от-этого-проекта]' \
  --repo [owner]/[repo-name]

# CLOUDFLARE_ACCOUNT_ID — из master.md §Deployment этого проекта
gh secret set CLOUDFLARE_ACCOUNT_ID \
  --body '[account-id-из-master.md]' \
  --repo [owner]/[repo-name]
```

- [ ] Проверить что Secrets установлены (должны появиться оба):
```bash
curl -s -H "Authorization: token ghp_[PAT]" \
  https://api.github.com/repos/[owner]/[repo-name]/actions/secrets \
  | python3 -m json.tool
```

---

## ШАГ 3 — GITHUB ACTIONS: создать workflow с нуля

Workflow создаётся вручную для каждого проекта. Три обязательных параметра нужно заменить: `PROJECT_NAME`, `BRANCH_NAME`, `DEPLOY_DIR`.

### 3.1 Базовый workflow (deploy on push)

Файл: `.github/workflows/deploy.yml`

```yaml
name: Deploy to Cloudflare Pages
on:
  push:
    branches: [BRANCH_NAME]    # ← заменить: main или master
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: cloudflare/wrangler-action@v3
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          command: >
            pages deploy DEPLOY_DIR
            --project-name=PROJECT_NAME
            --branch=BRANCH_NAME
```

### 3.2 Auto-Publish workflow (cron + Python скрипт, для blog/)

Используется когда публикация управляется через `publish.py` (перемещает статью из `blog/queue/` в `blog/`).

Файл: `.github/workflows/auto-publish.yml`

```yaml
name: Auto-Publish Blog Articles
on:
  schedule:
    - cron: '0 9 * * 3'   # каждую среду 09:00 UTC — изменить под проект
  workflow_dispatch:

permissions:
  contents: write          # ⚠️ ОБЯЗАТЕЛЬНО — иначе git push = 403 Permission denied (job падает ~через минуту)

jobs:
  publish-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Check queue
        id: check
        run: |
          if [ -z "$(ls -A blog/queue/ 2>/dev/null)" ]; then
            echo "Queue is empty, skipping"
            echo "skip=true" >> $GITHUB_OUTPUT
          else
            echo "skip=false" >> $GITHUB_OUTPUT
          fi

      - name: Publish next article
        if: steps.check.outputs.skip == 'false'   # ⚠️ exit 0 в шаге НЕ скипает job — нужен if-guard
        run: python3 publish.py

      - name: Commit published article back to repo
        if: steps.check.outputs.skip == 'false'
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add -A
          git diff --cached --quiet || git commit -m "auto-publish: blog $(date +%Y-%m-%d)"
          git pull --rebase origin BRANCH_NAME    # ⚠️ избегаем non-fast-forward rejection
          git push origin BRANCH_NAME

      - if: steps.check.outputs.skip == 'false'
        uses: cloudflare/wrangler-action@v3
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          command: >
            pages deploy DEPLOY_DIR
            --project-name=PROJECT_NAME
            --branch=BRANCH_NAME
            --commit-dirty=true
```

---

### 3.3 Auto-Publish Scheduled Guides (cron + папка drafts/)

Используется когда гайды лежат в `drafts/guides/` и публикуются по одному в неделю через `mv`.  
**Именно отсутствие commit-back шага и неверная ветка — главные причины падения этого workflow.**

Файл: `.github/workflows/auto-publish-guides.yml`

```yaml
name: Auto-Publish Scheduled Guides
on:
  schedule:
    - cron: '0 9 * * 0'   # каждое воскресенье 09:00 UTC — изменить под проект
  workflow_dispatch:

permissions:
  contents: write          # ⚠️ ОБЯЗАТЕЛЬНО — иначе git push = 403 Permission denied (job падает ~через минуту)

jobs:
  publish-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-node@v4
        with:
          node-version: '20'

      - name: Install dependencies
        run: npm install --prefer-offline 2>/dev/null || true

      - name: Check drafts queue
        id: check
        run: |
          if [ -z "$(ls -A drafts/guides/ 2>/dev/null)" ]; then
            echo "No guides in queue, skipping"
            echo "skip=true" >> $GITHUB_OUTPUT
          else
            echo "skip=false" >> $GITHUB_OUTPUT
          fi

      - name: Publish next guide
        if: steps.check.outputs.skip == 'false'
        run: |
          SLUG=$(ls drafts/guides/ | sort | head -1)
          echo "Publishing guide: $SLUG"
          mkdir -p output/guides
          mv "drafts/guides/$SLUG" "output/guides/$SLUG"
          node add_schema.js "$(pwd)/output"
          node generate_sitemap.js
          node generate_redirects.js output

      # ⚠️ ОБЯЗАТЕЛЬНЫЙ ШАГ — без него следующий запуск попытается
      # опубликовать тот же гайд повторно
      - name: Commit changes back to repo
        if: steps.check.outputs.skip == 'false'
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add output/guides/ drafts/guides/ output/sitemap.xml output/_redirects
          git diff --cached --quiet || git commit -m "auto-publish: guide $(date +%Y-%m-%d)"
          git pull --rebase origin BRANCH_NAME    # ⚠️ избегаем non-fast-forward rejection
          git push origin BRANCH_NAME

      - name: Deploy to Cloudflare Pages
        if: steps.check.outputs.skip == 'false'
        uses: cloudflare/wrangler-action@v3
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          command: >
            pages deploy DEPLOY_DIR
            --project-name=PROJECT_NAME
            --branch=BRANCH_NAME
            --commit-dirty=true
```

> ⚠️ **КРИТИЧНО для cron workflows (топ-3 причины падения «All jobs have failed»):**
> 1. **`permissions: contents: write`** на уровне workflow — без него дефолтный `GITHUB_TOKEN` read-only, и `git push` отдаёт `403 Permission denied`. Job падает уже ПОСЛЕ публикующего скрипта (~через минуту) — это и есть «Failed in 1 minute and N seconds» в уведомлении. **Не виден из письма — только в логах run'а (`gh run view <id> --log-failed`).**
> 2. **Ветка** в `git push origin BRANCH_NAME` и в `wrangler pages deploy --branch=BRANCH_NAME` должна совпадать с реальной (`git branch --show-current`). Расхождение `main` vs `master` — частая причина.
> 3. **`git pull --rebase origin BRANCH_NAME` перед push** — иначе non-fast-forward rejection, если ветку двигали после checkout (предыдущий auto-commit, параллельный run).

---

### Что подставить в workflow

| Параметр | Что подставить |
|---|---|
| `PROJECT_NAME` | точное имя из Cloudflare Pages dashboard |
| `BRANCH_NAME` | `main` или `master` — **проверить через `git branch`** |
| `DEPLOY_DIR` | `deploy`, `output` или `.` — зависит от структуры проекта |

### Checklist перед активацией cron workflow

- [ ] **`permissions: contents: write`** присутствует в workflow (иначе `git push` = 403)
- [ ] `BRANCH_NAME` в workflow совпадает с `git branch --show-current` в репозитории
- [ ] Папка очереди существует (`drafts/guides/` или `blog/queue/`)
- [ ] Пустая очередь скипает публикацию через `id: check` + `if: steps.check.outputs.skip == 'false'` (а НЕ `exit 0` внутри шага)
- [ ] Шаг `commit back to repo` присутствует и содержит `git pull --rebase origin BRANCH_NAME` перед `git push`
- [ ] Workflow протестирован вручную через `workflow_dispatch` до первого cron запуска:
```bash
gh workflow run auto-publish-guides.yml \
  --repo [owner]/[repo-name] \
  --ref BRANCH_NAME
```

---

## ШАГ 4 — MASTER.MD: обязательные блоки (Client Brief + Deployment)

`master.md` — **единый источник правды** для проекта: bief клиента и deployment credentials. Без него невозможно восстановить контекст при следующей сессии и невозможно автоматически запустить design reconnaissance (Шаг 2.5 [RULE-PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md)).

### 4.1 Client Brief (обязательно на старте)

Fixed-format секция — `ai-website-cloner` Шаг 2.5 читает `## Competitors` автоматически, поэтому структура обязательна.

```markdown
## Client brief

- **Domain:**            [project-name].com
- **Industry / niche:**  [financial services / legal / crypto / …]
- **Primary jurisdiction:** [CH / DE / SG / …]
- **Audience:**          [описание одной строкой]
- **Core offering:**     [что продаём — одна строка]
- **Languages:**         [en / en+de / en+de+ru / …]
- **Brandbook provided:** [yes / no / partial]
- **Client design direction:** [короткое описание: «строгий финансовый» / «modern editorial» / «cards-heavy»]

## Competitors

Fixed format — одна строка на URL, tag в скобках для семантики. `ai-website-cloner` harvest'ит все `[design-reference]`, SERP-анализ (`COMPETITORS.md`) подхватывает `[serp-competitor]`.

- https://competitor-one.com/ [design-reference] — client мнение: "like this hero and nav"
- https://competitor-one.com/services/ [design-reference]
- https://competitor-one.com/about/ [design-reference]
- https://competitor-two.com/ [design-reference, serp-competitor] — ranks #2 for primary kw
- https://competitor-three.com/ [serp-competitor] — SERP only, не design reference
```

**Правила для блока Competitors:**
- На design reconnaissance (Шаг 2.5) берутся URL с тегом `[design-reference]`. Остальные (`[serp-competitor]` и т.д.) идут в [RULE-COMPETITOR-ANALYSIS.md](RULE-COMPETITOR-ANALYSIS.md) для `COMPETITORS.md`.
- Если клиент дал один корневой URL конкурента (`https://competitor-one.com/`), но не перечислил ключевые страницы — **обязательно** расширить до 3–5 URL на конкурента перед запуском cloner (home + service + listing + contact + long-form). Расширение вписывается сюда же, рядом с клиентским URL.
- Минимум 2 `[design-reference]` конкурента для synthesis (по [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) — pixel-perfect копия одного запрещена).
- Если клиент не дал конкурентов — строка `## Competitors` пустая с комментарием `<!-- none provided by client — use awesome-design-md only -->`. Cloner в этом случае не запускается, дизайн строится от inspiration pool'a.

### 4.2 Deployment (обязательно перед первым deploy)

В `master.md` каждого проекта должен быть заполнен блок Deployment. Без него невозможно восстановить настройки при следующей сессии.

```markdown
## Deployment

- Cloudflare project-name:  [название]
- Cloudflare Account ID:    [account-id-из-CF-dashboard]
- Cloudflare Zone ID:       [zone-id после добавления домена]
- Cloudflare API Token:     [уникальный токен для этого проекта]
- Pages.dev URL:            [project-name].pages.dev
- GitHub owner:             [user-or-org]
- GitHub repo:              github.com/[owner]/[repo-name]
- GitHub branch:            main / master
- Deploy directory:         deploy / output / .
- Deploy command (manual):
    CLOUDFLARE_API_TOKEN=[token] \
    CLOUDFLARE_ACCOUNT_ID=[account-id] \
    npx wrangler pages deploy [dir] \
      --project-name=[name] --branch=[branch]
```

---

## ШАГ 5 — ФИНАЛЬНАЯ ПРОВЕРКА

Выполнить после первого успешного деплоя через Actions.

- [ ] Ручной деплой прошёл успешно (Шаг 1)
- [ ] Secrets установлены в правильном repo (не org-level)
- [ ] `project-name` в workflow совпадает с Cloudflare project-name
- [ ] `branch` в workflow совпадает с реальной веткой репозитория
- [ ] `DEPLOY_DIR` существует и содержит `index.html`
- [ ] Actions workflow запустился и прошёл (зелёный)
- [ ] Сайт открывается на `[project-name].pages.dev`
- [ ] Кастомный домен подключён (если нужен)
- [ ] `master.md` обновлён — все credentials записаны

```bash
# Проверить последний run
gh run list --repo [owner]/[repo-name] --limit 3

# Запустить workflow вручную для теста
gh workflow run deploy.yml \
  --repo [owner]/[repo-name] \
  --ref [branch]
```

---

## ДИАГНОСТИКА — частые ошибки

| Симптом | Причина | Решение |
|---|---|---|
| Failed in 30–40 сек | Неверный API Token в Secrets | Пересоздать Secret `CLOUDFLARE_API_TOKEN` |
| Authentication error | Secrets от другого проекта | Проверить какой токен установлен в Secrets |
| Project not found | `project-name` в workflow ≠ Cloudflare | Выровнять имена — копировать из Dashboard |
| Wrong branch / no push trigger | `branch` в workflow ≠ реальная ветка | `git branch` — проверить, исправить yml |
| Empty deploy / 0 files | Неверный `DEPLOY_DIR` | `ls [dir]` — убедиться что папка не пустая |
| Queue empty error | папка очереди не существует | Добавить проверку в workflow (см. Шаг 3.2 / 3.3) |
| Secrets not found | Secrets на уровне org, не repo | Установить Secrets именно для этого repo |
| Cron публикует один гайд повторно | Нет шага commit-back в workflow | Добавить `git commit + git push` после публикации (см. Шаг 3.3) |
| Cron падает на `git push` | `BRANCH_NAME` в push ≠ реальная ветка | `git branch -a` — проверить, исправить yml |
| **Failed in ~1 мин, `git push` → `403 / Permission denied / The requested URL returned error: 403`** | **Нет `permissions: contents: write` → `GITHUB_TOKEN` read-only** | **Добавить блок `permissions: contents: write` в workflow (см. Шаг 3.2/3.3)** |
| `git push` → `! [rejected] ... (fetch first)` / non-fast-forward | Ветку двигали после checkout (предыдущий auto-commit / параллельный run) | Добавить `git pull --rebase origin BRANCH_NAME` перед `git push` |
| Публикующий шаг падает при пустой очереди | `exit 0` в шаге Check queue НЕ скипает job | Заменить на `id: check` + `if: steps.check.outputs.skip == 'false'` на всех шагах ниже |
| Cron не триггерится | GitHub отключает cron если repo неактивен 60+ дней | Запустить вручную через `workflow_dispatch` |
| Уведомление «All jobs have failed» на почте, но непонятно почему | Письмо показывает только факт, не лог | `gh run view <run-id> --log-failed \| tail -40` — достать те самые «N annotations» |

---

## СПРАВКА — параметры текущих проектов

> Реальные параметры активных проектов хранятся **только в `master.md` каждого проекта** (§Deployment).
> Universal-rules не содержит ни project-name, ни account ID, ни owner — это контекст, не правило.

При старте нового проекта зафиксировать в его `master.md §Deployment`:

| Параметр | Где хранить |
|---|---|
| Cloudflare Account ID    | master.md §Deployment |
| Cloudflare project-name  | master.md §Deployment |
| Cloudflare API Token     | `.env` / `credentials.md` (gitignored), reference в master.md |
| GitHub owner + repo-name | master.md §Deployment |
| Production branch        | master.md §Deployment |
| Deploy directory         | master.md §Deployment |

---

*Этот файл — обязательный старт для каждого нового сайта. Хранить в корне каждого проекта.*
