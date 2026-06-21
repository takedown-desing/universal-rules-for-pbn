#!/usr/bin/env python3
"""Write research/deep/{slug}.md for meta-pages (no SERP research — brand/trust/legal).
Combines v1 brief + industry observations into a structured doc for Stage B subagents.
"""
import os, datetime

TODAY = datetime.date.today().isoformat()

META_NOTES = {
    'about': '''Fiduciary about pages typically balance two patterns:
- **Founder-centric** (one personality, photo-forward) — tempting for trust but brittle if person leaves.
- **Stats-centric** ("we’ve formed N companies since YYYY") — commoditising; every peer says it.

Our positioning differs: **why this firm exists for foreigners who don’t speak the language of Swiss law** — a stance, not a bio. Supporting signals: named Baarerstrasse 14 Zug address (concrete), 5 team cards with surnames (named, not anonymous), specialised niche menu (holding/FINMA/family office/crypto) as capability evidence rather than marketing claim.

**What we do NOT put on About:**
- Founding year (unless client verifies; facts cannot be invented).
- Awards or certifications we don’t hold.
- Regulatory status claims ("we are FINMA-regulated" — we are not).
- Client logos (NDA / brand integrity).
- Cross-brand links to sibling brand (brand-silence rule).''',

    'contact': '''Peer contact pages are typically sparse: address + email + phone + a form.

Our contact page diverges on three points:
- **No phone number** published (client decision — custom-quote funnel, qualified enquiries only).
- **One public email** — info@business-formation.example (routed via Cloudflare catch-all to info@example.com, but user sees only the public alias).
- **Form with intent picker** — "What are you interested in?" dropdown (formation / accounting / cantonal / specialised / other) — routes enquiry context into both Email + Telegram channels (server-side).

**Trust signals on contact:** office address Baarerstrasse 14 Zug, static map (no dynamic JS embed — privacy), office hours CET, clear "response within X business days" promise.

**What we do NOT put on Contact:**
- Team email addresses (emails are non-published per team discipline).
- Live chat / Calendly widget at v1 (brand decision).
- WhatsApp / Telegram public handles (channel is server-side only).''',

    'team': '''Peer team pages split into: (a) full-roster grid (findea.ch pattern — cut-out silhouettes, name + title), (b) leadership-only (Big4 pattern — partners first), (c) none (many small fiduciaries omit team entirely — anonymity as feature, not bug).

Our approach: **5 named personas, full grid** with specialisation labels (Corporate & Holding / FINMA & Regulatory / Family Office & Wealth / Accounting & VAT / Permits & Cross-border). Each card:
- Name (first + last).
- Title.
- One-line specialisation blurb (not a bio — keep it terse).
- Photo (cut-out silhouette on `--color-surface-alt`, nanobanana-generated with deliberate imperfections per master.md §5).
- NO email in the card (email lives on /contact/ only).
- NO "Dr." or bar-admission claims.

**What we do NOT put on Team:**
- Full biographies (drift toward generic text — avoid).
- Bar association logos (we don’t claim those).
- Years-of-experience counts as falsifiable concrete claims.
- LinkedIn URLs at v1 (cross-reference risk to sister brand).''',

    'fees-and-process': '''Peer fees/process pages take three forms: (a) published price lists (nexova.ch from CHF 290; companyformationswitzerland.com fee table) — anchors a race-to-bottom, (b) "contact for quote" placeholder (most law firms — unhelpful), (c) structured process walkthrough with quote-trigger CTA (swisscompany.com pattern).

Our approach: **the third**. Structured process, no prices, quote CTA. Sections:
- **Why we don’t publish prices** (single paragraph, honest: every engagement is custom because structure, canton, banking needs, and regulatory layer vary. Standardising would misprice either simple or complex cases.).
- **How we scope an engagement** (discovery call → structure decision → cantonal decision → quote → engagement letter).
- **Typical timeline** by entity type (AG 3–6 weeks / GmbH 2–4 weeks / Holding 6–10 weeks / FINMA application 6–18 months — from facts-switzerland.md).
- **What we need from you** (document checklist — signed ID, source-of-funds, UBO identification, business plan at volume thresholds).
- **What happens after incorporation** (AHV registration, VAT threshold monitoring, cantonal tax return timeline — link to /services/accounting/).

**Numbers to cite** (all from facts-switzerland.md): formation timelines per entity, VAT threshold CHF 100,000, UBO registration deadlines (TJPG), audit thresholds CHF 20M / 500 FTE / CHF 40M (OR Art. 727).''',

    'legal-pages': '''Peer legal pages (imprint / privacy / terms / cookies / disclaimer) are typically either (a) boilerplate generated from cookiebot/termly generators — generic EU/GDPR language not tuned to Switzerland, or (b) law-firm-written long documents pitched at Swiss regulatory compliance.

Our legal pages target (b) but pragmatic: every published claim must be defensible, every clause must match what the site actually does. Five pages:

- **Imprint (legally required in CH per ZGB § 57a / OR Art. 931):** company name, registered office (Baarerstrasse 14 Zug), legal representative, commercial register number (when assigned), VAT number (if registered), email contact. No phone (intentional omission consistent with /contact/). Correct legal-entity wording TBD with client (AG vs GmbH vs other structure).

- **Privacy (nFADP/DSG 2023-effective + GDPR where EU visitors):** what data we collect (form submissions: name, email, message, IP, UA, timestamp), why (process the enquiry + spam prevention), where it’s stored (Resend for email delivery, Telegram channel, Cloudflare KV for rate-limit IP hashes — all time-limited), retention (specify per category), legal basis, user rights (access, correct, delete, data portability, complaint to FDPIC), DPO placeholder, international transfers disclosure (Resend US sub-processor).

- **Terms of Use (web site ToU, not engagement terms):** use restrictions, intellectual property (site content, Lucide icons — attribution), disclaimer for general information (not legal advice), limitation of liability (Swiss-law-appropriate), governing law Switzerland + Zug forum.

- **Cookies:** strictly essential only (Turnstile challenge, rate-limit token) — no analytics, no marketing cookies at v1 per client decision.

- **Disclaimer:** the site provides general information; specific advice requires a client engagement; no attorney-client relationship formed via site browsing; jurisdictional scope (we serve foreign clients forming Swiss companies — not advising on non-Swiss law).

**Editorial constraints:**
- All 5 pages in English only (Impressum in English despite Swiss German norm — consistent with site language rule).
- NO references to sibling brand anywhere (brand-silence rule applies here too).
- Dates on each page (last-updated), version controlled.
- Required by Swiss law to publish; intentional omission of what we do NOT do is as important as what we do include.''',
}

