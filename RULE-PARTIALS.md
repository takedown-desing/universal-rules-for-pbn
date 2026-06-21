# RULE: Partials — shared HTML fragments

Use when: building any multi-page **static-HTML** site.

Related rules: [HTML-STRUCTURE](RULE-HTML-STRUCTURE.md), [CSS-DESIGN](RULE-CSS-DESIGN.md), [AUTOMATION](RULE-AUTOMATION.md), [FRAMEWORK-SELECTION](RULE-FRAMEWORK-SELECTION.md), [NEVER-DO § HTML](RULE-NEVER-DO.md#html).

> **Framework note:** This rule (marker pairs + `build-partials.js`) applies to **static HTML projects only**. For framework-based projects use the framework's native component/layout system instead:
> - **Astro:** `src/components/Header.astro`, `Footer.astro` imported in `BaseLayout.astro`
> - **Next.js:** `components/Header.tsx`, `Footer.tsx` in `app/layout.tsx`
> - **WordPress:** `get_template_part('template-parts/header')`
> - **Laravel:** `<x-layouts.header />` Blade anonymous component
>
> The underlying goal is identical in all frameworks: one change → one place → one deploy. Zero hand-duplication of shared HTML across pages.

---

## Rule (static HTML — non-negotiable)

Every HTML block that appears on more than one page **must** live in a single file under `partials/` and be included into each page via a marker-pair at build time. Never hand-duplicate a header, footer, nav, sprite, or head-assets block across pages.

**Why:** one change, one place, one deploy. Drift between pages is the single largest source of silent bugs in static HTML — missing nav links on one page, stale copyright year on another, a new service link that only reaches 8 of 17 pages.

**Cross-page enforcement:** the pre-deploy audit hashes the content inside each partial marker region and fails if more than one distinct hash exists site-wide.

---

## Partials every project must have

| Partial | Contents | Edit triggers |
|---|---|---|
| `partials/head-assets.html` | favicon · theme-color · all stylesheets in load order · font preconnect + href | New CSS file, new font weight, new preconnect |
| `partials/svg-sprite.html` | inline `<svg>` with all `<symbol>` definitions used anywhere site-wide | New icon anywhere |
| `partials/header.html` | `<header>` with brand, nav, top CTA | Adding/removing a section, changing nav copy |
| `partials/footer.html` | `<footer>` with brand line, column lists, legal line | Adding a legal page, updating address/year |

Optional (add when the project has them):

- `partials/schema-org.html` — shared Organization + WebSite JSON-LD. Per-page schema (Article / Service / WebPage / BreadcrumbList / FAQPage / Person) stays in the page.
- `partials/<section>-cta.html` — recurring "talk to us" block at the end of service pages, if that block is identical across pages.

## What MUST stay in the page (per-page uniqueness)

| In the page | Why |
|---|---|
| `<title>`, `<meta name="description">` | SEO — unique per page |
| `<link rel="canonical">` | Absolute URL — page-specific |
| `<meta property="og:*">` | Per-page social preview |
| Per-page schema nodes (Article, Service, WebPage, BreadcrumbList, FAQPage, Person) | Page-specific structured data |
| `<main>`, hero, body sections, FAQ | The reason the page exists |

## The marker convention

Each page has comment-pair markers around each partial region:

```html
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Per-page title</title>
<meta name="description" content="Per-page description">
<link rel="canonical" href="https://example.com/path/">
<!-- partial:head-assets -->
<!-- content from partials/head-assets.html is inlined here at build time -->
<!-- /partial:head-assets -->
<meta property="og:type" content="...">
<meta property="og:url" content="...">
<!-- per-page og:title, og:description, og:image -->
</head>
<body>
<a href="#main" class="skip-link">Skip to content</a>
<!-- partial:svg-sprite -->
<!-- /partial:svg-sprite -->

<!-- partial:header -->
<!-- /partial:header -->

<main id="main">
  <!-- page-specific content -->
</main>

<!-- partial:footer -->
<!-- /partial:footer -->
</body>
```

- Markers are **HTML comments** (survive in served HTML — useful for debug + grep).
- Content between markers is whatever was last built — fully valid HTML, not empty.
- The build script replaces everything between marker pairs with the current `partials/<name>.html` content.

## The two scripts

| Script | Purpose | When to run |
|---|---|---|
| `scripts/build-partials.js` | Reads `partials/*.html`, replaces content between marker pairs in every HTML under production directories. Idempotent. | **After every partial edit** · **first step of every deploy pipeline** (before schema injection, sitemap generation, Wrangler deploy) |
| `scripts/convert-to-partials.js` | One-shot: detects existing `<header>`, `<footer>`, inline SVG sprite, and head-assets in a page and wraps them with marker pairs. | Once per page that does not yet have markers (new page, imported page, legacy page) |

### `build-partials.js` reference implementation

```js
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const PARTIALS_DIR = path.join(ROOT, 'partials');
const ROOTS = [path.join(ROOT, 'output'), path.join(ROOT, 'articles-pending')];

function walk(dir) {
  const out = [];
  if (!fs.existsSync(dir)) return out;
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(p));
    else if (e.name.endsWith('.html')) out.push(p);
  }
  return out;
}

const partials = new Map();
for (const name of fs.readdirSync(PARTIALS_DIR)) {
  if (!name.endsWith('.html')) continue;
  partials.set(name.replace(/\.html$/, ''), fs.readFileSync(path.join(PARTIALS_DIR, name), 'utf8').trimEnd());
}

for (const f of ROOTS.flatMap(walk)) {
  let src = fs.readFileSync(f, 'utf8');
  const before = src;
  for (const [name, content] of partials) {
    const re = new RegExp(`<!--\\s*partial:${name}\\s*-->([\\s\\S]*?)<!--\\s*/partial:${name}\\s*-->`, 'g');
    src = src.replace(re, `<!-- partial:${name} -->\n${content}\n<!-- /partial:${name} -->`);
  }
  if (src !== before) fs.writeFileSync(f, src, 'utf8');
}
```

### `convert-to-partials.js` reference implementation

Detects each shared region via a regex, wraps it with marker pairs. Safe to re-run (skips pages already containing the marker).

```js
const conversions = [
  { name: 'head-assets', detect: /<link rel="icon"[^>]+favicon[^>]*>[\s\S]*?<link[^>]*fonts\.googleapis\.com[^>]*rel="stylesheet">/ },
  { name: 'svg-sprite',  detect: /<svg[^>]*aria-hidden="true"[^>]*>\s*<defs>[\s\S]*?<\/defs>\s*<\/svg>/ },
  { name: 'header',      detect: /<header class="site-header">[\s\S]*?<\/header>/ },
  { name: 'footer',      detect: /<footer class="site-footer">[\s\S]*?<\/footer>/ },
];
// for each HTML file: if marker for NAME is absent, replace detected block with marker pair.
```

Adapt the `detect` regex to the project's actual class names.

## Editing workflow

1. **Edit the partial** — `partials/footer.html` (e.g. change copyright year, add a legal page link).
2. **Run build** — `node scripts/build-partials.js`. Every HTML file with the `<!-- partial:footer -->` marker receives the new footer.
3. **Deploy** — the standard automation pipeline picks up the updated HTML.

You **never** edit the footer inside an individual page. If you find yourself doing so, you are introducing drift — stop, move the change into `partials/footer.html`, re-run build.

## Adding a new page

1. Copy an existing page as a template.
2. Keep the `<!-- partial:X -->...<!-- /partial:X -->` marker pairs intact — do not strip them.
3. Fill in per-page `<title>`, meta description, canonical, og:*, main content, page-specific schema.
4. Run `node scripts/build-partials.js` — the new page receives current partials.
5. Run the pre-deploy audit — 11-blocker check + partial drift check.

If you inherit a page with hand-inlined `<header>` / `<footer>` (e.g. legacy or agent-generated), run `node scripts/convert-to-partials.js` first. It wraps the existing blocks in markers. Then re-run `build-partials.js` to reconcile with the canonical partial.

## Removing duplication on an existing site

When legacy pages hand-duplicated headers/footers (N different hashes across M files):

1. Pick a canonical variant (usually the one on the most pages) and write it into `partials/<name>.html`.
2. Run `node scripts/convert-to-partials.js` — wraps legacy blocks with marker pairs.
3. Run `node scripts/build-partials.js` — replaces legacy content with the canonical partial.
4. Verify: hash the content inside each partial marker region across all pages; must be **exactly one hash**.
5. Audit: the pre-deploy audit should report zero drift.

## Current-page highlighting

Partials do **not** include per-page state like `aria-current="page"` on the active nav item. If the design needs a visual highlight on the active nav link:

- Add `<body data-page="contact">` to each page (one-line per-page attribute).
- Style via CSS: `body[data-page="contact"] .site-nav a[href="/contact/"] { /* highlight */ }` in `components.css`.

This keeps the partial truly single-source and pushes per-page state out to a `data-` attribute on `<body>`.

## What partials are NOT for

- Do not partial-ise unique page content (hero, FAQ body, article body) — those are the reason each page exists.
- Do not partial-ise per-page schema (Article, WebPage, BreadcrumbList, FAQPage) — those are page-specific by definition.
- Do not partial-ise meta description or title — every page must have its own.
- Do not partial-ise blocks that appear on only one page — no benefit.

## Deploy pipeline integration

`build-partials.js` must run **before** schema injection and sitemap generation. Canonical order:

```bash
node scripts/build-partials.js       # inline partials into pages
node scripts/add_schema.js           # inject @graph into <head>
node scripts/generate_sitemap.js     # rebuild sitemap.xml from output/
node scripts/generate_redirects.js   # rebuild _redirects
node scripts/seo-checklist-audit.js  # 11 blockers + drift check
npx wrangler pages deploy output --project-name=<name> --branch=main
```

Running `wrangler pages deploy` without running `build-partials.js` first in the same session publishes stale partials. Always-always run the full pipeline.

## NEVER

- **NEVER** copy-paste a header, footer, nav, or sprite from one page into another. Edit the partial and run build.
- **NEVER** strip the marker comments from a page — the build script needs them to find the insertion point.
- **NEVER** edit content inside a marker pair by hand — the next `build-partials.js` run will overwrite it. Edit the partial instead.
- **NEVER** run `wrangler pages deploy` without running `build-partials.js` first in the same pipeline — publishes stale partials.
- **NEVER** partial-ise unique per-page content (title, meta, canonical, og:*, per-page schema, `<main>` body).
