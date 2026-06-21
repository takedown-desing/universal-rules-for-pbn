# RULE: Thematic Design — National Palette & Country-Themed Imagery

> When the client's product, service, or content is anchored to a specific country / region / jurisdiction, use that country's **flag palette** as primary accent direction and source country-specific **photography** to fast-signal geographic relevance. This accelerates trust and reduces the "could be any site" effect common to templated SaaS builds.
>
> **Applies to:** geo-specific services (legal, tax, corporate formation, relocation, real-estate, local-directory, tourism, travel, banking-licence, visa, expat guides).
>
> **Does NOT apply to:** global SaaS, borderless fintech, developer tools, AI platforms without regional focus. For those, flag-colour palettes risk nationalist misread and constrain expansion.
>
> **Related rules:** [RULE-DESIGN-MD](RULE-DESIGN-MD.md) §Step 0 (inspiration + harvest feeding into DESIGN.md), [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) (avoid pixel-perfect copy of any single source — flag palette adds a 3rd vector to synthesis), [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) (token syntax), [RULE-IMAGE-BRIEFS](RULE-IMAGE-BRIEFS.md) (Pexels query guide — thematic pool feeds here), [RULE-IMAGES](RULE-IMAGES.md) (delivery discipline).

---

## WHY — the signal

A geo-anchored website (Swiss fiduciary, German tax advisor, Portuguese visa consultancy, Singaporean company formation) is evaluated by prospects on one question in the first 3 seconds: **"Is this actually based in the country they claim?"** Flag-linked colour palette + location-native photography answer that without copy. Foreign prospects scanning 6 competitor tabs in parallel will keep the tab that "looks Swiss" and close the one that "looks like a generic consulting template".

This is not decorative — it is a trust-compression device. Use it **once** (palette + imagery) and the rest of the site can be sober corporate. Use it **nowhere** and copy must work harder to earn the same trust.

---

## STEP 1 — Extract flag palette (official source, not Photoshop eyedropper)

**Source priority:**
1. Official government Pantone / HEX specification (usually a PDF or style-guide page on gov.xx / .gc.xx / equivalent).
2. Wikipedia "Flag of <country>" article — reliable Pantone table for top 100+ flags.
3. Brand-colour reference aggregators (encycolorpedia, colorhexa) — only as fallback.

**Always take the Pantone value → convert to HEX** for the project, not the raw sRGB screen rendition.

### Canonical flag palettes (quick reference — verify at project start, specs do change)

| Country | Primary accent (flag colour) | Supporting | Source Pantone |
|---|---|---|---|
| Switzerland | `#DA291C` red | `#FFFFFF` white | Pantone 485 C |
| Germany | `#000000` black + `#DD0000` red + `#FFCE00` gold | — | Pantone Black / 485 / 7405 |
| France | `#002654` blue + `#ED2939` red | `#FFFFFF` | Pantone 282 / 186 |
| UK | `#012169` blue + `#C8102E` red | `#FFFFFF` | Pantone 280 / 200 |
| USA | `#3C3B6E` blue + `#B22234` red | `#FFFFFF` | Pantone 282 / 193 |
| Italy | `#008C45` green + `#CD212A` red | `#F4F5F0` off-white | Pantone 17-6153 / 18-1662 |
| Spain | `#AA151B` red + `#F1BF00` gold | — | Pantone 485 / 7549 |
| Netherlands | `#AE1C28` red + `#21468B` blue | `#FFFFFF` | Pantone 186 / 288 |
| Austria | `#ED2939` red | `#FFFFFF` | Pantone 186 |
| Portugal | `#006600` green + `#FF0000` red | — | Pantone 349 / 485 |
| Ireland | `#169B62` green + `#FF883E` orange | `#FFFFFF` | Pantone 347 / 151 |
| Belgium | `#000000` black + `#FAE042` yellow + `#ED2939` red | — | — |
| Luxembourg | `#00A1DE` blue + `#EA141D` red | `#FFFFFF` | — |
| Japan | `#BC002D` red | `#FFFFFF` | Pantone 186 |
| Singapore | `#EF3340` red | `#FFFFFF` | Pantone Red 032 |
| UAE | `#00732F` green + `#FF0000` red + `#000000` black | `#FFFFFF` | Pantone 349 / 485 |
| Canada | `#FF0000` red | `#FFFFFF` | Pantone 485 |
| Australia | `#012169` blue + `#E4002B` red | `#FFFFFF` | Pantone 280 / 185 |

---

## STEP 2 — Translate flag palette into an interaction-discipline design system

