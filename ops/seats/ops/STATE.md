# Ops STATE. Last updated Dec 3 2026. Reference IDs from CLAUDE.md (archived copy); re-verify live.
- Kapso project KDV `97175b54-a67b-46d9-83c2-54852a0afa16`, phone_number_id `1352393681300763`. Allowlist: Founder 923005555968, Tahir 923002042352, Ahsan 923042528729.
- Front-desk Worker `kordovan-whatsapp-desk` (desk-1.0, `tools/whatsapp-desk/`): instant acks, store sales applied, `STOCK x` lookups.
- PostEx Sync Worker `kordovan-postex-sync` v5.4-wa-complete (`tools/postex-worker/worker.js`). Deploy = Founder pastes into Cloudflare (send as .txt). Verify `/health` + `workers_get_worker_code` diff.
- WhatsApp bridge v1.2 on Oracle VM (`~/wa-bridge`, pm2, Baileys 7).
- Open with team (HANDOVER Dec 3): Tahir = sourcing file, hat restock 114, unfulfilled orders. Ahsan = 5 photos, daily STORE SALES message.
- 7 live products with no images (shoot list `downloads/Kordovan_Photo_Shoot_List_Nov8.xlsx`). Gift sets DISCONTINUED (draft).
- Mocha Mate: restock ordered; do NOT throttle ads for low stock unless Founder says so.

## 2026-12-18 FINDING: WhatsApp CONFIRM replies not being recorded since ~Dec 1 (Founder asked if automation works)
Existing automation (tools/postex-worker + tools/wa-bridge on store phone) sends "Reply CONFIRM to lock your order or CANCEL" and tags orders "WA SENT"; a customer CONFIRM should add "WA CONFIRMED". Shopify check Dec 18: every order since Dec 1 has WA SENT (outbound tags OK), but the LAST order with WA CONFIRMED is KDV#23233 (Nov 30 22:43Z). Zero of ~180 Dec orders confirmed. Likely the inbound path (bridge -> worker) broke around Dec 1 (or replies not parsed). Cannot be verified from this container (bridge runs on Oracle VM / store phone). Also: dispatch is not gated on WA CONFIRMED (orders ship without it), so even a working reply path only helps if Tahir holds COD orders >= Rs 8,000 until confirmed (see COD_CONFIRMATION_RULE_DRAFT_2026-12-11.md).
Founder/Ahsan check: bridge /status page (bookmark from setup) says connected?; on VM `pm2 list` and `pm2 logs wa-bridge --lines 30`; store phone WhatsApp > Linked devices. My manual-message draft was withdrawn (duplicated the automation).
Dec 18 19:00 PKT bridge /status (Founder screenshot): WhatsApp connected, queue 0, 99 sent / 0 failed since restart, uptime 167h, last sent 7367798259952:placed 14:33Z, "Last reply in" = none, "Last message seen (any address)" = none, last error none. => outbound healthy; inbound handler has seen ZERO text messages in 7 days. Cause candidates (server.js messages.upsert): (a) env WORKER_INBOUND empty (handler returns silently), (b) Baileys 7 rc14 not delivering 'notify' events. Test: Founder texts the store number from his own phone; refresh /status; if still none, run on VM `pm2 env wa-bridge | grep WORKER_INBOUND` + `pm2 logs wa-bridge --lines 30`; fallback = unlink device + relink at /qr?k=<same key>. Needs VM/store phone access (Ahsan/Founder), not possible from this container.

## 2026-12-27 COD HOLD RULE (Founder yes)
COD orders of Rs 8,000+ are held (no dispatch) until the customer confirms on WhatsApp/call. No answer in 24h = cancel as "unconfirmed". Basis: Dec cancels, 9 orders Rs 146,850 = 56% of cancelled value. Data: downloads/cancelled_orders_dec_2026.csv.
Also: tag returned parcels "RTO" not "Fraud"; stock count hats/Mocha Mate/Rigor Lite. Re-read Jan 15 (cancel rate on Rs 8,000+ orders).

## 2026-12-27 Direct line to Tahir and Ahsan (Founder ask)
- Channel: WhatsApp Business via Kapso, number +1 202-474-5597 (phone_number_id 1352393681300763). Both already have chat history with it (Tahir = contact "Bronco" +92 300 2042352; Ahsan +92 304 2528729).
- Limit: free-form text only inside 24h of THEIR last message (Tahir last Dec 15, Ahsan last Dec 25: both closed). Outside the window only an approved template works.
- Template submitted Dec 27: team_update_kordovan (UTILITY, 1 variable), id 30056450280616217, status PENDING Meta review. Once APPROVED, send_whatsapp_message with the template reaches either of them any time. Utility template sends carry a small Meta per-message fee; Founder to confirm he accepts it.
- Every message sent to them is logged in ops/operations/TEAM_HANDOVER.md (not hidden from the Founder).
