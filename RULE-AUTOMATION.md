# RULE: Automation — Node.js Scripts, Sitemap Generation, Schema Injection

Use when: building automation pipeline, generating sitemaps, injecting schema markup.

Related rules: [DEPLOYMENT](RULE-DEPLOYMENT.md), [SEO](RULE-SEO.md), [COMMON-PITFALLS §1 Staggered publishing + §9 Pre-deploy check](RULE-COMMON-PITFALLS.md#1-staggered--scheduled-blog-publishing)

---

## Canonical Deploy Pipeline

Run in this order. Each step expects the previous step's output as input.

```bash
node scripts/build-partials.js        # 1. inline partials/ into HTML (must be first)
node scripts/add_schema.js            # 2. inject/update @graph JSON-LD in <head>
node scripts/generate_sitemap.js      # 3. rebuild sitemap.xml from output/
node scripts/generate_redirects.js    # 4. rebuild _redirects
node scripts/seo-checklist-audit.js   # 5. pre-deploy gate: 0 issues + 0 drift, non-zero exit on fail
npx wrangler pages deploy output \    # 6. ship
  --project-name=<project> --branch=main
```

Wrap in a single npm script for reliability:

```json
{
  "scripts": {
    "deploy": "node scripts/build-partials.js && node scripts/add_schema.js && node scripts/generate_sitemap.js && node scripts/generate_redirects.js && node scripts/seo-checklist-audit.js && wrangler pages deploy output --project-name=$CF_PROJECT --branch=main"
  }
}
```

Never skip steps. Never reorder. Running `wrangler pages deploy` without `build-partials.js` first publishes stale partials.

## Standard Automation Scripts

Every pure HTML project should have these scripts in `/scripts/`:

### 0. build-partials.js

Inlines shared HTML fragments (header, footer, SVG sprite, head-assets) from `partials/*.html` into every HTML file via `<!-- partial:NAME -->...<!-- /partial:NAME -->` marker pairs. Idempotent. Must be the **first** script in the deploy pipeline — everything downstream (schema injection, sitemap, audit) operates on the already-expanded HTML.

```javascript
// Key behavior:
// - Reads all partials/*.html into memory
// - For each HTML file under production dirs (output/, articles-pending/, etc):
//   - For each partial NAME:
//     - Find /<!-- partial:NAME -->([\s\S]*?)<!-- \/partial:NAME -->/
//     - Replace matched content with the current partials/NAME.html content
// - Write back only if changed
// - Idempotent: running twice produces identical output
```

Run: `node scripts/build-partials.js`

Full reference implementation and marker convention in [RULE-PARTIALS](RULE-PARTIALS.md).

### 1. generate_sitemap.js

Scans `output/` directory and generates `output/sitemap.xml`.

```javascript
// Key behavior:
// - Recursively scans output/ for index.html files
// - Generates <url> entries with <loc>, <lastmod>, <changefreq>, <priority>
// - Priority: homepage=1.0, services=0.9, blog=0.6, legal=excluded
// - Excludes: 404.html, privacy-policy, terms-of-service, cookie-policy
// - Writes to output/sitemap.xml
```

Run: `node scripts/generate_sitemap.js`

### 2. generate_redirects.js

Generates `output/_redirects` from URL mapping.

```javascript
// Key behavior:
// - Starts with www→non-www and http→https rules
// - Adds trailing slash enforcement
// - Adds custom redirects from redirect-map.json (if exists)
// - Writes to output/_redirects
```

Run: `node scripts/generate_redirects.js`

### 3. add_schema.js

Injects or updates Schema.org JSON-LD in all pages.

```javascript
// Key behavior:
// - Uses cheerio to parse each HTML file in output/
// - Determines page type (homepage, service, blog, FAQ, contact)
// - Generates appropriate schema (Organization, Service, Article, FAQPage, etc.)
// - Injects/replaces <script type="application/ld+json"> in <head>
// - Preserves existing content, only updates schema
```

Run: `node scripts/add_schema.js`

### 4. seo-checklist-audit.js (Required — pre-deploy gate)

Runs the 11-blocker SEO checklist across every HTML file plus cross-file drift checks. Must pass with 0 issues before deploy.

```javascript
// Key behavior:
// - For each HTML in production dirs:
//   - Check canonical (exactly 1), H1 (exactly 1), title length, meta description
//   - Check <img> alt/width/height, external links rel="nofollow noopener"
//   - Check FAQPage JSON-LD question count matches HTML <details class="faq"> count
//   - Check Organization schema has required fields (name, legalName if applicable, address, email)
//   - Check NO inline <style> blocks
//   - Check NO inline style="..." attrs on any element
//   - Check NO inline <script> with executable code (JSON-LD allowed)
//   - Check NO em-dashes in body content
// - Cross-file: hash each partial marker region, fail if >1 variant across pages
// - Exit with non-zero code if any issue found (CI-friendly)
```

Run: `node scripts/seo-checklist-audit.js`

### 5. extract-inline-css.js + extract-inline-styles.js (Rescue — idempotent)

Rescue scripts for when inline CSS leaks into HTML (careless copy-paste, agent output).

- `extract-inline-css.js` — pulls `<style>...</style>` bodies out of HTML into `/css/pages.css` and adds `<link rel="stylesheet">` if missing.
- `extract-inline-styles.js` — pulls `style="..."` attributes into named utility classes in `/css/pages.css` (via LUT, hash fallback) and replaces attributes with class references.

Both are idempotent; running twice produces the same output. Run when the audit flags inline CSS; do not include in the default deploy pipeline (the default assumes HTML is already clean).

### 6. fix_mobile.js (Optional)

Ensures mobile responsiveness across all pages.

```javascript
// Key behavior:
// - Checks for viewport meta tag
// - Adds mobile CSS if missing
// - Fixes common mobile issues (overflow, touch targets)
```

## Dependencies

```json
{
  "dependencies": {
    "cheerio": "^1.2.0"
  },
  "devDependencies": {
    "sharp": "^0.34.5"
  }
}
```

- **cheerio** — HTML parsing and manipulation (jQuery-like API for Node.js)
- **sharp** — Image optimization and format conversion

## Cron auto-publish workflow — commit-back contract

Любой scheduled workflow, который `git push`-ит результат публикации обратно в repo (`auto-publish.yml`, `auto-publish-guides.yml`, «Weekly blog publish»), ОБЯЗАН содержать:

- `permissions: contents: write` на уровне workflow — **без него дефолтный `GITHUB_TOKEN` read-only, и `git push` отдаёт `403 Permission denied`**. Job падает ~через минуту, уже после публикующего скрипта («Failed in 1 minute and N seconds» в письме-уведомлении). **Причина №1 молчаливых падений auto-publish; не видна из письма — только в `gh run view <id> --log-failed`.**
- `git pull --rebase origin BRANCH` перед `git push` — иначе non-fast-forward rejection (ветку двигал предыдущий auto-commit или параллельный run).
- Пустая очередь скипает публикацию через `id: check` + `if: steps.check.outputs.skip == 'false'` на всех последующих шагах (`exit 0` внутри шага завершает только шаг, не job).
- Шаг commit-back присутствует, ветка в `push` == `--branch=` == `git branch --show-current`.

Полный эталон + pre-activation checklist — `NEW-SITE-CHECKLIST.md §ШАГ 3`. Аудит здоровья прогонов — `skills/seo-audit/checks/15-ci-workflows.md` (фаза 15).

## Publish Schedule System

### publish-schedule.json

```json
[
  {
    "date": "2026-04-14",
    "slug": "article-slug",
    "title": "Article Title",
    "source": "drafts/blog/article-slug/index.html",
    "destination": "output/blog/article-slug/index.html",
    "status": "scheduled"
  }
]
```

### publish-next.js

```javascript
// Key behavior:
// - Reads publish-schedule.json
// - Finds entries where date <= today and status === "scheduled"
// - Copies source HTML to destination in output/
// - Updates status to "published"
// - Regenerates sitemap.xml
// - Returns list of published articles for git commit message
```

## Automation Script Checklist for New Projects

| Script | Required? | When to create |
|--------|----------|---------------|
| generate_sitemap.js | YES | Project init |
| generate_redirects.js | YES | Project init |
| add_schema.js | YES | After first pages created |
| unify_nav_footer.js | Optional | When 10+ pages exist |
| publish-next.js | Optional | When blog content pipeline starts |
| fix_mobile.js | Optional | As needed |

## Astro Projects

Astro projects do NOT need most of these scripts because:
- Sitemap: `@astrojs/sitemap` integration handles it
- Schema: Defined in page frontmatter/components
- Nav/Footer: Shared via Astro components
- Redirects: Still need `_redirects` or Astro redirect config

For Astro, only `_redirects` management and optional image optimization scripts are needed.

## NEVER

- Never manually edit sitemap.xml — always regenerate
- Never run automation scripts without cheerio installed
- Never modify output/ HTML files manually if automation scripts exist — they will overwrite
- Never add npm dependencies beyond cheerio and sharp (keep it minimal)
- Never run scripts on files outside output/ directory
- Never forget to regenerate sitemap after adding/removing pages
