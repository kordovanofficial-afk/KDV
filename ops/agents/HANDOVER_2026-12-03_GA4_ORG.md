# Handover Dec 3 2026 (paste into a fresh session)
Read CLAUDE.md first. Branch: claude/hopeful-mccarthy-grntwn. Founder = Asad. Work in baby steps: ONE instruction at a time (Founder asked).

## 1. GA4 connection (do this first)
- GA4 property: kordovanleather.com, ID 422976817 (live, ~25 active users). Account 298681879.
- Cloudflare Worker `kdv-seo-mcp` (connector "Kordovan GSC") was upgraded to v1.1-ga4 (code in tools/gsc-mcp-worker/worker.js, copy downloads/kdv-seo-mcp_worker_v1.1-ga4.txt). Founder DEPLOYED it, added variable GA4_PROPERTY_ID=422976817, refreshed the connector. gsc_debug showed token_test OK and ga4_property_id set.
- Worker service account = kdv-gsc@kordovan-seo.iam.gserviceaccount.com. Founder added it as Viewer in GA4 Property access management. Analytics Data API is Enabled in project kordovan-seo.
- New tools: ga4_report, ga4_realtime. The old session could not load them (tool list fixed at start). NEXT STEP: call ga4_report (last 28d by sessionDefaultChannelGroup; sessions, transactions, purchaseRevenue) and ga4_realtime. If it errors, read the message (403 = service account not Viewer on the property; API error = check the Analytics Data API). Then report to Founder in plain words and log in ops/agents/ALEX_BRIEFING.md. If the tools are still missing: ToolSearch "ga4"; tell the Founder the connector must be reconnected.

## 2. Org v2 proposal (waiting on Founder yes; NO agent files or schedules changed)
File: ops/agents/ORG_V2_PROPOSAL_2026-12-03.md. 9 desks (Paid Media, Creative, SEO+GSC, Content/Blog, Store CRO, Finance, Ops, Analytics+Market Intel, CQRO), one metric and one folder ops/seats/<seat>/ each, Market Intel daily task, CLAUDE.md slimmed to <80 lines, Monday scorecard. Week 1 = charters for Paid Media, Creative, SEO/Analytics + Market Intel task; once GA4 works the Analytics seat reads it. The `alex` agent type is NOT registered: use the Alex lens inline from .claude/agents/alex.md ([Alex lens] verdict). Founder has asked for the plan but not yet said "start Week 1".

## 3. Ads (Rs 5,000/day, read back Dec 3)
H1 Mocha 860 · Hats warm 840 · Gloves split 620 (new ad set 120256377917770428) · Prospecting 640 · Retarget 640 (campaign 120228534676850428) · Vault lane 500 · Vault stop-digging 500 (120256377708240428) · RT-W 400. Old Test set paused. All ad sets edited Dec 3 so the 72h lock runs to Dec 6. Daily monitor trig_01U3DPy6Fet1FxzGYzKhYUHG 13:17 PKT; brief trig_012Jpn5Q21CnXm1sG8nrsb6p Dec 4 08:00. Dec 3 13:18 read: report only, details in ops/marketing/ads/SCALING_LOG.md. Standing: pause gloves lifestyle ad 120256327312140428 at Rs 1,500 spend / 0 orders (now 1,129); RT-W pause Dec 6 if no new order; Retarget CPA read Dec 4.

## 4. Other dated items
Dec 4 SEO plan row 4 (Clarity via theme snippet; theme push needs a fresh deploy yes). Dec 5 team check-in + jackets CRO teardown. Dec 7 weekly read. Dec 9 blog. Open with team: Tahir (sourcing file, hat restock 114, unfulfilled orders), Ahsan (5 photos, daily STORE SALES).
