# RULE: HTML Structure

Use when: creating any HTML page for any project.

Related rules: [SEO](RULE-SEO.md), [CSS-DESIGN](RULE-CSS-DESIGN.md), [IMAGES](RULE-IMAGES.md), [FRAMEWORK-SELECTION](RULE-FRAMEWORK-SELECTION.md)

> **Framework note:** The SEO requirements in this rule (meta tags, canonical, OG, schema, heading hierarchy, landmark structure) apply to **all frameworks**. The implementation syntax differs — static HTML uses direct markup; Astro uses layout props; Next.js App Router uses `metadata` export; WordPress/Laravel use template systems. See [RULE-FRAMEWORK-SELECTION.md](RULE-FRAMEWORK-SELECTION.md) for per-framework implementation patterns. The templates below show the **static HTML form** as the canonical reference.

---

## Head Section (Required on Every Page)

```html
<!DOCTYPE html>
<html lang="[project-language]">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>[Page Title] | [Brand Name]</title>
  <meta name="description" content="[150-160 chars, action-oriented]">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="https://[domain]/[path]/">

  <!-- Open Graph — REQUIRED -->
  <meta property="og:title" content="[Same as title or shorter]">
  <meta property="og:description" content="[Same as meta description]">
  <meta property="og:url" content="https://[domain]/[path]/">
  <meta property="og:type" content="website"> <!-- or "article" for blog -->
  <meta property="og:image" content="https://[domain]/assets/images/og-[page].jpg">
  <meta property="og:site_name" content="[Brand Name]">

  <!-- Twitter Card — REQUIRED -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="[Same as og:title]">
  <meta name="twitter:description" content="[Same as og:description]">
  <meta name="twitter:image" content="[Same as og:image]">

  <!-- Favicon — REQUIRED -->
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png">

  <!-- CSS — external only. No <style> blocks. See RULE-CSS-DESIGN § CSS Delivery Strategy. -->
  <!-- Static HTML: four <link> tags below (typically in partials/head-assets.html — see RULE-PARTIALS). -->
  <!-- Astro: import in BaseLayout.astro. Next.js: Tailwind + globals.css in root layout. Laravel: @vite(). -->
  <link rel="stylesheet" href="/css/tokens.css">
  <link rel="stylesheet" href="/css/base.css">
  <link rel="stylesheet" href="/css/components.css">
  <link rel="stylesheet" href="/css/pages.css">

  <!-- Fonts (after CSS so tokens.css defines the font families first) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;900&display=swap" rel="stylesheet">

  <!-- Schema.org — REQUIRED (see RULE-SEO) -->
  <!-- application/ld+json is DATA, not executable JS; it is the ONLY <script> type allowed inline. -->
  <script type="application/ld+json">{ /* ... */ }</script>
</head>
```

### Shared fragments via partials

The `<head>` commonly contains a mix of per-page tags (title, meta description, canonical, og:*) and shared tags (favicon, theme-color, stylesheets, fonts). Extract the shared block into `partials/head-assets.html` and include it with a marker pair:

```html
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Per-page title</title>
<meta name="description" content="Per-page description">
<link rel="canonical" href="https://example.com/path/">
<!-- partial:head-assets -->
<!-- favicon · theme-color · stylesheets · fonts — injected at build time by scripts/build-partials.js -->
<!-- /partial:head-assets -->
<meta property="og:type" content="...">
<meta property="og:url" content="...">
<!-- per-page og:title, og:description, og:image -->
</head>
```

See [RULE-PARTIALS](RULE-PARTIALS.md) for the full marker convention and build-script reference implementation. The body-level `<header>`, `<footer>`, and inline SVG sprite follow the same pattern.

## Title Tag Format

```
[Primary Keyword] — [Value Proposition] | [Brand Name]
```

Examples:
- `[Service Name] [Location] — [Value Proposition] | [Brand]`
- `[Primary Keyword] — [Differentiator] | [Brand Name]`

Rules:
- Max 60 characters (visible in SERP)
- Primary keyword FIRST
- Brand name LAST after pipe `|`
- No duplicate titles across site

## Meta Description

- 150-160 characters
- Starts with action verb or value proposition
- Contains primary keyword naturally
- Ends with CTA or differentiator
- Unique per page

## Navigation Structure

> **Universal pattern, applies to every page of every project.** Desktop = hover-triggered dropdown (no JS for open/close). Mobile = full-screen overlay with `<button>`-driven accordion sections. Only JS used is a one-line `onclick` to toggle `aria-expanded` on the section toggles + open/close the mobile overlay. No frameworks, no fade-in libraries, no scroll-jack.

