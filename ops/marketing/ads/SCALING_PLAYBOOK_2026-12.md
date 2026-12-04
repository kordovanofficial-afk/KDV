# Scaling playbook — lowest spend, scale on proof (Founder Nov 28; Alex lens)
Principle: money only moves toward ads that PROVE themselves on Shopify-confirmed orders that survive COD. No indicator, no scaling. Budget moves first FROM losers TO winners (total unchanged); the TOTAL rises only after a green week.

## The 5 indicators (every read, per AD by utm_content)
1. Shopify orders by utm_content (Meta over-reports ~2.05x; never use Meta's purchases to scale).
2. CPA = spend / Shopify orders vs the product CEILING (DEC_2026_STRUCTURE_ALEX.md sec.6; Mocha 1,460, belt 1,700, hats ~1,800 provisional, gloves 1,000, catalogue mix ~1,500).
3. COD refusal / cancel rate of that ad's orders vs account average.
4. Spend vs ceiling (confidence): <1x = no verdict; 1x-1.5x = watch; >=1.5x = verdict.
5. Frequency + CTR trend (fatigue) and sellable stock.

## Decision table (checked every 3 days; judged on rolling 7 days unless noted)
| State | Rule | Action |
|---|---|---|
| Kill | spend >=1.5x ceiling and 0 Shopify orders; OR CPA >1.3x ceiling after >=2 orders and >=2x ceiling spend; OR refusal >1.5x account avg on >=4 orders; OR sellable stock <=3 | PAUSE the AD (never the ad set before listing every ad in it) |
| Fatigue | frequency >3 cold / >6 warm AND CTR down >=30% vs week 1 | new creative, same hook; keep ad running until replacement has data |
| Hold | spend <1x ceiling with no order; or CPA within 1.0-1.3x ceiling | change nothing; max 1 change per ad set per 72h |
| Descale | CPA 1.0-1.3x ceiling for 3 straight reads | budget -20% |
| VERTICAL scale | CPA <=0.8x ceiling, >=3 Shopify orders, refusal <= account avg, stock ok, ad set has had no edit for 72h | budget +20% (never more; never duplicate) |
| HORIZONTAL scale | vertical stalls (CPA >ceiling after two +20% steps) or frequency climbing | in order: (a) new creative variant of the winner into the SAME ad set; (b) same ad to a new audience (LLA 3%); (c) same angle on the next product (attitude angle test); (d) new placement set only after 4-core data |
| Graduate | test ad: >=2 Shopify orders at <=ceiling and refusal <= avg | joins Prospecting; test slot takes next challenger |
| Funding | any winner needs money | take it from killed/descaled ads first |

## Total budget ladder
- Dec starts at 5,000/day. Total rises only if the week's blended Shopify CPA <=1,400 AND refusal <= avg AND no stock red: **+25% of total per week, max +1,250/day per step (Founder yes Nov 29; was +10%/+500 which would take 17 weeks to reach 25k)**. Each step is spread as +20%/72h on the best-CPA ad set(s). Two red weeks in a row: -10%. Each step also measures cost-per-click elasticity for the simulation (ops/marketing/ads/simulation/).
- Learning protection: Meta's 50/week math says we are over-split (0.5 ad sets supportable at 5,000/day), so: no new ad set unless it replaces one; test = one ad per cell, 2 cells max, one product.
- Scale per product as ceilings allow: Mocha first (proven), hats (stock-gated), belt/gloves only after Prospecting data.

## Guards
Never touch H1 Mocha, Retarget v2, RT-W unless a Kill or stock rule fires. No pauses by ad-SET average (Nov 8 lesson). Every action logged in ALEX_BRIEFING.md + `ops/marketing/ads/SCALING_LOG.md` with before/after values and read-back. No fake urgency copy. Read Meta budgets back after every change; total must equal the cap.

## Addendum Nov 29 (Founder Q: placements + the 50/week problem; Alex lens)
**Placements:** 4 core (FB Feed, FB Reels, IG Feed, IG Reels) on NEW/changed ad sets only; = 89.8% of spend, 95.1% of Meta purchases (Nov 1-27). Best placement differs per ad (H1 = FB Reels, Clifford = IG Reels, chai dhaba = FB Feed, carousel = IG Feed) so we do NOT narrow to one placement. Proven ad sets untouched (placement edit resets learning). H1 watch: FB Reels orders cancel 33% (7/21) and IG Reels is weak for H1: read via utm_term={{placement}} in the Dec 7 read before any change.
**50/week math (Meta-reported counts, which run ~2x Shopify):** H1 ~3 Meta purchases/day = ~21/week at 1,860/day (Meta CPA ~550). 50/week at that CPA = ~3,900/day for ONE ad set. At 5,000/day we can feed about ONE ad set to 50/week, not six. Meta's tool text says "do not infer a fixed learning-exit threshold"; sources agree profitable ad sets run Learning Limited. So the gate for scaling is Shopify CPA vs ceiling, not the learning label.
**Ways to reach volume (ranked):** (1) concentrate money in fewer ad sets (Meta, Loomer); (2) graduate winners into one cold "engine" ad set rather than new sets; (3) TEST ONLY in Prospecting: optimise for Initiate Checkout until ~50/week, judged on cost per Shopify order (counter-evidence: Lebesgue says it hurts purchase quality; never on H1/Retarget); (4) raise total only on green weeks.
**Ladder:** Rs 5,000 (Dec): engine H1 1,860, Prospecting 640, Hats 700, Retarget 800, RT-W 500, Test 500. Green week -> +20%/72h on the best-CPA ad set. ~Rs 8-10k/day: ONE Advantage+ cold campaign (3-4 proven creatives) + ONE warm campaign + ABO test campaign (5-10%). Migrate by NEW campaign, never flip an existing one between ABO/CBO.

## FOUNDER RULE (Dec 4): Prospecting TEST lane = one ad per ad set, Rs 500/day each
1. Every new image/creative in Prospecting testing gets its OWN ad set at Rs 500/day (own audience settings = current Prospecting, 9 cities, COD Refusers excluded). No stacking ads in one ad set.
2. Winner (real Shopify CPA at or under the product ceiling) graduates to a scaling campaign with its own budget. Loser is paused.
3. Every time a test ad is closed, Claude researches and delivers ONE new angle (same or different product) as a ready prompt within 24h, so the test slate is never empty. Grounded in Ads Library + our winners (comparison hook first).
4. Goal of the lane: feed the bottom funnel and lower blended CAC.
Guardrails (Claude's reading, Alex lens): (a) Rs 500/day for 2 days = Rs 1,000, which is under the ceiling (~1,500), so 2 days can NOT prove a winner. Kill rule stays: spend >= 1.5x product ceiling with 0 Shopify orders (about 3 days at Rs 500). Early read at day 2 is for obvious duds only (no clicks / CTR far below account). (b) Each launch still gets a Founder yes (L3 spend). (c) Budget math: Rs 5,000/day total, so concurrent tests are capped by what is freed; today 1 slot (Prospecting's idle 640). (d) Per-ad CPAs are upper bounds (half of orders lack UTM).
