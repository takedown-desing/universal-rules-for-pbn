#!/usr/bin/env node
// sync-shelf-inventory.mjs
//
// Reads the latest `shelf-inventory-YYYY-MM-DD.md` from the shared
// knowledge-base and emits two artifacts into the project's data folder:
//
//   1. shelf-inventory.json  — sanitized array (NO verbatim Zweck), used
//                              by the project's ShelfCompaniesPage / data layer.
//   2. shelf-zweck-phrases.txt — verbatim Zweck strings, ONE per line,
//                                consumed by the pre-deploy leak check.
//                                MUST stay out of the public output/ dir
//                                (add to .gitignore-of-output or keep at
//                                project root only).
//
// Usage:
//   node scripts/sync-shelf-inventory.mjs \
//        --kb C:/Users/Администратор/.claude/seomachine/universal-rules-pbn/knowledge-base \
//        --out ./site/src/data
//
// Or via env vars:
//   KB_ROOT=... OUT_DIR=... node scripts/sync-shelf-inventory.mjs
//
// Source-of-truth: seomachine/universal-rules-pbn/knowledge-base/raw/swiss-shelf-companies/
//                  shelf-inventory-YYYY-MM-DD.md
// Workflow rules:  universal-rules-pbn/website-final-rules.md §10a
// Publication ban: universal-rules-pbn/RULE-NEVER-DO.md §"Shelf companies"

