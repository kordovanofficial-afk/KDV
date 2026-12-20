# BLOG PLAYBOOK (Founder Dec 3: one blog every TWO days, content is king). The daily 10:41 PKT task follows this file.
Goal: be findable for EVERYTHING people search about leather in Pakistan, and earn links. Honest framing: SEO compounds over 3-12 months; keep ads running until
organic revenue proves it can carry the business. Never trade quality for volume: Google demotes scaled thin content, one weak article costs more than it earns.

## The alternating cycle (ONE daily task, state lives in BLOG_QUEUE.md)
- Look at BLOG_QUEUE.md `## READY BRIEF`. If it holds a brief -> **PUBLISH DAY** (steps P1-P8). If empty -> **IDEATION DAY** (steps I1-I7). So every 2 days = 1 new article.
- Never do both in one run. Never publish without a READY brief. If a run fails, the next run resumes from the same state.

## IDEATION DAY (new idea, no publishing)
I1. Read TOPIC_MAP.md; take the top unpublished topic by (GSC demand x gap). Re-check live: `articles` list across all 7 blogs + collections so it does NOT duplicate or cannibalise an existing page. If it overlaps, pick the next topic or mark "REFRESH (needs Founder yes)".
I2. GSC (`siteUrl https://kordovanleather.com/`): pull the topic's real queries (impressions, position, current ranking page). Use them as the heading/FAQ language. No keyword stuffing.
I3. SERP check (WebSearch, free): what the top 5 results cover. The brief MUST list what we add that they lack: real Shopify prices, real measurements, honest "who should not buy", a table, original photos from our catalogue.
I4. Pull the facts the article needs from LIVE Shopify (products, prices, materials from `custom.material`, sizes). Anything unverifiable is dropped, not softened.
I5. Write the brief into BLOG_QUEUE.md `## READY BRIEF`: title, blog, primary + 3 secondary queries, search intent, outline (H2s), the facts table, 3+ internal links (money collections + 2 related articles), image list (Shopify CDN URLs), FAQ questions (from GSC), **link-earning angle** (why would a site, blogger or journalist link to this?), CQRO risks.
I6. Add the link-earning angle to `ops/marketing/seo/BACKLINK_PLAN.md` queue (outreach is done by humans/Founder approval; the task never sends anything).
I7. Commit + push to the session branch. Tell nobody unless something is wrong. STOP.

## PUBLISH DAY (write + publish the READY brief)
P1. Re-check the brief's facts live (prices/stock can change overnight).
P2. Write 1,500-2,200 words (comprehensive guides up to 2,500) as clean HTML: answer-first intro (the answer in the first 60 words), scannable H2/H3, at least one table, real numbers, an honest "who this is NOT for" paragraph, 5-7 question FAQ, short conclusion with ONE soft CTA. No filler, no repeated paragraphs, no generic "in today's fast-paced world".
P3. Original-value test (must pass or do not publish): would a Pakistani buyer learn something here they cannot get from the top 3 results? Does it contain data only we have (our prices, our sizes, our materials)? If no, rewrite.
P4. JSON-LD: Article/BlogPosting + FAQPage (matching the visible FAQ) + BreadcrumbList. 3+ internal links with descriptive anchors; images with unique alt text (Shopify CDN photos, never hot-linked elsewhere).
P5. CQRO RULE GATE on the HTML: no Karachi, coins, "our workshop" (say handcrafted/made in Pakistan), croc/snake/python/ostrich/exotic/fur/cigarette/tobacco words, "full-grain" on jackets (they are top-grain), RFID claims, invented reviews/stats/quotes/"X sold", fake urgency, unprovable claims, gift-set promotion, exact competitor prices (bands only). MTO terms always with the reason. If ANY item fails and cannot be fixed from proven facts: DO NOT PUBLISH, leave the brief, tell the Founder why.
P6. `articleCreate` in the matching blog (isPublished true, author Kordovan, SEO title <= 65 and meta <= 160 containing "Pakistan"); read back live (handle, publishedAt, seo, no stray backslashes).
P7. Append to BLOG_QUEUE.md Published log + SEO_DAILY_LOG.md; clear `## READY BRIEF`; add internal-link REQUESTS for 1-2 older articles to `ops/seats/seo-analytics/INBOX.md` (editing old articles needs the Founder's yes: never do it here). Note for the Founder: "Request indexing in Search Console" for the new URL (manual).
P8. Commit + push to the session branch (never `kordovan`). Send the Founder 3 lines: title, live link, number to watch (GSC clicks on that URL at 14 days). STOP.

P9 SUSPENDED (Founder Dec 12: 'dont make any new reels for the blogs, just publish and create blogs; we will work on a better way to handle the reel thing after some time'). Do NOT build, spec or send reels on blog days. Reel tooling in tools/reel/ stays as is. Resume only when the Founder says so.

## Quality bar (what "good" means here)
Experience: real product facts, honest limits. Expertise: leather types, care, sizing explained correctly. Authority: cite only facts we can prove; no invented stats. Trust: no exaggeration, terms stated with reasons.
Measure at 14 and 45 days: GSC impressions/clicks/position for the URL and its target queries; log results in BLOG_QUEUE.md. Topics whose articles do not index or rank by day 45 are rewritten (Founder yes), and the pattern is learned.

## P10 REFRESH RULE (Founder yes, Dec 20 2026)
Rhythm: money pages (collections, top products) monthly | top-5-by-clicks posts every 4-6 weeks | price-index and "best/top in Pakistan" lists every 6-8 weeks | evergreen guides every 6 months | new posts checked at 14, 30, then 90 days.
Immediate triggers (flag in the daily SEO row): position slip >= 1.5 for 2-3 weeks; clicks down > 20-25% vs previous period with no seasonal reason; impressions up but CTR down (fix title/description); a fact changed (price, product, warranty, delivery term: sweep EVERY surface); a competitor outranks us with fresher/fuller content; seasonal timing (winter jackets/gloves before October, gift guides before wedding season/Eid).
A real refresh (30-60 min): fix outdated facts, add what top results cover that we lack (sections, FAQs, real photos), rewrite title/description if CTR is low, add internal links to newer posts/collections, check links.
Don'ts: do not bump the date without real changes; do not rewrite everything; do not touch a stable or rising post.
Process: before-value file in ops/seats/seo-analytics/before/<date>/, CQRO rule gate, read-back, log, 14-day re-read. Editing an OLD article still needs the Founder's yes each time (P7).
Daily SEO task: once a week, compare GSC last 28d vs prior 28d per blog URL; any URL meeting a trigger goes on the refresh list in ops/marketing/seo/SEO_DAILY_LOG.md and is shown to the Founder.
