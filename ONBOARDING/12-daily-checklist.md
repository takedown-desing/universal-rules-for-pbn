# 12. Ежедневный чеклист

Короткий справочник "что делать в начале и в конце рабочего дня", плюс рутины для старта любой сессии Claude Code.

---

## В начале рабочего дня

### 1. Обновить universal-rules-pbn (1 минута)

```bash
cd "C:\Users\{user}\.claude\seomachine\universal-rules-pbn"
git pull
```

Если кто-то из студии обновил правила — прилетят новые `RULE-*.md` или фиксы к существующим. Работать на устаревших правилах — источник bugs.

### 2. Поднять Docker Desktop (если работали с DeerFlow)

Открыть Docker Desktop из меню Пуск. Ждать пока кит в трее станет зелёным (обычно 30 секунд).

### 3. Поднять DeerFlow (если планируется research)

```bash
cd "C:\Users\{user}\.claude\seomachine\deer-flow-main"
make docker-start
curl http://localhost:2026/api/health
# ожидаем {"status":"ok"}
```

Если уже был запущен в предыдущей сессии — проверить:
```bash
docker ps --filter name=deer-flow-
# должны быть 4 контейнера Up: deer-flow-nginx, -gateway, -langgraph, -frontend
```

### 4. Проверить клиентский репозиторий

Переход в папку проекта, проверка git-статуса:
```bash
cd "C:\Users\{user}\.claude\seomachine\<project>"
git pull    # на случай если сотрудник студии мёржил что-то
git status
git log --oneline -5
```

### 5. Прочитать `master.md §Project status tracker`

Понять, в каком gate проект, что уже закрыто, что следующее.

---

## Старт сессии Claude Code

### Открыть сессию в папке проекта

```bash
cd "C:\Users\{user}\.claude\seomachine\<project>"
claude
```

### Первое сообщение

Дать Claude контекст:
- "Продолжаем работу над <project>. Посмотри master.md и расскажи status проекта — на каком Gate, что последнее закрыли."
- Или: "Начнём новую задачу: <описание>".

Claude автоматически:
- Прочитает `CLAUDE.md` → подтянет все `@import`-правила.
- Активирует релевантные Superpowers skills (обычно `brainstorming` на любой creative start).

### Memory

Claude при старте читает `~/.claude/projects/<hash>/memory/MEMORY.md` — персистентную память по этому проекту. Там могут быть ранее зафиксированные user preferences и feedback.

Если нужно заглянуть вручную:
```bash
ls "C:\Users\{user}\.claude\projects\" | grep <project-slug>
# откройте MEMORY.md внутри
```

---

## Правила работы в сессии

1. **Давайте Claude полный контекст.** Вместо "почини бага" — "в функции X в файле Y на строке Z".
2. **Проверяйте, что делает Claude.** Его summary описывает намерение, не факт. Если он пишет "задеплоил" — проверьте `gh run list`.
3. **Используйте `/plan` / `/analyze`** (если нужен сложный анализ) — активирует Plan subagent.
4. **Разбивайте большие задачи на gate** — не "сделай весь сайт", а "закроем Gate 2 по страницам A, B, C".
5. **Не игнорируйте red flags** Superpowers (например, `verification-before-completion` просит реальную проверку — сделайте её).

---

## Перед коммитом

1. **Ревью diff:**
   ```bash
   git diff
   git status
   ```
2. **Запустить локально pre-deploy check (если трогали вёрстку):**
   ```bash
   node scripts/build-partials.js
   node scripts/add_schema.js
   node scripts/generate_sitemap.js
   node scripts/generate_redirects.js
   node scripts/seo-checklist-audit.js
   ```
   Все должны отработать без ошибок.
3. **Проверить em-dash:**
   ```bash
   grep -rn '—' output/**/*.html
   # должно быть пусто
   ```
4. **Коммит с осмысленным сообщением:**
   ```bash
   git add <specific files>
   git commit -m "<type>(<scope>): <description>"
   ```
   Типы: `feat`, `fix`, `chore`, `docs`, `refactor`, `style`, `test`.

**Никогда не комми́тим `.env`, credentials, generated assets, node_modules.**

---

## Перед push в main

Работа обычно в `dev` → через fast-forward в `main`:

```bash
# В dev
git push origin dev

# Ревью через GitHub UI / WhatsApp / и т.д.

# После approve
git checkout main
git merge --ff-only dev
git push origin main
```

GitHub Actions подхватит, запустит pipeline, задеплоит на Cloudflare Pages. Результат:

```bash
gh run list --repo <org>/<repo> --limit 3
```

