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

## Dec 8 (late): duplicate-line test, drawer footer fix, MTO size gate (live, commit ede4541)
- Test (Playwright, mobile): add-to-cart creates NO duplicate lines (single click, double click, quick add, sticky button). The 2-3 identical lines in orders KDV#23095/23238/23235 etc. are not a button bug; likely two colours/sizes or staff edits (see CRO audit sec. 14).
- BUG 1 (live until now): after an AJAX add of an MTO piece the cart drawer footer still said "Cash on delivery available", "7-day returns" and showed the COD icon, while checkout offers card/JazzCash only. Footer was server-rendered once at page load. Fix: assets/theme.js CartDrawer.syncFooter re-fetches /?sections=cart-drawer after every render and swaps .cd__fine/.cd__trust/.cd__pay.
- BUG 2: Add to Cart on a MTO jacket with no size tapped silently added size S (chest 36-38). Fix: snippets/pdp-main.liquid sets data-require-size on MTO products with a Size option; AddToCart.submit scrolls to the size selector with "Please choose your size first. Each piece is cut to the size you pick." ?variant= links count as chosen.
- CQRO: APPROVED both (note: confirm source of "Lifetime warranty" wording; it is live pre-existing text).
- Read-back live: jacket plain Add -> cart empty + warning; size M -> added, drawer shows paid online + Lifetime warranty; wallet and gloves unchanged (COD + 7-day returns, no gate).
- Before-values: ops/seats/store-cro/before/2026-12-08b/ (theme.js, pdp-main.liquid). Revert = restore those two files on kordovan.
- Watch: jackets PDP ATC rate and checkout-to-order (baseline 1 order from 26 checkouts, 90d; Maverick ATC 2.4%). Revert the size gate if jackets ATC falls below 1.5% over 7 days (Dec 15); keep the drawer fix regardless (it removes a false promise).
- Not fixed, flagged: cart-page announcement bar still reads "COD nationwide" while an MTO piece is in cart (bar text comes from section settings); price shown as "Rs.25,600.00" in the sticky bar vs "PKR 25,600" in the drawer; 24 collection images without alt (alt text must respect policy words).

## Dec 8 (night): cart-page top banner (live, commit 725e02a)
- Bug: cart page with a made-to-order jacket showed "CASH ON DELIVERY NATIONWIDE" in the top bar above a card/JazzCash-only cart.
- Fix: sections/site-header.liquid sets announce_mto on the cart template when any cart item is MTO (same test as cart-drawer.liquid). Existing wording "Made to order · paid online"; no new copy. CQRO APPROVED (note: bar wording omits the reason; the cart lines already carry it; add the reason on the next copy pass).
- Read-back live: empty cart and wallet-only cart keep "Cash on delivery nationwide"; jacket+wallet cart shows "Made to order · paid online"; home page unchanged.
- Before-value: ops/seats/store-cro/before/2026-12-08c/site-header.liquid. Revert = restore that file on kordovan.
- Deliberately left: home/collection pages still say COD nationwide when the cart has an MTO piece (a wallet shopper may still want COD for a separate order).

## 2026-12-09 jackets "Why this jacket is paid online" block (LIVE, kordovan 4c25659)
Founder yes Dec 9. snippets/pdp-main.liquid only, jackets with made_to_order=true, above Add to Cart. CQRO RETURNED one phrase -> fixed ("Top-grain sheepskin as standard", because PDPs offer cow hide as an option) + gated on made_to_order. Warranty line left out (source unconfirmed). Before-value: before/2026-12-09/pdp-main.liquid. Live read-back OK on the Rebel cafe racer PDP. Watch: jackets collection ATC (1.7% now, target >3%); revert if <1.5% over 7 days (Dec 16).

## 2026-12-09 jackets collection WhatsApp line: already live, nothing to build
Founder asked to build it. It has been live since Dec 8 (kordovan 1f56c03, sections/main-collection.liquid, "Not sure of your size? WhatsApp us your chest and shoulder"). Read back on /collections/mens-leather-jackets: present. Session branch copy had a stray unsourced "Lifetime warranty" in the collection strip; resynced that file to kordovan (no warranty). Watch: collection add-to-cart rate (1.7% now, target >3%; revert both jacket blocks if <1.5% over 7 days, Dec 16).

