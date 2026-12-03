# Ops STATE. Last updated Dec 3 2026. Reference IDs from CLAUDE.md (archived copy); re-verify live.
- Kapso project KDV `97175b54-a67b-46d9-83c2-54852a0afa16`, phone_number_id `1352393681300763`. Allowlist: Founder 923005555968, Tahir 923002042352, Ahsan 923042528729.
- Front-desk Worker `kordovan-whatsapp-desk` (desk-1.0, `tools/whatsapp-desk/`): instant acks, store sales applied, `STOCK x` lookups.
- PostEx Sync Worker `kordovan-postex-sync` v5.4-wa-complete (`tools/postex-worker/worker.js`). Deploy = Founder pastes into Cloudflare (send as .txt). Verify `/health` + `workers_get_worker_code` diff.
- WhatsApp bridge v1.2 on Oracle VM (`~/wa-bridge`, pm2, Baileys 7).
- Open with team (HANDOVER Dec 3): Tahir = sourcing file, hat restock 114, unfulfilled orders. Ahsan = 5 photos, daily STORE SALES message.
- 7 live products with no images (shoot list `downloads/Kordovan_Photo_Shoot_List_Nov8.xlsx`). Gift sets DISCONTINUED (draft).
- Mocha Mate: restock ordered; do NOT throttle ads for low stock unless Founder says so.
