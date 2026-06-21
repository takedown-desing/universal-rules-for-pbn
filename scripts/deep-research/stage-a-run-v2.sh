#!/bin/bash
# Stage-A retry runner using prescribed-peer-audit strategy.
# Used for pages where the open SERP-research prompt caused DeerFlow recursion loops.
# Gives the agent 5 candidate peer domains and tells it to audit 2-3 that fit the topic.
# Usage: scripts/stage-a-run-v2.sh <slug> <primary_kw> "<sec1|sec2>" "<page_type>"

set -u

SLUG="${1:?slug required}"
PRIMARY="${2:?primary keyword required}"
SECONDARIES="${3:-}"
PAGE_TYPE="${4:-service}"

DEERFLOW_URL="http://localhost:2026/api/langgraph/runs/wait"
MEMORY_URL="http://localhost:2026/api/memory"
CONTAINER="deer-flow-langgraph"
OUT_FILE="research/deep/${SLUG}.md"

TEMP_DIR_FWD="/tmp/deerflow"
mkdir -p "$TEMP_DIR_FWD" 2>/dev/null || true
PAYLOAD="${TEMP_DIR_FWD}/df-v2-${SLUG}.json"
RESP="${TEMP_DIR_FWD}/df-v2-resp-${SLUG}.json"
TODAY=$(date -u +%Y-%m-%d)

echo "START ${SLUG} primary=\"${PRIMARY}\" type=${PAGE_TYPE} strategy=prescribed-audit"

# Skip if already done at reasonable size
if [ -f "$OUT_FILE" ]; then
    EXISTING_SIZE=$(stat -c%s "$OUT_FILE" 2>/dev/null || echo 0)
    if [ "$EXISTING_SIZE" -gt 5000 ]; then
        echo "SKIP ${SLUG} already_exists size=${EXISTING_SIZE}"
        exit 0
    fi
fi

DEL_STATUS=$(curl -s -m 10 -X DELETE "$MEMORY_URL" -o /dev/null -w "%{http_code}")
echo "MEMORY_CLEAR ${SLUG} http=${DEL_STATUS}"

START_EPOCH=$(date +%s)

export SLUG PRIMARY SECONDARIES PAGE_TYPE PAYLOAD
python3 <<'PYEND'
import json, os
slug = os.environ['SLUG']
primary = os.environ['PRIMARY']
secondaries = os.environ['SECONDARIES']
page_type = os.environ['PAGE_TYPE']
payload_path = os.environ['PAYLOAD']

sec_formatted = secondaries.replace('|', '", "')
if sec_formatted:
    sec_formatted = f'"{sec_formatted}"'
else:
    sec_formatted = '(none)'

