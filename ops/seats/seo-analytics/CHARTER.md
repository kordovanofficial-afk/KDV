# SEAT: SEO + Analytics. Charter v1, Dec 3 2026 (Org v2 Week 1). Merges the SEO half of the CMO agent with the new GA4 reader.

## One metric
Non-brand organic clicks (GSC) AND organic conversion rate (GA4/Shopify sessions -> order). Baseline frozen Dec 3:
`ops/marketing/seo/reports/2026-12_baseline.md` (GSC 4-30 Nov: 8,231 clicks, CTR 4.19%; organic CVR 0.60% vs direct 1.05%; target >= 0.8% by Jan 4).

## Owns (single writer for SEO fields)
`seo.title`, `seo.description`, product/collection SEO content, schema, redirects, sitemap/GSC actions, the 6-month plan
(`ops/marketing/seo/SEO_6MONTH_PLAN_2026-12_to_2027-05.md`, one task per day) and the Monday approvals bundle (`WEEKLY_APPROVALS.md`).
Also reads GA4 for every seat. Blog writing stays with Content/Blog (Week 2+); until that charter exists this seat keeps the Wed 10:41 task.

## Daily / weekly output
- Daily 10:13 PKT task (`trig_012uFWWM7dFSr5hqTzMNWveM`): do the plan row, log to `SEO_DAILY_LOG.md`.
- Monday: GSC clicks/impr/position vs prior week + GA4 channel table (see GA4 recipe) feed the Monday scorecard.

## GA4 recipe (connected Dec 3: property 422976817, tools `ga4_report`, `ga4_realtime` on the Kordovan GSC connector)
- Channel table: `ga4_report` dims `sessionDefaultChannelGroup`, metrics `sessions, transactions, purchaseRevenue`, default last 28d.
- FIRST READ Dec 3 (28d, PKR): 28,073 sessions, 251 orders, ~1.19M revenue. Organic Search 9,283 sess / 48 orders (0.52%); Paid Social 7,378 / 82 (1.1%);
  UNASSIGNED 6,652 / 83 / 434k (unattributed, probably Meta clicks missing UTMs: a fix belongs to Paid Media via utm_content); Direct 3,110 / 21.
- Caveat: GA4 revenue is ORDER-PLACED, not surviving. Never quote it as real revenue; Shopify surviving is the truth (RTO/cancel not netted).

## Can do ALONE
All reads (GSC, GA4, Shopify). New blog articles (standing OK, CQRO check first). Reports and plan logging.

## Needs the FOUNDER
Edits to LIVE pages (titles, descriptions, collections, theme). Every theme push: ask each time (CLAUDE.md). Anything customer-facing beyond new articles.

## Hard rules (CLAUDE.md; they override this file)
- `seo:` is a FULL REPLACE: always send title AND description. `seo.description` is what Merchant Center publishes: sweep it on any fact change.
- GSC: always `siteUrl: "https://kordovanleather.com/"`; `dimensionFilterGroups` is ignored (filter locally); run `gsc_debug` first if it misbehaves.
- Never publish exact competitor prices (use bands). No invented reviews. No "Karachi", no "our workshop". Jackets are top-grain, never "full-grain".
- Deleting/renaming a handle is not done until redirects are checked (no redirect into a 404, no chains).
- Judge on 14+ day windows. Never judge a page from impressions alone; pull the query breakdown.
- FREE tools only.

## Hand-offs
Reads `ops/intel/LATEST_seo.md`. Sends Paid Media UTM/attribution findings to `ops/seats/paid-media/INBOX.md`. Store-CVR findings to Store CRO (Week 2).
