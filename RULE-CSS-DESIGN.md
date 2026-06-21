# RULE: CSS & Design System

Use when: styling any page or component.

Related rules: [DESIGN-MD](RULE-DESIGN-MD.md), [HTML-STRUCTURE](RULE-HTML-STRUCTURE.md), [COMMON-PITFALLS §2 Responsive tables](RULE-COMMON-PITFALLS.md#2-tables-overflow-on-tablet--narrow-desktop-7681024px), [WEBSITE-CLONER](RULE-WEBSITE-CLONER.md) (источник harvested tokens из конкурентов — `drafts/design-harvest/competitor*/tokens.md` → merged в `DESIGN.md`)

---

## CSS Architecture

### Approach: CSS Custom Properties + Semantic Classes

Every project uses CSS variables defined in `:root`. The specific values come from the project's `DESIGN.md`. This rule defines the STRUCTURE, not the colors.

### Required CSS Variable Categories

```css
:root {
  /* === Colors (defined in DESIGN.md) === */
  --color-primary: ;        /* Brand primary */
  --color-primary-hover: ;
  --color-secondary: ;      /* Accent / CTA */
  --color-secondary-hover: ;
  --color-surface: ;        /* Page background */
  --color-surface-alt: ;    /* Alternate section bg */
  --color-card-bg: ;        /* Card background */
  --color-text: ;           /* Main text */
  --color-text-muted: ;     /* Secondary text */
  --color-text-light: ;     /* Tertiary text */
  --color-border: ;         /* Default border */
  --color-dark: ;           /* Dark sections */
  --color-on-dark: ;        /* Text on dark */

  /* === Typography === */
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono: 'JetBrains Mono', monospace;
  /* Optional display font defined in DESIGN.md */

  /* === Spacing === */
  --spacing-unit: 1.5rem;   /* Base unit */
  --spacing-section: 4.5rem; /* Between major sections */
  --max-width: 1360px;      /* Container max-width */
  --header-height: 72px;

  /* === Borders & Shadows (if used) === */
  --radius-sm: 8px;
  --radius-card: 16px;
  --radius-pill: 100px;
  --shadow-card: 0 2px 12px rgba(0,0,0,0.06);
  --shadow-hover: 0 8px 24px rgba(0,0,0,0.1);
}
```

### Reset (Required on Every Project)

```css
*, *::before, *::after {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

body {
  font-family: var(--font-sans);
  color: var(--color-text);
  background: var(--color-surface);
  line-height: 1.6;
}

img {
  max-width: 100%;
  height: auto;
  display: block;
}

a {
  color: inherit;
  text-decoration: none;
}
```

## Typography Rules

### Font Loading (Google Fonts via preconnect)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;900&display=swap" rel="stylesheet">
```

### Responsive Font Sizing with clamp()

```css
h1 { font-size: clamp(2rem, 3.5vw, 3rem); line-height: 1.15; font-weight: 800; }
h2 { font-size: clamp(1.5rem, 2.5vw, 2rem); line-height: 1.25; font-weight: 700; }
h3 { font-size: clamp(1.2rem, 2vw, 1.5rem); line-height: 1.3; font-weight: 600; }
p  { font-size: clamp(0.95rem, 1.1vw, 1.1rem); line-height: 1.7; }
```

### Font Weight Usage

| Weight | Usage |
|--------|-------|
| 300 | Decorative labels, light captions |
| 400 | Body text, descriptions |
| 500 | Navigation links, buttons |
| 600 | Subheadings, card titles |
| 700 | Section headings (h2, h3) |
| 800-900 | Hero h1, page titles |

## Layout System

### Container

```css
.container {
  width: 100%;
  max-width: var(--max-width);
  margin: 0 auto;
  padding: 0 2.5rem;
}

@media (max-width: 768px) {
  .container { padding: 0 1.25rem; }
}
```

### Responsive Grid

```css
.grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: var(--spacing-unit); }
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--spacing-unit); }
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: var(--spacing-unit); }

