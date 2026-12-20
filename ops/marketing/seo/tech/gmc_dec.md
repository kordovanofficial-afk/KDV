# Merchant Center health read, SEO row 20 (2026-12-20) - L0, read only
Limit: no Merchant Center API tool is connected, so disapprovals and price-mismatch flags cannot be read directly. This is a Shopify-side read of the first 100 active products (more than 100 active; second page not read).

Findings (Shopify side):
- Missing featured image: 0 of 100 (the "5 no-photo products" in the plan are not in this page; check the remaining active products or drafts).
- seo.description present on all 100, no policy words, no Karachi, no coins seen.
- Negative inventory on 6 active products: Extendable Travel Laptop Bag (-1), Executive Briefcase (-1), Shelby & Thomas wallet (-1), Imperial Reversible Belt (-3), Imperial Keychain (-3), Black Stripe Cowboy Hat (-4). Stock counts below zero can confuse Merchant Center availability; fix needs Tahir's stock count (already requested), not a guess.
- MTO jackets and shoes show totalInventory 0 as expected; confirm they stay "in stock/preorder" via continue-selling, not "out of stock", in the feed.
- Price check: Mocha Mate seo.description says Rs 3,200 while the live checkout price was noted earlier as Rs 3,450 (open item; confirm which is correct before any price-mismatch can be fixed; price is Founder's call).
- The Casual Belt seo.description says "single strip of full-grain hide" (belt, not jacket, so hard rule not breached; keep unless the supplier says otherwise).

Founder action: open Merchant Center > Products > Diagnostics and send a screenshot of the disapproved/limited list, so I can fix by item. Number to watch: free-listing clicks.
