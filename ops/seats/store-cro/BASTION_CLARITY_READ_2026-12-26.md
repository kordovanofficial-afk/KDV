# Bastion PDP: Clarity read (Dec 24-26, last 3 days, by URL) + checkout notes
Source: Clarity Data Export (pull.sh), project zjmokg1zfq. Clarity sees ~10% of sessions; checkout (Shopify hosted) is NOT tracked.
| Metric | Bastion PDP (58 URLs, ~63 sessions) | Other wallets (Vault/Mocha/Plain/Luke) |
|---|---|---|
| Dead / rage / error clicks | 0% | dead 3.3%, rage 0% |
| Quick-back (leave fast) | 4.8% | 13.3% |
| Script errors | 9.5% of sessions | 5.0% |
| Avg scroll depth | 23% | 21% |
| Active time / total | 16.6s / 45s | 27.0s / 51.6s |
Read: page works (no frustration, few bounces) but visitors scroll only ~23% down and interact less, so anything below the buy buttons is rarely seen. Delivery cost is not on the PDP at all; it first appears in checkout (Rs 250 online / Rs 500 COD under Rs 5,500).
GA4 (all traffic, Dec 19-26): Bastion 22 checkouts -> 6 purchases (27%) vs other wallets 31-35%, store ~38%.
Draft (NOT deployed): snippets/pdp-main.liquid, one line under the buy buttons on non-MTO products. Before-value: before/2026-12-26/pdp-main.liquid.
Revert rule: revert if PDP add-to-cart rate falls >20% relative over 7 days with no gain in checkout completion. Re-read Jan 2.
Open: script errors on Bastion PDP 9.5% (check which script); Founder OK needed for deploy to kordovan.
