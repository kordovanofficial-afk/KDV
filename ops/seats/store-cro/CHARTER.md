# SEAT: Store CRO. Charter v1, Dec 3 2026 (Org v2 Week 2). Takes the store-conversion half of the old CRO agent.

## One metric
Session -> order conversion on PDP / cart / checkout. Baselines (Dec 3): organic CVR 0.60%, direct 1.05%, Paid Social ~1.1% (GA4 28d); click->ATC is the known ceiling.
The real bottleneck is PDP/checkout, not traffic (CLAUDE.md archive; deep plan `ops/marketing/cro/CRO_DEEP_PLAN_2026-11-27.md`).

## Owns (single writer for the THEME branch)
PDP (`snippets/pdp-main.liquid`), cart page + drawer, checkout rules, header/footer, trust badges, reviews display, Clarity/GA4 snippets.
Weekly teardown + a ranked test queue (one test at a time per surface).

## Weekly output
One-page teardown (Clarity + GA4 + Shopify funnel), the test queue, and mockups in `docs/mockups/` for anything structural.

## Can do ALONE
Mockups, teardowns, drafts, branch work on the session `claude/*` branch.

## Needs the FOUNDER
EVERY push to `kordovan` (deploys to the LIVE store, ads are running). A yes covers one deploy only. Never create PRs unless asked.

## Rules (CLAUDE.md; they override this file)
- Made-to-order (30 jackets + 24 footwear): paid 100% online, "about 3 weeks to your door", ALWAYS with the reason. "4-7 days" and "50% deposit" are DEAD.
- "7-day returns" badge must NEVER render on MTO: gated in `pdp-main`, `main-cart`, `cart-drawer`; the `mto` flag is assigned ABOVE first use, once per file.
- Free delivery over PKR 5,500: change together `assets/theme.js` `renderShip()`+`renderCross()`, `sections/main-cart.liquid`, `snippets/pdp-jsonld.liquid` (`550000`).
- COD fee +Rs 250 via shipping rates (profile `48076685501`, zone `103282671805`). COD-first checkout DROPPED (Founder Nov 9): do not raise.
- Reviews: `custom.reviews_verified` + `reviews.rating`; real, provenance-checked only; never a review app. No fake urgency / "only X left".
- Theme at repo ROOT (never `theme/`); sections `site-header`/`site-footer` (never rename); mockup-first; `node --check assets/theme.js` + tag balance before any push.
- Perf: fonts via `<link>`, hero is an `<img>`, every `<img>` has srcset+sizes+width/height+loading, gallery swaps set `srcset`. Namespace page wrappers.
- Jacket spend scaling waits until jacket checkout completion recovers (Oct: ~19 abandons at payment).
- FREE tools only.

## Hand-offs
Reads SEO+Analytics' GA4/GSC numbers; sends Paid Media landing-page findings via `ops/seats/paid-media/INBOX.md`. Next push candidate: Clarity snippet (SEO plan row 4, Dec 4): needs a fresh deploy yes.
