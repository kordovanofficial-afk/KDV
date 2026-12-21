
## 2026-12-17 check (scheduled reminder, 06:30Z)
- Shopify orders Dec 14 to Dec 17 (26): none carry utm_campaign=winback_dec26 (campaigns seen: tof_test_dec26, warm_202612, vault_dec26, bof_retarget). So no attributed win-back orders yet.
- Cannot see whether the 10% batch was sent or its Shopify Email stats (no API access). Asking the Founder: did the 10% batch go out, and when? Please send delivered / open / click / unsubscribe from Shopify Email > the campaign.
- Rule: unsubscribes under 0.5% and no complaints = propose the remaining ~90%; otherwise stop. Founder approves the send; I never send to customers.

## 2026-12-17 (evening PKT): Founder reports the win-back email is SENT (built with Sidekick in Shopify Messaging)
- Unknown: audience size (10% sample vs full 8,356) and whether prices/links were checked. Asked Founder.
- Check in 24h: delivered / open / click / unsubscribe from Messaging > Email; Shopify orders with utm_campaign=winback_dec26.
- Rule: unsubscribes < 0.5% and no complaints = propose rest; otherwise stop.

## 2026-12-17 evening: Founder update
- Sent to the WHOLE segment (not a 10% sample): about 94% delivered-to, ~6% invalid/wrong addresses (about 8,356 x 0.94 = ~7,850). Open rate low in the first hours (normal).
- The staged-test safeguard was skipped, so judge it on the full send: unsubscribes < 0.5% and no spam complaints = fine; otherwise no further sends to this segment.
- Watch tomorrow: orders with utm_campaign=winback_dec26, site sessions from Email (GA4), COD voids (more order volume = more Tahir/ops load), unsubscribes.
- Founder will report stats tomorrow; 24h reminder trigger trig_01SmtG7HR5UznwV2d5piPunA fires Dec 18 12:26Z.

## 2026-12-18 17:27 PKT 24h read (reminder trigger)
Shopify orders since Dec 17 10:00 PKT with utm_campaign=winback_dec26: 0 (none of the 14 non-cancelled orders carries it). GA4 Dec 17-18: Email channel 52 sessions, 0 transactions (the send lands in Email/Unassigned; 52 sessions on ~7,850 recipients = early, low). Messaging > Email stats (delivered/open/click/unsub) NOT yet received: asked Founder. Unsub <0.5% rule cannot be judged until he sends the numbers. No decision to re-mail the segment.

## 2026-12-18 Founder stats (Shopify Email report screenshot, ~24-30h after send)
Sent 7,596 | delivery 94% | bounce 6.6% | open 13% (939 opens) | click rate 0.5% (53 unique clicks) | unsubscribe 0.3% | spam 0% | sessions 55 | orders 0 | sales Rs 0. Smart delivery skipped 5 of 7,626.
Rule check: unsub 0.3% < 0.5% PASS, spam 0% PASS. Deliverability caution: bounce 6.6% is high (old list); do not re-mail the segment; Shopify suppresses bounced addresses.
Read: low open on a cold 180d+ list is normal; 0 orders after ~1 day, buyers often come 2-4 days later. Re-read orders tagged winback_dec26 + GA4 Email on Dec 21. If still 0 orders by Dec 21: no repeat to this segment; next test = smaller warm segment (180d-365d, opened/clicked before) with a new subject, not the full cold list.

## Re-read Dec 21 2026 (Founder yes Dec 18; window Dec 17-21)
- Shopify orders by utm_source/medium Dec 17-21: facebook/meta paid_social 15, ig 1, facebook paid 1, no UTM 16. NONE from email or utm_campaign=winback_dec26 = 0 orders, Rs 0.
- GA4 Email channel: campaign winback_dec26 = 39 sessions, 0 add-to-carts, 0 transactions; Shopify Email "Still carrying the same wallet?" = 26 sessions, 0 ATC, 0 transactions. Total ~65 email sessions, 0 carts. ("Pick up where you left off" 25 sessions is the cart-recovery flow, 0 ATC.)
- COD voids from win-back: none (no orders to void).
- Rule applied: still 0 orders = NO repeat to the cold segment.
- Proposal (Founder decides, nothing sent): smaller warm test, customers who bought 180-365 days ago, new subject that names a reason to open (not "Still carrying the same wallet?"), one send, read after 5 days. No discount or offer unless the Founder approves one. Next re-read 5 days after any send.
