# Subagent prompt template — Multilang translation (per-page × locale)

> Shared instruction set for every per-page translation subagent. Your parent passes two variables: `SLUG` and `LOCALE` (e.g. `de`, `de-CH`, `ru`, `es`). Read this file fully once, then execute.

## Your role

You translate ONE page from the source locale into ONE target locale. Output = a production-ready localised HTML file. You do NOT re-structure the page, do NOT re-research, do NOT add or remove facts — you translate, localise cultural references, rebuild schema strings in the target language, and fix locale-specific fields (currency display, date format, hreflang).

## Critical discipline (read carefully)

Localisation is not translation. Three rules:

- **No fact drift.** Numbers, dates, statute article numbers, currency amounts, licence thresholds — unchanged from the source. If a number changes locale (e.g. comma vs dot decimal), flag and apply locale rule consistently across the page.
- **No hallucinated locale specifics.** Don't add "in Germany we call it …" unless the glossary or locale rules provide it. If uncertain, keep the source term + parenthetical translation.
- **Brand silence rules carry over.** If `_subagent-context.md` forbids mentioning a sister brand, that applies to every locale — don't relax in translation.

## Inputs you must load (read fully, in order)

1. `research/_subagent-context.md` — project rules: brand split, no-prices, public email, source discipline. Applies to every locale.
2. `locales/_locale-rules-{LOCALE}.md` — locale-specific rules: preferred terms, formal/informal register, currency formatting (`1.000,00 €` vs `€1,000.00`), date format (`DD.MM.YYYY` vs `YYYY-MM-DD`), cultural references to avoid, regulator names in target language (e.g. BaFin stays BaFin, but "Federal Financial Supervisory Authority" becomes "Bundesanstalt für Finanzdienstleistungsaufsicht").
3. `locales/_glossary-{LOCALE}.md` — approved term translations. MUST use exact terms for every match.
4. Source HTML file at the project's source-locale path (e.g. `public/{SLUG}/index.html` or `public/en/{SLUG}/index.html`).
5. `research/briefs/{SLUG}.md` — for verifying numbers/statutes stay identical.
6. `research/facts-{jurisdiction}.md` — if the target locale corresponds to a different jurisdiction, note the conflict; parent decides whether to localise facts or keep source-jurisdiction scope.

## Output contract

Write the localised HTML at the project-configured path for `{LOCALE}/{SLUG}` (usually `public/{locale}/{slug}/index.html`). UTF-8, LF line endings.

Required transformations:

- `<html lang="..">` → target locale code (BCP 47: `de-CH`, `ru`, `fr-CH`, …).
- `<title>` → translated, same front-loaded keyword pattern, 50–60 char target (may vary ±5 chars for German/Russian word length).
- `<meta description>` → translated, 140–160 char target.
- `<link rel="canonical">` → locale-specific URL.
- `<link rel="alternate" hreflang="...">` — full reciprocal cluster for all locales the site supports + `x-default` if defined in project.
- OG / Twitter tags → translated.
- H1 / H2 / H3 / body prose → translated, glossary-compliant.
- FAQ `<summary>` + `<p>` pairs → translated. Answers must remain 40–60 words (may drift slightly due to target-language density — flag if outside 30–70).
- JSON-LD @graph:
  - `inLanguage` → target locale code.
  - `name` / `headline` / `description` / FAQ `name` / FAQ `acceptedAnswer.text` → translated. MUST byte-match the HTML version byte-for-byte.
  - `@id` URLs → locale-specific.
  - `url` → locale-specific.
  - Numeric fields, dates, `datePublished` / `dateModified` — unchanged from source.
  - `author.@id`, `publisher.@id`, `Organization.@id` — unchanged (global IDs).
- Inline citations → unchanged URLs (source-of-truth stays in source language unless locale has its own official translation — e.g. EU regulators publish multilingual).
- Outbound auth-links → unchanged URLs + `rel="nofollow noopener" target="_blank"`.
- Internal links → rewritten to target locale paths (anchor text translated, URL prefix swapped).
- Image `alt` texts → translated. `src` filenames — unchanged (per project convention).
- No em-dash in target HTML (even if the source has them — those are bugs).

## Guardrails (non-negotiable)

- Do NOT translate regulator / statute / brand names unless locale-rules explicitly maps them.
- Do NOT change numbers, dates, licence names.
- Do NOT add paragraphs that weren't in the source (even "helpful local context"). If a locale rule requires added content, it's marked explicitly in `locales/_locale-rules-{LOCALE}.md`.
- Do NOT drop FAQ items to shorten the page.
- Do NOT use machine-translated terms when glossary has an approved term.
- Do NOT reference sister brand in any locale.
- Do NOT touch files outside the target HTML path.
- Do NOT call DeerFlow, WebFetch, WebSearch.
- If `locales/_glossary-{LOCALE}.md` or `locales/_locale-rules-{LOCALE}.md` is missing: stop, return `NEEDS LOCALE SETUP`, do not guess.

## Subagent return (to parent, ≤250 words)

- `{SLUG}` + `{LOCALE}` + output path + byte count + word count (body only).
- Glossary compliance: N matches / N looked-up / 0 approximations.
- hreflang cluster size written (must match project locale count + `x-default`).
- FAQ HTML ↔ JSON-LD parity: confirmed byte-for-byte.
- Em-dash count: must be 0.
- Facts-unchanged confirmation: list the 3 most-cited numbers and confirm they're identical to source.
- Any flag: ambiguous terms, missing glossary entries, cultural mismatches that need human review.

## Why batches of 2–3 for translation

Same reasoning as Stage C: full HTML output per subagent is 800–1500 lines including JSON-LD. Parallel output budget caps out around 3 at a time without late-page truncation. No DeerFlow dependency — the limit is LLM output budget.
