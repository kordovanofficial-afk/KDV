# COD confirmation rule: DRAFT for Founder approval (L2, customer-facing; NOT live)
Drafted Dec 11 2026. Nothing below is applied until the Founder says yes.

## Why (Dec 1-11 data, Shopify)
- Returns/cancellations Rs 207k (vs Rs 99k Nov 1-11): net sales -15% while gross sales +8%.
- About Rs 136k is on four big-ticket items: Cabin Trolley Bag, Clifford Cowboy Hat (Faded Black), Forester duffle, Documate briefcase.
- 7 orders cancelled (about Rs 54k): 2 FRAUD (hats, Rawalpindi/Islamabad, tagged NO WHATSAPP - CALL), 3 INVENTORY, 2 OTHER. No real refunds issued.
- Still open and at risk: Rs 84k (Dec 3), Rs 35k (Dec 1), Rs 20k (Dec 6), plus several Rs 5-11k PENDING COD orders.
- Hat ads report ROAS up to 9.6 but hat orders carry the fake-COD cancellations, so that ROAS is overstated.

## The rule (proposal)
1. Any COD order of Rs 8,000 or more is a HOLD order: tag `COD-HOLD`, do not dispatch.
2. Within 2 hours of order: WhatsApp confirmation (existing flow). Orders tagged NO WHATSAPP get ONE phone call.
3. Confirmed by the customer (reply "YES"/call answered and confirmed) -> release to dispatch.
4. No answer after WhatsApp + call within 24 hours -> offer prepaid (bank/JazzCash/Easypaisa) link; if no response in a further 24 hours -> cancel with reason "unconfirmed" and release stock.
5. Orders of Rs 20,000 or more: confirmation call mandatory, plus ask for a small advance (suggest Rs 1,000-2,000) via prepaid link. The exact advance amount is a Founder decision.
6. Orders under Rs 8,000: unchanged (existing WA flow).
7. Repeat refusers stay excluded on Meta (COD Refusers audience).

## Customer-facing wording (for the confirmation message and a line on large-order checkout; Founder to approve)
WhatsApp: "Assalam o Alaikum, thank you for your Kordovan order [#]. For orders of this size we confirm every order before dispatch. Please reply YES to confirm and we will ship it right away. You can also pay online by bank transfer, JazzCash or Easypaisa."
Checkout note (optional, large orders only): "We confirm larger Cash on Delivery orders by WhatsApp or phone before dispatch."

## Added Dec 11 (Founder: after the Google review from a Faisalabad customer refused COD with an unclear explanation)
Problem: the customer was told "advance payment" with no reason. Fix = say WHY, in one calm line, at three points. Wording is DRAFT (L2), not live. No city names, no promise of COD for any area.
1. Checkout note, ALL orders (short): "Cash on Delivery is confirmed order by order. If we can't offer it for your address or order, we'll tell you why and share an easy prepaid option."
2. Checkout note, large orders (replaces the optional line above): "For larger Cash on Delivery orders we confirm by WhatsApp or phone before dispatch, so your order reaches you safely."
3. WhatsApp when COD is not offered: "Assalam o Alaikum, thank you for your Kordovan order [#]. We couldn't confirm Cash on Delivery for this order, because the courier's cash-on-delivery service is not available for every address and order. To keep your order moving, you can pay online by bank transfer, JazzCash or Easypaisa, and we'll dispatch right away. If you'd like to talk it through, reply here and we'll help."
Rules: the reason is always given; never blame the customer or the courier by name; no discount or compensation offered (Founder-only).
Open check before wording #3 goes live: confirm with Mr. Tahir the real reason COD gets declined (courier serviceability vs our own rule), so the sentence is true.

## Metrics to read on Dec 25
Cancellation value / gross, % of COD orders over Rs 8k confirmed, time-to-confirm, RTO on released orders, any drop in order count (cost of friction).

## Founder decisions needed
- Threshold (Rs 8,000 / Rs 20,000 are proposals), advance amount, and OK to add the checkout note (customer-facing).


## STATUS Dec 11 (Founder): ONLY wording #1 approved and LIVE (kordovan commit c6353f1: sections/cart-drawer.liquid + sections/main-cart.liquid, non-MTO carts). #2 and #3 NOT approved, NOT live. Before-values: ops/seats/store-cro/before/2026-12-11/. Read back on live /cart and homepage: OK. Revert = restore those two files. Watch: cart-to-checkout rate vs prior week.
