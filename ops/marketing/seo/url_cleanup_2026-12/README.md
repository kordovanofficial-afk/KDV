# Product URL cleanup — APPROVED by Founder Nov 22 2026, RUN on Wed Dec 2 (after the Blessed Friday revert)
30 products (kodo-vertical-2-0 dropped from the Nov 21 list: it is already clean). Map: `handle_map.json` (old → new).
Method: `productUpdate(product:{id, handle:NEW, redirectNewHandle:true})` → Shopify creates a 301 from the old URL
(query strings / utm kept). ≤29 aliases per call.
Pre-checks on the day: (1) each NEW handle is free (`productByHandle`), (2) theme has no hard-coded old handles
(checked Nov 22 on origin/kordovan: none), (3) BF revert finished.
After: read back handles + `urlRedirects(query:"path:/products/OLD")` for each; Merchant Center + Meta catalogue
pick up the new URLs on the next feed sync. Revert = productUpdate back to OLD handle (redirect auto-handled).

## RESULT Dec 2 2026 (daily SEO task row 2, run ~10:20 PKT)
29 of 29 renamed (the 30th, kodo-vertical-2-0, was already clean). Pre-checks: all new handles free, old handles matched live, no hard-coded old handles in theme code (only docs/ops files mention them). productUpdate with redirectNewHandle: 0 errors. Read-back: all 29 old paths have a 301 to the new path (urlRedirects). Revert = productUpdate back to the OLD handle from handle_map.json. Duplicate scheduled run (trig_01BHowarp4eTeyw9xZduj96h, 11:17 PKT) deleted so it does not run twice.
Watch: the live Clifford Faded Black hat ad links the OLD URL (copy-of-kordovans-premium-leather-western-cowboy-hat-rustic-maroon); it now 301s to /products/clifford-cowboy-hat-faded-black with utm kept. Check its click-to-order rate in the Dec 4 monitor; if it dips, point the ad link to the new URL (new creative per the immutable rule). Merchant Center/Meta catalogue pick up new URLs on next feed sync.
