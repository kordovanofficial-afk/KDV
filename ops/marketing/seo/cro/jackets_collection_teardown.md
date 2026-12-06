# /collections/mens-leather-jackets CRO teardown (plan row 5, 2026-12-05)

## Data (GA4, 90d to Dec 4; GSC Nov 7-Dec 3)
- Collection landing: mobile 1,880 sessions / 39 add-to-cart / 17 checkouts / 0 purchases / engagement 37.7%. Desktop 519 sessions / 2 ATC / 0 checkouts / 0 purchases / engagement 35.8%. Total 2,399 sessions, ~1.7% add to cart, 0 orders.
- Maverick PDP (mobile) 309 sessions / 8 ATC / 9 checkouts / 0 purchases. Shadow Rider PDP 176 sessions / 14 ATC / 9 checkouts / 1 purchase (so a jacket CAN sell here).
- Compare: Mocha Mate PDP 1,784 sessions -> 32 purchases; gloves 945 -> 19. Jackets leak AFTER people get interested.
- GSC: "leather jacket men" 9,478 impr, pos 7.2, CTR 1.5%; "leather jacket pakistan / in pakistan" ~5,650 impr, pos ~7, CTR 3-4%; "leather jacket price in pakistan" 2,547 impr, pos 4.8, CTR 2.8%. Intent is price + brand-shopping, not ready-to-buy.

## Top 5 blockers and fixes (in order of rupee impact)
1. **Checkout drop-off on a Rs 30K+ made-to-order, paid-online-only piece** (26 checkouts started across collection + Maverick + Shadow Rider PDPs, 1 order). No COD on MTO is a hard rule, so the fix is trust at the payment step, not COD. Fix: reassurance block next to checkout/cart for MTO jackets (pay by card/JazzCash, why paid online, free delivery over PKR 5,500, "about 3 weeks" with reason). Status: PDP 3-step block + WhatsApp measurements link LIVE Dec 4; cart/checkout reassurance NOT done (next).
2. **Collection page bounces (37% engagement)**: 4 in 5 mobile visitors leave without ADDING a jacket. Likely price-shock plus nothing to compare. Fix: sort by best-sellers first, show price + "made to your size" on each card, and cap the grid above the fold to 6 cards on mobile. Status: MTO strip live; card order and price badge not done.
3. **3-week wait reads as a risk, not a feature**. Fix: say "Cut for you" first and the wait second (live on the strip). Test with the jacket ad (st_jacket_cutforyou_v1, read Dec 8).
4. **No proof**: no verified customer photos/reviews on jackets. Rule: nothing invented. Fix: ask Tahir/Ahsan for real jacket customers' own words + photos with consent (via TEAM_HANDOVER); until then show craftsmanship detail photos (stitching, lining, leather) from the product gallery.
5. **Size doubt**: no size help at decision time. Fix: size-chart link + WhatsApp "send chest/shoulder/sleeve" CTA near the add button (WhatsApp link live Dec 4); add a one-line "between sizes? we make it to your measurements" on collection cards.

## Measurement
- Success = jackets collection add-to-cart rate >3% (now 1.7%) and first jacket purchase from cold traffic by Dec 18. Revert any theme change if collection add-to-cart rate falls below 1.5% over 7 days.
- Note GSC traffic here is brand/price research (the "top 10 jacket brands" blog drives 900 sessions at ~0 ATC); don't judge the collection page on that blog traffic.
