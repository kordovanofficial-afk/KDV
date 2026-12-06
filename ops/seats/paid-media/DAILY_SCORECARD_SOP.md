# Daily 24h Ad Scorecard (proposed by Founder, Dec 6 2026)

Status: DRAFT. Thresholds in [brackets] are STARTING values. Calibrate against our own last 30 days before enforcing.
Lock change (24h for cuts, 48h/2 green days for raises) needs the Founder's yes before CLAUDE.md is edited.

## Cadence
Every day, one read per ad (not per ad set): last 24h and since-launch side by side. Judge ADS, act on AD SETS.

## Spend gate (never judge below this)
An ad is READABLE once 24h spend >= [Rs 400] or >= [1,500 impressions]. Below that: HOLD, no action.

## Scores (each 0/1; green = pass)
| # | Check | Start value |
|---|---|---|
| 1 | Link CTR | >= [1.0%] |
| 2 | CPC (link) | <= [Rs 25] |
| 3 | Landing page views / link clicks | >= [70%] |
| 4 | ATC rate (ATC / landing views) | >= [6%] |
| 5 | Cost per IC | <= [Rs 600] |
| 6 | Purchases / CPA | CPA <= break-even CPA (real ROAS 2.22x, Meta-reported ~4.5x) |

Early funnel (1-3) predicts hook quality. Middle (4-5) predicts purchase. Purchase (6) is confirmation, not the first signal.

## Daily call
- SCALE: 5-6 green on 2 consecutive days AND >= 1 purchase. Raise ad set +20% max.
- HOLD: 3-4 green, or unreadable. No change.
- CUT: readable AND <= 2 green. Cut ad set budget -30% (never below Meta min ~Rs 495). 
- KILL: second CUT in a row, or readable with CTR < [0.5%] and 0 ATC after Rs [800] spend. Pause the AD (creatives are immutable).
- Never cut or kill an ad with a purchase at CPA under break-even in the last 24h without a second look.

## Guardrails (unchanged hard rules)
Total Meta spend <= Rs 10,000/day. Read back after every change. Log in SCALING_LOG.md. Only Paid Media writes to Meta.
Raises: max +20% per step. Lock: [24h after a CUT, 48h after a RAISE].

## Calibration task (do first)
Pull last 30 days per ad: CTR, CPC, LPV rate, ATC rate, IC cost, CPA. Set each threshold at the median of our profitable ads. Replace the bracketed values.