prompt = f"""Focused competitor audit for page `{slug}` (page type: {page_type}) on business-formation.example — English-only site for foreign entrepreneurs forming Swiss companies.

PRIMARY QUERY: "{primary}"
SECONDARY QUERIES: {sec_formatted}
REGION: en-CH
STRATEGIC ANGLE: A+B+C (foreigner hub + specialised niches + cantonal depth). Custom-quote model. 5-person team with 8-12y Swiss law experience and Big4 alumni; no fake credentials.

IMPORTANT PROCESS (follow strictly — do NOT do open-ended SERP discovery; previous attempts at that hit the recursion limit):

1. From the candidate fiduciary domains below, pick THREE URLs whose topic is closest to `{slug}`. You MUST pick exactly 3. Use reasonable URL path guesses (e.g. /{{topic}}/, /en/{{topic}}/, /services/{{topic}}/) — if a guess 404s, move to the next sibling section of the same site. Do NOT consult Google SERP.

CANDIDATE PEER DOMAINS (5):
- swisscompany.com (or swisscompany.com/en/)
- sigtax.com
- companyformationswitzerland.com
- nexova.ch (or nexova.ch/en/)
- findea.ch (or findea.ch/en/)

Also acceptable if obviously relevant:
- kmu.admin.ch (Swiss SECO SME portal — gov)
- admin.ch / fedlex.admin.ch (Swiss legal codes — gov, for article citations only)
- estv.admin.ch (Swiss FTA — for tax numbers only)
- FINMA.ch (NOT finma.ch as competitor, only as regulator citation)

EXCLUDE hub.example (client's sister brand).

2. Fetch each of the 3 URLs. If a fetch returns 404 or no content, note it and skip (do not retry indefinitely). Max 4 total fetches across all research.

3. Produce a markdown report with EXACTLY these 8 H2 sections, in order. No H1, no YAML, no outer code fence, no page-structure recommendations:

## Peer audit (3 URLs)
For each of the 3 URLs you actually fetched: domain · URL · 2-3 sentence summary of what the page covers · typical H2 sequence · FAQ yes/no · schema cues (if inferable) · outbound-auth-link count · image style · lead-capture pattern · any price disclosure yes/no · relative word count estimate.

## Content patterns
3-5 sentences summarising common vs divergent patterns across the 3 peers for this topic. What is table-stakes? What do all 3 miss?

## Entities & concepts we must cover on our page
Named entities (laws, regulators, forms, thresholds, cantons, terms-of-art) peers feature. Split into: (a) covered by all 3, (b) covered by some, (c) missing from all 3 that our A+B+C angle should own.

## Numbers / facts we must cite
Numeric claims on peer pages: capital, fees, timelines, tax rates, VAT thresholds. Row: value + source domain + flag VERIFY if source is a competitor marketing page (i.e. not admin.ch / fedlex / ESTV / FINMA / zefix / cantonal Handelsregister / kmu.admin.ch).

## FAQ candidates
5-10 questions (no answers) that this page should answer, derived from competitor FAQs + inferred PAA for the primary query.

## Content gaps we can win
3-8 bullets: what the peer pages do NOT cover well that our A+B+C angle can own.

## Internal-link targets
Up to 6 internal pages from our site IA (homepage / services hub + 5 sub-services / cantons hub + sub-cantons / guides hub + 5 guides / specialised hub + 4 niches / team / about / contact / fees-and-process / tools/capital-requirements-calculator / 5 legal pages) that this page should link to. One bullet per target with short rationale.

## Sources
Every URL actually fetched + any URL attempted-but-blocked, with today's date.

CONSTRAINTS (hard):
- EXACTLY 3 URL fetches plus optionally 1 gov page (max 4 total).
- Every numeric claim cites source domain; flag VERIFY where appropriate.
- No page-structure recommendations.
- No prices.
- Output: pure markdown, 8 sections only.
- Work compactly — this is a peer audit, not an exhaustive keyword study.
- Do NOT use global memory from prior runs; this is a fresh task for `{slug}`.
"""

payload = {
    "assistant_id": "lead_agent",
    "input": {"messages": [{"role": "user", "content": prompt}]},
    "config": {"recursion_limit": 150}
}
with open(payload_path, 'w', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False)
print(f"PAYLOAD {slug} bytes={os.path.getsize(payload_path)} chars={len(prompt)}")
PYEND

if [ ! -f "$PAYLOAD" ]; then
    echo "ERROR ${SLUG} payload_not_created"
    exit 10
fi

HTTP_CODE=$(curl -s -m 900 -X POST "$DEERFLOW_URL" \
    -H "Content-Type: application/json" \
    -d @"$PAYLOAD" \
    -o "$RESP" \
    -w "%{http_code}" || echo "000")
END_EPOCH=$(date +%s)
DURATION=$((END_EPOCH - START_EPOCH))
RESP_SIZE=$(stat -c%s "$RESP" 2>/dev/null || echo 0)
echo "CURL_DONE ${SLUG} http=${HTTP_CODE} size=${RESP_SIZE} dur=${DURATION}s"

