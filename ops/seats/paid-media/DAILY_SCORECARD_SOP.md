# Daily 24h Ad Scorecard (proposed by Founder, Dec 6 2026)

Status: LIVE Dec 6 2026 (Founder approved). Thresholds calibrated on last 30 days (profitable ads = Meta ROAS >= 4.5x, spend >= Rs 600). Re-calibrate monthly.
Lock: 24h after a CUT, 48h after a RAISE (Founder Dec 6).

## Cadence
Every day, one read per ad (not per ad set): last 24h and since-launch side by side. Judge ADS, act on AD SETS.

## Spend gate (never judge below this)
READABLE once 24h spend >= Rs 400 or >= 1,500 impressions. Below that: HOLD, no action.

## Scores (1 point each; green = pass). Two lanes, because warm audiences behave differently.
| # | Check | COLD (TOF / Test) | WARM (retarget / warm) |
|---|---|---|---|
| 1 | Link CTR | >= 1.5% | >= 2.5% |
| 2 | CPC | <= Rs 18 | <= Rs 12 |
| 3 | Landing views / link clicks | >= 85% | >= 85% |
| 4 | ATC / landing views | >= 6% | >= 5% |
| 5 | Cost per IC | <= Rs 550 | <= Rs 330 |
| 6 | CPA (Meta-reported) | <= Rs 770 | <= Rs 770 |
Break-even CPA Rs 770 = avg order value ~Rs 3,450 / 4.5x (Meta-reported break-even ROAS). Real ROAS must stay >= 2.22x.
Source: 30-day medians of profitable ads (Retarget, Clifford hat, bof_clean_v2, W01 Comparison, st_gloves_feel, warm_vault_stopdigging). 1-3 predict hook, 4-5 predict purchase, 6 confirms.

## Daily call
- SCALE: 5-6 green on 2 consecutive days AND >= 1 purchase. Raise ad set +20% max.
- HOLD: 3-4 green, or unreadable. No change.
- CUT: readable AND <= 2 green. Cut ad set budget -30% (never below Meta min ~Rs 495). 
- KILL: second CUT in a row, or readable with CTR < 0.8% and 0 ATC after Rs 600 spend, or 0 ATC after Rs 700 spend. Pause the AD (creatives are immutable).
- Never cut or kill an ad with a purchase at CPA under break-even in the last 24h without a second look.

## Guardrails (unchanged hard rules)
Total Meta spend <= Rs 10,000/day. Read back after every change. Log in SCALING_LOG.md. Only Paid Media writes to Meta.
Raises: max +20% per step. Lock: 24h after a CUT, 48h after a RAISE.

## Calibration findings (Dec 6)
- Comparison (biggest spender, Rs860/day): 30d Meta ROAS 3.02x, CPA Rs1,141 -> BELOW Meta break-even 4.5x. First scorecard run must read its last 7d and decide cut vs hold.
- Warm lane wins: Retarget 7.6x, Clifford hat 10.9x, bof_clean_v2 4.9x.
- Dead on arrival: belt_tenyears (CTR 1.35%, 0 ATC at Rs688), vault_split_comparison (CTR 0.82%).
