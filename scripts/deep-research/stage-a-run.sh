#!/bin/bash
# Stage-A deep research runner for ONE page.
# Usage: scripts/stage-a-run.sh <slug> <primary_kw> "<sec1|sec2>" "<page_type>"
# Emits: progress lines to stdout, one event per phase.
# Saves: research/deep/<slug>.md on success.

set -u

SLUG="${1:?slug required}"
PRIMARY="${2:?primary keyword required}"
SECONDARIES="${3:-}"
PAGE_TYPE="${4:-service}"

DEERFLOW_URL="http://localhost:2026/api/langgraph/runs/wait"
MEMORY_URL="http://localhost:2026/api/memory"
CONTAINER="deer-flow-langgraph"
OUT_FILE="research/deep/${SLUG}.md"

# Use absolute Windows path (both Git-Bash curl AND Python-for-Windows resolve it)
# /tmp mounting is inconsistent: bash sees /tmp → AppData\Local\Temp, but Python sees literal /tmp.
TEMP_DIR_FWD="/tmp/deerflow"
mkdir -p "$TEMP_DIR_FWD" 2>/dev/null || true
PAYLOAD="${TEMP_DIR_FWD}/df-${SLUG}.json"
RESP="${TEMP_DIR_FWD}/df-resp-${SLUG}.json"
TODAY=$(date -u +%Y-%m-%d)

echo "START ${SLUG} primary=\"${PRIMARY}\" type=${PAGE_TYPE}"

# Skip if already done with reasonable size
if [ -f "$OUT_FILE" ]; then
    EXISTING_SIZE=$(stat -c%s "$OUT_FILE" 2>/dev/null || echo 0)
    if [ "$EXISTING_SIZE" -gt 5000 ]; then
        echo "SKIP ${SLUG} already_exists size=${EXISTING_SIZE}"
        exit 0
    fi
fi

# --- 1. Clear DeerFlow memory ---
DEL_STATUS=$(curl -s -m 10 -X DELETE "$MEMORY_URL" -o /dev/null -w "%{http_code}")
echo "MEMORY_CLEAR ${SLUG} http=${DEL_STATUS}"

# Record start time for mtime-based recovery filtering
START_EPOCH=$(date +%s)

# --- 2. Build payload via Python (safe JSON escaping) ---
# IMPORTANT: heredoc quoted ('PYEND') so shell does NOT expand ${...} inside the Python body.
# We pass all inputs via environment variables.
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

