# CLAUDE.md — {PROJECT_NAME}

> **Bootstrap convention (2026-04-24+):** Universal rules live in a single canonical location — `~/seomachine/universal-rules-pbn/` — and are referenced by absolute path, NOT copied into each project. When rules are updated in the canonical folder, this project picks them up automatically on the next Claude Code session.
>
> This file is the project-specific entry point. It imports the core canonical rules, then adds project-only context (deploy commands, directory map, NEVER list).

---

## Universal rules (canonical, auto-reloaded every session)

Core pipeline + process + bootstrap — always load these:

@~/seomachine/universal-rules-pbn/RULE-PAGE-CREATION-PIPELINE.md
@~/seomachine/universal-rules-pbn/RULE-SUPERPOWERS.md
@~/seomachine/universal-rules-pbn/NEW-SITE-CHECKLIST.md
@~/seomachine/universal-rules-pbn/RULE-WEBSITE-CLONER.md
@~/seomachine/universal-rules-pbn/RULE-DEEP-RESEARCH.md

**Everything else** lives in the canonical folder, referenced on-demand via Read tool:

- `RULE-*.md` (40+ rules) — per-topic guidelines (HTML, CSS, schema, authors, personas, i18n, etc.)
- `SEO-CHECKLIST.md` — pre-deploy QA
- `seo_audit_checklist_drmax_2026.md` — full-site audit checklist
- `templates/` — subagent prompts (structure, content, audit, translation, author-bio), CLAUDE-template, master-template
- `scripts/` — Stage A deep-research pipeline
- `promts/` — author-method prompt texts

`RULE-PAGE-CREATION-PIPELINE.md` (imported above) has the full integration table — follow its «ИНТЕГРАЦИЯ С ОСТАЛЬНЫМИ ПРАВИЛАМИ» section as the map.

---

## Project-specific

### Brief + Competitors + Deployment

Canonical source: @master.md

`master.md` holds:
- §Client Brief (domain, industry, audience, languages, offering)
- §Competitors (tagged `[design-reference]` / `[serp-competitor]`)
- §Deployment (Cloudflare project, API token, GH repo, deploy command)

See [NEW-SITE-CHECKLIST §4](~/seomachine/universal-rules-pbn/NEW-SITE-CHECKLIST.md) for the master.md format.

### Design system

Project `DESIGN.md` (at repo root) is the single source of visual truth. Built per [RULE-DESIGN-MD §Step 0](~/seomachine/universal-rules-pbn/RULE-DESIGN-MD.md) — inspiration + (optionally) competitor harvest → merged tokens.

### Build & Deploy

```bash
# Schema → sitemap → redirects → deploy
node scripts/add_schema.js
node scripts/generate_sitemap.js
node scripts/generate_redirects.js

# Deploy to Cloudflare Pages (credentials in master.md §Deployment)
CLOUDFLARE_API_TOKEN=<from-master.md> \
CLOUDFLARE_ACCOUNT_ID=<from-master.md> \
npx wrangler pages deploy output \
  --project-name=<from-master.md> --branch=main
```

### Directory Map

- `output/` — production HTML (what gets deployed)
- `master.md` — client brief + deployment
- `DESIGN.md` — visual design system
- `research/` — clusters, deep-research, structures, facts packs
- `drafts/` — briefs, serp-research, design-harvest, structures (work-in-progress)
- `public/` — final pages if used directly (project choice)
- `context/` — brand voice, style guide
- `scripts/` — project-local automation (schema, sitemap, redirects)

### Architecture

- Static HTML deployed to Cloudflare Pages
- No framework — vanilla HTML + CSS + JS only
- JSON-LD @graph schema on every page
- FAQ HTML = FAQPage JSON-LD byte-for-byte
- No em-dashes (`—`) in prose (use commas/periods/colons/en-dash for ranges)

### Compact Instructions

When compressing context, preserve in priority order:
1. Architecture decisions and project-specific NEVER list
2. Modified files and their key changes
3. Current verification status (deploy pass/fail, schema validity)
4. Open TODOs and rollback notes
5. Tool outputs (can drop, keep pass/fail only)

### NEVER

- Never edit files outside `output/` or `public/` without explicit instruction
- Never deploy without running generate_sitemap.js + add_schema.js
- Never create pages without schema.org @graph markup
- Never use frameworks (React, Vue, Angular) — static HTML only
- Never commit `.env` or credentials (they live in master.md, gitignored if applicable)
- Never use em-dashes (`—`) in prose
- Never reference sister-brand domains if §Competitors or §Client Brief defines a brand-silence rule

---

## Knowledge Base (shared)

- Shared domain wiki: `~/seomachine/universal-rules-pbn/knowledge-base/`
- Before WebFetch research — check `wiki/<Concept>.md` or run `olw query "..." --vault ~/seomachine/universal-rules-pbn/knowledge-base`
- New client / domain materials (PDFs, briefs) → drop into `knowledge-base/raw/<client-or-topic>/`, run `olw run`
- Full details: `RULE-KNOWLEDGE-BASE.md` in canonical universal-rules-pbn

---

*This CLAUDE.md is generated from `universal-rules-pbn/templates/CLAUDE-template.md` during project bootstrap. Customize the "Project-specific" section; leave the "Universal rules" @imports block as-is so canonical updates flow automatically.*
