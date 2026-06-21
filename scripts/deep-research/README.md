# Deep-research pipeline scripts

Reusable Stage-A (deep research) scripts for SEO content briefs. Built for DeerFlow `lead_agent` on `localhost:2026` (see `../../RULE-DEEP-RESEARCH.md`).

## Files

- `stage-a-manifest.py` — builds TSV from `research/briefs/*.md` (slug / primary / secondaries / page-type).
- `stage-a-run.sh` — single-page runner (v1 open-SERP prompt). Best for pages with narrow commercial queries.
- `stage-a-run-v2.sh` — single-page runner (v2 prescribed-peer-audit prompt). Best for hub pages and broad queries where v1 hits recursion loops.
- `stage-a-batch.sh` — sequential orchestrator calling `stage-a-run.sh` per slug.
- `stage-a-batch-v2.sh` — sequential orchestrator calling `stage-a-run-v2.sh` per slug.
- `stage-a-meta-pages.py` — synthesises deep-research docs for brand/meta/legal pages without DeerFlow (v1 brief + industry observations).

## Prerequisites

1. **DeerFlow running** — `curl -s http://localhost:2026/health` must return `{"status":"healthy",...}`. If not, `cd ~/seomachine/deer-flow-main && make docker-start`.
2. **Project layout** — scripts are launched from the project root and expect:
   - `research/briefs/*.md` (v1 briefs — one per page, with `**Primary:**` marker).
   - `research/_subagent-context.md` (per-project fill of `templates/subagent-context-template.md`).
   - `research/facts-{{jurisdiction}}.md` (consolidated numeric source pack).
3. **Python 3.9+ + curl + docker** on host shell (Git Bash on Windows works).

## Usage recipe

```bash
# 1. Build manifest (from project root)
python3 scripts/stage-a-manifest.py > /tmp/briefs-manifest.tsv

# 2. Run meta-pages (brand/legal, no DeerFlow needed) — edit script to match your 4–6 meta slugs
python3 scripts/stage-a-meta-pages.py

# 3. First batch — open-SERP strategy (v1)
cat /tmp/briefs-manifest.tsv | bash scripts/stage-a-batch.sh \
    slug1 slug2 slug3 ... 2>&1 | tee /tmp/stage-a-batch.log

# 4. Collect failed slugs from step 3 (rc=3 means recursion loop / workspace-recovery-fail)
#    Retry them through v2 strategy
cat /tmp/briefs-manifest.tsv | bash scripts/stage-a-batch-v2.sh \
    failed_slug1 failed_slug2 ... 2>&1 | tee /tmp/stage-a-batch-v2.log
```

## Expected outcomes

- **v1 (open-SERP)** — ~40–60% success on a mixed batch. Works when primary query is narrow-commercial. Fails when primary is a 1–2 word broad term (hub page, generic topic).
- **v2 (prescribed-peer)** — 100% success rate observed on retries of v1-failed pages. Uses 5 fixed peer candidates; agent picks 3.
- **Meta-pages** — instant, no DeerFlow.

Target coverage: 100% of briefs have `research/deep/{slug}.md` before Stage B starts.

## Paths scripts assume

- Project root is cwd when scripts run.
- Temp dir is `/tmp/deerflow/` — hardcoded because Git-Bash `/tmp` ≠ Windows-Python `/tmp`. Edit `TEMP_DIR_FWD=...` at the top of `stage-a-run*.sh` if your studio uses a different user.
- Output directory: `research/deep/{slug}.md`.

## Known DeerFlow bugs the scripts work around

See `../../RULE-DEEP-RESEARCH.md` §"Known bugs and workarounds".

1. **`/api/memory` cross-run leak** — `DELETE /api/memory` called before every run.
2. **Recursion loop on broad queries** — v2 `stage-a-run-v2.sh` uses prescribed-peer prompt; recursion_limit bumped to 150.
3. **Parallel overload in dev-mode** — batch scripts are strictly sequential.
4. **Curl timeout vs workspace write** — scripts fall back to `docker cp` from `/app/backend/.deer-flow/threads/<id>/user-data/outputs/` when the response is empty but the file was already saved.