**Flag colours are saturated and attention-commanding.** Used as section backgrounds they look cheap and patriotic-politicized. Used as accent-only on interactive elements they signal geographic heritage without shouting.

### Rules (non-negotiable — BMW-style discipline)

1. **Flag accent is interactive-only.** Buttons, links (hover/active), focus-rings, active-nav, selected-tab, form-validation success, progress indicators. Never as block background, never as decorative fill, never as illustration tint.
2. **Flag accent ≤ 5% of visible pixel area on any screen.** If a screen has more, you are decorating.
3. **The secondary flag colour becomes the deep/hover state.** Example: Switzerland → Swiss red `#DA291C` primary, deep crimson `#A31D14` hover. Germany → red primary, black for hover-on-light and focus-ring.
4. **White from the flag becomes a surface tone.** Pure `#FFFFFF` on cards; warm off-white `#FAFAF7` on page background (distinct from clinical white — softer E-E-A-T signal).
5. **Text is charcoal `#1a1d24`, never pure black and never the flag-dark.** Flag-black (Germany / Belgium / UAE) risks visual collision with interactive accent.
6. **Dark sections use a neutral dark (`#1a1d24` / `#232830`), not a flag colour.** Flag-coloured dark sections look like political posters.
7. **Add one "neutral bridge" token** (warm off-white / parchment / sand) so pages don't oscillate only between flag-red and white — too flat.

### Example: Switzerland DESIGN.md token set

```css
:root {
  /* Swiss flag palette */
  --color-accent: #DA291C;           /* Swiss red, Pantone 485 — primary accent */
  --color-accent-hover: #A31D14;     /* Deep crimson — hover, active */
  --color-accent-focus-ring: rgba(218, 41, 28, 0.30);

  /* Surface tones */
  --color-surface: #FAFAF7;           /* Warm off-white page bg */
  --color-surface-alt: #F3F2ED;       /* Section-alt bg */
  --color-surface-dark: #1a1d24;      /* Dark rhythm section bg */
  --color-card-bg: #FFFFFF;           /* Card surface, pure white */

  /* Text */
  --color-text: #1a1d24;              /* Charcoal body text */
  --color-text-muted: #6b7180;
  --color-on-dark: #F7F8F8;

  /* Borders */
  --color-border: #e6e4dc;            /* Warm-tinted */
  --color-border-strong: #c8c4b8;
}
```

---

## STEP 3 — Country-themed imagery pool

Flag palette answers "where"; imagery answers "how real is this". Stock-style generic "businessman with laptop" imagery kills the geographic signal that the palette just built. Override with a country-themed Pexels / Unsplash / commissioned pool.

### Selection principles (apply in this order)

1. **Architecture before landscape.** Business / financial / legal audiences respond to buildings (registered addresses, old-town façades, banking districts) faster than mountains. Mountains come second.
2. **Landscape that is globally iconic for the country.** Matterhorn / Swiss Alps, Eiffel Tower, Reichstag, Colosseum, Tokyo Tower, etc. — one hero image on the homepage, no more.
3. **Currency / document details** — close-ups of banknotes, passports, seals, stamps. Powerful for legal / formation / visa services.
4. **Urban infrastructure** — canton/city flags, public transit, courts, registry buildings.
5. **Cultural detail** — food, craft, industry — USE SPARINGLY. Chocolate / fondue / watches for Switzerland can feel tacky if front-and-centre; acceptable in deep guides or about-us, never in hero.

### Pexels / Unsplash query templates (country-agnostic — substitute `<country>`)

Copy-paste into `research/image-briefs-v2.md` and substitute:

| Slot type | Query | Aspect |
|---|---|---|
| Home hero — establishing | `<country> skyline dusk financial district` | 16:9 or 21:9 |
| Home hero — architecture | `<country> old town cobblestone facade` | 16:9 |
| Cantonal / regional landing | `<city> lakefront aerial` | 4:3 |
| Services hub | `<country> professional boardroom meeting` | 16:9 (generic fine here) |
| Trust / about | `<country> official registry building` | 3:2 |
| Guides — legal | `<country> passport document close-up` | 16:9 |
| Guides — banking | `<country> franc / euro banknote macro` (or currency of country) | 3:2 |
| Guides — relocation | `<country> family walking neighbourhood` | 16:9 |
| Footer / section break | `<country> landscape alpine lake` (or iconic landscape) | 21:9 letterbox |

### Switzerland-specific pool (worked example for a CH project)

High-trust (architecture / finance / heritage):
- `zurich paradeplatz bank facade`
- `geneva lake jetty quai wilson`
- `zug baarerstrasse modern office`
- `swiss alps matterhorn zermatt sunrise`
- `bern federal palace parliament`
- `swiss franc banknote 200` (close-up, macro)
- `swiss passport document`
- `handelsregister trade register document swiss`
- `swiss mountains train glacier express`