export SLUG RESP TODAY OUT_FILE
CONTENT_LEN=$(python3 <<'PYEND'
import json, os, datetime
slug = os.environ['SLUG']
resp = os.environ['RESP']
out = os.environ['OUT_FILE']
today = os.environ['TODAY']

def extract_longest(data):
    msgs = data.get('messages', [])
    best = ""
    for m in msgs:
        if m.get('type') != 'ai':
            continue
        c = m.get('content', '')
        if isinstance(c, list):
            text_parts = []
            for b in c:
                if not isinstance(b, dict):
                    continue
                if b.get('type') == 'text':
                    text_parts.append(b.get('text', ''))
                elif b.get('type') == 'tool_use' and b.get('name') == 'write_file':
                    wf_content = b.get('input', {}).get('content', '')
                    if len(wf_content) > 1000:
                        text_parts.append(wf_content)
            t = '\n'.join(text_parts)
            if len(t) > len(best):
                best = t
        elif isinstance(c, str) and len(c) > len(best):
            best = c
    return best

content = ""
try:
    with open(resp, encoding='utf-8') as f:
        data = json.load(f)
    if '__error__' not in data:
        content = extract_longest(data)
except Exception:
    pass

if len(content) >= 3000:
    header = f"""# Deep research: {slug}

> Source: DeerFlow `lead_agent` (claude-sonnet-4-6) with prescribed-peer-audit prompt (v2 strategy). Generated: {today}.
> Brief: `research/briefs/{slug}.md`. Input for `research/structures/{slug}.md`.
> Note: open-SERP research hit recursion loop on this page; v2 uses 3 prescribed peer URLs instead.

---

"""
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(header + content)

print(len(content))
PYEND
)

if [ "$CONTENT_LEN" -ge 3000 ]; then
    FINAL_SIZE=$(stat -c%s "$OUT_FILE")
    echo "SAVED ${SLUG} size=${FINAL_SIZE} source=response_extract"
    exit 0
fi

echo "RECOVERY_ATTEMPT ${SLUG} response_content_len=${CONTENT_LEN}"

NEWEST_THREAD=$(docker exec "$CONTAINER" sh -c "for d in \$(ls -t /app/backend/.deer-flow/threads/ 2>/dev/null); do mtime=\$(stat -c %Y /app/backend/.deer-flow/threads/\$d); if [ \$mtime -ge ${START_EPOCH} ]; then echo \"\$d\"; break; fi; done" 2>/dev/null | tr -d '\r\n')

if [ -z "$NEWEST_THREAD" ]; then
    echo "RECOVERY_FAIL ${SLUG} no_fresh_thread start_epoch=${START_EPOCH}"
    exit 2
fi

NEWEST_FILE=$(docker exec "$CONTAINER" sh -c "ls /app/backend/.deer-flow/threads/${NEWEST_THREAD}/user-data/outputs/ 2>/dev/null | head -1" | tr -d '\r\n')
if [ -z "$NEWEST_FILE" ]; then
    echo "RECOVERY_FAIL ${SLUG} no_workspace_file thread=${NEWEST_THREAD}"
    exit 3
fi

RECOVER_LOCAL="${TEMP_DIR_FWD}/df-v2-recovered-${SLUG}.md"
docker cp "${CONTAINER}:/app/backend/.deer-flow/threads/${NEWEST_THREAD}/user-data/outputs/${NEWEST_FILE}" "$RECOVER_LOCAL" >/dev/null 2>&1

RECOVER_SIZE=$(stat -c%s "$RECOVER_LOCAL" 2>/dev/null || echo 0)
if [ "$RECOVER_SIZE" -lt 3000 ]; then
    echo "RECOVERY_FAIL ${SLUG} file_too_small size=${RECOVER_SIZE}"
    exit 4
fi

mkdir -p "$(dirname "$OUT_FILE")"
{
    echo "# Deep research: ${SLUG}"
    echo ""
    echo "> Source: DeerFlow \`lead_agent\` prescribed-peer-audit v2 — workspace-recovered from thread ${NEWEST_THREAD} (curl did not return clean response)."
    echo "> Brief: \`research/briefs/${SLUG}.md\`. Input for \`research/structures/${SLUG}.md\`."
    echo "> Original filename in workspace: ${NEWEST_FILE}"
    echo ""
    echo "---"
    echo ""
    cat "$RECOVER_LOCAL"
} > "$OUT_FILE"

FINAL_SIZE=$(stat -c%s "$OUT_FILE")
echo "SAVED ${SLUG} size=${FINAL_SIZE} source=workspace_recovery thread=${NEWEST_THREAD}"
exit 0
