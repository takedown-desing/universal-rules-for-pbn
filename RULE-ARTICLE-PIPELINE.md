# RULE: ARTICLE PIPELINE — v2, конвейер статей с экономией токенов

Use when: нужно написать серию информационных статей для уже существующих сайтов (по одному запросу или группе запросов), особенно в YMYL-темах (право, налоги, лицензии), где каждая цифра должна иметь официальный источник; а также когда надо сократить расход токенов на цепочке research → brief → article.

Related rules: [RULE-PAGE-CREATION-PIPELINE](RULE-PAGE-CREATION-PIPELINE.md) (полный 4-gate pipeline для новых страниц; этот файл его облегчённая v2-версия для статей), [RULE-KNOWLEDGE-BASE](RULE-KNOWLEDGE-BASE.md) (хранилище фактов; порядок источников: KB first, official sites next, write back), [RULE-DEEP-RESEARCH](RULE-DEEP-RESEARCH.md) (исследование по новым темам), [RULE-SERP-DRIVEN-CONTENT](RULE-SERP-DRIVEN-CONTENT.md) (SERP-паттерны), [RULE-AUTHORITY-SOURCES](RULE-AUTHORITY-SOURCES.md) (traceability источников), [RULE-CONTENT-CALENDAR](RULE-CONTENT-CALENDAR.md) (даты публикации).

---

## TL;DR

Две субагентные стадии на статью вместо трёх: **stage 1 research** (факты в таблицу с цитатами), затем **stage 2 = структура + статья в одном контексте** (факты не копируются, ссылки на строки research по `F<n>`). Отдельного brief нет. Источники строго по порядку: **база знаний → официальный сайт ведомства напрямую (бесплатно) → Firecrawl только при отказе хоста → запись найденного обратно в базу**. Каждая стадия заканчивается гейтами (verify, artifact scan, slop check, KB fact-check). Stage 3 (brief) в v2 убран, нумерация сохранена; stage 4 = адаптация под формат сайта и постановка в очередь.

Pipeline адаптирует цепочку сборки сайта (site build chain) к сайтам, которые уже существуют и публикуются каждый в своём формате. Каждый субагент читает этот файл первым, затем только секцию своей стадии.

---

## Tools from the private law toolkit

Скрипты ниже живут в закрытом тулките (`$UR`) и в этом репозитории **не лежат**. Шаги можно выполнить любым эквивалентом; важно поведение, а не имя файла.

| Tool | What it does | Equivalent if you lack it |
|---|---|---|
| `fc-fetch.py` | Fetches a page and caches it as a file inside the knowledge-base folder (`sources/`). `--direct` = plain HTTP, free. Without it = through Firecrawl (credits). `--search "<q>" --site <host>` = search restricted to one host. `--index` lists the cached pages, `--grep "<re>"` prints matching lines of the cached copy (no network), `--cache <dir>` sets a scratch cache. Cache folder comes from `FC_CACHE`. | `curl`/headless fetch + saving the page text next to the knowledge base, a grep over the saved copy |
| `verify-dossier.py` | For every fact line or Facts-table row checks that the verbatim quote occurs in the cached copy of the cited URL and that the host is on the allowed list (`--allow-hosts`). `--research <file>` reads the Facts table by its column names. Pass condition: 0 NOT FOUND, 0 not in this cache. | A script that greps each quote in the saved page |
| `kb-factcheck.py` | Extracts fact tokens (figures, dates, rates, fees, deadlines, article numbers) from an article and checks that each occurs in the knowledge-base markdown (it skips `sources/`, `parts/`, `harvest/`, so `topics/` counts). Result `kb-not-verified` or `not-in-kb` = FAIL. | A regex extraction of numbers and article refs, then a grep over the KB |
| `slop-check.mjs` | Scores a draft for machine-sounding prose (filler, stock phrases, empty restating sentences); `--min-score 35` is the pass threshold used here. | A manual pass against the "write so the gates pass" list below |
| `ai-artifact-scan.mjs` | Scans drafts for artefacts: em and en dashes as punctuation, Cyrillic, stock openers, placeholders, unencoded URLs. | A grep for those patterns |

---

## Paths and variables

