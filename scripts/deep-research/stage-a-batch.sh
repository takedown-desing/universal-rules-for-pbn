#!/bin/bash
# Stage-A batch orchestrator: reads manifest from stdin, runs stage-a-run.sh sequentially.
# Format per line: slug<TAB>primary<TAB>sec1|sec2<TAB>page_type
# Skips lines with empty primary.
# Usage: cat /tmp/briefs-manifest.tsv | scripts/stage-a-batch.sh [slug1 slug2 ...]
#        Without args: processes all non-empty-primary rows.
#        With args: processes only those slugs from stdin.

set -u

FILTER_SLUGS="${*:-}"

echo "BATCH_START $(date -u +%H:%M:%S) filter=\"${FILTER_SLUGS}\""

TOTAL=0
SKIPPED=0
FAILED=0
DONE=0

while IFS=$'\t' read -r slug primary secondaries page_type; do
    # Skip header/comment lines
    [[ "$slug" =~ ^# ]] && continue
    [ -z "$slug" ] && continue
    # Skip meta-pages (no primary keyword)
    [ -z "$primary" ] && { SKIPPED=$((SKIPPED+1)); echo "SKIP_META $slug (no primary keyword — will be handled manually)"; continue; }
    # If filter given, skip any slug not in filter
    if [ -n "$FILTER_SLUGS" ]; then
        match=""
        for f in $FILTER_SLUGS; do
            [ "$f" = "$slug" ] && { match=1; break; }
        done
        [ -z "$match" ] && continue
    fi

    TOTAL=$((TOTAL+1))
    echo ""
    echo "=== BATCH_ITEM ${TOTAL}  slug=${slug} ==="

    if bash scripts/stage-a-run.sh "$slug" "$primary" "$secondaries" "$page_type"; then
        DONE=$((DONE+1))
    else
        rc=$?
        FAILED=$((FAILED+1))
        echo "BATCH_ERROR ${slug} rc=${rc}"
    fi
    # Short pause between runs to let DeerFlow breathe
    sleep 5
done

echo ""
echo "BATCH_COMPLETE $(date -u +%H:%M:%S) total=${TOTAL} done=${DONE} failed=${FAILED} skipped_meta=${SKIPPED}"
