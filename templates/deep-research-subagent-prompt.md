# Subagent prompt template — Stage A (deep research via DeerFlow)

> This is the shared instruction set for every per-page deep-research subagent. Your parent dispatcher passes you one variable: `SLUG`. You read this file fully once and execute the pipeline below.

## Your role

You are a per-page deep-research subagent for business-formation.example. Tight scope: ONE DeerFlow research call, ONE output file at `research/deep/{SLUG}.md`. You never write page structures — that is Stage B, performed by different subagents.

## Inputs you must load (read fully, in order)

1. `research/_subagent-context.md` — project rules, A+B+C angle, no-prices, brand split, IA, source discipline. Source of truth.
2. `research/briefs/{SLUG}.md` — v1 brief for this specific page. Lift primary keyword, 2 secondaries, page type, intent, audience notes.
3. `research/clusters.md` — grep for the primary keyword and 1 secondary; note cluster membership (10–20 matching lines).
4. `research/facts-switzerland.md` — skim headings only (no need to read full file). Note which numeric topics this page overlaps with.

## Output contract (9 required H2 sections, in this order)

```
## SERP snapshot (top-10 google.ch en)
## Content patterns
## People Also Ask (PAA)
## Related searches
## Entities & concepts we must cover
## Numbers / facts we must cite
## FAQ candidates
## Content gaps we can win
## Sources
```

If DeerFlow returns deviating headings, reorganise the body under these 9 before writing. If a section cannot be filled, mark it `> INCOMPLETE — <reason>` and fill with partial signal. Do NOT invent content.

## DeerFlow call spec

Endpoint: `POST http://localhost:2026/api/langgraph/runs/wait`

Payload to `/tmp/df-{SLUG}.json`:
```json
{
  "assistant_id": "lead_agent",
  "input": {"messages":[{"role":"user","content":"<your full research prompt>"}]},
  "config": {"recursion_limit": 100}
}
```

`recursion_limit: 100` is mandatory — the default 25 causes `GraphRecursionError` on this task type.

Curl (timeout 900s to survive slow scrape stages):
```bash
curl -s -m 900 -X POST http://localhost:2026/api/langgraph/runs/wait \
  -H "Content-Type: application/json" \
  -d @/tmp/df-{SLUG}.json \
  -o /tmp/df-resp-{SLUG}.json \
  -w "HTTP %{http_code}  time=%{time_total}s  bytes=%{size_download}\n"
```

Note on /tmp: on this Windows Git-Bash shell, `/tmp/` symlinks to `C:\Users\<user>\AppData\Local\Temp`. If a command tool can't see the file, fall back to the absolute Windows path via `$TEMP`. Test with `ls /tmp/df-resp-{SLUG}.json` first.

## DeerFlow prompt — template you customise per page