## 2026-12-09 Blog entry points: homepage "Kordovan Journal" + footer "Guides" column (LIVE, kordovan)
Founder ask: visitors had no way into the blog. New sections/home-journal.liquid (5 hand-picked guides: jacket price [featured], gloves, wallet price, real vs fake, jacket size; title/image read live from the articles; skipped if an article is missing), placed after Shop by Category in templates/index.json; footer gets a 5th "Guides" column (5 direct links + "All guides" -> /blogs/news), grid in assets/home.css. Lessons: Liquid article.handle is "blog/handle"; first push rendered an empty grid for ~10 minutes (fixed in 3 follow-up pushes, header-only section showed briefly). Before-values: before/2026-12-09b/. Read-back: desktop + mobile screenshots OK, all 6 links 200.
Watch: sessions to /blogs/* from the homepage (GA4), blog-to-product clicks, homepage CVR vs last 7 days; revert (remove "journal" from index.json order/sections) if homepage CVR drops. Not done: header nav "Guides" item (ask), guide->product module inside articles (needs Founder yes to edit old posts), a real guides hub page (/blogs/news only lists news-blog posts).

## 2026-12-09 "Guides" in the top menu (LIVE, kordovan)
Founder yes. sections/site-header.liquid: "Guides" -> /blogs/news between Winter and Sale, desktop nav and mobile menu. First push made the 8-item nav wrap "New Arrivals" onto two lines between 1001 and 1280px; fixed with a tighter-spacing rule in assets/home.css (nowrap, smaller gap). Read-back: desktop 1366/1100/1024 and mobile menu screenshots OK. Before-value: before/2026-12-09b/site-header.liquid. Watch: GA4 sessions to /blogs/*, homepage CVR; revert = delete the two Guides lines.

## 2026-12-09 Guides hub page /pages/guides (LIVE)
Founder yes. New page (Shopify page "Leather Guides", handle guides, id 166100730096, SEO title/description set) rendered by snippets/guides-hub.liquid via a 'guides' case in sections/main-page.liquid. Lists every article of the jackets, wallets, news, bags, shoes and handbags blogs (19 today, newest first, grouped, "sale" blog excluded; branded text tile when an article has no photo); new articles appear automatically. Menu "Guides", footer "All guides" and the homepage Journal link now point here. Read-back: 200, 19 cards / 4 sections on desktop and mobile (mobile = 2 across, swipe chips). Known nit: on phones the date sits on its own line with a leading dot. Watch: GA4 views of /pages/guides and clicks into articles; revert = remove the 'guides' case and repoint the 3 links to /blogs/news. Before-values: before/2026-12-09b/ (main-page, site-footer.v1, home-journal.v1).

## 2026-12-09 — Article CTA block (SEO deep dive fix)
- Finding: top-10-leather-jacket-brands article = 833 GA4 sessions, 0 transactions; no sales path beyond a footer line.
- Fix (LIVE, kordovan): `sections/main-article.liquid` adds a "Shop jackets / wallets" CTA under every article in blogs `jackets` and `wallets`. Before-value: `before/2026-12-09c/main-article.liquid`.
- Read-back: CTA present on jackets + wallets guides, absent on news blog. Revert if jackets-guide -> collection clicks stay flat by Dec 16.

## 2026-12-10 URGENT: Checkout button hidden in mobile cart drawer (iOS Safari)
- Cause: `.cart-drawer` used `height:100vh`; on iPhone Safari 100vh includes the area behind the bottom toolbar, so the footer (Checkout) sat under it. MTO carts have the longest footer, so jackets were hit hardest.
- Fix LIVE (commit 4ef2eb4 on kordovan): `height:100dvh; max-height:100dvh`, footer `padding-bottom: calc(18px + env(safe-area-inset-bottom))` in assets/home.css.
- Before-value: ops/seats/store-cro/before/2026-12-10b/home.css
- Verified: iPhone 13 emulation, reacher in cart: drawer 664px in 664px viewport, Checkout button bottom 580px (visible).
- TODO: Founder real-device test; read jacket add-to-cart -> checkout rate, revert check Dec 16.

## 2026-12-10 Corporate gifting page BUILT (noindex, unlinked, awaiting Founder OK)
- Live at /pages/corporate-gifting (Shopify page 166103679216). Theme files pushed to kordovan: snippets/corporate-gifting.liquid, sections/main-page.liquid (case 'corporate-gifting'), layout/theme.liquid (noindex line for this handle), 5 assets/corporate-gifting-*.webp.
- Before-values: ops/seats/store-cro/before/2026-12-10c/. CQRO: approved after fixes (unsourced mug claim, "companies across Pakistan", wedding favours removed).
- Images: Founder's 5 generated pictures. 104 (real bank logos on cards) and 105 (brand text misspelt KORBOVAN) were CROPPED to exclude those areas; ask Founder for clean regenerations later.
- GO-LIVE steps (after Founder OK): remove noindex line in layout/theme.liquid; add footer/nav link; 301 /pages/corporate -> /pages/corporate-gifting (old page promises 10-20% discounts and 20-unit minimum, conflicts with MOQ 50); add link to outreach signature.
- Form = native Shopify contact form -> shop email admin@kordovanleather.com (tag corporate-gifting).