> **MANDATORY — header is always a dropdown menu.** Every top-level nav item that HAS sub-pages MUST be a dropdown (`nav-item--has-dropdown`), never a flat link to a deep page. This includes content sections: `Blog` / `Guides` expose their categories as a dropdown, not a single bare link. The only items allowed as plain links (`nav-item` without dropdown) are single-destination pages with no children — e.g. `Contact`. A flat row of top-level links to deep pages, with no dropdowns exposing site structure, is FORBIDDEN — it wastes the header's internal-linking and crawl-surface value.

### Why this shape
- **Hover (not click) on desktop:** drops latency on power users who scan header by hovering. Click also works because the parent `<a>` is a real link to the section's hub page.
- **Caret `▾` rotates on hover/focus** so the affordance is visible without JS.
- **Mobile uses `<button>`** for sub-section toggles (not `<a>`) — accessibility: button is the right element when the action is "open this section in place," not "navigate to a URL."
- **Accordion via `max-height` transition** — no JS show/hide. The `aria-expanded="true"` attribute selector triggers CSS `max-height` change and caret rotation.
- **Sub-section first link is the hub page** ("Firm overview", "Company formation") so users who tap the parent text on mobile (or hover but then move away on desktop) still reach a sensible page.

### Desktop + mobile HTML (one fragment, used in every page)

```html
<header class="nav">
  <div class="nav-inner">
    <a href="/" class="nav-logo" aria-label="[Brand]">
      <!-- inline SVG logo -->
      <span>[Brand]</span>
    </a>
    <nav aria-label="Primary">
      <ul class="nav-list">

        <!-- Mega-dropdown: multi-column section -->
        <li class="nav-item nav-item--has-dropdown">
          <a href="/[hub]/">Services<span class="nav-caret" aria-hidden="true">▾</span></a>
          <div class="nav-dropdown" role="menu">
            <div class="nav-dropdown-grid">
              <div class="nav-dropdown-col">
                <span class="nav-dropdown-heading">[Group A]</span>
                <a href="/[a1]/">[A1]</a>
                <a href="/[a2]/">[A2]</a>
              </div>
              <div class="nav-dropdown-col">
                <span class="nav-dropdown-heading">[Group B]</span>
                <a href="/[b1]/">[B1]</a>
              </div>
              <div class="nav-dropdown-col">
                <span class="nav-dropdown-heading">[Group C]</span>
                <a href="/[c1]/">[C1]</a>
              </div>
            </div>
          </div>
        </li>

        <!-- Narrow dropdown: single-column -->
        <li class="nav-item nav-item--has-dropdown">
          <a href="/locations/[primary]/">Locations<span class="nav-caret" aria-hidden="true">▾</span></a>
          <div class="nav-dropdown nav-dropdown--narrow" role="menu">
            <a href="/locations/[a]/">[A] office</a>
            <a href="/locations/[b]/">[B] office</a>
          </div>
        </li>

        <!-- Content section WITH children → dropdown (Blog/Guides expose categories) -->
        <li class="nav-item nav-item--has-dropdown">
          <a href="/blog/">Blog<span class="nav-caret" aria-hidden="true">▾</span></a>
          <div class="nav-dropdown nav-dropdown--narrow" role="menu">
            <a href="/blog/category/[a]/">[Category A]</a>
            <a href="/blog/category/[b]/">[Category B]</a>
            <a href="/blog/">All posts</a>
          </div>
        </li>

        <!-- Plain link ONLY for single-destination pages with no children -->
        <li class="nav-item"><a href="/contact/">Contact</a></li>
      </ul>
    </nav>
    <span class="nav-phone">[+1 555 555 5555]</span>
    <button class="nav-burger" aria-label="Open menu"
            onclick="document.getElementById('mob-nav').classList.add('open')">≡</button>
  </div>
</header>

<div class="nav-mobile" id="mob-nav">
  <button class="nav-mobile-close" aria-label="Close menu"
          onclick="document.getElementById('mob-nav').classList.remove('open')">×</button>
  <ul>
    <li class="nav-mobile-group">
      <button class="nav-mobile-toggle" aria-expanded="false"
              onclick="this.setAttribute('aria-expanded', this.getAttribute('aria-expanded')==='true'?'false':'true')">
        Services<span class="nav-caret" aria-hidden="true">▾</span>
      </button>
      <ul class="nav-mobile-sub">
        <li><a href="/[hub]/">[Hub overview]</a></li>
        <li><a href="/[a1]/">[A1]</a></li>
      </ul>
    </li>
    <li class="nav-mobile-group">
      <button class="nav-mobile-toggle" aria-expanded="false"
              onclick="this.setAttribute('aria-expanded', this.getAttribute('aria-expanded')==='true'?'false':'true')">
        Blog<span class="nav-caret" aria-hidden="true">▾</span>
      </button>
      <ul class="nav-mobile-sub">
        <li><a href="/blog/">All posts</a></li>
        <li><a href="/blog/category/[a]/">[Category A]</a></li>
      </ul>
    </li>
    <!-- Plain link only for childless single pages -->
    <li><a href="/contact/">Contact</a></li>
  </ul>
</div>
```

