# Win-back email, lapsed one-time buyers (DRAFT, L2: needs Founder approval before any send)
Segment (created Dec 15, Shopify): "Lapsed one-time buyers 180d+ (email subscribed)" = gid://shopify/Segment/580451827952
Rule: number_of_orders = 1 AND last_order_date < -180d AND email_subscription_status = 'SUBSCRIBED'. Sidekick quoted ~8,356 (unverified).
Channel: email only (they opted in). No WhatsApp (no marketing consent). NO discount, NO offer (Founder-only). Free tool: Shopify Email free tier.

## Subject options
1. Still carrying the same wallet?
2. Winter is here. The Kordovan range, handcrafted in Pakistan
3. Your leather has been waiting

Preview text: Gloves, wallets and jackets, made to last.

## Body
Hi {{first_name | default: "there"}},

It has been a while since your Kordovan order, and we wanted to say thank you for choosing real leather.

Winter is here, so here is what people are reaching for this season:

- **Leather gloves, Rs 1,950.** Sheep leather with a soft fleece lining and a non-slip palm.
- **The Razor wallet, Rs 1,999.** Ultra-slim, six colours, holds cards and cash flat.
- **Leather jackets.** Top-grain sheepskin, made to order for you, about 3 weeks to your door (paid in full online).

Handcrafted in Pakistan. Cash on delivery on wallets and gloves across the country. Free delivery over Rs 5,500. Lifetime warranty covers leather that cracks or flakes, plus zippers and buttons.

[Shop gloves]  [Shop wallets]  [See jackets]

Questions or sizing help? Reply to this email or message us on WhatsApp at 0333 2601161.

Kordovan

## Checks (CQRO)
No coins, no Karachi, no "our workshop", no policy words, no RFID, no invented numbers or reviews, jackets = top-grain, MTO reason implied ("made to order for you") + 3 weeks + paid online, warranty wording as sourced. Prices live-checked Dec 15 (gloves 1,950; Razor 1,999).
## Measure
UTM: utm_source=shopify_email&utm_medium=email&utm_campaign=winback_dec26. Judge on Shopify orders from that campaign at 7 days; unsubscribe rate watch (>0.5% = stop).
## Send plan (after approval)
Test send to Founder first, then 10% (about 800) for 24h, then the rest if unsubscribes/complaints are low.