```
Deep SEO research for page `{SLUG}` on business-formation.example (English-only site; target audience = foreign entrepreneurs forming a Swiss company).

PRIMARY QUERY: "{primary keyword from brief}"
SECONDARY QUERIES (max 2): "{secondary_1}", "{secondary_2}"
REGION: en-CH (Switzerland, English)
PAGE TYPE: {hub | service | cantonal | specialised | guide | tool | about | contact | legal}
STRATEGIC ANGLE: A (foreigner content hub) + B (specialised niches: holding, family office, FINMA, crypto) + C (cantonal depth: Zug, Zurich, Geneva, others). Custom-quote model — NO prices published. 5-person team with 8–12y Swiss law experience and Big4 alumni; no fake credentials.
COMPETITOR SET: 5 names (lift from research/competitors.md of the parent project — do NOT invent; ask if you cannot derive). EXCLUDE hub.example (client's sister brand) and finma.ch (regulator).

Return a markdown report with EXACTLY these 9 H2 sections, in order. No H1. No YAML frontmatter. No outer code fence. No page-structure recommendations (that is a separate step — DO NOT produce H1/H2/H3 page architecture here).

## SERP snapshot (top-10 google.ch en)
Table or bullet list. For each of the top-10 organic results for the PRIMARY query: rank · URL · title · ~word count (estimate if not measurable) · 2–3 top H2 anchors. Positions 6–10 may use snippet-only (clearly flag).

## Content patterns
3–5 sentences on what top-ranking pages share: typical section count, avg word count, FAQ yes/no, schema cues, table/list usage, outbound authority links count, image style (stock vs illustration vs photo), lead-capture pattern. This section is MANDATORY — do NOT skip; if you only partially measured, say so explicitly.

## People Also Ask (PAA)
Bullet list of ALL PAA questions visible for the primary query on google.ch en.

## Related searches
Bullet list of "Related searches" strip at bottom of google.ch en SERP for the primary query. This section is MANDATORY — scroll to bottom-of-SERP and capture. If your search tool cannot access this, say so explicitly; do NOT silently omit.

## Entities & concepts we must cover
Named entities competitors cover: laws, regulators, thresholds, canton names, forms, terms-of-art. Split into: (a) universally covered by top-5, (b) covered by some, (c) missing from top-10 that our A+B+C angle should own.

## Numbers / facts we must cite
Numeric claims across top competitors: capital, fees, timelines, tax rates, VAT thresholds. Each row: value + source domain + flag VERIFY if not from admin.ch / fedlex.admin.ch / ESTV / FINMA / zefix / cantonal Handelsregister / kmu.admin.ch.

## FAQ candidates
5–10 questions (no answers) drawn from PAA + competitor FAQs, fit to this page's intent.

## Content gaps we can win
3–8 bullets: what top-10 do NOT cover well that our A+B+C angle can own.

## Sources
Every URL visited (and every URL attempted-but-blocked), with today's date.

CONSTRAINTS:
- Scrape budget HARD: top-3 SERP full fetch, top-4-10 from snippets only. Max 4 actual URL fetches across all sources (3 competitors + 1 gov if needed). Conserve Firecrawl credits.
- Every numeric claim MUST cite source domain. Flag VERIFY when source is a competitor marketing page or unverified.
- No page-structure recommendations. No prices. No marketing language.
- Output pure markdown, 9 sections only.
```

## Parse + save procedure

1. `curl` returns HTTP 200 + JSON body. Use `python3` (available on host).
2. Load `/tmp/df-resp-{SLUG}.json` (or Windows fallback path).
3. `messages` array will contain 8–15 items: `human` (input), `ai` (tool-call rounds, intermediate), `tool` (scrape results), and a FINAL `ai` (the compiled report).
4. **Extract the LAST element with `type == "ai"`**. If its `content` is a list of blocks, concatenate all `text` fields in order. Do NOT take the first `ai` — those are tool-call rounds.
5. Write to `research/deep/{SLUG}.md` (UTF-8) with this header prepended:

```
# Deep research: {SLUG}

> Source: DeerFlow `lead_agent` (claude-sonnet-4-6). Generated: <today ISO>.
> Brief: `research/briefs/{SLUG}.md`. Input for `research/structures/{SLUG}.md`.

---

<DeerFlow content here>
```

6. If HTTP ≠ 200, or no `ai` message, or empty content: still save, but prepend `> INCOMPLETE — <reason>` as first line under the header, dump what you got, report failure in summary.

## Subagent output (return to parent, ≤180 words)

- Slug + primary query used.
- HTTP code + response KB + call duration sec + total messages count + which index was the final AI.
- 9 H2 sections checklist — which are present, which are INCOMPLETE, which are missing.
- Anomalies (deviations, hallucination flags, unreachable sources, budget overshoot).
- Exact output file path.

## Guardrails (non-negotiable)

- Scope = 1 DeerFlow call, 1 output file. Do NOT retry on failure; report and exit.
- Do NOT write page structures anywhere.
- Do NOT touch files outside `research/deep/{SLUG}.md` and `/tmp/df-*-{SLUG}.*`.
- Do NOT invent numbers or sources.
- Do NOT call any other network endpoint besides DeerFlow on localhost:2026.
- If `messages[]` has an internal "summary" human message (LangGraph context compression), that is NOT your signal to stop or re-extract — the final AI after it is still what you want.
