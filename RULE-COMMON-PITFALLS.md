# RULE-COMMON-PITFALLS — known bugs and their fixes

Reference log of real bugs encountered on live projects plus the working fix for each. Treat this as a "previously hit, don't hit again" checklist.

> **Scope: every page of every project.** The responsive rules in §2, §2a, §2b, §2c are not page-specific — they belong in the project's baseline `style.css` and apply to every service page, blog post, location hub, author profile and legal page. When setting up a new project's CSS, copy these rules before writing any component. Never hand-fix them per page.

Related: [RULE-CSS-DESIGN.md](RULE-CSS-DESIGN.md) · [RULE-IMAGES.md](RULE-IMAGES.md) · [RULE-DEPLOYMENT.md](RULE-DEPLOYMENT.md) · [RULE-AUTOMATION.md](RULE-AUTOMATION.md) · [RULE-PROJECT-INIT.md](RULE-PROJECT-INIT.md) · [RULE-NEVER-DO.md](RULE-NEVER-DO.md) · [RULE-SUPERPOWERS.md](RULE-SUPERPOWERS.md) (`systematic-debugging` — 4 фазы reproduce→isolate→root-cause→fix ловит pitfalls до того как они становятся живыми багами)

---

## 1. Staggered / scheduled blog publishing

**Problem:** when delaying blog articles (publish 1 now, rest weekly), listing them in a hub while the article pages exist is not the whole story. There are **4 places** that must be filtered in sync, otherwise Google indexes "hidden" URLs via sitemap or HTML sitemap.

**Places that list blog URLs:**
1. `output/blog/index.html` — the blog hub card grid
2. `output/sitemap.xml` — XML sitemap
3. `output/sitemap/index.html` — **HTML sitemap page** (easy to forget)
4. `<meta name="robots">` inside each article — must be `noindex,nofollow` until publish date

**Working pattern — single `scripts/publish-blog.js` + schedule JSON:**

```json
// scripts/blog-schedule.json
[
  { "slug": "first-article", "publishDate": "2026-04-16" },
  { "slug": "second-article", "publishDate": "2026-04-23" }
]
```

The script must do **all four** operations on each run:
- remove unpublished article cards from blog hub
- set/remove `noindex,nofollow` on each article
- remove unpublished URLs from XML sitemap
- remove unpublished `<li>` entries from HTML sitemap

Weekly GitHub Actions cron runs the script, commits any changes, then redeploys to Cloudflare Pages.

> ⚠️ **Cron commit-back contract — иначе workflow молча падает с «All jobs have failed»:**
> - `permissions: contents: write` на уровне workflow — без него `GITHUB_TOKEN` read-only и `git push` отдаёт **403** (job падает ~через минуту, уже после публикующего скрипта). Причина №1, не видна из письма-уведомления.
> - `git pull --rebase origin BRANCH` перед `git push` — иначе non-fast-forward rejection.
> - Пустая очередь скипается через `id: check` + `if: steps.check.outputs.skip == 'false'`, а не `exit 0` внутри шага (он завершает только шаг, не job).
> - Полный эталон workflow и линт — `NEW-SITE-CHECKLIST.md §ШАГ 3` + аудит-фаза `skills/seo-audit/checks/15-ci-workflows.md`.

**Check after run:**

```bash
# Should list only published slugs
grep -o '/blog/[a-z-]*/' output/sitemap/index.html | sort -u
grep -o '/blog/[a-z-]*/' output/blog/index.html | sort -u
grep -c '/blog/' output/sitemap.xml
```

See the same pattern in `scripts/publish-blog.js` + `.github/workflows/publish-blog.yml` in any project using scheduled publishing.

---

## 2. Tables — wrapper fits viewport, scroll happens INSIDE the table

**Problem:** `<table class="data-table">` with 5+ columns causes two failure modes:

1. **No wrapper at all:** table overflows `.wrap` at 768–1024px, page gets horizontal scroll, content clipped on the right.
2. **Wrapper with `overflow-x: auto` but no table `min-width`:** table shrinks to fit narrow wrapper. No overflow → scroll never triggers. Columns become too cramped to read ("15.825%" over 3 lines in a 40px cell).

