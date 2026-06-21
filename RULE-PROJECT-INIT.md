# RULE: Project Initialization

Use when: starting a new website project from scratch.

Related rules: [CLAUDE-MD](RULE-CLAUDE-MD.md), [DESIGN-MD](RULE-DESIGN-MD.md), [DEPLOYMENT](RULE-DEPLOYMENT.md), [PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md), [FRAMEWORK-SELECTION](RULE-FRAMEWORK-SELECTION.md), [COMMON-PITFALLS §4-5 Windows git setup](RULE-COMMON-PITFALLS.md#4-windows-long-filenames-break-git-add)

> After project bootstrap, the **only** way to add a content page is through [RULE-PAGE-CREATION-PIPELINE.md](RULE-PAGE-CREATION-PIPELINE.md) (research → brief → structure → page). No page shall be created without passing all four gates.

---

## Directory Structure

Every project MUST follow this layout:

```
project-name/
├── CLAUDE.md                    # AI agent instructions (per-project)
├── DESIGN.md                    # Visual design system (per-project)
├── README.md                    # Human-readable project docs
├── CONTRIBUTING.md              # Contribution guidelines
├── .env.example                 # Environment variables template
├── package.json                 # Node.js dependencies
├── .gitignore                   # Git exclusions
│
├── .claude/                     # Claude Code workspace
│   ├── agents/                  # Specialized agent roles
│   ├── commands/                # Slash commands
│   └── skills/                  # Reusable skills
│
├── .github/workflows/           # GitHub Actions
│   ├── deploy.yml               # Push-to-deploy
│   └── auto-publish.yml         # Scheduled publishing
│
├── output/                      # PRODUCTION static files
│   ├── index.html               # Homepage
│   ├── 404.html                 # Custom 404 page
│   ├── robots.txt               # Crawler rules
│   ├── sitemap.xml              # XML sitemap
│   ├── _redirects               # Cloudflare redirect rules
│   ├── assets/
│   │   ├── style.css            # External CSS (or inline)
│   │   ├── favicon.svg
│   │   ├── favicon.ico
│   │   ├── images/              # Optimized images
│   │   └── authors/             # Author headshots
│   ├── contact/                 # Contact form page
│   ├── about/                   # About pages
│   ├── blog/                    # Blog articles
│   ├── faq/                     # FAQ page
│   ├── sitemap/                 # HTML sitemap
│   ├── privacy-policy/
│   ├── terms-of-service/
│   ├── cookie-policy/
│   └── [service-pages]/         # Per-project service pages
│
├── context/                     # Brand & content guidelines
│   ├── brand-voice.md
│   ├── style-guide.md
│   ├── seo-guidelines.md
│   ├── internal-links-map.md
│   ├── competitor-analysis.md
│   └── writing-examples.md
│
├── partials/                    # Shared HTML fragments (see RULE-PARTIALS)
│   ├── head-assets.html         # favicon, theme-color, stylesheets, fonts
│   ├── svg-sprite.html          # inline SVG <symbol> defs used site-wide
│   ├── header.html              # <header> with brand, nav, CTA
│   └── footer.html              # <footer> with brand, columns, legal line
│
├── output/css/                  # External stylesheets (see RULE-CSS-DESIGN)
│   ├── tokens.css               # CSS custom properties (:root only)
│   ├── base.css                 # reset + element defaults
│   ├── components.css           # reusable components + utility classes
│   └── pages.css                # page-specific selectors + generated trailer
│
├── scripts/                     # Automation scripts
│   ├── build-partials.js        # inline partials/ → output/ (FIRST in pipeline)
│   ├── generate_sitemap.js
│   ├── generate_redirects.js
│   ├── add_schema.js
│   └── seo-checklist-audit.js   # pre-deploy gate (11 blockers + drift)
│
├── data_sources/                # Analytics integrations
│   ├── modules/
│   ├── config/
│   ├── cache/
│   └── requirements.txt
│
├── drafts/                      # Unpublished content
├── published/                   # Archive of published content
├── research/                    # SEO research outputs
└── topics/                      # Topic ideas queue
```

## Initialization Checklist

### Step 1: Repository
- [ ] Create private GitHub repository
- [ ] Initialize with `.gitignore` (node_modules, .env, .wrangler, dist, *.log)
- [ ] Set default branch to `main` or `master`

### Step 2: Cloudflare Pages
- [ ] Create Cloudflare Pages project (project-name matches domain)
- [ ] Configure custom domain
- [ ] Enable HTTPS, HSTS
- [ ] Set Auto Minify: CSS + JS + HTML
- [ ] Configure Email Routing: info@[domain] → [project forwarding email]

### Step 3: GitHub Secrets
- [ ] `CLOUDFLARE_API_TOKEN` or `CLOUDFLARE_API_KEY` + `CLOUDFLARE_EMAIL`
- [ ] `CLOUDFLARE_ACCOUNT_ID`

### Step 4: Core Files
- [ ] Create `CLAUDE.md` (see [RULE-CLAUDE-MD](RULE-CLAUDE-MD.md)) — must include `## Framework` declaration (static-html | astro | nextjs | wordpress | laravel); see [RULE-FRAMEWORK-SELECTION](RULE-FRAMEWORK-SELECTION.md)
- [ ] Create `DESIGN.md` (see [RULE-DESIGN-MD](RULE-DESIGN-MD.md))
- [ ] Create `output/` directory with index.html, 404.html, robots.txt
- [ ] Create `output/_redirects` with www→non-www rule
- [ ] Create `partials/` directory with `header.html`, `footer.html`, `head-assets.html`, `svg-sprite.html` (see [RULE-PARTIALS](RULE-PARTIALS.md))
- [ ] Create `output/css/` with `tokens.css`, `base.css`, `components.css`, `pages.css` (see [RULE-CSS-DESIGN § CSS Delivery Strategy](RULE-CSS-DESIGN.md#css-delivery-strategy))
- [ ] Add `scripts/build-partials.js` and `scripts/seo-checklist-audit.js` to the automation set (see [RULE-AUTOMATION § Canonical Deploy Pipeline](RULE-AUTOMATION.md#canonical-deploy-pipeline))
- [ ] Create `.github/workflows/deploy.yml`

### Step 5: Package Setup
```json
{
  "name": "project-name",
  "version": "1.0.0",
  "private": true,
  "dependencies": {
    "cheerio": "^1.2.0"
  },
  "devDependencies": {
    "sharp": "^0.34.5"
  }
}
```

### Step 6: SEO Audit Setup
- [ ] Copy `config/competitors.json` template for [seo_competitor_analysis.py](seo_competitor_analysis.py)
- [ ] Familiarize with [SEO-CHECKLIST.md](SEO-CHECKLIST.md) — run before every page deploy
- [ ] Schedule monthly audit via [seo_audit_checklist_drmax_2026.md](seo_audit_checklist_drmax_2026.md)

### Step 7: Forms Setup (Resend)
- [ ] Создать аккаунт Resend (один на сайт), API-ключ → env vars Cloudflare (`RESEND_API_KEY`)
- [ ] Cloudflare Turnstile (site key + `TURNSTILE_SECRET`) и KV namespace `FORM_KV` (rate-limit)
- [ ] Обработчик `functions/api/contact.js` (см. [RULE-FORMS.md](RULE-FORMS.md))
- [ ] Configure Telegram bot notification if applicable (declared in `CLAUDE.md §Telegram Bot`)
- [ ] Test form submission (email + Telegram + redirect `/thanks/`)

## NEVER

- Never commit `.env` files with real credentials
- Never deploy without a working 404 page
- Never start content without CLAUDE.md and DESIGN.md in place
- Never start markup without `## Framework` declared in `CLAUDE.md`
- Never switch frameworks mid-project without a documented migration plan

## Technology Decision

Framework is chosen based on project requirements — client spec, ai-website-cloner output, design reconnaissance result, or technical need. It is declared in `CLAUDE.md §Framework` before any markup begins.

See [RULE-FRAMEWORK-SELECTION.md](RULE-FRAMEWORK-SELECTION.md) for per-framework implementation patterns: head/meta, CSS delivery, shared fragments, JS/animations, schema, deploy.
