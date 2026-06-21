# RULE: Framework Implementation Guide

Use when: starting markup on any project. Framework is chosen by the project (client requirements, ai-website-cloner output, design reconnaissance result) — not by this rule. This file documents HOW to implement SEO and markup requirements in each framework.

Related rules: [PROJECT-INIT](RULE-PROJECT-INIT.md), [HTML-STRUCTURE](RULE-HTML-STRUCTURE.md), [CSS-DESIGN](RULE-CSS-DESIGN.md), [PARTIALS](RULE-PARTIALS.md), [JAVASCRIPT](RULE-JAVASCRIPT.md), [DEPLOYMENT](RULE-DEPLOYMENT.md), [WEBSITE-CLONER](RULE-WEBSITE-CLONER.md)

---

## Framework Declaration (mandatory at project init)

Add to `CLAUDE.md` before any markup begins. Framework is determined by the project — client requirement, cloner output, design reconnaissance, or technical need:

```markdown
## Framework
static-html   # or: astro | nextjs | nuxt | vue | react | wordpress | laravel | [any other]
```

All downstream rules (HTML structure, CSS delivery, shared fragments, JS patterns) adapt to this declaration. If the framework changes mid-project — update `CLAUDE.md §Framework` first, then adapt the code.

---

## Per-Framework Implementation Guide

### Static HTML

**Head / meta:** Direct HTML in each page. Full template in [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md).

**CSS delivery:** Four external files loaded via `<link>` in `<head>`:
```html
<link rel="stylesheet" href="/css/tokens.css">
<link rel="stylesheet" href="/css/base.css">
<link rel="stylesheet" href="/css/components.css">
<link rel="stylesheet" href="/css/pages.css">
```

**Shared fragments (header, footer, nav):** `partials/` directory + `scripts/build-partials.js`. See [RULE-PARTIALS.md](RULE-PARTIALS.md).

**JavaScript:** External vanilla JS files — `<script src="/js/nav.js" defer></script>`. See [RULE-JAVASCRIPT.md](RULE-JAVASCRIPT.md). Animations: CSS transitions/keyframes by default; GSAP/Motion acceptable when the design requires it.

**Schema / JSON-LD:** Inline `<script type="application/ld+json">` in `<head>`.

**Deploy:** `node scripts/build-partials.js` → `add_schema.js` → `generate_sitemap.js` → `wrangler pages deploy output`.

**Directory structure:**
```
project/
├── output/              # production static files
│   ├── css/             # tokens.css, base.css, components.css, pages.css
│   ├── js/              # nav.js, faq.js, forms.js
│   └── assets/images/
├── partials/            # header.html, footer.html, head-assets.html, svg-sprite.html
└── scripts/             # build-partials.js, generate_sitemap.js, add_schema.js
```

---

### Astro

**Head / meta:** Per-page title/description passed as props into `src/layouts/BaseLayout.astro`:

```astro
---
// src/layouts/BaseLayout.astro
const { title, description, canonical, ogImage, schema } = Astro.props;
---
<html lang={lang}>
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content={description}>
  <link rel="canonical" href={canonical}>
  <meta property="og:title" content={title}>
  <meta property="og:description" content={description}>
  <meta property="og:url" content={canonical}>
  <meta property="og:image" content={ogImage}>
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json" set:html={JSON.stringify(schema)} />
</head>
<body>
  <slot />
</body>
</html>
```

**CSS delivery:** Global styles imported in `BaseLayout.astro`. Component-scoped via `<style>` blocks (Astro scopes automatically):
```astro
import '../styles/tokens.css';
import '../styles/base.css';
import '../styles/components.css';
```
Page-specific styles: `<style>` block in the page `.astro` file, or imported CSS module.

**Shared fragments:** Astro components — `src/components/Header.astro`, `Footer.astro`, `Nav.astro`. Imported directly in layout. No `build-partials.js` needed.

**JavaScript / animations:** `<script>` blocks inside `.astro` components (vanilla, Astro-scoped). `client:load` / `client:visible` for hydrated islands. Animation libraries (GSAP, Motion, Framer Motion) acceptable when design requires.

**Schema / JSON-LD:**
```astro
<script type="application/ld+json" set:html={JSON.stringify(schema)} />
```

**Deploy:** `astro build` → `dist/`. CF Pages: build command `npm run build`, output dir `dist`.

**Directory structure:**
```
project/
├── src/
│   ├── layouts/         # BaseLayout.astro, ArticleLayout.astro
│   ├── components/      # Header.astro, Footer.astro, Nav.astro, Card.astro
│   ├── pages/           # index.astro, blog/[slug].astro
│   ├── content/         # blog/*.md (Astro content collections)
│   └── styles/          # tokens.css, base.css, components.css
├── public/              # favicon, images (served as-is)
├── astro.config.mjs
└── package.json
```