import { readdirSync, readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { argv, env, exit } from 'node:process'

// --- args ---
function arg(name, fallback) {
  const i = argv.indexOf(`--${name}`)
  return i >= 0 ? argv[i + 1] : fallback
}
const KB_ROOT = arg('kb', env.KB_ROOT)
const OUT_DIR = arg('out', env.OUT_DIR ?? './data')
if (!KB_ROOT) {
  console.error('FAIL: --kb (or env KB_ROOT) is required. Point it at the knowledge-base root.')
  exit(1)
}

// --- locate latest inventory file ---
const SHELF_DIR = join(KB_ROOT, 'raw', 'swiss-shelf-companies')
if (!existsSync(SHELF_DIR)) {
  console.error(`FAIL: ${SHELF_DIR} does not exist. Is KB_ROOT correct?`)
  exit(1)
}
const inventoryFiles = readdirSync(SHELF_DIR)
  .filter(f => /^shelf-inventory-\d{4}-\d{2}-\d{2}\.md$/.test(f))
  .sort()
if (inventoryFiles.length === 0) {
  console.error(`FAIL: no shelf-inventory-YYYY-MM-DD.md files in ${SHELF_DIR}`)
  exit(1)
}
const latestFile = inventoryFiles[inventoryFiles.length - 1]
const snapshotDate = latestFile.match(/(\d{4}-\d{2}-\d{2})/)[1]
const sourcePath = join(SHELF_DIR, latestFile)
const md = readFileSync(sourcePath, 'utf8')

// --- parse proposals ---
// Format of each table row containing the entry:
//   | Name Region Year of registration ... | AG <CANTON> <YEAR> <CAPITAL with spaces> CHF — (<PAID>% paid) <ACTIVITY> CHF <PRICE with spaces> 1 day |
// The activity may itself contain "CHF" never; the trailing CHF is the price.
// Strategy: split on "AG <2-3 letters> <4-digit year>" ... use anchored regex.

const ENTRY_RE = /\|\s*AG\s+([A-Z]{2,3})\s+(\d{4})\s+([\d\s]+)\s*CHF\s*[—\-]\s*\((\d{1,3})%\s*paid\)\s*(.+?)\s*CHF\s+([\d\s]+)\s+1\s*day\s*\|/g

function toInt(s) { return parseInt(String(s).replace(/\s+/g, ''), 10) }

const items = []
let m, id = 0
while ((m = ENTRY_RE.exec(md)) !== null) {
  id += 1
  const [, canton, year, capitalRaw, paid, activity, priceRaw] = m
  items.push({
    id,
    form: 'AG',
    canton,
    year: toInt(year),
    capital_chf: toInt(capitalRaw),
    paid_pct: toInt(paid),
    zweck_internal: activity.trim(),  // INTERNAL ONLY — not exported to safe JSON
    price_chf: toInt(priceRaw),
    transfer_days: 1,
  })
}

if (items.length === 0) {
  console.error(`FAIL: no entries parsed from ${sourcePath}. Check ENTRY_RE against current source format.`)
  exit(1)
}

// --- categorize Zweck → broad category (rule-based) ---
// Categories match those documented in `swiss-shelf-companies/README.md`.
// Order matters: first match wins. Tune phrases when source vocabulary shifts.
const CATEGORY_RULES = [
  { cat: 'Holding & financial services', re: /holding|financial services|fiduciary|insurance/i },
  { cat: 'Trade & import-export',         re: /\b(trade|trading|import|export|foodstuffs|autos)\b/i },
  { cat: 'Manufacturing & industrial',    re: /manufacture|manufacturing|production|processing|metalworker|industrial waste|fashion|paper|cellulose|radio|electronics|medical/i },
  { cat: 'Media & advertising',           re: /media|music|advertising|marketing|publishing|printed/i },
  { cat: 'Hospitality & services',        re: /hospitality|gastronomy|travel|car wash/i },
  { cat: 'Infrastructure & utilities',    re: /communication networks|oil|gas|extraction/i },
  { cat: 'Consulting & professional services', re: /consulting|business consulting|tax consulting|training|services/i },
]
function categorize(zweck) {
  for (const r of CATEGORY_RULES) if (r.re.test(zweck)) return r.cat
  return 'Other'
}
items.forEach(it => { it.category = categorize(it.zweck_internal) })

// --- aggregate stats ---
const cantons = [...new Set(items.map(i => i.canton))].sort()
const years = items.map(i => i.year)
const capitals = items.map(i => i.capital_chf)
const prices = items.map(i => i.price_chf)
const totals = {
  count: items.length,
  year_min: Math.min(...years),
  year_max: Math.max(...years),
  cantons,
  capital_min: Math.min(...capitals),
  capital_max: Math.max(...capitals),
  price_min: Math.min(...prices),
  price_max: Math.max(...prices),
  category_counts: items.reduce((acc, it) => { acc[it.category] = (acc[it.category] ?? 0) + 1; return acc }, {}),
}

// --- emit safe JSON (no zweck_internal) ---
const safeItems = items.map(({ zweck_internal, ...rest }) => rest)
const safePayload = {
  snapshot_date: snapshotDate,
  source_file: latestFile,
  publication_rules: {
    note: 'See universal-rules-pbn/RULE-NEVER-DO.md §"Shelf companies"',
    drop_one_per_card: ['canton', 'year', 'capital_chf'],  // RENDERER must drop one per card
    safe_to_publish: ['category', 'price_chf', 'transfer_days', 'paid_pct', 'totals.*'],
    never_publish: ['verbatim Zweck (kept in shelf-zweck-phrases.txt — internal grep target only)'],
  },
  totals,
  items: safeItems,
}
const OUT = resolve(OUT_DIR)
mkdirSync(OUT, { recursive: true })
const jsonPath = join(OUT, 'shelf-inventory.json')
writeFileSync(jsonPath, JSON.stringify(safePayload, null, 2) + '\n', 'utf8')

// --- emit Zweck-phrase list for pre-deploy leak check ---
const phrases = items
  .map(it => it.zweck_internal)
  .map(s => s.replace(/\s+/g, ' ').trim())
  // drop trivial fragments that would false-positive on every page (e.g. "holding")
  .filter(s => s.length >= 14)
  .filter((s, i, a) => a.indexOf(s) === i)  // dedupe
  .sort()
const phrasesPath = join(OUT, 'shelf-zweck-phrases.txt')
writeFileSync(phrasesPath,
  '# AUTO-GENERATED by scripts/sync-shelf-inventory.mjs — do not edit.\n' +
  '# Source: ' + latestFile + '\n' +
  '# Used by pre-deploy leak check. One Zweck per line. Update by re-running sync.\n' +
  phrases.join('\n') + '\n',
  'utf8',
)

console.log(`OK  source:  ${latestFile}`)
console.log(`OK  items:   ${items.length}`)
console.log(`OK  cantons: ${cantons.length} (${cantons.join(', ')})`)
console.log(`OK  json:    ${jsonPath}`)
console.log(`OK  phrases: ${phrasesPath} (${phrases.length} entries)`)
