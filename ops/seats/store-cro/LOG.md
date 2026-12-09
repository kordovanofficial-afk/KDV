# Store CRO LOG (append only)
- 2026-12-03 seat created (Org v2 Week 2).

## Dec 4 2026: jackets trust draft (on branch claude/hopeful-mccarthy-grntwn, NOT deployed to `kordovan`)
Why: jackets collection ~1,270 sessions / 0 orders in 2 weeks (ops/intel/2026-12-04_growth_study.md).
Changes (3 files, +36 lines, additive only):
- `snippets/pdp-main.liquid`: for MTO pieces, a 3-step "what happens after you pay" block; for jackets only, a prefilled WhatsApp "send your measurements" button. Inside the existing `{%- if mto -%}` branch, so non-MTO PDPs are untouched.
- `sections/main-collection.liquid`: 3-fact strip under the hero on collections whose handle contains "jacket" (not on tag-filtered URLs).
- `assets/home.css`: styles for the above (appended).
Rules checked: no reviews/counts/guarantees added; every fact already on the PDP (about 3 weeks, paid online WITH the reason, cut for one customer, lifetime warranty, free delivery over 5,500); no COD promise; no "our workshop" (says "skilled leather artisans in Pakistan"); no Karachi.
Not verified: no local Shopify renderer here. Liquid tags are balanced; the available linter cannot parse Shopify tags (same errors on HEAD). Verify after deploy: load a jacket PDP + /collections/mens-leather-jackets on mobile, then read back.
Before-value: files at HEAD of this branch before this commit (git history is the before-file).
Needs: Founder deploy yes (one deploy), CQRO check.

## Dec 4 2026: DEPLOYED jackets trust (commit 659d79e on `kordovan`, Founder yes "deploy it", CQRO checked)
- Live read-back: jacket PDP shows kv-mto-steps + kv-mto-fit; /collections/mens-leather-jackets shows kv-coll__mto; Mocha PDP untouched.
- Dropped "Lifetime warranty" from my new collection strip (CQRO: per-jacket warranty UNVERIFIED, JC-11). The existing PDP badge is unchanged.
- Removed the unsourced "winter is our busiest season and the bench is full" from the PDP accordion (theme). The same phrase is ALSO in all 30 jackets' product descriptionHtml (data, not theme). Sweep needs a Founder yes (L2 bulk write, before-value file first).

## 2026-12-04 - Jacket description sweep (Founder: "yes, sweep the 30 jacket descriptions")
- Removed the unsourced capacity claim "winter is our busiest season and the bench is full, so " from `descriptionHtml` of all 30 active jackets. Sentence now reads "...we would rather quote you honestly than promise a date we can't hold."
- Only descriptionHtml changed (no seo, no metafields; shadow-rider reviews_verified untouched). 2 batches x 15 `productUpdate`, 0 userErrors.
- Before/after files: `ops/marketing/seo/jackets_bench_sweep_2026-12-04/before.json` and `after.json`.
- Read-back: 4 products (rebel, maverick, durham, shadow-rider) read from Shopify show the new text; live Maverick PDP has 0 matches for "bench is full". Shopify text search still lists 14 handles for the phrase = stale search index, not content (direct reads are clean).
- Revert: write `before.json` descriptionHtml back via productUpdate.

## 2026-12-06 Jacket PDP size-confidence block LIVE (Founder yes Dec 6; kordovan commit 498e382)
File: snippets/pdp-main.liquid only (+ id="size-guide" on the size guide section). Before-value: ops/seats/store-cro/before/pdp-main.liquid.before_2026-12-06_size-block. Live read-back OK on The Iconic PDP (block + anchor present); gloves PDP unchanged. Watch: jacket add-to-cart rate and jackets checkouts vs baseline (26 checkouts / 1 order Nov 28-Dec 5). Re-read Dec 13; revert (restore before file, push kordovan) if add-to-cart or conversion is worse.

## 2026-12-09 — Warranty wording (Founder-approved scope)
- Replaced vague "repair or replace if it fails because of how it was made" and "no questions asked" with the sourced scope: genuine leather cracking/flaking, zippers/buttons/fittings covered; cuts, tears, burns, rough use/neglect not covered; claim by WhatsApp photos.
- Files (LIVE, kordovan): snippets/pdp-main.liquid (badge, accordion, guarantee section), snippets/our-story.liquid. Before-values: before/2026-12-09d/. Read-back OK on a jacket PDP + About page; "no questions asked" gone from PDP.
- Not changed: short badges ("Lifetime warranty") in cart/drawer/SEO; returns.liquid pillar (already says manufacturing defect).
- Watch: vegan/faux items (e.g. Diva vegan bag) must not show "genuine leather does not crack" wording; check if any such PDP is live.

## 2026-12-09 — Vegan/faux audit + warranty gate
- Audit of all ~170 active products (custom.material): 3 non-genuine live: The Diva Tote | Vegan, The Vibe LITE | Vegan, A4 Handle Folio | Bali (faux/vegan). Urban Rider jacket has a faux collar (already worded "plush collar").
- Fix (LIVE): snippets/pdp-main.liquid gates the new warranty wording on material containing "vegan"/"faux"; those 3 PDPs show the plain manufacturing-defect line. Before-value: before/2026-12-09d/pdp-main.liquid.v2. Read-back: 3 vegan PDPs OK, jacket PDP unchanged.
- OPEN (Founder): do the 3 vegan items keep "Lifetime warranty" badge? Scope Founder gave covers real leather cracking/flaking only. Badges (lines ~163/266, cart, drawer, JSON-LD) untouched.