### CSS (universal baseline — copy into every project's `style.css`)

```css
/* Header */
.nav { position: sticky; top: 0; z-index: 10; background: var(--surface);
       border-bottom: 1px solid var(--outline-variant); height: 64px;
       display: flex; align-items: center; }
.nav-inner { width: 100%; display: flex; align-items: center;
             justify-content: space-between; gap: 32px;
             max-width: var(--max-width); margin: 0 auto; padding: 0 var(--side-pad); }
.nav-logo { display: flex; align-items: center; gap: 8px;
            font-family: var(--font-display); font-weight: 700; font-size: 20px; }
.nav-list { display: flex; gap: 32px; list-style: none; margin: 0; }
.nav-list > li { position: relative; }
.nav-list a { font-family: var(--font-mono); font-size: 12px; font-weight: 500;
              letter-spacing: 0.1em; text-transform: uppercase;
              display: inline-flex; align-items: center; gap: 4px; }
.nav-caret { font-size: 10px; opacity: 0.6; transition: transform 150ms ease; }
.nav-item--has-dropdown:hover .nav-caret,
.nav-item--has-dropdown:focus-within .nav-caret { transform: rotate(180deg); }
.nav-phone { font-family: var(--font-mono); font-size: 13px; color: var(--on-surface-variant); }
.nav-burger { display: none; background: none; border: none;
              font-family: var(--font-mono); font-size: 20px; cursor: pointer; }

/* Desktop dropdown */
.nav-dropdown { position: absolute; top: 100%; left: 0; min-width: 240px;
                background: var(--surface); border: 1px solid var(--outline-variant);
                padding: 16px 0; display: none; z-index: 30; }
.nav-dropdown--narrow { padding: 8px 0; }
.nav-dropdown a { display: block; padding: 8px 24px; font-family: var(--font-body);
                  font-size: 14px; font-weight: 400; letter-spacing: 0;
                  text-transform: none; color: var(--on-surface); border-bottom: none; }
.nav-dropdown a:hover { background: var(--surface-container-low);
                        color: var(--tertiary); border-bottom: none; }
.nav-dropdown-grid { display: grid; grid-template-columns: repeat(3, 220px);
                     gap: 8px; padding: 0 8px; }
.nav-dropdown-col { display: flex; flex-direction: column; }
.nav-dropdown-heading { font-family: var(--font-mono); font-size: 11px;
                        font-weight: 500; letter-spacing: 0.15em;
                        text-transform: uppercase; color: var(--on-surface-variant);
                        padding: 12px 24px 6px; }
/* Mega-dropdown shifts left so first column aligns with the link */
.nav-item--has-dropdown:nth-child(1) .nav-dropdown { left: -16px; }
.nav-item--has-dropdown:hover > .nav-dropdown,
.nav-item--has-dropdown:focus-within > .nav-dropdown { display: block; }

/* Mobile overlay */
.nav-mobile { display: none; position: fixed; inset: 0; background: var(--surface);
              z-index: 20; padding: 80px 32px 32px; overflow-y: auto; }
.nav-mobile.open { display: block; }
.nav-mobile ul { list-style: none; margin: 0; }
.nav-mobile > ul > li { margin-bottom: 16px; }
.nav-mobile a { font-family: var(--font-display); font-size: 24px;
                font-weight: 600; display: block; padding: 4px 0; }
.nav-mobile-close { position: absolute; top: 24px; right: 32px;
                    background: none; border: none; font-size: 28px; cursor: pointer; }

/* Mobile accordion toggles */
.nav-mobile-toggle { width: 100%; background: none; border: none; text-align: left;
                     font-family: var(--font-display); font-size: 24px; font-weight: 600;
                     cursor: pointer; padding: 4px 0; color: var(--on-surface);
                     display: flex; align-items: center; justify-content: space-between; }
.nav-mobile-toggle .nav-caret { font-size: 18px; opacity: 0.6;
                                 transition: transform 200ms ease; }
.nav-mobile-toggle[aria-expanded="true"] .nav-caret { transform: rotate(180deg); }
.nav-mobile-sub { max-height: 0; overflow: hidden;
                   transition: max-height 250ms ease;
                   padding-left: 16px;
                   border-left: 1px solid var(--outline-variant);
                   margin-top: 0 !important; }
.nav-mobile-toggle[aria-expanded="true"] + .nav-mobile-sub {
  max-height: 1000px; margin-top: 12px !important;
}
.nav-mobile-sub li { margin-bottom: 8px !important; }
.nav-mobile-sub a { font-size: 16px; font-weight: 400; padding: 6px 0;
                     color: var(--on-surface-variant); }

/* Burger / nav-list visibility per breakpoint */
@media (max-width: 768px) {
  .nav-list, .nav-phone { display: none; }
  .nav-burger { display: block; }
}
```