Если workflow упал — `gh run view <run-id> --log` для диагностики.

---

## В конце рабочего дня

### 1. Закрыть сессию Claude Code

Обычное `Ctrl+C` или `/quit`.

### 2. Остановить DeerFlow (опционально, экономит RAM)

```bash
cd "C:\Users\{user}\.claude\seomachine\deer-flow-main"
make docker-stop
```

### 3. Обновить `master.md §Project status tracker`

Отметить что закрыли сегодня. Следующий сотрудник (или вы завтра) поймёт состояние за 30 секунд.

### 4. Смоук-тест production (если деплой был сегодня)

```bash
curl -I https://<client-domain>/
curl -I https://<client-domain>/sitemap.xml
```

Оба должны отвечать `200`.

### 5. Push pending branches

Если локально есть коммиты в `dev` / feature-branch — push чтобы не потерять.

```bash
git push origin <branch>
```

---

## Еженедельная рутина

### Понедельник — обновление инструментов

```bash
npm update -g @anthropic-ai/claude-code
npm update -g wrangler
pip install -U obsidian-llm-wiki

# DeerFlow (если используется активно)
cd "C:\Users\{user}\.claude\seomachine\deer-flow-main"
git pull
make docker-init     # пересобрать, если есть обновления images
```

### Среда — мониторинг живых сайтов

```bash
# Для каждого активного клиентского сайта
curl -I https://<client-domain>/
# 200 ожидается
```

Проверка в GSC → Coverage report → нет всплеска errors.

### Пятница — GitHub Actions cron jobs

Если есть auto-publish-guides / blog-publish cron — проверить, что последние run'ы зелёные:

```bash
gh run list --repo <org>/<repo> --workflow=auto-publish-guides.yml --limit 5
```

---

## Monthly

### Первая неделя месяца

1. **SEO audit активных сайтов** — `seo_audit_checklist_drmax_2026.md` для каждого:
   ```
   В Claude Code:
   "Запусти полный T.E.E.A. аудит по seo_audit_checklist_drmax_2026.md, результат в audit/YYYY-MM-report.md"
   ```
2. **GSC review** — зайти в Google Search Console, посмотреть queries / impressions / coverage за последний месяц для каждого активного сайта.
3. **Обновление knowledge-base** — если были крупные research-корпусы в прошедшем месяце, прогнать `olw run`.

### Последняя неделя месяца

1. **Rotate Cloudflare API tokens** с TTL 90 дней — перед истечением пересоздать, обновить в GitHub secrets.
2. **Проверить backup** — для каждого клиентского репо: `gh repo list --limit 50`, подтвердить что все private и нигде не утекло в public.

---

## Quarterly

### Один раз в квартал

1. **Competitor gap analysis** — `seo_competitor_analysis.py` для каждого активного проекта.
2. **Backlink health check** — для клиентов с серьёзной SEO-работой — проверка через Ahrefs.
3. **Technical audit** — `Чек лист на технический, SEO аудит сайта и аудит индексации.md` — GSC Coverage, `site:` оператор, Screaming Frog crawl, robots/canonical conflicts.
4. **Review рабочих процессов студии** — что работает, что не работает, какие правила устарели, что добавить в `RULE-COMMON-PITFALLS.md` по итогам квартала.

---

## При аварии

### Production упал / 500 error

1. `curl -I https://<domain>/` — проверить status.
2. Cloudflare Dashboard → Pages → <project> → Deployments — найти последний `success` deployment.
3. Click "Rollback to this deploy". Через 30 секунд — `curl` снова — должно работать.
4. Расследовать, почему последний deploy упал — `gh run view` / Dashboard → Build logs.
5. Зафиксировать root cause в `RULE-COMMON-PITFALLS.md` после фикса.

### Форма перестала отправлять

1. Проверить GitHub Actions logs — деплой успешен?
2. В Resend Dashboard → Emails → есть ли последние отправки? Если нет — проверить status домена (`verified`?), API key не просрочен?
3. В Telegram — приходят ли уведомления? Если нет — проверить `TELEGRAM_BOT_TOKEN` и `TELEGRAM_CHAT_ID` в Pages env-vars.
4. Cloudflare Pages Function logs (если доступны) — `/api/contact` — что возвращает?

### DeerFlow sessions не работают

См. [10-troubleshooting.md §9–13](10-troubleshooting.md).

---

## Дальше

- [13-rules-index.md](13-rules-index.md) — индекс всех `RULE-*.md`.
- [README.md](README.md) — индекс всей онбординг-папки.
