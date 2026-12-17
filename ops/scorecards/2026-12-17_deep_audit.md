# KORDOVAN deep brand audit, 2026-12-17 (L0 analysis, no live changes)
Sources: Shopify orders Dec 1-17 (169 orders), GA4 Dec 1-16, GSC Nov 19-Dec 16, Meta MTD reads (Dec 17), Instagram last 12 posts. Numbers marked ~ are estimates.

## 1. Scoreboard (Dec 1-17)
- Orders: 169 placed. 15 voided COD (8.9%), 5 expired card checkouts. ~149 real orders = ~8.8/day.
- GA4 Dec 1-16: ~17,400 sessions, 167 purchases, ~Rs 684k reported revenue (~Rs 42.8k/day), AOV ~Rs 4,100, CVR ~0.96%.
- Meta spend recent ~Rs 6-7k/day (cap 10k). Blended revenue/spend ~6-7x (estimate; Meta alone over-reports ~2x).
- Payment mix: ~85% COD, ~13% card. Cancel rate is entirely COD.

## 2. Channels (GA4, sessions / purchases / revenue / CVR)
- Organic Search 5,636 / 26 / 182.5k / 0.46%  -> biggest traffic, weakest conversion. Traffic is informational (jacket collection, "top 10" blogs).
- Paid Social 4,677 / 54 / 180.3k / 1.15%.
- Unassigned 3,945 / 62 / 208.1k / 1.6% -> attribution gap (missing UTMs/ref). Real source of ~37% of purchases is unknown.
- Direct 2,287 / 16 / 59.5k. Organic Social 410 / 5 / 43.1k. AI assistants 385 / 4 / 10.7k (ChatGPT orders exist: KDV#23280, #23382). Email 8 sessions / 0.

## 3. Products
- Gloves are the engine: roughly 55-60% of orders (Rs 2,200, Rs 2,450 with COD fee). Several multi-glove baskets. Low-ticket, winter-seasonal: revenue risk when winter ends.
- Wallets steady second: Vault (Rs 3,450-3,700), Mocha Mate, Bastion, Saffiano, Plain Bifold, Sheppard/Midtown Lite (Rs 1,749-1,999). Razor ~4 orders, 0 from Razor ads at scale.
- Hats: Clifford Rs 10,500-10,750 sells but 3 of 6 orders voided/pending (COD risk on high ticket). Crushable 4 orders, 2 voided.
- Large one-offs: Forester x2 (Rs 69,000 card; Rs 61,250), Cabin trolley Rs 84,250, Documate Rs 35,450, plus Rs 21,200 4-wallet order today. ~Rs 270k of the period = 5 orders. High-ticket bags convert organically with zero ad spend: real opportunity.
- Jackets: collection has 1,960 GSC clicks but ~0 jacket orders in 17 days (only an expired Rs 25,900 card order). Biggest leak.

## 4. Ads (Meta, MTD, Meta-reported)
- Winners: gloves_feel (Rs 10.8k / 26 purch, Shopify CPA ~Rs 850), gloves_gift (Rs 8.4k / 12), warm_clifford (Rs 6.5k / 8), warm_vault (Rs 4.5k / 6).
- Retarget bof_clean_v2 Rs 10.9k / 19, frequency 3.4: fatigued, needs fresh creative (founder L3).
- Razor: ~Rs 12k spent, ~2 Meta sales; all Razor ads now paused (a8 paused today).
- Gloves feel +20% done today (lock to Dec 19).
- Risk: ~65% of ad-attributed orders are gloves at Rs 2.2k; margin per order small, CPA Rs 700-850 eats most of it. Break-even real ROAS 2.22x.

## 5. SEO
- GSC (28d): jackets collection 1,960 clicks / 92.6k impr / CTR 2.1% / pos 6.7 -> CTR is the lever (title/meta tests, rich snippets). Home 1,107 (10.4% CTR). Wallets collection 939 / 3.3%. Top-10 jacket brands blog 697 clicks. Gloves collection 511 / 12.9%.
- Brand + blog engine live: 2 new articles this week (wallet Dec 15, biker/bomber/cafe racer Dec 17). Core Web Vitals lab: LCP ~1.1s, CLS ~0, but page weight 2.4-3.8 MB.
- Gap: high impressions on jacket queries, almost no conversion: jackets are made-to-order, ~3 weeks, 100% prepaid, which kills impulse buyers. Test: clearer PDP reason + WhatsApp CTA + a "ready stock" jacket line if any.

## 6. Socials (Instagram @kordovan.leather, last 12 posts, Nov 25-Dec 16)
- Cadence good (near daily). Engagement near zero: likes 0-8, comments 0-4 per post. Reels 6-8 likes. Video/reel performance not better than images.
- Content is mostly informational/brand story. No real customer content, no faces, no UGC.
- Price mismatch to verify: Dec 10 gloves caption says Rs 1,950 and Nov 25 Mocha Mate caption says Rs 3,200, while checkout shows Rs 2,200 (+250 COD) and Rs 3,450. Stale prices in captions = trust risk.
- Organic social drives 5 purchases / 43k (a few large orders). Real value is retargeting pool, not reach.

## 7. Ops / CX
- Fulfilment is mostly FULFILLED fast. Stuck/unfulfilled: #23364 (paid card Rs 3,450), #23368, #23374 (Clifford Rs 10,500), #23398, #23400, #23401, #23402 (today).
- Voids: 15 COD cancels (customer/phone confirmation). 5 abandoned card checkouts, incl. a Rs 25,900 jacket.
- Stock: gloves counts just corrected from Tahir's count; Brown S now 6, hats low.
- Win-back email: unknown whether 10% batch went out; no winback_dec26 orders visible.

## 8. Root problems
1. Revenue concentrated in one low-ticket seasonal product (gloves) and one ad lane.
2. High-intent organic traffic (jackets, wallets) converts at 0.46%: the site is not closing it.
3. 37% of purchases are unattributed, so scaling decisions rely on partial data.
4. COD void rate ~9% plus unconfirmed high-ticket COD.
5. Social content gets no engagement; brand proof (real customers, real reviews with provenance) is missing.

## 9. 30-day action plan (impact order)
1. Fix organic conversion: A/B title/meta on jackets & wallets collections; add trust strip + Lifetime warranty + delivery on PDP/collection (store CRO, standing authority 3). Impact: +0.2pt CVR on ~5.6k sessions = ~+11 orders/mo organic.
2. Jackets: reason-first MTO block + WhatsApp/size-help CTA above fold; capture expired checkouts (abandoned checkout email, free native Shopify). Impact: recover 1-2 jackets/mo = Rs 25-50k.
3. Gloves scale carefully: keep gloves_feel (lock to Dec 19), then raise only if Shopify CPA <= Rs 800 on 3+ orders; build a bundle (2 gloves + wallet) to lift AOV above Rs 5,500 free-delivery threshold.
4. Fresh Retarget creative (L3 ask) to replace fatigued bof_clean_v2.
5. Attribution: enforce UTMs on every ad and email link; audit "Unassigned" traffic in GA4.
6. COD: phone/WhatsApp confirmation before dispatch on COD orders above Rs 5,000 (Ops).
7. Instagram: real hands/real customer content (Ahsan shoot list), correct stale prices in captions, ask for customer content with provenance (no incentives).
8. Winter-fade hedge: push high-ticket bags and wallets in organic/AI/search content; plan spring lane (belts, bags) now.

## 10. Needs Founder yes
- Fresh Retarget creative (L3).
- Win-back email status (sent? stats?).
- Whether to apply the CRO changes in item 1-2 under standing authority (will log before-values).
- Verify caption prices (gloves Rs 1,950, Mocha Mate Rs 3,200) are old or an error.
- Stuck orders #23364, #23368, #23374 and today's four.


## CORRECTION (Dec 17, later)
The gloves PRODUCT price is Rs 1,950. Rs 2,200 = Rs 1,950 + Rs 250 standard delivery (COD total shipping Rs 500). The 'caption price mismatch' (Rs 1,950) in this audit was wrong: the Instagram caption price is correct. Retarget v3 ad was launched with 'Rs 2,200' in the image, caught and paused; rebuilt images say Rs 1,950.