```
UR      = <path to the private law toolkit>              (read-only: run its scripts, never write into it)
KB      = <rules repo>/knowledge-base/raw                (one folder per country or topic: raw/<country>-general)
CP      = <content-plan folder>                          (one folder for the whole programme)
WORK    = $CP/work                                       (per site: <domain>/plan.json, positioning.md, inventory.json, keywords.csv)
SITE    = $CP/sites/<domain>                             (article workspace of one site; layout below)
SERP    = $CP/work/serp                                  (paid SERP captures: top 10 + PAA + AI overview, en, US)
SCRATCH = <scratch folder>                               (temporary files only: $SCRATCH/<domain>-<slug>/)
```

### Workspace of one site (`$SITE`)

```
master.md                         **Domain:** / **Brand:** / **Country:** / **KB:** lines, then the article status table
research/deep/<slug>.md           stage 1 output
research/_conflicts.md            corrections found by research (`?` in the # column)
drafts/structure/<slug>.md        stage 2, step A: page structure (outline, tables, FAQ, links; Facts by F<n>)
drafts/content/<slug>.md          stage 2, step B: the article (markdown, no HTML)
drafts/adapted/<slug>/            stage 4 output before it is copied into the site repo
_STAGE-PROMPTS.md                 the short site format spec (replaces pilot articles, see token budget)
```

Status flow in `master.md`: `planned -> researched -> written -> queued` (v2; older workspaces also show `briefed`).

### Knowledge-base folders per group

| Group | Folders (read in this order) |
|---|---|
| A country site | `<country>-general` |
| A site with a specialised layer | `<country>-general`, then the specialised folders (`<country>-<topic>`, `<topic>-general`) |
| A sector group (licensing, funds, ...) | `<sector>-general`, then the folder of the jurisdiction the article is about |
| A topic about another country | that country's folder, plus the site's own group folder for the comparison side |

In each folder: `facts-*.md` (every cited fact, grep it), `country-dossier-*` or sector dossier (the law), `*-addendum-*` (procedures, documents, timelines, fees, penalties), `*-operator-*` (who may do the work, what the site may say), `topics/` (facts added by earlier articles), `SOURCES-INDEX.md` and `sources/` (the cached official pages themselves).

### Derived legal readings

Where no official source states a conclusion and the practical layer of the base only derives it from the wording of a statute and the case law, the article states the statute and the case-law rule, may say a case "does not fall under them on the wording of the provisions", and never writes "legal" or "guaranteed". It always names the exposed cases (the situations where the reading fails). Mark such a reading as DERIVED in the base.

---

## Token budget (v2)

Owner's rule: spend fewer tokens. Measured on a 25-article site under the three-stage chain: research ~250k, brief ~310k, article ~245k subagent tokens per article. The brief was the waste: it re-read the research and copied 100+ Facts rows with quotes into a ~67 KB file that the writer then read again; every agent also read three pilot files (~37k tokens) and the whole plan.json (~10k) for one row. v2 therefore:

