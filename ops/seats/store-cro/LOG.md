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

## Dec 6 2026: mobile collection fixes (Founder screenshot) - LIVE on kordovan (b9e5b6d, 18e8e3b, 10c3455)
- assets/home.css: closed .cart-drawer box-shadow leaked a dark band on the right edge of every phone page. Shadow now only when .is-open.
- assets/home.css (max-width:560px): "Choose Options"/"Quick Add" sits BELOW the photo (was covering the jacket). Desktop hover overlay unchanged.
- sections/main-collection.liquid: intro = first two sentences (was truncatewords:40, cut mid-sentence). Jackets MTO sentence now only in the 3 trust boxes below.
- Before-value = previous commit of each file. Read-back done on live mobile view. Revert if CVR on collection pages drops.
- Dec 6 (later) LIVE b060459: jackets collection on phones = products first. Intro 1 sentence (rest hidden <=560px), breadcrumb/eyebrow hidden, MTO 3 boxes -> one slim line "Cut to your size after you order - about 3 weeks to your door" that opens to the same 3 explanations (reason kept). Desktop unchanged. First jacket now ~360px from top (was ~800+). Revert = previous commit of the two files. Read CVR/ATC on collection page in GA4 by Dec 13.
- Dec 6 (later) LIVE bf7ab3a: premium product cards (all grids using snippets/card-product): "Name" + small descriptor instead of cut-off title, no frame border + warm gradient, whole-rupee price (Rs.25,600), phone button = slim outlined pill below photo. Before-value = prior commit of assets/home.css + snippets/card-product.liquid. Note: ★ stars on cards come from product.metafields.reviews.rating (pre-existing); confirm those metafields are all real before relying on them.
- Dec 6 (later) LIVE 99b56df + 71ccbea: journey pass. (a) MTO tag on jacket cards "Made to your size - about 3 weeks"; (b) announcement bar on jackets collection no longer says COD nationwide; (c) footer had ZERO side padding on every page (fixed); (d) PDP badge says "Made to order" not "In stock" on MTO; (e) ATC button no longer wraps, whole-rupee price; (f) home bestsellers + PDP related cards use name/descriptor style; (g) hardcoded five stars on home bestsellers now only where reviews.rating exists; (h) brand story copy no longer says "we work ... by hand" (supplier rule). OPEN: Belts/Shoes category tiles have no image; thank-you page not audited (checkout is Shopify-hosted); WhatsApp float overlaps CTAs on tracking/hero. Image prompts: ops/marketing/site/IMAGE_PROMPTS_2026-12-06.md
- Dec 6 (later) LIVE 5c88b69: Founder images wired. kdv-404-cart.png -> 404 page + empty cart; kdv-made-to-size_jpg.png -> PDP (jackets only, 150px strip above the 3 steps); kdv-jackets-banner-wide.png -> jackets collection hero on DESKTOP only (phones stay products-first). kdv-jackets-banner-portrait.png, kdv-order-confirmed.png, kdv-tile-belts.png uploaded but NOT used yet (see notes). CORRECTION: my earlier "Belts/Shoes tiles have no image" was a lazy-load screenshot artifact; the live tiles are fine. kdv-tile-shoes was never uploaded.
- CORRECTION (Founder, Dec 6): the jackets banner photo (kdv-jackets-banner-wide/portrait) shows our real Vanguard jacket, not a generic one. Earlier note calling it "AI-made generic, close to Nightfall" was wrong. Banner stays.
- Dec 8 LIVE 1f56c03 (kordovan, Founder yes on "2 and 3"): (2) cart + cart drawer paid-online line now gives the reason ("because it is cut for you alone"; PDP and collection already had it). (3) jackets collection page: WhatsApp "send your chest and shoulder" line under the made-to-order strip. Only these 3 files merged onto kordovan; the session branch also holds an unrelated "Lifetime warranty." addition on the collection strip that is NOT on kordovan (left alone). Before-values: ops/seats/store-cro/before/2026-12-08/. Read-back: collection page live shows the WhatsApp line; cart text only renders with a made-to-order item in the cart (not read live). Re-read Dec 13: collection add-to-cart rate (1.7% now; revert if <1.5% over 7 days).
- Dec 8 LIVE (Founder yes): removed the sentence "Rated 4.7 stars by 6 verified buyers" (black) and "Rated 4.8 stars by 10 verified buyers" (brown) from the glove descriptions; read back OK. Before-values in gloves_rating_lines.txt. STILL LIVE: the `custom.reviews_verified` metafield on both men's gloves feeds the visible star/review block and AggregateRating JSON-LD (4.67 from 6, 4.8 from 10) with named reviews. Not touched: removing it deletes data, Founder-only. Asked Founder.
- Dec 8 LIVE (Founder yes): deleted custom.reviews_verified on both men's gloves (black 7471350087920, brown 7471350350064). Live read-back: no AggregateRating, no named reviews, no 'Rated x stars' text on either PDP. Before-value: ops/seats/store-cro/before/2026-12-08/gloves_reviews_verified_metafield.json. Watch: gloves ATC/CVR over 7 days (gloves are a top ad lane); revert only with provenance for those reviews.
