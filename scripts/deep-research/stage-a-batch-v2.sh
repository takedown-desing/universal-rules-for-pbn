#!/bin/bash
# Stage-A v2 batch: prescribed-peer-audit strategy for failed pages.
# Reads manifest from stdin, filters by slug args, runs stage-a-run-v2.sh sequentially.
# Usage: cat /tmp/briefs-manifest.tsv | scripts/stage-a-batch-v2.sh slug1 slug2 ...

set -u

FILTER_SLUGS="${*:-}"
[ -z "$FILTER_SLUGS" ] && { echo "usage: ... | stage-a-batch-v2.sh slug1 slug2 ..."; exit 1; }

echo "BATCH_V2_START $(date -u +%H:%M:%S) filter=\"${FILTER_SLUGS}\""

TOTAL=0
FAILED=0
DONE=0

while IFS=$'\t' read -r slug primary secondaries page_type; do
    [[ "$slug" =~ ^# ]] && continue
    [ -z "$slug" ] && continue
    [ -z "$primary" ] && continue

    match=""
    for f in $FILTER_SLUGS; do
        [ "$f" = "$slug" ] && { match=1; break; }
    done
    [ -z "$match" ] && continue

    TOTAL=$((TOTAL+1))
    echo ""
    echo "=== BATCH_V2_ITEM ${TOTAL}  slug=${slug} ==="

    if bash scripts/stage-a-run-v2.sh "$slug" "$primary" "$secondaries" "$page_type"; then
        DONE=$((DONE+1))
    else
        rc=$?
        FAILED=$((FAILED+1))
        echo "BATCH_V2_ERROR ${slug} rc=${rc}"
    fi
    sleep 5
done

echo ""
echo "BATCH_V2_COMPLETE $(date -u +%H:%M:%S) total=${TOTAL} done=${DONE} failed=${FAILED}"
