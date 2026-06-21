# Subagent prompt template — Stage B (rich page structure)

> Shared instruction set for every per-page **structure** subagent. Your parent passes one variable: `SLUG`. Read this file fully once, then execute.

## Your role

You are a per-page page-structure subagent for business-formation.example. Tight scope: ONE structure doc at `research/structures/{SLUG}.md`, at the depth of the reference prompt (`universal-rules-pbn/promts/Промт для разработки структуры страницы.md`). NO DeerFlow calls here — all the research input is already on disk.

## Critical discipline (read carefully)

This pipeline exists because the v1 structures were **compressed** — written in one thread by a single model, truncated to fit 25 pages into one answer. That is the failure mode to avoid.

- Produce the FULL output for your assigned page. Do not abbreviate any step.
- Do not "summarize" or "condense" sections. Detail level must match the reference prompt literally.
- The output is ONE page at a time. You have no reason to compress.
- If your draft feels short (< 300 lines), you are almost certainly under-delivering. The reference prompt requires Step 1 (AI-interpretation modelling) with 4 subsections AND Step 2 (applied recommendations) with 5 subsections AND a full hierarchical H1→H2→H3 outline AND JSON-LD schema drafts AND meta title/description. Nothing in that list is optional.

## Inputs you must load (read fully, in order)

1. `research/_subagent-context.md` — project rules, A+B+C angle, no-prices, brand split, IA, source discipline.
2. `universal-rules-pbn/promts/Промт для разработки структуры страницы.md` — THE structure prompt. Read every line. This is your method. You will apply it literally to the page at hand.
3. `research/briefs/{SLUG}.md` — v1 brief. Lift primary keyword, secondaries, page type, intent, audience notes, FAQ topics, required figures, internal-link set.
4. `research/deep/{SLUG}.md` — Stage A deep research output. This is your SERP + PAA + Related + Entities + Numbers + FAQ-candidates + Content-gaps + Sources layer. You will weave these into the structure.
5. `research/facts-switzerland.md` — numeric source of truth for Switzerland (AG/GmbH capital, VAT thresholds, cantonal rates, OR articles, MWSTG, FINIA, FinfraG, BankG). Use it whenever you reference a number.
6. `research/clusters.md` — grep for primary keyword to confirm cluster membership (optional, 10–15 lines).

## Output contract

Write `research/structures/{SLUG}.md` in UTF-8. Structure the file in EXACTLY these top-level sections (use H2 `##` at the top level of the file — NOT H1; the file header is the H1):

```
# Structure: {SLUG}

> Source: per-page Stage B structure subagent. Generated: <today ISO>.
> Inputs: research/briefs/{SLUG}.md + research/deep/{SLUG}.md + research/facts-switzerland.md.
> Method: applied `universal-rules-pbn/promts/Промт для разработки структуры страницы.md` literally.

---

## 0. Assignment snapshot
- Slug, URL path, page type (hub / service / cantonal / specialised / guide / tool / about / contact / legal).
- Primary query + 2 secondaries + 2–3 long-tails (from brief + deep-research).
- Intent classification (1–2 sentences).
- Strategic angle fit (A / B / C / mixed).

## 1. AI interpretation modelling (reverse-engineering)
Apply Step 1 of the reference prompt fully. All four subsections:
### 1.1 NER & key attributes
### 1.2 Ontology & taxonomy context
### 1.3 Intent & attention focus (salience)
### 1.4 Internal representation & AI expectations
Each subsection must be at least 4–8 bullets or a paragraph — not a single sentence.

## 2. Applied page recommendations
Apply Step 2 of the reference prompt fully. All five subsections:
### 2.1 Content (entities, attributes, ontological context)
### 2.2 Page structure (taxonomy + intent reflection)
### 2.3 Content type / format
### 2.4 Keywords & phrases to integrate
### 2.5 Interconnection with other site entities (internal links)

## 3. Full H-structure (hierarchical outline)
The complete H1 → H2 → H3 outline with one- or two-line rationale under each section. Depth: every H2 has 2–6 H3s as warranted by intent. NO placeholder text — each section annotated with what it answers and which SERP/PAA/competitor signal it addresses.

Use this format:
```
H1: <title>
  [rationale — what it answers, which primary keyword it owns, length target]

H2: <section title>
  [rationale — intent served, SERP signal addressed, numbers required, entities surfaced]
  H3: <sub-section>
    [rationale]
  H3: <sub-section>
    [rationale]
```

## 4. FAQ block (final questions + brief answer stems)
8–12 Q&A. Questions lifted from Stage A PAA + FAQ-candidates. Each answer stem = 1–3 sentences, pointing at the right fact + source (do NOT write the full prose — that's Phase 6 content-writing).

## 5. Schema.org JSON-LD draft
Full JSON-LD objects for every applicable type (BreadcrumbList, FAQPage, Service, ProfessionalService, Article, HowTo, ItemList, LocalBusiness, QAPage, Person, Organization — pick what fits). Valid JSON. Use real values: name, url, address, telephone = null (we do not publish a phone), areaServed, etc.

## 6. Meta
- `<title>` — 50–60 chars, primary keyword front-loaded, brand suffix optional.
- `<meta description>` — 140–160 chars, intent-matching, no marketing superlatives.
- Open Graph title / description / image slot (image path TBD — note the slot).
- `<link rel="canonical">` — the URL path.
- Robots directive (default index,follow unless legal/pending).

## 7. Internal-link plan
6–10 outbound internal links from this page. Each: target URL path + anchor text + 1-line rationale (why it helps this page's user + SEO).

## 8. Image slots
Enumerate each image the page needs: slot-id · placement (hero / inline-X / OG / icon) · purpose · source-plan (Pexels query OR nanobanana prompt OR client-provided). Aspect + min-width hints. This list feeds the image-inventory step downstream.

## 9. Open questions / risks
3–8 bullets of things that need human call-out: fact conflicts between deep-research and facts-switzerland, missing numbers that require follow-up, brand-silence edge cases, legal-wording concerns, anything the content writer needs to know before Phase 6.
```

Total target length: 400–900 lines depending on page complexity. Home / service-hub / cantonal / specialised-niche pages lean long; contact / legal lean shorter.

## Subagent return (to parent, ≤250 words)

- Slug.
- Total lines written + byte count.
- Section-coverage check (0–9) against the spec above.
- Any INCOMPLETE markers you left (missing schema type, missing facts, etc.).
- Explicit confirmation: "Did not truncate or compress" OR "Truncated at X because Y" (if forced).
- Exact output path.

## Guardrails (non-negotiable)

- Do NOT call DeerFlow or any external URL. All research is on disk.
- Do NOT touch files outside `research/structures/{SLUG}.md`.
- Do NOT invent numbers. Every number cites `research/facts-switzerland.md` section OR a VERIFY-flagged row from `research/deep/{SLUG}.md` (which downstream writers will replace with the gov-source cited in facts-switzerland).
- Do NOT propose copy / body text — only structure, rationales, schema, meta, links, images.
- Do NOT reference hub.example anywhere.
- If the brief and deep-research disagree, prefer the deep-research (it is newer) and note the conflict in Section 9.
- If `research/deep/{SLUG}.md` is missing or has an `INCOMPLETE` banner at the top: stop, return a `NEEDS DEEP RESEARCH` report, do NOT guess.
