# RULE: Design Diversity — escape the templated SEO-site look

Use when: building any new project. **Default static-site templates produce visually identical sites** — same hero + 4 bignums + 3 cards + FAQ + form. SEO sites that all look the same waste their structural quality. This rule defines the **minimum visual variety** every project must build.

Related: [RULE-DESIGN-MD](RULE-DESIGN-MD.md) · [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) · [RULE-HTML-STRUCTURE](RULE-HTML-STRUCTURE.md) · [RULE-IMAGES](RULE-IMAGES.md) · [RULE-WEBSITE-CLONER](RULE-WEBSITE-CLONER.md) (competitor harvest — обязательно минимум 3 источника при synthesis, запрет pixel-perfect копии одного конкурента) · **shared library:** `seomachine/universal-rules-pbn/awesome-design-md/` — 59+ inspiration systems (single copy for all projects, see [RULE-DESIGN-MD §Step 0](RULE-DESIGN-MD.md#step-0--mandatory-pick-13-inspiration-design-systems-first))

---

## 0. Inspiration source — `awesome-design-md/` is the cure for templated-look

The single biggest reason SEO-machine sites blur together is this: every project starts DESIGN.md from the same blank template, so every project ends up with the same color palette philosophy, the same typography hierarchy, the same component shapes. The fix is structural — at project bootstrap, **pull 2–3 different reference design systems from the shared `seomachine/universal-rules-pbn/awesome-design-md/` collection** and synthesize a unique mix.

**The collection has 59+ real DESIGN.md files** extracted from Apple, BMW, Stripe, Linear, Notion, WIRED, Sanity, Ferrari, Lamborghini, Tesla, Vercel, Cohere, Claude, Spotify, Nike, Pinterest, etc. Each one is 8–12 KB of structured tokens, hierarchy, and component patterns. Browse locally: `~/seomachine/universal-rules-pbn/awesome-design-md\design-md\<name>\`. Or fetch the latest version online: `npx getdesign@latest add <name>` (writes a DESIGN.md into the current directory).

**Per-project rule:**
- Pick **a different combination** every project — never reuse the same mix twice across two sister sites
- Document the borrow lineage in the project's DESIGN.md preamble ("Inspired by: BMW palette discipline + WIRED typography + Sanity editorial layout")
- The combination should match the project's **industry, audience, tone** — see industry → inspiration map in [RULE-DESIGN-MD §Step 0](RULE-DESIGN-MD.md#step-0--mandatory-pick-13-inspiration-design-systems-first)

**Working example (professional service site):**
- BMW for palette discipline (single accent color, used only for interactive elements, no decorative use)
- WIRED for typography (broadsheet density, custom serif display, mono uppercase kickers)
- Sanity for layout (accent + content-first editorial)
- → Synthesized into the project's DESIGN.md without being any of the three

**Anti-pattern:** copying any single system 1:1 still produces a templated look (just templated to *that* system). Always mix.

**Anti-pattern (competitor harvest):** pixel-perfect копия дизайна одного конкурента через `ai-website-cloner` — категорически запрещено. Всегда minimum 3 источника при synthesis: 2+ конкурента + 1+ inspiration из `awesome-design-md/`. Каждый паттерн в итоговом DESIGN.md должен иметь explicit attribution «borrowed from: {source} — rationale: {why}». Монопривязка = legal риск (ToS, design IP) + visual confusion с оригиналом в SERP при одинаковых запросах. См. [RULE-WEBSITE-CLONER.md §IP Guardrails](RULE-WEBSITE-CLONER.md).

---

---

## Why this matters

Reference benchmarks from professional firms (advant-nctm.com, hengeler.com): they don't look like SEO sites because they invest in **photography-driven editorial layouts**, **distinctive logos**, and **practice-area iconography**. A typical static-site template stack (hero → bignum → card grid → FAQ → form) repeated across 47 pages reads as commodity. The reader's pattern detector says "templated" before they read a word.

This rule breaks the template by mandating a **section-type diversity quota** and a **visual-identity standard** every project must hit.

---

## 1. Logo — never just a wordmark of initials

A 2-letter monogram in a system font (Space Grotesk "GF", Inter "VC", etc.) is the default fail. Every project's logo must be:

- **A custom geometric mark** (hand-drawn SVG path, not a typeface character) OR
- **A distinctive wordmark treatment** with custom kerning, letterform alteration, or contextual ornament (a thin colored bar, a vertical separator, mixed weights)

**Approved patterns:**
- Brutalist geometric monogram (architectural blocks, Bauhaus angles)
- Stencil/cut-out negative-space character
- Custom letterform with non-standard proportions
- Small mark + wordmark lockup with red/accent rule

**Banned patterns:**
- Plain "AB" / "GF" / "XY" 2-letter wordmark in default font
- Generic "shield + scales" legal clip art
- Stock icon library symbols (Material Symbols, FontAwesome, etc.) repurposed as logo

**SVG favicon:** must use a `<path>` (geometric construction), never `<text>`. Text-as-favicon renders inconsistently across OS and breaks at 16×16. Provide PNG fallbacks (32, 180) generated from the same path.

**Working example:** geometric letterform with a single accent rule. See the most recent project's `output/assets/brand/favicon.svg`.

---

## 1.5. EVERY section sits inside `.wrap` — no accidental full-bleed

**Hard rule.** Every content section uses this exact wrapping pattern:

```html
<section class="section">
  <div class="wrap">
    <!-- the section's content goes here -->
  </div>
</section>
```

Where `.wrap` provides `max-width: 1280px` + `padding: 0 var(--side-pad)`. This is the **content zone**. Every block — bignum-row, cards, tile-grid, editorial-split, quote-pull, prose, table — must live inside it. They share the same right edge (per RULE-COMMON-PITFALLS §2c).

**The single intentional exception:** `.bleed-band` is the only pattern that goes edge-to-edge of the viewport. It's a cinematic image-overlay band used sparingly (~once per landing page max) for visual rhythm break. Its inner content has its own `max-width: var(--max-width); margin: 0 auto;` lock so the text is still aligned.

**Anti-pattern (real bug encountered in production):**

```html
<!-- WRONG — section stretches full viewport width -->
<section class="editorial-split">
  <div class="editorial-image">...</div>
  <div class="editorial-content">...</div>
</section>
```

**Correct:**

```html
<section class="section">
  <div class="wrap">
    <div class="editorial-split">
      <div class="editorial-image">...</div>
      <div class="editorial-content">...</div>
    </div>
  </div>
</section>
```

**Pre-deploy detection:** open the homepage at 1280px viewport and visually compare the right edge of every section. If `.editorial-split` extends past the right edge of `.bignum-row` or `.cards`, that's the bug.

---

## 2. Section-type quota — every project's CSS baseline must support all of these

A site that uses only `hero + bignum-row + cards + faq` everywhere will look templated. Build the CSS for **all** of these patterns at project bootstrap, even if not every page uses every pattern. Pages that need variety can mix and match without requiring new CSS.

### Required components (in `style.css`)

| Component | Purpose | Visual signal |
|---|---|---|
| `.editorial-split` | Image + text 2-column with 5/7 or 7/5 ratio | Editorial / magazine feel |
| `.editorial-split--reverse` | Same but image right | Visual rhythm break |
| `.quote-pull` | Display quote (28px) with author photo | Human voice, breaks data density |
| `.tile-grid` | 3-col image tiles for service categories | Visual category navigation |
| `.bleed-band` | Full-width image band with overlaid text | Cinematic, separates major sections |
| `.illustration` | Padded container for SVG infographics | Diagram-driven explanation |
| `.hero` (typographic) | Default hero | Workhorse |
| `.hero` (architectural — image background) | Hero alternative | Heavy-image version |
| `.bignum-row` | Number-led data display | Quantitative authority |
| `.cards` | Standard service cards | Workhorse |
| `.timeline` | Numbered step process | Procedural sections |
| `.data-table` (in `.table-scroll`) | Comparison table | Detailed data |
| `.faq` | FAQ accordion | Schema-friendly |

A page with only **3 distinct section types** is at risk of being templated. Aim for **5+ distinct types** on the homepage and major commercial pages.

---

## 3. Iconography — custom SVG, not stock libraries

Every project must ship **a set of 6–10 custom SVG icons** representing its core service categories. They live in `assets/illustrations/icon-*.svg`.

**Standard:**
- 80×80 viewBox
- 2px stroke, single color via `currentColor` (so they inherit text color)
- One single-color accent stroke optional (e.g. `stroke="#D62828"`)
- No gradient, no shadow
- One concept per icon — no clip-art-style busy compositions

**Why custom:** stock icon libraries (Material Symbols, FontAwesome, Heroicons) are visible to readers. They've seen these icons on 100 other sites this week. A custom set is a 30-minute investment per icon and is a strong differentiation signal.

**Working example:** a set of 6 custom SVG icons covering the project's main service categories (e.g., `icon-{service-a,service-b,service-c,...}.svg`).

---

## 4. Editorial illustrations — not just decoration

A typical SEO page has 0–1 images. A diversified page has **3–5 visual elements**:
- 1 hero image OR strong typographic hero
- 1 editorial illustration (map, diagram, chart) explaining the page's core concept
- 1 author/quote photo block
- 2–4 SVG icons for category navigation
- Charts/infographics inline where data lives

**Where to put illustrations on each page type:**

| Page type | Illustration |
|---|---|
| Homepage | Map of office locations + structure diagram of core service |
| Service pillar page | Diagram of the legal/structural mechanism (org chart, flow) |
| Location page | Map detail of city + building exterior + interior |
| Author profile | Single high-quality portrait + workspace context |
| Blog post | Diagram or chart relevant to the article's central claim |

**SVG-first policy:** for diagrams, maps, structures, **always SVG** (renders crisp at any zoom, small file, indexable text inside). Photography for office, people, and the rare cinematic hero. **No stock photography** (handshakes, lightbulbs, scales-of-justice — see [RULE-IMAGES](RULE-IMAGES.md)).

**Working examples:**
- `assets/illustrations/map-[country]-offices.svg` — country outline + office location pins + dashed network lines
- `assets/illustrations/diagram-gmbh-structure.svg` — corporate structure: shareholders → entity → registries

---

## 5. Hero variation — at least 3 hero patterns per project

A site where every page opens with the same hero is templated by the time you've seen 3 pages. Define and use **at least 3 hero patterns**:

1. **Typographic hero** (no image) — workhorse, uses display H1 + sub + 2 CTAs
2. **Author-led hero** — typographic with right column showing the page owner
3. **Architectural hero** — full-width image background with text overlay
4. **Editorial split hero** — H1 left, illustration right

Use the simplest pattern (1) on most pages, but reach for 2–4 on hub pages, location pages, blog posts.

---

## 6. Per-page diversity check (pre-deploy)

Before deploying a new project, run this mental check on the homepage and 3 random pages:

- [ ] Logo is custom geometric mark, not 2 letters in system font
- [ ] Favicon SVG uses `<path>`, not `<text>`
- [ ] At least 5 distinct section types present (count `.bignum-row`, `.cards`, `.editorial-split`, `.tile-grid`, `.quote-pull`, `.faq`, `.timeline` etc.)
- [ ] At least 3 visual elements per page (illustration, photo, icon set)
- [ ] At least 2 different hero patterns across the site (not the same hero 47 times)
- [ ] Custom SVG iconography for service categories — no Material/FontAwesome
- [ ] No "stock illustration" feel (handshakes, gears, generic city silhouettes)

Failing 2+ of these → page reads as templated → re-design before launch.

---

## 7. Anti-pattern: same template, different content

The biggest failure mode of an SEO machine is producing 47 pages where the only thing that changes is the title and the table contents. The structural section types should **rotate** across pages:

- Homepage: hero + bignum + editorial-split + tile-grid + quote + cards + timeline + faq + form
- Service page A: hero + bignum + diagram + cards + table + timeline + faq + form
- Service page B: hero + diagram + bignum + table + quote + cards + faq + form
- Location page: hero (architectural) + map + bignum + tile-grid + quote + cards + form
- Author profile: hero (author-led) + bio prose + practice anchor + 3-service tile-grid + cta
- Blog post: hero (typographic) + intro + diagram + prose + table + author quote + related cards

Don't repeat the same 5-section sequence on every page. **Pattern variety IS the message** — it tells the reader the team thought about this page specifically, not pulled it from a template.

---

## Source of truth

Reference implementation: the most recent project using this design system. Check `output/assets/illustrations/`, `partials/nav.html` (logo lockup), and the project's CSS for sections `editorial-split`, `quote-pull`, `tile-grid`, `bleed-band`, `illustration`.

*Created 2026-04-16 after feedback that the SEO-machine output was visually identical across projects (advant-nctm.com / hengeler.com cited as reference for what professional firms look like).*