for slug in ['about', 'contact', 'team', 'fees-and-process', 'legal-pages']:
    brief_path = f'research/briefs/{slug}.md'
    out_path = f'research/deep/{slug}.md'
    if not os.path.isfile(brief_path):
        print(f'MISSING {slug}')
        continue
    with open(brief_path, encoding='utf-8') as f:
        brief_body = f.read()
    header = f'''# Deep research: {slug}

> Source: meta-page — no SERP research performed. Generated: {TODAY}.
> Brief: `research/briefs/{slug}.md`. Input for `research/structures/{slug}.md`.
> Rationale: this page is brand/meta/legal, NOT keyword-targeted. The v1 brief below carries the structural and content intent; Stage B will enrich with schema, meta, internal-link plan and full H-structure.

---

## Meta-page baseline (from v1 brief)

'''
    peer_notes = META_NOTES.get(slug, '')
    tail = f'''

---

## Peer-page patterns (industry observations)

{peer_notes}
'''
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(header + brief_body + tail)
    print(f'SAVED_META {slug} size={os.path.getsize(out_path)}')

print()
print('=== research/deep/ inventory ===')
for f in sorted(os.listdir('research/deep')):
    path = os.path.join('research/deep', f)
    print(f'  {f}  {os.path.getsize(path)} bytes')