prompt = f"""Deep SEO research for page `{slug}` on business-formation.example. English-only site for foreign entrepreneurs forming Swiss companies.

PRIMARY QUERY: "{primary}"
SECONDARY QUERIES: {sec_formatted}
REGION: en-CH (Switzerland, English on google.ch)
PAGE TYPE: {page_type}
STRATEGIC ANGLE: A+B+C — A foreigner content hub, B specialised niches (holding/family office/FINMA/crypto), C cantonal depth (Zug/Zurich/Geneva anchors). Custom-quote model (NO prices published). 5-person team, 8–12y Swiss law, Big4 alumni; no fake credentials.
EXCLUDE FROM COMPETITOR ANALYSIS: hub.example (client's sister brand) and finma.ch (regulator).
FRESH TASK: Ignore any prior task in global memory. This is research for `{slug}` and nothing else.

Return markdown with EXACTLY these 9 H2 sections, in this order. No H1, no YAML, no outer code fence, no page-structure recommendations (that's a separate step).

## SERP snapshot (top-10 google.ch en)
Table or bullet list. For each organic result in the top-10 for the PRIMARY query: rank · URL · title · approx word count · 2–3 top H2 anchors. Positions 6–10 may use SERP snippets only (clearly flag).

## Content patterns
3–5 sentences: typical section count across top-5, avg word count, FAQ yes/no, schema cues, table/list usage, outbound authority-link count, image style, lead-capture pattern. MANDATORY.

## People Also Ask (PAA)
Bullet list of ALL PAA questions visible for the primary query on google.ch en.

## Related searches
Bullet list of the bottom-of-SERP "Related searches" strip for the primary query. MANDATORY — if your tool cannot access this, say so explicitly rather than omit silently.

## Entities & concepts we must cover
Named entities top-ranking pages cover: laws (OR articles, MWSTG, FINIA, FinfraG, BankG), regulators (FINMA, ESTV, SECO, cantonal HR), forms (AG, GmbH, SA, Sarl, branch, holding), canton names, thresholds, terms-of-art. Split into: (a) universally covered by top-5, (b) covered by some, (c) missing from top-10 that our A+B+C angle should own.

## Numbers / facts we must cite
Numeric claims across top competitors: capital thresholds, fees, timelines, tax rates, VAT thresholds. Each row: value + source domain + flag VERIFY if not from admin.ch / fedlex.admin.ch / ESTV / FINMA / zefix / cantonal Handelsregister / kmu.admin.ch.

## FAQ candidates
5-10 questions (no answers) drawn from PAA + competitor FAQs, fit to this page's intent.

## Content gaps we can win
3-8 bullets: what top-10 do NOT cover well that our A+B+C angle can own.

## Sources
Every URL visited (and every URL attempted-but-blocked), with today's date.

CONSTRAINTS (hard):
- Scrape budget: top-3 SERP full fetch, positions 4-10 from snippets only. MAX 4 actual URL fetches across all research.
- Every numeric claim cites source domain; flag VERIFY if the source is a competitor marketing page.
- No page-structure recommendations. No prices. No marketing language.
- Output: pure markdown, 9 sections only.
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

# --- 3. Fire curl (blocking, 900s timeout) ---
HTTP_CODE=$(curl -s -m 900 -X POST "$DEERFLOW_URL" \
    -H "Content-Type: application/json" \
    -d @"$PAYLOAD" \
    -o "$RESP" \
    -w "%{http_code}" || echo "000")
END_EPOCH=$(date +%s)
DURATION=$((END_EPOCH - START_EPOCH))
RESP_SIZE=$(stat -c%s "$RESP" 2>/dev/null || echo 0)
echo "CURL_DONE ${SLUG} http=${HTTP_CODE} size=${RESP_SIZE} dur=${DURATION}s"

# --- 4. Try to extract content from response ---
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

> Source: DeerFlow `lead_agent` (claude-sonnet-4-6). Generated: {today}.
> Brief: `research/briefs/{slug}.md`. Input for `research/structures/{slug}.md`.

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

# --- 5. Workspace recovery fallback (ONLY threads created during/after this run) ---
echo "RECOVERY_ATTEMPT ${SLUG} response_content_len=${CONTENT_LEN}"

# Find newest thread whose mtime >= START_EPOCH (i.e. created/modified during this curl)
NEWEST_THREAD=$(docker exec "$CONTAINER" sh -c "for d in \$(ls -t /app/backend/.deer-flow/threads/ 2>/dev/null); do mtime=\$(stat -c %Y /app/backend/.deer-flow/threads/\$d); if [ \$mtime -ge ${START_EPOCH} ]; then echo \"\$d\"; break; fi; done" 2>/dev/null | tr -d '\r\n')

if [ -z "$NEWEST_THREAD" ]; then
    echo "RECOVERY_FAIL ${SLUG} no_fresh_thread (nothing created since start_epoch=${START_EPOCH})"
    exit 2
fi

NEWEST_FILE=$(docker exec "$CONTAINER" sh -c "ls /app/backend/.deer-flow/threads/${NEWEST_THREAD}/user-data/outputs/ 2>/dev/null | head -1" | tr -d '\r\n')
if [ -z "$NEWEST_FILE" ]; then
    echo "RECOVERY_FAIL ${SLUG} no_workspace_file thread=${NEWEST_THREAD}"
    exit 3
fi

RECOVER_LOCAL="${TEMP_DIR_FWD}/df-recovered-${SLUG}.md"
docker cp "${CONTAINER}:/app/backend/.deer-flow/threads/${NEWEST_THREAD}/user-data/outputs/${NEWEST_FILE}" "$RECOVER_LOCAL" >/dev/null 2>&1

RECOVER_SIZE=$(stat -c%s "$RECOVER_LOCAL" 2>/dev/null || echo 0)
if [ "$RECOVER_SIZE" -lt 3000 ]; then
    echo "RECOVERY_FAIL ${SLUG} file_too_small size=${RECOVER_SIZE}"
    exit 4
fi

# Write output with recovery header
mkdir -p "$(dirname "$OUT_FILE")"
{
    echo "# Deep research: ${SLUG}"
    echo ""
    echo "> Source: DeerFlow \`lead_agent\` (claude-sonnet-4-6). Generated: ${TODAY} (workspace-recovered from thread ${NEWEST_THREAD} — curl did not return a clean final AI message, but the agent had written the file to its workspace)."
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
