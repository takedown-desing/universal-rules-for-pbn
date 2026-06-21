# Spec: Advanced Stacks, QA Loop, Post-Launch Checklist, Pre-Project Semantics, DESIGN.md Tokens

**Date:** 2026-05-02  
**Scope:** 5 parallel improvements to universal-rules-pbn workflow

---

## 1. RULE-ADVANCED-STACKS.md (new file)

Covers all non-base-HTML stacks in one file. Sections:

- **GSAP** — ScrollTrigger, gsap.context(), performance budget (≤16ms/frame), NEVER: animating layout properties, ignoring reduced-motion
- **Three.js / R3F** — canvas sizing, asset loading pipeline, no-WebGL fallback, disposal on unmount
- **React + Vite** — file structure (pages/components/hooks/lib), component conventions, form handling, env vars
- **Next.js** — App Router (default), SSG for marketing pages, SSR for dynamic, headless CMS connection
- **Eleventy** — data cascade, collections, shortcodes, when to prefer over Astro (simpler data pipeline, no build complexity)
- **Swiper.js** — initialization, touch/swipe config, autoplay pause on hover, a11y: aria-label on each slide

Each section: when to choose, file structure stub, NEVER DO (3–5 items), links to related rules.

Cross-links OUT: RULE-SITE-BUILD-PIPELINE, RULE-CSS-DESIGN, RULE-DESIGN-MD, RULE-JAVASCRIPT, RULE-ACCESSIBILITY

---

## 2. RULE-SITE-BUILD-PIPELINE.md additions

### Phase −1: Pre-project semantics
Position: BEFORE Этап 1 (Бриф). Applies to SEO sites only (skip for portfolios/promos).

Content:
- Run promts S01 (keyword cleaning) → S02+S03 (taxonomy + site tree)
- Output: CLUSTERS.md, URL structure draft
- Only then proceed to Этап 1

### Этап 9.5: QA Iteration Loop
Position: after existing Этап 9 (QA checklist).

Content:
- If any CRITICAL items in qa-report.md: `/model haiku` → fix → re-run relevant checks
- If logic error or complex CSS: switch to `/model sonnet`  
- Loop until qa-report.md shows 0 CRITICAL, ≤3 WARNING accepted by operator
- Max 3 iterations before escalating to Opus for diagnosis

---

## 3. website-final-rules.md — navigation block

Add at top:
- Link back to README
- Position: Phase 4 / Post-launch
- Links to: RULE-SITE-BUILD-PIPELINE (Этап 11), CHECKLIST-LAUNCH, SEO-CHECKLIST, seo_audit_checklist_drmax_2026

---

## 4. RULE-DESIGN-MD.md — token implementation by stack

Add section at end: "Реализация токенов по стеку"

Table mapping DESIGN.md token → implementation location:

| Token type | Legacy HTML+CSS | Astro+Tailwind | React+Vite |
|---|---|---|---|
| Color palette | tokens.css :root | globals.css :root + tailwind.config.mjs | globals.css + tailwind.config.js |
| Typography scale | tokens.css :root | globals.css :root + tailwind theme.extend.fontSize | same |
| Spacing | tokens.css :root | globals.css :root + tailwind theme.extend.spacing | same |
| Container max-width | base.css .wrap | globals.css .container-x | globals.css .container |
| Component styles | components.css | globals.css @layer components | CSS modules or styled-components |

Rule: DESIGN.md is always the single source of truth. Code files implement tokens, not define them.

---

## 5. Cross-links summary

New bidirectional links:
- RULE-ADVANCED-STACKS ↔ RULE-SITE-BUILD-PIPELINE
- RULE-ADVANCED-STACKS ↔ RULE-CSS-DESIGN  
- RULE-ADVANCED-STACKS ↔ RULE-DESIGN-MD
- RULE-ADVANCED-STACKS ↔ RULE-JAVASCRIPT
- RULE-DESIGN-MD ↔ RULE-ADVANCED-STACKS (token section)
- website-final-rules ↔ RULE-SITE-BUILD-PIPELINE
- website-final-rules ↔ CHECKLIST-LAUNCH
- website-final-rules ↔ SEO-CHECKLIST
- promts/00-INDEX ↔ RULE-SITE-BUILD-PIPELINE

---

## Files changed

| File | Action |
|---|---|
| RULE-ADVANCED-STACKS.md | CREATE |
| RULE-SITE-BUILD-PIPELINE.md | MODIFY (prepend Phase -1, add Этап 9.5) |
| RULE-DESIGN-MD.md | MODIFY (append token stack section) |
| website-final-rules.md | MODIFY (prepend nav block) |
| README.md | MODIFY (add RULE-ADVANCED-STACKS + website-final-rules entries) |
| promts/00-INDEX.md | MODIFY (add pipeline reference) |
