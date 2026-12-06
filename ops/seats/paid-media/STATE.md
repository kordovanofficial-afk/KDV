# Paid Media STATE (rewrite in place; history goes in LOG.md). Last updated Dec 3 2026.
Source: HANDOVER_2026-12-03_GA4_ORG.md section 3, read back Dec 3 2026. Re-pull from Meta before acting; this is a note, not data.

## Budget map (total Rs 5,000/day)
H1 Mocha 860 | Hats warm 840 | Gloves split 620 (ad set 120256377917770428) | Prospecting 640 | Retarget 640 (campaign 120228534676850428)
Vault lane 500 | Vault stop-digging 500 (120256377708240428) | RT-W 400. Old Test set paused.

## Locks
All ad sets edited Dec 3 -> 72h lock runs to Dec 6. No edits before then.

## Standing rules (these are the ONLY pauses this seat may do alone)
1. Pause gloves lifestyle ad 120256327312140428 at Rs 1,500 spend with 0 orders (was 1,129 on Dec 3).
2. RT-W: pause Dec 6 if no new order.
3. Retarget CPA read Dec 4 (decision input for warm vs cold shift, threshold CPA > 1,400).

## Open question for Founder
CLAUDE.md says pausing is L3 (ask). The Org V2 table says "pause per kill rule" alone. This charter takes the narrow reading:
alone ONLY for the 2 written standing rules above. Confirm or widen.

## Reference IDs (from CLAUDE.md, archived copy docs/archive/CLAUDE_FULL_2026-12-03.md; IDs drift: re-read live)
- Account `995683712074843`. Pixel/dataset `1865080707652548`.
- City keys: Karachi 1800796, Lahore 1807162, Islamabad 1796084, Rawalpindi 1822222, Faisalabad 1784775, Multan 1814658, Sialkot 1827865, Gujranwala 1792796, Hyderabad 1795700. No radius.
- Audiences: LLA 1% `120254216730060428`, LLA 3% `120254216735280428`, Purchasers 180D `120252468019140428`, Delivered SEED `120254215371460428`,
  All Visitors 180D `120252468018150428`, Jacket visitors 30D `120255689014190428`. COD Refusers EXCLUDE `120253660257910428`.
- targeting is a FULL REPLACE (read + merge). After `ads_create_campaign` (sales) non-catalogue: set `{"promoted_object":{}}`.
- Retarget v2 ad `120256265936730428`, clean product set `1166452646327632`. TEST ad set `120256327307520428`. BOF DPA / TOF-J / RT-J / MOF paused per history.
- Shopify-managed Autopilot campaign `120256204494880428` PAUSED Nov 24. Playbook: `ops/ADS_PLAYBOOK_PK.md`, `ops/marketing/ADS_OPERATING_SYSTEM.md`, `ops/marketing/ads/SCALING_PLAYBOOK_2026-12.md`.