Medium-trust (scenic / lifestyle — use for guides, not hero):
- `swiss village wooden chalet winter`
- `lake lucerne panorama`
- `swiss family hiking alps`
- `geneva international organizations un building`

Low-trust / avoid (cliché / tourist-stereotype):
- `swiss cowbell yodel heidi` → tacky
- `swiss chocolate shop window` → weak for legal/fiduciary
- `cuckoo clock` → not even Swiss, it's German folklore
- `swiss army knife` → stereotype, sits badly on a corporate site

**Discipline:** every thematic image must survive the "would this run in a Swiss bank's annual report?" test. If not, move it to the avoid list.

---

## STEP 4 — Anti-patterns

1. **Flag colour as section background.** Screams patriotic rally. Use as interactive accent only (rule 1 of Step 2).
2. **Two flag colours side-by-side as 50/50 split screen.** Designer shortcut, looks like a political campaign site.
3. **Stock "businessman + flag in window" photo.** Zero information, fake trust. Replace with a real local-architecture shot.
4. **Photo of the national flag itself on the hero.** Heavy-handed, juvenile. Flag should live in the palette, not as wallpaper.
5. **Mixing 3+ national flags on the same site (e.g. "we serve UK+US+CH clients" with three flags).** Use country-neutral palette instead, mention jurisdictions in body copy.
6. **Stereotype imagery in hero** (cowbells, cuckoo clocks, beer steins, pizza). Acceptable deep in guides or about-us, never front-door.
7. **Flag colour used as a card accent-border everywhere.** Over-applied, loses meaning. Reserve for CTA / link / focus-ring / success-state.
8. **Dark sections painted in the flag-dark colour** (flag-red-darker, flag-blue-darker). Looks like a political site. Dark sections stay neutral (`#1a1d24`).

---

## STEP 5 — Integration with other rules

| Other rule | How this one plugs in |
|---|---|
| [RULE-DESIGN-MD](RULE-DESIGN-MD.md) | During **Step 0 — pick inspiration + harvest competitors**, if the project is geo-anchored, ALSO lift flag palette per Step 1 of this rule. DESIGN.md §1 Color Palette lists the flag-derived `--color-accent` explicitly. |
| [RULE-CSS-DESIGN](RULE-CSS-DESIGN.md) | Token syntax for `--color-accent` / `--color-accent-hover` uses flag HEX from the canonical table; document the Pantone source in a comment above the declaration. |
| [RULE-DESIGN-DIVERSITY](RULE-DESIGN-DIVERSITY.md) | Flag palette adds a 3rd synthesis vector — clones can never produce it silently, it has to be an explicit project decision. |
| [RULE-IMAGE-BRIEFS](RULE-IMAGE-BRIEFS.md) | Every `research/image-briefs.md` for a geo-anchored project begins with Step 3 country-themed pool as the first-pass query set. |
| [RULE-IMAGES](RULE-IMAGES.md) | Delivery discipline (AVIF+WebP, lazy, `width`/`height`) unchanged; only the content of images is country-themed. |
| [NEW-SITE-CHECKLIST](NEW-SITE-CHECKLIST.md) | Bootstrap checklist should include a `☐ Project is geo-anchored? → Apply RULE-THEMATIC-DESIGN` decision gate. |

---

## CHECKLIST — per project

- [ ] Is the project geo-anchored (one country / region / jurisdiction)? If no, skip this rule entirely.
- [ ] Flag palette extracted from official Pantone source (not eyedropper from flag PNG).
- [ ] `--color-accent` set to primary flag colour; `--color-accent-hover` set to deeper tonal variation (not literally black / grey).
- [ ] Accent used interactive-only; no block backgrounds painted in flag colour.
- [ ] Country-themed imagery pool drafted in `research/image-briefs.md` (or v2 equivalent), at least 10 queries.
- [ ] Avoid-list documented (cliché / stereotype imagery you will NOT use).
- [ ] DESIGN.md §1 Color Palette preamble states "Accent `#XXXXXX` — flag of <country>, Pantone XYZ, applied per RULE-THEMATIC-DESIGN."
- [ ] No flag-coloured dark section backgrounds.
- [ ] No "businessman + flag in window" / "flag as wallpaper" hero images.
- [ ] Project DESIGN.md references this rule explicitly.

---

*Generalized from a geo-anchored project where the client requested a country flag palette as a trust accelerator. Applies to any project where geographic identity is a core branding element.*