- **Two agents per article, not three:** stage 1 research, then stage 2 = page structure + article in one context. Facts are never copied: the structure and the article cite research Facts rows by `F<n>`.
- **No pilot files.** The format is the short spec in `$SITE/_STAGE-PROMPTS.md`; nobody reads a model article.
- **The orchestrator pastes the plan row into the prompt** (one JSON line); agents do not open plan.json.
- **Caps:** research 15-20 questions, at most 90 Facts rows, competitor pages read for headings only (`fc-fetch.py <url> --direct --grep "^#"`), stop when every question is answered or OPEN. Write so the gates pass first time (rules below), run each gate once, fix everything, rerun once.
- **Source order for research (owner's rule):** every question goes through these steps in order and stops at the first that answers it:
  1. the knowledge base: `$KB/<folder>/topics/`, the plan row's `kb_sources`, a grep of the group's folders, and the cached official pages (`fc-fetch.py --index | grep ...`, then `--grep` on the cached copy: free, no network);
  2. only if the base does not answer: the official site of the government body, regulator, register or consulate, fetched with `fc-fetch.py "<url>" --direct` (free);
  3. Firecrawl (`fc-fetch.py` without `--direct`, or `--search ... --site <official host>`) only when that host refuses a direct fetch, within the credit budget of the task;
  4. what step 2 or 3 found is written back to the base (`topics/<slug>.md`), so the next article stops at step 1.

  No other web source supplies a fact: no search engine snippets, law-firm or provider blogs, Wikipedia or AI answers. Competitor pages are opened only for their headings (SERP patterns), never for facts.
- **Reuse:** before fetching, `ls $KB/<folder>/topics/`: a topics file from a sister site on the same subject makes stage 1 a delta (SERP + the gaps only).
- **Orchestrator:** one short line per event, never read agent transcripts, `/clear` after each site's report (`master.md` carries the state).

The owner's rule on the knowledge base behind this: it must answer every question an article raises; whatever an article needs and the base lacks is fetched from an official site and **written into the base**, so the next article and the next site get it free.

---

## Rules for every stage

- Site language only (English in this setup). **No em dashes, no en dashes as punctuation.** No Cyrillic in any file under `$SITE`.
- A figure, date, rate, fee, deadline or article number comes from the knowledge base or from an official page you fetched with `fc-fetch.py`; never from memory, a competitor, a law-firm blog, an agent or Wikipedia. Competitor pages are read for patterns and gaps only.
- The law states, it does not advise. No service prices. No promises of outcomes (licence granted, account opened).
- Edit with the Edit or Write tool or Python, never `sed -i`. Scratch files in `$SCRATCH/<domain>-<slug>/` only.
- Do not touch the site repositories except in stage 4, and there only as stage 4 says.
- `$UR` is read-only: run its scripts with `PYTHONDONTWRITEBYTECODE=1`, never write into it.
- Paid calls: Firecrawl only through `fc-fetch.py` with the budget given in your task; `--direct` first (free). No SERP-API calls (the SERP is already captured).

---

## Stage 1 — deep research (subagent, sonnet) → `research/deep/<slug>.md`

Inputs, read once each:
1. The plan row, pasted by the orchestrator into the task (do not open plan.json): title, primary and secondary keywords with volumes, intent, silo, `link_to`, `kb_sources`, `kb_note`, `cross_site_note`, flags.
2. `$WORK/<domain>/positioning.md` (what the site sells, role in its group, what sister sites own).
3. The SERP capture for the primary keyword: `ls $SERP | grep <primary keyword with _ for spaces>`; read the organic top 10 (url, title, description), `people_also_ask`, `ai_overview`, `related_searches`. If there is none, write `> SERP: not captured` and work from the plan row.
   **Most organic results read `domain: google.com` with a `google.com/goto?url=...` link: the real site is in the `breadcrumb` field** ("https://www.x.com › path › ..."; for forums and social, `website_name`). Use that host and path; when the breadcrumb path is cut with "...", find the page with `fc-fetch.py --search "<title>" --site <host>` (2 credits) only if you need its body, otherwise work from title and description.
   The capture is Google US, English. For a legal term of another jurisdiction or language it may be off-topic (a statute-article query returned another country's statutes, a foreign legal term returned dictionaries and a bank). Start `## SERP snapshot` with one line `SERP verdict: on-topic | mixed | off-topic`. When it is off-topic, say which secondary keyword of the plan row (or which wording from `$WORK/<domain>/keywords.csv`) describes the article better, and write the article for the reader the plan title names; the orchestrator decides on the primary.
4. The knowledge base: the files named in `kb_sources`, then grep the group's folders (table above) for the topic's terms. Read the relevant sections, not whole dossiers.

Then:
- Read the top 3 organic competitor pages for headings only: `fc-fetch.py "<url>" --direct --cache $SCRATCH/<domain>-<slug>/serp --grep "^#"` (free; skip any that refuse); note their H2s and whether they carry tables and FAQs: the content-patterns evidence.
- List the questions the article must answer (from PAA, the AI overview, the competitors' H2s, the plan's title): 15-20, the ones a reader of this title needs. At most 90 Facts rows; stop when every question is answered or OPEN. For each, find the answer in the knowledge base. **A question the base does not answer** is researched on an official site: `export FC_CACHE=$KB/<folder>/sources`, `python3 $UR/scripts/fc-fetch.py --index | grep ...`, then `fc-fetch.py "<url>" --direct --grep "<re>"`, Firecrawl only when direct fails, within the credit budget of your task. The cached page lands in the base's `sources/`.
- **Write back to the base**: every fact you established from an official page that the base did not hold goes into `$KB/<folder>/topics/<slug>.md` (create it; header below), one line per fact in the dossier line format:
  `- **<the rule in English>.** [src: <URL> · accessed <date> · "<verbatim words from the cached page>"] (<act, article>)`
  Header of a topics file:
  `# Topic: <title> · <date>` / `> Added by the article pipeline for <domain>/<slug>. Source level A only. Verified with verify-dossier.py.`
  Then run `FC_CACHE=$KB/<folder>/sources PYTHONDONTWRITEBYTECODE=1 python3 $UR/scripts/verify-dossier.py $KB/<folder>/topics/<slug>.md --allow-hosts "$(paste -sd, $KB/<folder>/_ALLOWED-HOSTS.txt 2>/dev/null)"` and fix every failure (0 NOT FOUND, 0 not in this cache). When the topic spans several folders, `FC_CACHE` may list several `sources/` folders separated by `:`.

Output `research/deep/<slug>.md`, these H2s in order:

```
# Deep research: <slug>
> Site <domain> · primary "<kw>" (<sv>/mo worldwide en) · researched <date> · KB folders used: ...
## SERP snapshot           (top 10: rank, domain, title, what it is: guide / provider / government / forum)
## Content patterns        (3-5 sentences: length, sections, tables, FAQ, what the top 3 share)
## People Also Ask         (verbatim)
## AI overview             (what it says, which sources it leans on; "none" if absent)
## Questions the article must answer   (numbered; each with "KB: <file>" or "fetched: <URL>" or "OPEN")
## Facts table             (header exactly: | # | fact | value | quote | url | level |  -- verify-dossier finds the
                           columns by these names: `quote` holds the verbatim words, `url` the full https:// URL)
## Entities and terms      (official names in the original language with English gloss)
## FAQ candidates          (10-15 questions)
## Content gaps we can win (what the top 10 miss that official sources answer)
## Internal links          (link_to from the plan + live pages from $WORK/<domain>/inventory.json that fit, with the anchor idea)
## Sources                 (every official URL used, accessed date; competitor URLs listed separately as "read for patterns")
## Open items              (anything still OPEN, with what was tried)
```

Facts table rules: one fact per row; the quote is verbatim from the cached page (at least 12 letters, no `]`); the URL is the full official URL (never "same URL"); level is `primary source, archived` or `verified live`.

Gate before replying (run, read the output file, fix, rerun):

```
FC_CACHE=<the folders' sources joined by :> PYTHONDONTWRITEBYTECODE=1 python3 $UR/scripts/verify-dossier.py --research $SITE/research/deep/<slug>.md
node $UR/scripts/ai-artifact-scan.mjs --drafts $SITE/research/deep > $SCRATCH/<domain>-<slug>/scan.txt 2>&1; echo $?
```

Reply in at most 150 words: file, questions answered from KB / fetched / OPEN, facts written back to the KB (file and count), credits spent, gate results.

---

## Stage 2 — structure and article (one subagent, sonnet) → `drafts/structure/<slug>.md` + `drafts/content/<slug>.md`

Reads, once each: this file (rules, this section), `$SITE/_STAGE-PROMPTS.md` (site format spec), the research file `research/deep/<slug>.md`, the plan row and the orchestrator's decisions (both in the task prompt). Nothing else unless a link target must be checked (`ls` the repo's `content/`, read a frontmatter's `publish_date`).

**Step A, the page structure** (`drafts/structure/<slug>.md`, at most ~1,200 words, no quotes copied):

```
<!-- Structure: <slug> -->
## Assignment   H1, meta title (<= 60 chars, primary kw), meta description (140-155), slug, primary/secondaries,
                word target (YMYL legal/tax: running copy 2,000-2,800), intent and angle in two sentences
## Short answer (40-60 words, written out)
## Outline      per H2: its job in one line, the Facts it uses (F<n>, ...), component (prose / steps / table /
                checklist / callout)
## Tables       per table: columns, rows, Facts (F<n>)
## FAQ          11 or 12 questions, each with its key Facts (F<n>)
## Links        internal 4-8 (url + anchor, live by the publish date), outbound 4-10 official URLs from Facts
## Do not say   from the research's OPEN items, the conflicts rows and the orchestrator's decisions
```

**Step B, the article**, in the same context, from the structure and the research Facts rows only, in the site format of `_STAGE-PROMPTS.md`. Every figure is a Facts row, with its act or article in the same sentence or the next.

Write so the gates pass first time: no em or en dashes, no Cyrillic; no filler intro, no "comprehensive guide", no "In today's...", no rhetorical question opening a section, no sentence that only restates its heading, no "it is important to note", no closing summary that repeats the article; no sentence about the research itself ("the sources read do not say"): leave an unknown out or say the topic is outside the guide; no figure without an official source; URLs with `(`, `)` or `_` percent-encoded.

Gates, run each once, fix everything, rerun once (output to a file, read the file):

```
node $UR/scripts/ai-artifact-scan.mjs --drafts $SITE/drafts/content
node $UR/scripts/slop-check.mjs $SITE/drafts/content/<slug>.md --min-score 35
cd $SITE && PYTHONDONTWRITEBYTECODE=1 python3 $UR/scripts/kb-factcheck.py <slug> --kb $KB/<main folder of the group>
```

No brief exists in v2, so kb-factcheck checks every fact token of the article against the base only (tested on a finished article: 177 of 177 tokens verified, no brief needed). Do not point `--briefs` at `drafts/structure`. kb-factcheck reads every `.md` of the folder except `sources/`, `parts/`, `harvest/` (so `topics/` counts).

A topic spanning several countries (comparisons): run it once against a merged scratch copy of the folders (`mkdir $SCRATCH/kb-merged && cp -R $KB/<a> $KB/<b> ... $SCRATCH/kb-merged/`, then `--kb $SCRATCH/kb-merged`).

A `kb-not-verified` or `not-in-kb` token is a FAIL: the fact goes into the base first (stage 1 write-back rule, verified quote) or it leaves the article. Never weaken the sentence to dodge the checker.

Reply in at most 100 words: words of running copy / FAQ / tables, gate counts, anything the orchestrator must decide.

Older workspaces have three stages and `drafts/briefs/`; v2 starts with the next site.

---

## Orchestrator prompt templates (v2; paste, fill the <>, add decisions only)

Stage 1:

```
Stage 1 of $CP/_ARTICLE-PIPELINE.md for <domain> <slug> (publishes <date>). Site format and paths:
$SITE/_STAGE-PROMPTS.md. Plan row: <one JSON line>. KB folder <folder>; read first <topics files>. Scope: <5-8
points>. Source order: KB first, then official sites `--direct`, Firecrawl only if refused, write back to KB.
Firecrawl budget <n> credits. Reply as stage 1 says plus "SERP verdict: ...".
```

Stage 2:

```
Stage 2 of $CP/_ARTICLE-PIPELINE.md for <domain> <slug> (publishes <date>), primary "<kw>". Plan row: <one
JSON line>. Decisions: <keyword, what to leave out, central table, links allowed and barred>.
```

(Copy this file into `$CP` under that name, or adjust the path in the templates.)

---

## Stage 4 — adapt and queue (orchestrator or a sonnet subagent per site)

1. In the site repo: `git fetch` and fast-forward to `origin/<branch>` first (the live domain is the source of truth; the local copy is old). Push with the credential header taken from the local secrets file, never a token in a URL.
2. Copy the format of one live article of that site exactly (template, frontmatter, components, author block, schema, CSS classes) and render the draft into it in `drafts/adapted/<slug>/`, then into the repo path the site's publishing mechanism needs (`positioning.md`, "Publishing mechanism"), with the plan date as the publish date and the item set to scheduled / draft / queued as that mechanism says.
3. Build or run the site's own checks where the repo has them (link check, build). A broken internal link to a page that is not live yet is removed or pointed at a live page.
4. Commit `content: queue <slug> for <date>` with the attribution line, push, and record `queued` in `master.md`.