---

### Next.js (App Router)

**Head / meta:** `metadata` export in `page.tsx` / `layout.tsx`. Dynamic via `generateMetadata()`.

```tsx
// app/[slug]/page.tsx
export const metadata: Metadata = {
  title: 'Page Title | Brand',
  description: '150–160 char description',
  alternates: { canonical: 'https://domain.com/slug/' },
  openGraph: {
    title: 'Page Title | Brand',
    description: '...',
    url: 'https://domain.com/slug/',
    images: [{ url: 'https://domain.com/og/slug.jpg', width: 1200, height: 630 }],
    type: 'website',
  },
  twitter: { card: 'summary_large_image' },
};
```

Shared meta (favicon, robots, site-wide OG defaults) in `app/layout.tsx` root `metadata`.

**CSS delivery:** Tailwind CSS default (configured in `tailwind.config.ts`, tokens mapped from DESIGN.md). Global baseline in `app/globals.css`. Component-scoped via CSS modules (`*.module.css`) or Tailwind utilities. No inline `style={{}}` props.

**Shared fragments:** `app/layout.tsx` with `<html>`, `<head>`, `<body>`. Shared UI in `components/` — imported in root layout via JSX.

**JavaScript / animations:** React component model with React event handlers. `'use client'` for interactive components. Animation libraries (Framer Motion, GSAP, Motion) per design requirements.

**Schema / JSON-LD:**
```tsx
// components/JsonLd.tsx
export function JsonLd({ schema }: { schema: object }) {
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }} />;
}
```

**Deploy:** `next build` → `.next/`. CF Pages with `@cloudflare/next-on-pages` adapter, or Vercel.

**Directory structure:**
```
project/
├── app/
│   ├── layout.tsx       # Root layout — html, head, body, Header, Footer
│   ├── page.tsx         # Homepage
│   ├── globals.css
│   └── [slug]/page.tsx
├── components/          # Header.tsx, Footer.tsx, Nav.tsx, JsonLd.tsx
├── lib/                 # utils, data fetching, schema builders
├── public/              # static assets
├── tailwind.config.ts
└── package.json
```

---

### Nuxt / Vue

**Head / meta:** `useHead()` / `useSeoMeta()` composables in `<script setup>`:

```vue
<script setup>
useSeoMeta({
  title: 'Page Title | Brand',
  description: '150–160 char description',
  ogTitle: 'Page Title | Brand',
  ogDescription: '...',
  ogImage: 'https://domain.com/og/slug.jpg',
  ogUrl: 'https://domain.com/slug/',
  twitterCard: 'summary_large_image',
});
useHead({
  link: [{ rel: 'canonical', href: 'https://domain.com/slug/' }],
});
</script>
```

Shared meta in `app.vue` or `nuxt.config.ts` `app.head`.

**CSS delivery:** Global styles in `assets/css/` (tokens → base → components → pages), imported in `nuxt.config.ts`:
```ts
css: ['~/assets/css/tokens.css', '~/assets/css/base.css', '~/assets/css/components.css']
```
Component-scoped via `<style scoped>` blocks.

**Shared fragments:** `layouts/default.vue` with `<NuxtLayout>`. Shared UI in `components/` — auto-imported by Nuxt.

**JavaScript / animations:** Vue Composition API. Animation libraries (GSAP, Motion, VueUse) per design requirements.

**Schema / JSON-LD:**
```vue
<script setup>
useSchemaOrg([{ '@type': 'WebPage', name: title }]);
// or useHead with script tag
</script>
```

**Deploy:** `nuxt build` → `.output/`. CF Pages adapter or Vercel.

---

### WordPress

**Head / meta:** Via Yoast SEO or RankMath plugin (recommended). Manual fallback in `functions.php`:

```php
add_action('wp_head', function() {
    if (is_singular()) {
        echo '<link rel="canonical" href="' . esc_url(get_permalink()) . '">' . "\n";
    }
});
```

**CSS delivery:** `wp_enqueue_style()` in `functions.php` with four-file order:
```php
function theme_enqueue_styles() {
    wp_enqueue_style('theme-tokens',     get_stylesheet_directory_uri() . '/css/tokens.css');
    wp_enqueue_style('theme-base',       get_stylesheet_directory_uri() . '/css/base.css',       ['theme-tokens']);
    wp_enqueue_style('theme-components', get_stylesheet_directory_uri() . '/css/components.css', ['theme-base']);
    wp_enqueue_style('theme-pages',      get_stylesheet_directory_uri() . '/css/pages.css',      ['theme-components']);
}
add_action('wp_enqueue_scripts', 'theme_enqueue_styles');
```