@media (max-width: 1024px) {
  .grid-4 { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 768px) {
  .grid-2, .grid-3, .grid-4 { grid-template-columns: 1fr; }
}
```

### Section Spacing

```css
.section {
  padding: var(--spacing-section) 0;
}
```

## Responsive Breakpoints

| Breakpoint | Target |
|-----------|--------|
| 1300px+ | Large desktop |
| 1024px | Desktop / tablet landscape |
| 900px | Tablet |
| 768px | Mobile / tablet portrait |
| 640px | Small mobile |
| 480px | Extra small mobile |

Approach: **Mobile-first** (min-width) or **Desktop-first** (max-width) — decide per project in DESIGN.md, but be consistent within a project.

## Component Patterns

### Buttons

```css
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0.875rem 2rem;
  font-weight: 600;
  font-size: 0.95rem;
  text-decoration: none;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-primary {
  background: var(--color-secondary);
  color: var(--color-on-dark);
}
.btn-primary:hover {
  background: var(--color-secondary-hover);
  transform: translateY(-1px);
}

.btn-outline {
  background: transparent;
  border: 2px solid var(--color-border);
  color: var(--color-text);
}
```

### Cards

```css
.card {
  background: var(--color-card-bg);
  border: 1px solid var(--color-border);
  padding: 2rem;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-hover);
}
```

### FAQ Accordion

```css
.faq-item { border-bottom: 1px solid var(--color-border); }
.faq-q {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.25rem 0;
  cursor: pointer;
  font-weight: 600;
}
.faq-a {
  max-height: 0;
  overflow: hidden;
  transition: max-height 0.3s ease;
}
.faq-item.open .faq-a {
  max-height: 500px;
  padding-bottom: 1.25rem;
}
.faq-icon {
  transition: transform 0.3s ease;
}
.faq-item.open .faq-icon {
  transform: rotate(45deg);
}
```

### Sticky Header

```css
.header {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--color-border);
  height: var(--header-height);
}
```

## CSS Delivery Strategy

**Hard rule:** no inline `<style>` blocks injected into rendered HTML content. No inline `style="..."` attributes on any element. Every declaration lives in a stylesheet and is loaded via the framework's standard mechanism. This applies to every project type.

### Four-layer CSS architecture (universal)

The four-layer structure applies in all frameworks. Only the delivery mechanism differs:

| Layer | File name | Purpose |
|---|---|---|
| **Tokens** | `tokens.css` | CSS custom properties only (`:root` selectors). Colors, spacing, fonts, radii. |
| **Base** | `base.css` | Reset + element defaults (`*`, `body`, `img`, `a`, `h1–h6`). |
| **Components** | `components.css` | Reusable UI: buttons, cards, nav, footer, forms, icons, utility classes. |
| **Pages** | `pages.css` | Page-specific selectors (`.article-hero`, `.pillar-hero`, `.contact-grid`). |

Order matters: tokens → base → components → pages. Later layers override earlier ones.

### Per-framework delivery

**Static HTML** — Four `<link>` tags in `<head>` (typically inside `partials/head-assets.html`):
```html
<link rel="stylesheet" href="/css/tokens.css">
<link rel="stylesheet" href="/css/base.css">
<link rel="stylesheet" href="/css/components.css">
<link rel="stylesheet" href="/css/pages.css">
```

**Astro** — Import global styles in `BaseLayout.astro`. Component-scoped styles via `<style>` blocks (Astro scopes them automatically). No `<style>` blocks injected into page HTML content:
```astro
import '../styles/tokens.css';
import '../styles/base.css';
import '../styles/components.css';
// page-specific styles: <style> block in the page .astro file
```

**Next.js** — Tailwind CSS as default (configured in `tailwind.config.ts`, tokens mapped from DESIGN.md). Global baseline in `app/globals.css` (CSS custom properties + Tailwind base layer). Component-scoped styles via CSS modules (`*.module.css`) when Tailwind utilities are insufficient. No inline `style={{}}` props — use className.

**WordPress** — `wp_enqueue_style()` in `functions.php` with the same four-file order. See [RULE-FRAMEWORK-SELECTION §WordPress](RULE-FRAMEWORK-SELECTION.md).

**Laravel** — Vite bundles `resources/css/` files. `@vite(['resources/css/tokens.css', 'resources/css/app.css'])` in Blade layout. See [RULE-FRAMEWORK-SELECTION §Laravel](RULE-FRAMEWORK-SELECTION.md).

For per-framework details: [RULE-FRAMEWORK-SELECTION.md](RULE-FRAMEWORK-SELECTION.md).

### Rescue scripts (idempotent)

Two scripts handle the rare case when inline CSS leaks in (careless copy-paste, agent not following the rule). Both are idempotent — running them twice produces the same result.

| Script | Purpose |
|---|---|
| `scripts/extract-inline-css.js` | Finds any `<style>...</style>` block inside HTML, moves its body into `/css/pages.css` (with `/* === source-file === */` header comments), deletes the inline block, adds a `<link rel="stylesheet" href="/css/pages.css">` if not already present. |
| `scripts/extract-inline-styles.js` | Finds any `style="..."` attribute, looks it up in a lookup table (see "Utility class naming" below) or hashes it to a short class name, adds the class definition to a trailer block in `/css/pages.css`, replaces the inline attribute with the class reference on the element. |

### Pre-deploy audit

The audit script (see [RULE-AUTOMATION](RULE-AUTOMATION.md)) must fail on any HTML containing `<style>` or any `style="..."` attribute. No exceptions for "one-off tweaks" — the tweak belongs in a class.

## Utility class naming

When inline styles are extracted into classes (via the rescue script or during initial build), class names must be **human-readable semantic names**, not random hashes. A grep on `.btn-row` returns the declaration; a grep on `.u-a3f2b1` returns nothing meaningful.

### Naming convention

- **Single-property basics** — Tachyons-style short names tied to the property + value:
  - `text-white`, `text-link`, `text-center`
  - `op-60` (opacity .6)
  - `mt-3`, `mt-6`, `mt-9` (margin-top using spacing tokens 3/6/9)
  - `my-7` (margin-block)
  - `pos-abs` (position: absolute)
  - `col-span-6`, `col-span-7`
  - `grid-3` (3-column grid, spacing token 4)
  - `icon-14` (width/height 14px — sized SVG icon)
- **Small combinations** — named by role:
  - `link-reset` (text-decoration:none; color:inherit)
  - `link-block-reset` (+ display:block)
  - `img-rounded` (width 100%, border-radius)
  - `flex-end-gap-7`, `flex-start-gap-8` (common flex configs)
- **Multi-property contextual blocks** — named after their role, not their properties:
  - `footer-tagline` (small muted text under the brand line)
  - `figure-caption` (mono/tertiary caption under inline figures)
  - `btn-row` (flex row of buttons below a hero/CTA)
  - `body-lede` (serif paragraph under H1 with max-width)
  - `section-divider` (top-border + padding sep between long sections)
  - `table-caption` (caption above tables)
  - `row-end-between` (layout that needs a specific name)
- **Page-specific long patterns** — numbered variants with a shared prefix:
  - `body-lede-60`, `body-lede-62`, `body-lede-62-sm` — same pattern, different max-width / font-size

### The lookup table

Maintain a single LUT in `scripts/extract-inline-styles.js` (or `rename-utility-classes.js`) mapping normalised declarations to names:

```js
const LUT = {
  'color:#fff': 'text-white',
  'opacity:.6': 'op-60',
  'margin-top:var(--space-3)': 'mt-3',
  'display:flex; gap:var(--space-3); margin-top:var(--space-6); flex-wrap:wrap': 'btn-row',
  // ...
};
```

Unknown declarations get a short `u-<4hex>` hash fallback with a warning — the warning is a prompt to add a proper name to the LUT on the next pass. The goal is zero `u-<hash>` names in production.

### Why semantic names matter

1. **Grep-able.** Searching the codebase for `.btn-row` finds every use and the definition. Searching for `.u-228689` is noise.
2. **Reviewable.** A pull request that adds `class="btn-row-mt-7"` to an element is readable. `class="u-82b335"` is not.
3. **Stable.** Hashes change if a property is reordered even trivially. Semantic names are stable through code-formatting changes.
4. **Discoverable.** A designer or new contributor can scan `components.css` / `pages.css` for `.btn-row`, see it styled, and reuse it. Hash names force them to read the declaration.

## NEVER

- Never place `<style>` blocks inside HTML pages. All CSS is in external files under `/css/`.
- Never use inline `style="..."` attributes on HTML or SVG elements. Every declaration belongs in a stylesheet as a named class.
- Never leave `u-<hash>` utility class names in production. Rename to semantic names via the LUT.
- Never use `!important` except for border-radius override in angular designs.
- Never use pixel values for font-size on body text — use rem or clamp().
- Never set fixed height on text containers — let content flow.
- Never use more than 3 font weights on a single page.
- Never embed large CSS frameworks (Bootstrap, Bulma) — custom CSS only.
- Never use CSS `float` for layout — use Grid or Flexbox.
- Never omit hover states on interactive elements.
- Never hardcode breakpoint values — use consistent breakpoints.
- Never omit mobile styles — every layout must work on 320px width.