### Sizing the dropdown
- 1 column (sites with ≤6 links per section): use `.nav-dropdown--narrow`, default 240px wide
- 2 columns: change `.nav-dropdown-grid` to `repeat(2, 220px)`
- 3 columns mega-menu (sites with 12+ service links grouped by category): default

### Anti-patterns to avoid
- **Click-only dropdown on desktop** — kills hover affordance, slower on power users
- **Pure CSS-only `:target` mobile menu** — breaks back button (URL hash gets sticky)
- **Slide-in side drawer instead of full-screen overlay** — too small for ≥10 links, requires gesture libraries
- **JS-driven `display: none` ↔ `block` toggle** — adds reflow jank, lose CSS transition
- **Putting the section hub link only inside the dropdown** — tapping the parent label on touch devices does nothing; always make the parent `<a>` link to the hub page
- **Top-level item with children rendered as a flat link** — any nav section that has sub-pages MUST be a dropdown (see MANDATORY note above); only childless single pages (Contact) may be a plain link

### Source of truth
The live reference implementation is the most recent project using this nav pattern. Check `partials/nav.html` + `.nav-*` selectors in the project's CSS.

## Breadcrumbs (Required on All Non-Homepage Pages)

```html
<nav class="breadcrumb" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/[parent]/">[Parent Page]</a></li>
    <li aria-current="page">[Current Page]</li>
  </ol>
</nav>
```

## Footer Structure

```html
<footer class="footer">
  <div class="footer-grid">
    <!-- Column 1: Brand -->
    <div class="footer-brand">
      <img src="/assets/logo.svg" alt="[Brand]" width="[w]" height="[h]">
      <p class="footer-tagline">[One-line description]</p>
      <address class="footer-address">[Street, City, Country]</address>
    </div>
    <!-- Column 2: Services -->
    <div class="footer-col">
      <h3 class="footer-heading">Services</h3>
      <ul>
        <li><a href="/[service]/">[Service Name]</a></li>
      </ul>
    </div>
    <!-- Column 3: Resources -->
    <div class="footer-col">
      <h3 class="footer-heading">Resources</h3>
      <ul>
        <li><a href="/blog/">Blog</a></li>
        <li><a href="/faq/">FAQ</a></li>
      </ul>
    </div>
    <!-- Column 4: Company -->
    <div class="footer-col">
      <h3 class="footer-heading">Company</h3>
      <ul>
        <li><a href="/about/">About</a></li>
        <li><a href="/contact/">Contact</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <p>&copy; [Year] [Company Legal Name]. All rights reserved.</p>
    <nav class="footer-legal">
      <a href="/privacy-policy/">Privacy Policy</a>
      <a href="/terms-of-service/">Terms of Service</a>
      <a href="/cookie-policy/">Cookie Policy</a>
      <a href="/impressum/">Impressum</a>
    </nav>
  </div>
</footer>
```

## Heading Hierarchy

HARD RULE: Every page MUST have exactly ONE `<h1>`. Subheadings follow strict hierarchy:

```
h1 — Page title (one per page)
  h2 — Major section headings
    h3 — Subsection headings
      h4 — Detail headings (rare)
```

- NEVER skip levels (h1 → h3 without h2)
- NEVER use headings for styling — use CSS classes instead
- h1 must contain primary keyword
- h2s should contain secondary keywords naturally

## Required Legal Pages

Every project MUST have:
- `/privacy-policy/` — with `noindex` if boilerplate
- `/terms-of-service/` — with `noindex` if boilerplate
- `/cookie-policy/` — with `noindex` if boilerplate
- `/impressum/` or `/disclaimer/` — depends on jurisdiction

## NEVER

- Never hand-duplicate `<header>`, `<footer>`, nav, SVG sprite, or head-assets across pages — use partials (see [RULE-PARTIALS](RULE-PARTIALS.md)).
- Never place a `<style>` block inside HTML — CSS is external only (see [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) § CSS Delivery Strategy).
- Never use inline `style="..."` attributes on any element — every declaration belongs to a class in a stylesheet.
- Never place a `<script>` block with code inside HTML. The only allowed inline script is `<script type="application/ld+json">` for schema data.
- Never omit `<meta name="viewport">` tag.
- Never omit canonical URL.
- Never omit og:image — every page must have one.
- Never use `<figcaption>` elements (forbidden per project convention).
- Never duplicate title or description across pages.
- Never put content-bearing text in `<div>` without semantic wrapper.
- Never omit `alt` attribute on images.
- Never use inline `onclick` handlers — use event listeners.
- Never omit `aria-label` on icon-only buttons.