**Shared fragments:** Template parts via `get_template_part('template-parts/header')`. Gutenberg block patterns for recurring sections.

**JavaScript / animations:** `wp_enqueue_script()` with `$in_footer = true`. Animation libraries enqueued the same way.

**Schema / JSON-LD:** Yoast/RankMath for base schema. Custom type-specific schema via `wp_head` hook.

**Deploy:** FTP/SSH, WP Engine, Kinsta CI, or similar PHP hosting.

---

### Laravel + Blade

**Head / meta:** Blade layout component with `@props`:

```blade
{{-- resources/views/components/layouts/app.blade.php --}}
@props(['title', 'description', 'canonical', 'ogImage', 'schema' => null])
<!DOCTYPE html>
<html lang="{{ app()->getLocale() }}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ $title }}</title>
    <meta name="description" content="{{ $description }}">
    <link rel="canonical" href="{{ $canonical }}">
    <meta property="og:title" content="{{ $title }}">
    <meta property="og:description" content="{{ $description }}">
    <meta property="og:url" content="{{ $canonical }}">
    @if($ogImage)<meta property="og:image" content="{{ $ogImage }}">@endif
    @vite(['resources/css/tokens.css', 'resources/css/app.css', 'resources/js/app.js'])
    @if($schema)<script type="application/ld+json">{!! json_encode($schema) !!}</script>@endif
</head>
<body>
    <x-layouts.header />
    {{ $slot }}
    <x-layouts.footer />
</body>
</html>
```

**CSS delivery:** Vite bundles `resources/css/` (tokens → base → components → pages). Compiled and versioned by `npm run build`.

**Shared fragments:** Blade anonymous components in `resources/views/components/` — used in layout via `<x-layouts.header />`.

**JavaScript / animations:** Vite-bundled `resources/js/app.js`. Alpine.js acceptable for lightweight reactivity. Animation libraries via npm + Vite.

**Schema / JSON-LD:** Computed in a model method or `JsonLdBuilder` class, passed to layout as PHP array, encoded in Blade with `json_encode`.

**Deploy:** `composer install --no-dev && npm run build` → PHP hosting, Forge/Vapor, or Docker.

---

## SEO Requirements — Universal (All Frameworks)

Every page regardless of framework must satisfy:

| Requirement | Static HTML | Astro | Next.js | Nuxt | WordPress | Laravel |
|---|---|---|---|---|---|---|
| `<title>` 50–60ch | Direct HTML | Prop → layout | `metadata.title` | `useSeoMeta` | Yoast | Blade prop |
| `<meta name="description">` | Direct HTML | Prop → layout | `metadata.description` | `useSeoMeta` | Yoast | Blade prop |
| `<link rel="canonical">` | Direct HTML | Prop → layout | `metadata.alternates.canonical` | `useHead` | Yoast / hook | Blade prop |
| `og:title / description / image` | Direct HTML | Props → layout | `metadata.openGraph` | `useSeoMeta` | Yoast | Blade prop |
| JSON-LD `@graph` | Inline `<script>` | `set:html` | `JsonLd` component | `useHead` script | Yoast + hook | `json_encode` in Blade |
| `<meta name="viewport">` | Direct HTML | Layout (once) | Root `layout.tsx` | `app.vue` / config | `functions.php` | Layout (once) |
| Favicon set | Direct HTML | `public/` | `app/favicon.ico` | `public/` | `wp_site_icon` | `public/` |

Full per-tag requirements: [RULE-HTML-STRUCTURE.md](RULE-HTML-STRUCTURE.md) · [RULE-TITLE-META.md](RULE-TITLE-META.md) · [RULE-SEO.md](RULE-SEO.md).

---

## CSS Architecture — Universal

The four-layer structure applies in all frameworks. Delivery mechanism differs per framework (see above), but the layers and their purpose do not change:

| Layer | File name | Purpose |
|---|---|---|
| **Tokens** | `tokens.css` | CSS custom properties only (`:root` selectors) |
| **Base** | `base.css` | Reset + element defaults |
| **Components** | `components.css` | Reusable UI components + utility classes |
| **Pages** | `pages.css` | Page-specific selectors and layout overrides |

No inline `style="..."` attributes. No `<style>` blocks injected into HTML content outside of framework-scoped component styles.

---

## NEVER

- Never declare a framework in CLAUDE.md and silently use a different one — creates rule conflicts.
- Never mix paradigms (e.g., `build-partials.js` in an Astro project — Astro components replace it natively).
- Never start markup without `## Framework` declared in `CLAUDE.md`.
