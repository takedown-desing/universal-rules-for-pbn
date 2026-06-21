# RULE: 404 Page & Redirects

Use when: creating error pages, handling URL changes, site migration.

Related rules: [DEPLOYMENT](RULE-DEPLOYMENT.md), [SEO](RULE-SEO.md)

---

## 404 Page Requirements

### Location

- Pure HTML: `output/404.html` (Cloudflare Pages auto-serves this)
- Astro: `src/pages/404.astro`

### Required Elements

```html
<!DOCTYPE html>
<html lang="[language]">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Page Not Found | [Brand Name]</title>
  <meta name="robots" content="noindex, nofollow">
  <!-- Same fonts and critical CSS as other pages -->
</head>
<body>
  <!-- Standard header/navigation -->
  <header>...</header>

  <main class="error-page">
    <div class="error-content">
      <span class="error-code">404</span>
      <h1>Page Not Found</h1>
      <p>The page you're looking for doesn't exist or has been moved.</p>

      <div class="error-actions">
        <a href="/" class="btn btn-primary">Go to Homepage</a>
        <a href="/contact/" class="btn btn-outline">Contact Us</a>
      </div>

      <!-- Quick Links Grid -->
      <div class="error-links">
        <h2>Explore Our Site</h2>
        <ul>
          <li><a href="/[main-service-1]/">[Service 1]</a></li>
          <li><a href="/[main-service-2]/">[Service 2]</a></li>
          <li><a href="/blog/">Blog</a></li>
          <li><a href="/about/">About Us</a></li>
          <li><a href="/faq/">FAQ</a></li>
          <li><a href="/contact/">Contact</a></li>
        </ul>
      </div>
    </div>
  </main>

  <!-- Standard footer -->
  <footer>...</footer>
</body>
</html>
```

### 404 Page Styling

- Must match site's visual design (same header, footer, colors, fonts)
- Large "404" code displayed (decorative, low opacity)
- Clear h1 explaining the error
- 2 CTA buttons: primary (homepage) + secondary (contact)
- Grid of 4-8 links to key pages
- Full responsive layout

### 404 Meta

- `<meta name="robots" content="noindex, nofollow">` — REQUIRED
- Do NOT include in sitemap.xml
- Do NOT set canonical URL

## Redirect Rules

### _redirects File Location

`output/_redirects` (Cloudflare Pages format)

### Mandatory Redirects (Every Project)

```
# www → non-www (301)
https://www.[domain]/* https://[domain]/:splat 301

# HTTP → HTTPS
http://[domain]/* https://[domain]/:splat 301
http://www.[domain]/* https://[domain]/:splat 301
```

### Common Redirect Patterns

```
# Page rename
/old-page-name/ /new-page-name/ 301

# Section restructure
/old-section/page/ /new-section/page/ 301

# Trailing slash enforcement
/page https://[domain]/page/ 301

# Remove index.html from URLs
/page/index.html /page/ 301
```

### Redirect Status Codes

| Code | When to use |
|------|------------|
| 301 | Permanent move (default for all URL changes) |
| 302 | Temporary redirect (rare, avoid for SEO) |
| 307 | Temporary, method-preserving (API redirects) |

### Redirect Priority

Cloudflare processes `_redirects` top-to-bottom. First match wins. Place specific rules before wildcards.

## URL Change Protocol

When changing any URL:

1. **Before change:** Document old URL → new URL mapping
2. **Add 301 redirect** in `_redirects` (old → new)
3. **Update internal links** across all pages pointing to old URL
4. **Update sitemap.xml** (remove old, add new)
5. **Update external links** if possible (Google Search Console URL removal)
6. **Monitor 404s** in analytics for 30 days after change

## NEVER

- Never deploy without a 404.html page
- Never use 302 for permanent URL changes — always 301
- Never chain redirects (A→B→C) — redirect directly (A→C)
- Never redirect to a page that itself redirects (redirect loops)
- Never have more than 2000 redirect rules (Cloudflare limit)
- Never delete _redirects file — it accumulates over project lifetime
- Never forget to update internal links when adding redirects
- Never redirect the homepage (/) to another URL
- Never redirect sitemap.xml or robots.txt
