# PLAN: Be #1 on Google for leather jackets in Pakistan (Founder, Dec 9 2026)
Owner: SEO + Analytics seat. Executor: scheduled task "Jackets #1 Pakistan" `trig_01Jk6yUS4uuhQCjkTN54iLCK` (Mon + Thu 12:23 PKT, runs in this session so it has GSC + Shopify) + the existing 10:13 daily SEO and 10:41 blog tasks (which must prefer this plan's rows).
Rules: CLAUDE.md hard rules apply (free only; no Karachi in new copy; supplier-made wording; no fake reviews; Meta policy words; jackets are top-grain; lifetime warranty scope; before-value + CQRO + read-back + log). Founder input = zero unless the item is on the FOUNDER-ONLY list (prices, discounts, spend, refunds, MTO terms, fake claims).

## 1. Scoreboard (baseline GSC Nov 11–Dec 8, Pakistan queries)
Core 12 queries (position now → target):
| Query | Impr | Clicks | Pos now | Target |
|---|---|---|---|---|
| leather jacket pakistan | 3,208 | 87 | 7.3 | 1-3 |
| leather jackets in pakistan | 2,625 | 93 | 6.8 | 1-3 |
| leather jacket price in pakistan | 3,012 | 82 | 4.6 | 1-2 |
| leather jackets pakistan | 1,099 | 44 | 8.1 | 1-3 |
| leather jacket men pakistan | 770 | 39 | 5.3 | 1-3 |
| original leather jacket price in pakistan | 1,003 | 31 | 4.3 | 1-2 |
| genuine leather jacket pakistan | 453 | 27 | 5.4 | 1-3 |
| black leather jacket pakistan | 604 | 21 | 4.6 | 1-3 |
| best leather jackets in pakistan | 601 | 19 | 7.6 | top 3 |
| leather jacket brands in pakistan | 149 | 7 | 5.8 | top 3 |
| biker jacket pakistan | 334 | 7 | 3.6 | 1 |
| jackets for men in pakistan | 2,047 | 12 | 6.7 | top 5 (broad, lower priority) |
Already #1: "kordovan leather jacket". "top 10 leather jacket brands in pakistan" sits at 2.7 (listicle intent).
**Goals:** 30 days (Jan 8): avg position of the core 11 (excl. broad) <= 5.0. 60 days (Feb 8): <= 3.5. 90 days (Mar 9): #1 on >=5 of the 11, top 3 on all; non-brand jacket clicks 2x baseline (~1,900/28d to ~3,800/28d). Honest note: aggregators (ProPakistani lists, Daraz, Hub, Gul Ahmed) hold some of these slots; "#1 on the brand-owned result" for each query is the fallback KPI.
Tracking: `ops/seats/seo-analytics/RANK_TRACKER.md` updated every Monday from `gsc_query` (28d windows, `siteUrl` https://kordovanleather.com/, filter locally).

## 2. Diagnosis (why we are 5-8, not 1-3)
1. **Authority:** competitors in Pakistan are big retail domains and press listicles. We have few Pakistani referring domains. Links are the biggest gap. (Their DA is not ours to match on global terms; local relevance wins.)
2. **Wrong page ranking:** broad queries ("jackets for men in pakistan") land on a single PDP (Spy, 13K impr at 0.36% CTR) instead of the collection. Dilutes signals and loses clicks.
3. **CTR below position norms:** at position 4-7 we expect 4-7% CTR; we get 1.7-2.7% on the collection. No review stars in the snippet (no verified reviews yet).
4. **Engagement:** jackets collection has high bounce/low checkout (see conversion plan). Weak engagement hurts rankings over time.
5. **What is NOT the problem:** on-page depth (collection has 2,000 words, FAQ and CollectionPage schema), indexing (key URLs indexed), titles (price-in-title done Nov 13; read Dec 11).

## 3. Workstreams (priority order)
### A. Authority: Pakistan-relevant links (biggest lever; weekly)
- Targets: (1) ProPakistani "10 best leather jackets brands" list + similar listicles (Mendeez, other PK fashion/lifestyle blogs) = request inclusion/update; (2) Pakistani fashion, men's lifestyle, business and craft blogs; (3) free directories (Pakistan brand/ecommerce listings, Bing Places, Yelp-type); (4) PR: "made-to-measure leather jackets handcrafted in Pakistan" story, pitched to ~10 PK publications; (5) forum/Q&A presence (Quora, Reddit r/pakistan, Facebook groups) with genuine answers linking to the price/size guides (nofollow, but traffic + entity signals).
- **Link magnets** (we publish, they cite): "Leather Jacket Price in Pakistan 2026" (live), "Leather Jacket Size Guide" (live), "Real vs Fake Leather" (live), plus NEW: "Pakistan Leather Jacket Price Index 2026" (bands only, no competitor exact prices), "How to measure for a leather jacket (printable chart)".
- Execution: agent researches targets and writes ready-to-send emails/forms into `ops/marketing/seo/outreach/` and `downloads/`; human sends = team (see TEAM_HANDOVER), NOT Founder. Log each in `BACKLINK_LOG.md`. Target: 8 new relevant referring domains/month. Never buy links.
### B. Page consolidation + internal linking (week 1-2, no external dependency)
- Make `/collections/mens-leather-jackets` the single target for broad queries: every jacket PDP gets a visible "All men's leather jackets" breadcrumb/link; every guide links to it with varied anchors ("leather jackets in Pakistan", "men's leather jackets", price); home page, menu and footer already link.
- Sibling collections (biker, bomber, cafe racer, black, brown, women's) cross-link from the hub with descriptive anchors; ensure each ranks for its own type query (biker 3.6 already).
- Check Spy/Alison/Iconic PDP titles are PDP-intent ("The Spy brown bomber jacket price") not broad.
### C. CTR + SERP features (ongoing)
- Read Dec 11 price-title test; roll winners to the sibling collections. A/B one change per page per 14 days (judge on 14+ day windows).
- FAQPage + Product + BreadcrumbList schema validated on jacket collection and top PDPs; Merchant Center free listings healthy.
- Review stars: ONLY from real, sourced reviews (provenance rule). Ask delivered jacket buyers by WhatsApp (team), no incentives; publish via the verified-reviews metafield when received.
### D. Local + brand entity
- Google Business Profile (verified): weekly post, jacket photos, product list, Q&A, services; real reviews only.
- Keep brand search growing (ads/Instagram); "kordovan leather jacket" stays #1.
### E. Content that supports the head terms (blog engine, 1 article / 2 days)
- Queue jacket-first (before wallets): sheepskin vs cowhide in Pakistan, leather jacket care in Pakistani winters, how to style (biker/bomber/cafe racer), "best leather jacket colours", gift guide, Lahore/Islamabad winter guide (NOT Karachi). Each links to the collection + 2 PDPs. Refresh the top-10 jackets and price articles monthly (dateModified + facts).
### F. Technical hygiene (weekly, 15 min)
- Index status of all jacket URLs (`gsc_inspect_url` sample), new 404s, sitemap fetched, PageSpeed (free API) on the collection and two PDPs, LCP < 2.5s on mobile, no CLS from the new CTA/Journal blocks.
### G. Conversion guard (so rankings pay)
- Keep Store CRO jacket plan running (ATC 1.7% to >3%); engagement and sales feed back into rankings.

## 4. Cadence for the executor (each Mon + Thu run)
1. Pull GSC for the core 12 (28d); Monday: write the weekly row in RANK_TRACKER.md; flag any query losing >1 position.
2. Do the next UNDONE item in section 5 (one meaningful action, not a report).
3. Log in `ops/seats/seo-analytics/LOG.md` + `SEO_DAILY_LOG.md`; update STATE.md "next 3 actions".
4. Anything a human must do: write the ready-to-send file in `downloads/` + one line in `ops/operations/TEAM_HANDOVER.md`.
5. Decision rules: no change if a test <14 days old; if avg position of the core set is not better by >=1.0 after 4 weeks, double-down on workstream A and re-diagnose; revert any change that drops a core query by >2 positions.
6. Founder gets ONE line in the Monday scorecard (core avg position, clicks, links won). Ask only for FOUNDER-ONLY items.

## 5. Task list (check off in STATE.md; dates are targets)
- [x] Dec 10: create RANK_TRACKER.md with baseline above
- [x] Dec 10-12: PDP-to-collection breadcrumb/link + anchor-text audit of all guides (done Dec 10: no change needed, see SEO_DAILY_LOG)
- [x] Dec 11: read price-title CTR test; roll winner to siblings (done in SEO_DAILY_LOG row 11)
- [x] Dec 12-15: link-target research (5 confirmed, honest), pitch drafted for team: downloads/Jackets_Link_Targets_Dec14.md
- [~] Dec 15 (pack ready Dec 14, team to send, not confirmed sent): pitch to ProPakistani-style listicles for inclusion/update
- [x] Dec 16 (pack ready Dec 28, team to post): GBP post + product list refresh; request real reviews (team) after next 5 deliveries
- [x] Dec 18: Price Index 2026 article + chart (link magnet) (brief done Dec 24; publish pending)
- [x] Dec 21: schema validation pass on jacket collection/top PDPs (schema valid; see log). PageSpeed lab test still not run (no free API access from here)
- [ ] Jan 8: 30-day review vs goals; adjust
- [ ] Jan 15-Feb 8: second wave of outreach; refresh top-10 + price articles; Ramadan jackets angle
- [ ] Feb 8 and Mar 9: 60/90-day reviews

## 6. Out of scope for now (Founder Dec 9)
International SEO/shipping (revisit after Pakistan #1). Competitor deep dive: `ops/intel/competitors/THEJACKETMAKER_DEEP_DIVE_2026-12-09.md`.