**Rule — always both together:**

- The scroll wrapper (`.table-scroll`) fits within the content zone (`.wrap`) at **every** viewport. It never causes page horizontal scroll.
- The table (`.data-table`) has a `min-width` (default `640px`) so that on narrow viewports it forces the wrapper's `overflow-x: auto` to trigger, and the user scrolls horizontally **inside** the table wrapper only.

**CSS (universal baseline — copy into every project's `style.css`):**

```css
.table-scroll {
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 24px 0;
  border: 1px solid var(--outline-variant);
  /* Edge gradient hints that content scrolls horizontally */
  background:
    linear-gradient(to right, var(--surface) 30%, rgba(251,249,244,0)) left center / 20px 100% no-repeat,
    linear-gradient(to left,  var(--surface) 30%, rgba(251,249,244,0)) right center / 20px 100% no-repeat,
    linear-gradient(to right, rgba(0,0,0,.08), rgba(0,0,0,0)) left center / 8px 100% no-repeat,
    linear-gradient(to left,  rgba(0,0,0,.08), rgba(0,0,0,0)) right center / 8px 100% no-repeat;
  background-attachment: local, local, scroll, scroll;
}
.table-scroll .data-table { margin: 0; border: 0; }
.data-table {
  width: 100%;
  min-width: 640px;      /* THE KEY — without this the table shrinks and never scrolls */
  border-collapse: collapse;
  margin: 24px 0;
  font-size: 14px;
}
.data-table th, .data-table td {
  padding: 12px 16px;
  border: 1px solid var(--outline-variant);
  text-align: left;
  vertical-align: top;
  white-space: normal;
}
```

**HTML:**
```html
<div class="table-scroll">
  <table class="data-table">...</table>
</div>
```

**Sizing `min-width` per table type:**
- 2–3 column comparison table: `min-width: 480px` (optional — default 640 fine)
- 4–5 column tax or feature matrix: `min-width: 640px` (default)
- 6+ column dense data table (multi-city tax breakdown etc.): `min-width: 760px`

Override per-table if the default is too tight:
```html
<div class="table-scroll">
  <table class="data-table" style="min-width: 760px">...</table>
</div>
```

**Automated enforcement:** include `scripts/wrap-tables.js` in the build pipeline — idempotent script that wraps every `<table class="data-table">` in `<div class="table-scroll">`. Skip already-wrapped tables so re-runs are safe.

**Pre-deploy check:**

```bash
# Every data-table must live inside a table-scroll
unwrapped=$(grep -l '<table class="data-table"' output/**/*.html 2>/dev/null \
  | xargs grep -L 'table-scroll' 2>/dev/null || true)
[ -z "$unwrapped" ] || { echo "FAIL: unwrapped tables: $unwrapped"; exit 1; }
```

---

## 2a. Long unbreakable words overflow on tablet (769–1024px)

**Problem:** German, Finnish, Dutch etc. have long compound words that don't break at spaces: `haftungsbeschränkt` (18), `Handelsregister` (15), `Aktiengesellschaft` (18), `Vorratsgesellschaft` (20), `Geschäftsführer` (15). At 56–72px hero-display font in a 7/12 column at 769–1024px viewport (~411–525px column width), these single words exceed the column and push horizontal overflow onto the page — visible as a right-side gap or horizontal scroll.

Same class of bug hits `.prose` text, `.step-desc` in narrow timeline cells, and any `white-space: nowrap` element (e.g. `.statute` for `§ 8b KStG` style references).

**Fix — force break on narrow viewports:**

```css
h1, h2, h3, h4, .hero-display {
  overflow-wrap: break-word;
  word-break: break-word;
  hyphens: auto;
}
.prose, .prose p, .prose li,
.step-desc, .faq-answer, .card p, .card h3 {
  overflow-wrap: break-word;
  word-break: break-word;
}
/* Collapse hero-grid sooner on tablets so hero-left has full width */
@media (max-width: 1024px) {
  .hero-grid, .grid-7-5 { grid-template-columns: 1fr; }
  .statute { white-space: normal; }  /* allow breaks on narrow */
}
```

**Detection:** write a tablet-viewport smoke test (playwright 900×900) and assert `document.documentElement.scrollWidth === document.documentElement.clientWidth`. If the number is larger, something overflows.

---

## 2b. Big-number blocks overflow on narrow phones

**Problem:** `.bignum-row` with 4 values (price, capital, timeline, tax rate) laid out in 2 columns at ≤768px still overflows on narrow phones (≤400px). Mono numeric values like `€25,000` at 36px are ~130px wide; a 2-column layout at 360px viewport leaves only ~150px per column minus 32px padding = ~118px of content space. Number clips.

**Rule:** on mobile (≤768px) always collapse `.bignum-row` to **a single vertical stack**, not 2 columns. The visual integrity of "one hero number per row" is more important than horizontal density.

**Fix:**

```css
@media (max-width: 768px) {
  .bignum-row, .bignum-row--3 { grid-template-columns: 1fr; }
  .bignum {
    padding: 24px;
    border-right: none;
    border-bottom: 1px solid var(--outline-variant);
  }
  .bignum:last-child { border-bottom: none; }
}
```

Same principle for any component that shows wide numeric/monetary values side-by-side: force vertical stack on mobile rather than trying to shrink the font. Numbers carry semantic weight — truncating them breaks the signal.

---

## 2c. Inconsistent block widths — prose capped while siblings go edge-to-edge

**Problem:** classic typography advice says body text should cap at 60–75 characters per line (~720–900px). But on an SEO/landing page the `.prose` block sits alongside `.bignum-row`, `.data-table`, `.cards`, all of which fill the full `.wrap` width. A `.prose { max-width: 760px }` rule leaves a visible right-side gap next to the wider blocks. The page reads as broken even though both widths are individually "correct."

**Rule:** every direct child block inside the same `.wrap` must share the same right edge. Either:
- (A) all blocks cap at a shared narrower content column, or
- (B) all blocks go full width of `.wrap`.

For dense SEO pages with side-by-side data tables, bignum blocks, and prose, **choose B** — remove the prose max-width. Line length concern is better handled per-paragraph via `max-width: 72ch` on `p` **only if** you also align other blocks (e.g. center the prose column and let tables overflow a wider container).

**Fix (option B — default for this system):**

```css
.prose {
  /* no max-width — inherit from .wrap */
  overflow-wrap: break-word;
  word-break: break-word;
}
```

**Check:** visually scan at desktop 1280px, tablet 900px, mobile 400px. Right edge of every sibling block inside a section should align. If a `.prose` paragraph stops 400px short of the bignum row above it, that is the bug.

---

## 2d. New section types accidentally rendered full-bleed (no `.wrap`)

**Problem:** when adding a new section component (e.g. `.editorial-split`, `.tile-grid`, `.quote-pull`) directly as a top-level `<section>` instead of inside the standard `.wrap` container, the section stretches edge-to-edge of the viewport. Every other content block on the page is constrained to `max-width: 1280px + side padding`, so the new section visually overflows past sibling `.bignum-row`, `.cards`, `.prose` blocks. Reads as broken alignment to anyone scrolling past.

**Example bug:** an `.editorial-split` was put directly as `<section class="editorial-split">` while sibling sections used `<section class="section"><div class="wrap">...`. The illustration and text spilled to viewport edges, the `.bignum-row` above and `.cards` below were locked to 1280px. Visible alignment break at desktop ≥1280px.

**Rule:** every content section uses this wrapping skeleton, no exceptions other than `.bleed-band`:

```html
<section class="section">
  <div class="wrap">
    <!-- ANY content component: editorial-split, tile-grid, quote-pull,
         bignum-row, data-table, cards, prose, etc. -->
  </div>
</section>
```

**Detection:** at desktop 1280px, visually scan the right edge of every section in the homepage. They should align to the same vertical line. If one section reaches past the right edge of others, it's missing the `.wrap` container.

**Sole intentional exception:** `.bleed-band` (full-bleed image overlay) — this pattern's CSS includes its own inner max-width centering, so the text is still aligned even though the image goes edge-to-edge.

See [RULE-DESIGN-DIVERSITY §1.5](RULE-DESIGN-DIVERSITY.md#15-every-section-sits-inside-wrap--no-accidental-full-bleed) for the full pattern.

---

## 3. German/foreign city names — filename vs URL slug mismatch

**Problem:** German cities have two common transliterations:
- Düsseldorf → `dusseldorf` (English, no umlaut) OR `duesseldorf` (German, ue)
- München → `munich` OR `muenchen`
- Köln → `cologne` OR `koeln`

Mixing the two breaks images. Example bug: HTML referenced `/assets/photos/office-dusseldorf.jpg`, file was saved as `office-duesseldorf.jpg` → 404 on live site, image silently missing in hero.

**Rule:** pick **one** spelling per project and enforce sitewide:

- **Preferred:** English spelling (no umlauts, no `ue/oe/ae`). URLs and filenames become `dusseldorf`, `munich`, `cologne`.
- URL slugs, photo filenames, CSS class names, schema `addressLocality` slugs — all must use the same form.
- Add a pre-deploy check:

```bash
# Should be empty
grep -rln 'duesseldorf\|muenchen\|koeln' output/ --include="*.html"
```

If the German form appears anywhere in HTML, rename the files or update the references before deploy.

---

## 4. Windows: long filenames break `git add`

**Problem:** on Windows the default MAX_PATH is 260 characters. Saved HTML pages (e.g. archived articles, .html + _files folders from browser "Save as") often generate filenames that exceed this limit when combined with a project path. `git init && git add -A` fails with:

```
error: open("universal-rules-pbn/...long filename..."): Filename too long
fatal: adding files failed
```

**Fix — before initial `git add`:**

```bash
# Enable long-path support globally (one-time)
git config --global core.longpaths true

# Or, per-repo
git config core.longpaths true
```

**Also:** never commit browser "Save as" archives directly. Delete or move them out of the repo before `git add`. Pattern to watch for: `*_files/` directories and .html files with 200+ char names.

---

## 5. Windows: `git init` default branch is `master`, GitHub wants `main`

**Problem:** `git init` on older Git / Windows creates branch `master`. GitHub creates new repos with `main` as default. Pushing `master` to a `main`-expecting remote fails:

```
error: src refspec main does not match any
```

**Fix:**
```bash
git branch -m master main
git push -u origin main
```

**Prevent next time:**
```bash
git config --global init.defaultBranch main
```

---

## 6. Cloudflare API token — zone vs account scope

**Problem:** custom API tokens have two permission surfaces. A token with only `Account - Cloudflare Pages - Edit` **cannot**:
- create zones
- access Email Routing Addresses (destinations)
- change account-level settings

**Rule — what scopes a "full setup" token needs** for a new site:

| Task | Required permission |
|---|---|
| Deploy to Pages | Account — Cloudflare Pages — Edit |
| Create zone (add site) | Account — Zone — Edit (account-level) |
| Add DNS records | Zone — DNS — Edit |
| Enable Email Routing on a zone | Zone — Email Routing Rules — Edit |
| Add destination addresses | Account — Email Routing Addresses — Edit |
| Set catch-all forwarding | Zone — Email Routing Rules — Edit |

Create tokens with **all six** permissions scoped to `All zones` and `All accounts` for the bootstrap run. After setup, rotate to a minimal Pages-only token for CI.

**Destination email verification is not bypassable via API** — Cloudflare sends a verification email to the destination address, a human must click the link. Plan for this: the operator of the destination mailbox must be available during bootstrap.

---

## 7. CRLF warnings on Windows don't fail the command — but a missing autocrlf setting can confuse the first commit

**Problem:** on Windows, `git add` produces a flood of `LF will be replaced by CRLF` warnings. These are not fatal. But if a single file in the tree has a path problem (see #4), `git add -A` can abort and leave the index in a partially-staged state that's easy to misread as success.

**Fix — check actual state after `git add`:**

```bash
git add -A 2>&1 | tail -5
git status --short | wc -l   # count of staged entries
```

Proceed only when staged count matches expected. If `git add` printed `fatal:` anywhere, resolve the root cause (usually filename or permissions) before committing.

Also set line-ending policy once:
```bash
git config --global core.autocrlf true
```

---

## 8. Cloudflare Pages custom domain needs zone to be "active"

**Problem:** you can attach a custom domain to a Pages project via API even if the zone is not yet active in the Cloudflare account. Domain sits in `initializing` state indefinitely — nothing happens. The domain will not serve traffic until the registrar's NS records are pointed at the zone's assigned CF nameservers (e.g. `adam.ns.cloudflare.com`, `indie.ns.cloudflare.com`).

**Order of operations for a new domain on Cloudflare:**

1. Create zone in CF account (requires account-level Zone:Edit)
2. Read back the zone's assigned nameservers
3. **Change NS records at the registrar** (manual step at whoever owns the domain)
4. Wait for NS propagation (minutes to 24h)
5. Zone transitions from `pending` → `active`
6. Pages custom domain transitions from `initializing` → `active`, certificate issues

**Don't skip step 2 → 3**. The NS values are assigned per-zone and differ across CF accounts.

---

## 9. Pre-deploy sanity check script

Add this to every project as `scripts/pre-deploy-check.sh` (or Node equivalent):

```bash
#!/bin/bash
set -e

# 1. No German spelling collisions
if grep -rln 'duesseldorf\|muenchen\|koeln' output/ --include="*.html"; then
  echo "FAIL: mixed German/English city spellings in HTML"; exit 1
fi

# 2. All referenced images exist
for img in $(grep -rho 'src="/assets/[^"]*"' output/ | sort -u | sed 's/src="//;s/"$//'); do
  if [ ! -f "output$img" ]; then echo "FAIL: missing $img"; exit 1; fi
done

# 3. Tables are wrapped
unwrapped=$(grep -l '<table class="data-table"' output/**/*.html 2>/dev/null | xargs grep -L 'table-scroll' 2>/dev/null || true)
if [ -n "$unwrapped" ]; then
  echo "FAIL: unwrapped tables in: $unwrapped"; exit 1
fi

# 4. Blog hub, XML sitemap, HTML sitemap agree on published slugs
hub=$(grep -o '/blog/[a-z-]*/' output/blog/index.html | sort -u)
xml=$(grep -o '/blog/[a-z-]*/' output/sitemap.xml | sort -u)
html=$(grep -o '/blog/[a-z-]*/' output/sitemap/index.html | sort -u)
if [ "$hub" != "$xml" ] || [ "$xml" != "$html" ]; then
  echo "FAIL: blog URL lists out of sync between hub, XML, HTML sitemap"; exit 1
fi

echo "OK"
```

Run before every deploy. Hooking into `.github/workflows/deploy.yml` prevents drift.

---

## 10. Framework projects (React + Vite + Tailwind + framer-motion) — pitfalls

> **Источник:** `seomachine/swiss-company.example/LAYOUT-BUGS.md` (live проект на Vite + React 18 + TS + Tailwind + framer-motion + react-router v7 + Cloudflare Pages Functions). Связанные стек-правила — [RULE-ADVANCED-STACKS](RULE-ADVANCED-STACKS.md) (секции «React + Vite», «Framer Motion», «SPA SEO»).

Применяется ко всем проектам, где DESIGN.md / CLAUDE.md выбрал **React + Vite + Tailwind** (или производные: Next.js + Tailwind, Astro + React-islands + Tailwind). Анти-паттерны и фиксы взяты из реального production-проекта.

### 10.1 Компонент с `border`/`padding` без обёртки `Container`

**Симптом:** компонент типа `ServiceByline` или `LegalDisclaimer` рендерит `border-b`/`border-t` и `padding` напрямую — на странице, где он вызван вне `<section>` с `Container`, граница растягивается на всю ширину viewport.
**Причина:** общий компонент полагался на родителя, который оборачивает его в `Container`. На ~половине страниц обёртки нет.
**Фикс:** перенести `Container` **внутрь** самого компонента — внешний div несёт `border-b`, внутренний `<Container>` ограничивает ширину контента. Один коммит исправляет все страницы.

```tsx
// Плохо (полагается на родителя):
<aside className="border-t mt-12 pt-6 pb-2">...</aside>

// Хорошо:
<Container>
  <aside className="border-t mt-12 pt-6 pb-2">...</aside>
</Container>
```

**Правило:** компонент с границей или фоном **сам отвечает** за свою ширину. Не надеяться на родителя.

### 10.2 Tailwind-токен в секциях с нестандартной темой

**Симптом:** глобальная замена токена (`bg-card: '#162E5A' → '#FFFFFF'`) автоматически ломает тёмные секции (`WhySwitzerland`, `Testimonials`), карточки которых использовали этот токен — текст `text-cream/60` оказывается на белом фоне, не виден.
**Причина:** Tailwind-токен — глобальное состояние. Секции с нестандартной (не-default) темой не должны на него полагаться.
**Фикс:** в намеренно тёмных секциях **захардкодить** цвета: `bg-[#0F1E38] border border-white/10` вместо `bg-card border-...`.
**Превентивно:** перед сменой глобального токена — `grep -rln "bg-card\|text-cream" src/` и руками заменить хардкоды в нестандартных секциях.

### 10.3 Batch-replace цветов через пробел-разделитель пропускает opacity-варианты

**Симптом:** PowerShell-batch `text-cream → text-navy` через `' text-cream '` / `"text-cream"` оставил **554 случая** в 50 файлах: `text-cream font-semibold`, `text-cream underline`, `text-cream"`.
**Причина:** в Tailwind токен может стоять последним классом, перед/после него может быть кавычка, угловая скобка, не пробел.
**Фикс:** regex `text-cream(?!/)` — все вхождения, кроме перед `/` (opacity-суффикс типа `text-cream/50`).

```powershell
$c = [regex]::Replace($c, 'text-cream(?!/)', 'text-navy')
```

**Verify:** `grep -rn "text-cream" src/ | grep -v "text-cream/"` — должно вернуть 0 строк.

### 10.4 Opacity-калибровка не переносится между тёмной и светлой темой

**Симптом:** после `text-cream/50 → text-navy/50` текст стал нечитаемым серым (`rgba(11,28,61,0.5)` на белом ≈ `#8D94A0`).
**Причина:** opacity-значения откалиброваны для cream (#E8E6D4) на тёмном фоне; navy на светлом с теми же значениями значительно светлее.
**Фикс:** при смене с тёмного на светлый фон поднять все opacity на ~20pp. **Замены идти от наибольшего к наименьшему**, чтобы не было двойного применения:
```
/85 → /100 (или просто убрать суффикс)
/80 → /95
/70 → /85
/65 → /80
/50 → /65
```

### 10.5 Хардкодные `text-white/N` в shared-компонентах

**Симптом:** после смены глобальной темы на светлую ServiceByline, AuthorityLinks остались с `text-white/80`, `text-white/40` — невидимы на светлом фоне. Batch-replace `text-cream → text-navy` их не поймал.
**Причина:** компоненты были написаны под тёмный фон с белым текстом напрямую, минуя кастомный токен.
**Фикс:** после любой смены темы — дополнительный проход `grep -rn "text-white/" src/components/`. Заменить на `text-navy/(N+20)`.

### 10.6 Section border-разделители как «серые полосы» на одноцветной теме

**Симптом:** на тёмной теме `<section className="... border-y border-navy/10">` создавал нужный визуальный ритм. После смены на светлую тему — между одноцветными секциями (`#F5F7FA` на `#F5F7FA`) появились видимые серые линии.
**Причина:** `rgba(11,28,61,0.1)` поверх `#F5F7FA` = тонкая, но видимая серая полоса.
**Фикс:** убрать `border-t/b/y border-navy/10` **только из `<section>` тегов** (не трогая `<div>`, `<header>`, card-разделители). PowerShell `MatchEvaluator`:

```powershell
$evaluator = [System.Text.RegularExpressions.MatchEvaluator] {
    param($m)
    $cls = $m.Groups[2].Value
    $cls = $cls -replace '\s+border-(y|t|b)\s+border-navy/(10|8)', ''
    return $m.Groups[1].Value + $cls + $m.Groups[3].Value
}
[regex]::Replace($c, '(<section\b[^>]*?\bclassName=")([^"]+)(")', $evaluator)
```
Разделение секций — через **чередование bg-цветов**, не через border.

### 10.7 Inline-стили в JSX для статических значений

**Симптом:** `style={{ fontSize: 'clamp(60px, 11.5vw, 200px)' }}`, `style={{ background: 'radial-gradient(...)' }}`, `style={{ gap: '0 0.22em' }}` — статические значения, прописанные прямо в JSX.
**Причина:** проще написать, чем заводить класс.
**Фикс:** выгрузить в `index.css` под именем (`.h1-hero { font-size: clamp(...) }`, `.cta-glow { background: radial-gradient(...) }`); gap — Tailwind arbitrary value (`gap-x-[0.22em]`).
**Единственное исключение:** `style={{ opacity }}` где `opacity` — `MotionValue` framer-motion (runtime-анимация, не статический объект). Задокументировать в `LAYOUT-NOTES.md` проекта.

### 10.8 Inline CTA — `<button>` без `onClick`/`href`

**Симптом:** `<button className="btn-primary">Free Consultation</button>` — декоративная кнопка без действия. Клик ничего не делает.
**Причина:** при копипасте из дизайн-макета забыли заменить семантику.
**Фикс:** CTA — это всегда `<a href="/contact/" className="btn-primary">`. `<button>` оставить только для form submit и реальных JS-handlers.
**Диагностика:** `grep -rn '<button[^>]*btn-primary' src/` — все случаи привести к `<a href>`.

### 10.9 Скругление кнопок vs карточек

**Симптом:** `.btn-primary` — pill (`rounded-full`), но десятки inline CTA по сайту используют `rounded-lg` (8px) или `rounded-xl` (12px). Дизайн непоследовательный.
**Признак различения для batch-replace:**
- Кнопка: `inline-flex ... px-N py-M ... whitespace-nowrap` + hover-эффект
- Карточка: `flex items-start ... p-4/p-6/p-7` (единый паддинг)

**Фикс — безопасные batch-паттерны:**
```
rounded-lg/xl hover:bg-red             → rounded-full
rounded-lg/xl hover:opacity-90         → rounded-full
rounded-xl ... whitespace-nowrap       → rounded-full
```
**НЕ менять:** form inputs (`rounded-lg px-4 py-3 ... w-full`), card containers (`p-4/6/7 rounded-xl`), stat/badge chips.

### 10.10 Дублирующий навбар внутри Hero

**Симптом:** `Hero.tsx` содержал собственный полный навбар (~80 строк); `SiteNav.tsx` существовал отдельно и использовался на остальных страницах. На главной хедер визуально отличался.
**Причина:** Hero был сгенерирован как «landing с собственным nav», потом появился общий `SiteNav`, дубль не удалили.
**Фикс:** удалить внутренний навбар; явно импортировать `<SiteNav />` в `HomePage.tsx` перед `<Hero />`. Hero становится pure-контентом.
**Правило:** навбар существует **в одном файле** (`SiteNav.tsx`), явно добавляется на каждую страницу.

### 10.11 SPA: страница без `<SEOHead>` или с дефолтным `og:type`

**Симптом:** HomePage без `SEOHead` отдавала только дефолтный `index.html` (BUG-05). Все 15 статей блога отдавали `og:type="website"` вместо `"article"` (BUG-04).
**Причина:** дефолт `ogType` в `SEOHead` — `"website"`; ArticleLayout не передавал `ogType="article"` явно.
**Фикс:**
- `<SEOHead>` — первый компонент на каждой странице, без исключений.
- `ArticleLayout` обязан передавать `ogType="article"` в `SEOHead`.
- Для SPA рассмотреть pre-rendering (`vite-plugin-ssg` / `react-snap`) — иначе non-JS боты увидят пустой `index.html`.
- `PAGE_FAQ` объявляется **до** `JSON_LD` (const не поднимается).

См. полный workflow в [RULE-ADVANCED-STACKS § «SPA SEO — клиентская инжекция meta/JSON-LD»](RULE-ADVANCED-STACKS.md#spa-seo--клиентская-инжекция-metajson-ld-react-router--vite).

### 10.12 Cloudflare Pages: `wrangler` запущен из подпапки → `uses_functions: false`

**Симптом:** деплой `npx wrangler pages deploy dist/` из `site/` отдавал `uses_functions: false`; `/api/contact` возвращал 404.
**Причина:** `functions/` лежит в **корне** проекта, а не внутри `site/`. Wrangler ищет `functions/` относительно cwd.
**Фикс:** деплой только из корня:
```bash
cd /path/to/project-root
npm --prefix site run build
npx wrangler pages deploy site/dist/ --project-name=projectname
```
Задокументировать команду в `credentials.md` / `CLAUDE.md` проекта.

### 10.13 Семантика: `<aside>`/`<LegalDisclaimer>` после `</main>`

**Симптом:** `<LegalDisclaimer />` стоял между `</main>` и `<Footer />`, вне основного контента страницы.
**Причина:** опечатка при сборке страницы.
**Фикс:** `<aside>` всегда внутри `<main>`. Визуально это уже исправлено через п.10.1 (Container внутри компонента), но семантически нужен отдельный коммит.

### 10.14 Чек-лист «после смены глобальной темы / токена»

После любой замены `bg-card`, `text-cream`, `text-white` на сайте — пройти по списку:

```bash
# 1. Не остался ли старый токен (без opacity-суффикса)
grep -rn "text-cream\b" src/ | grep -v "text-cream/"

# 2. Не торчат ли хардкодные `text-white/N` в светлой теме
grep -rn "text-white/" src/components/

# 3. Полупрозрачные тёмные карточки на светлом фоне
grep -rn "bg-\[#" src/ | grep -E "/[0-9]+"

# 4. Section-border'ы (на одноцветной теме видны как серые полосы)
grep -rn '<section[^>]*border-' src/

# 5. CTA-кнопки `<button>` без onClick/href
grep -rn '<button[^>]*btn-primary' src/
```

Все пять должны вернуть 0 (или только заведомо валидные исключения).

---

## 11. Платформенные различия PowerShell vs bash

> **Контекст:** разработка ведётся под Windows + PowerShell 5.1 (см. system prompt). Большинство SEO/dev-проектов используют bash-скрипты из чужих репозиториев.

### 11.1 PowerShell не поддерживает `&&` / `||` chain operators

**Симптом:** `npm run build && npm run deploy` — parser error «The token '&&' is not a valid statement separator».
**Фикс:**
```powershell
# Вместо:  cmd1 && cmd2
npm run build; if ($?) { npm run deploy }

# Вместо:  cmd1 || cmd2
npm run build; if (-not $?) { Write-Host "Build failed" }
```
Документация bash-команд в README/CLAUDE.md для Windows-проектов — давать оба варианта.

### 11.2 `2>&1` для нативных exe в PowerShell ставит `$?` в `$false`

**Симптом:** `npx wrangler ... 2>&1` — exit code 0, но `$?` = `$false`, скрипт обрывается.
**Причина:** Windows PowerShell 5.1 оборачивает каждую stderr-строку в `ErrorRecord`.
**Фикс:** не редиректить stderr нативных exe — она уже захвачена. Если очень нужно объединить — использовать `*>&1` или `Tee-Object`.

### 11.3 Default-encoding для `Out-File` / `Set-Content` — UTF-16 LE с BOM

**Симптом:** другие тулы читают сгенерированный файл (sitemap.xml, _redirects) и ломаются на BOM или non-UTF-8 байтах.
**Фикс:** всегда `-Encoding utf8` (или `utf8NoBOM` в PS 7+):
```powershell
"sitemap content" | Out-File -FilePath sitemap.xml -Encoding utf8
```

---

*Updated when a new class of bug is hit. Keep it factual: symptom → cause → fix. No speculation.*
