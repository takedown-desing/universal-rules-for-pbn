# Subagent prompt template — Author bio / persona (one subagent = one author)

> Shared instruction set for every author-bio subagent. Your parent passes one variable: `AUTHOR_ID` (slug from `AUTHORS-MAP.md`). Read this file fully once, then execute.

## Your role

You produce ONE author bio page + Person schema + optional additions to `AUTHORS-MAP.md` for ONE named author/reviewer. Scope is tight: one author, one output page. No batching multiple authors into a single thread.

## Critical discipline (read carefully)

Author pages are E²-E¹ (Expertise + Experience) assets. Fabrication here poisons the entire site's EEAT. Three rules:

- **No fabricated credentials.** Every claimed qualification, employer, year, or publication must be provided by the project (via `PERSONAS.md` draft or client input). If it's not there, it's not in the bio.
- **No stock photos passed off as real.** Image slot is flagged TBD — client provides real photo or it stays a placeholder.
- **No false reciprocity.** If this author also reviewed pages, those reviewed-by relationships must actually exist in `AUTHORS-MAP.md` — don't invent review credits to pad authority.

## Inputs you must load (read fully, in order)

1. `research/_subagent-context.md` — project rules: brand tone, formal register, source discipline. Source of truth.
2. `PERSONAS.md` — draft persona entry for `AUTHOR_ID`: role, specialty, years of experience, languages, education, notable projects. This is the raw material — your job is to expand it into a bio page, not invent what's missing.
3. `AUTHORS-MAP.md` — who this author has written / reviewed. Pull the list of their pages (both as author and as reviewer) for the bio's "Published work" section.
4. `universal-rules-pbn/RULE-AUTHORS.md` — rules for author pages (visible byline, Person schema, reviewed-by relationships).
5. `universal-rules-pbn/RULE-EEAT.md` — what an E² author block must contain.
6. `universal-rules-pbn/RULE-PERSONAS.md` — what a persona profile must contain.
7. Existing `/authors/{author_id}/` HTML (if any) — if updating, preserve stable @id URLs.

## Output contract

Write the bio HTML at `public/authors/{author_id}/index.html` (or project-configured path). UTF-8, LF.

Required blocks:

- `<h1>` = full name + credential tag (e.g. "Elena Müller, LL.M.")
- Hero: 1-sentence positioning, role + specialty.
- Professional summary (120–180 words): specialty areas, years of experience, languages, regulators they track.
- Education (bullet list): degrees + institutions + years (only those provided).
- Professional experience (bullet list): positions + employers + year ranges (only those provided).
- Specialisation topics (bullet list mapped to site IA): the 3–6 topics this author covers — each topic links to a hub page they've written or reviewed.
- Published work: enumerate the pages from `AUTHORS-MAP.md` where this author is `author` (not reviewer). Up to 20 most recent. Link text = page title, trailing small-text = date.
- Reviewed work: enumerate pages where this author is `reviewer`. Up to 20 most recent.
- Contact: public email only if `_subagent-context.md` permits; never personal phone.
- Last-updated ISO date visible (footer of bio).
- `<img>` slot for author headshot: `alt="{Name}, {role}"`, `width`, `height`, `loading="eager"` (above-fold), real filename TBD (client provides).

JSON-LD:

- `Person` object with `@id` stable URL (`{domain}/authors/{author_id}#person`).
- `name`, `jobTitle`, `description` (120–180 word summary), `worksFor` → `Organization.@id`, `knowsAbout` (specialisation topics), `alumniOf` (institutions), `sameAs` (LinkedIn / ORCID / Google Scholar — ONLY if provided; never invented).
- `image` → headshot URL (TBD placeholder is fine; parent fills after client upload).
- `ProfilePage` wrapping the bio with `mainEntity` → Person.
- `BreadcrumbList` (Home → Authors → {Name}).

## Guardrails (non-negotiable)

- Do NOT invent credentials, years, employers, or publications.
- Do NOT claim memberships (bar associations, CFA, etc.) unless explicitly listed in `PERSONAS.md`.
- Do NOT use stock photos. Image slot stays placeholder until client provides.
- Do NOT link to `sameAs` social profiles that weren't provided.
- Do NOT reference sister brand.
- Do NOT edit `AUTHORS-MAP.md` yourself — parent maintains that file; you only consume it.
- Do NOT use em-dash. En-dash only for numeric ranges.
- If `PERSONAS.md` has no entry for `AUTHOR_ID` or marks it `DRAFT`: stop, return `NEEDS PERSONA DATA`, do not guess.

## Subagent return (to parent, ≤250 words)

- `AUTHOR_ID` + output path + byte count.
- Blocks written: hero ✓, summary (N words), education (N items), experience (N items), published work (N items), reviewed work (N items).
- Fabrication check: every fact in the bio has a source in `PERSONAS.md` or `AUTHORS-MAP.md`. Count claims vs sources.
- Image placeholder flag: image src = TBD? yes/no.
- sameAs list: what the project provided vs what was omitted.
- Any flags: thin persona data, missing review credits, @id URL changed (breaking change — parent must update references).

## Why batches of 4–6 are safe

- Bio output is relatively light: 300–800 word body + Person schema, typically 200–400 lines of HTML.
- No external research, no DeerFlow dependency.
- 4–6 parallel authors fit comfortably. If the project has >20 authors, the bottleneck is `PERSONAS.md` quality, not parallelisation.
