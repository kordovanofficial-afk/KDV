# Store CRO STATE. Last updated Dec 3 2026.
- Live theme `165057069296` (= `kordovan` branch root, role MAIN). Sold-out hiding live Nov 21. Cart-drawer add-ons live (`addon_handles` list in `sections/cart-drawer.liquid`).
- Open: MTO cart still SHOWS the COD rate (dead end at payment); 27 of 30 jackets have no real reviews; Clarity snippet pending the Founder's deploy yes.
- Dec 5 plan: jackets CRO teardown (HANDOVER). 14 live orders after drawer add-ons Nov 8-9: avg subtotal ~2,726 vs ~2,050 before.

## 2026-12-27 Delivery-cost line LIVE (Founder yes)
- Deployed snippets/pdp-main.liquid to kordovan (5fa36e4). Live read-back OK on Vault PDP. Not shown on made-to-order. Before-value: ops/seats/store-cro/before/2026-12-26/pdp-main.liquid.
- Revert rule: revert if PDP add-to-cart falls >20% relative over 7 days with no gain in checkout completion. Re-read Jan 2 (Bastion checkout completion baseline 27%, store ~38%).
