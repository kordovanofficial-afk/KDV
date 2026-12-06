# ORG V2: role desks (PROPOSAL, Founder Dec 3; Alex lens inline). NOT live until the Founder says yes.

## Why it feels tangled (3 root causes, from the repo)
1. Scope overlap. CRO owns Meta + store CVR + promos + email; CMO owns content + SEO + creative; ad-director also makes ads; CFO "grades" CRO.
   Meta alone is touched by CRO agent, ad-director, the daily monitor, the check-in and the CEO session.
2. Scheduled tasks pick work independently (check-in "pick the ONE highest-impact task", SEO daily, ads monitor, blog, brief). Nobody owns the priority list.
3. One shared memory. CLAUDE.md = 275 lines of rules + state + history for every task; agents are prompt files with no memory except files.

## Verdict on "one expert per role"
Right direction (one owner per outcome), wrong mechanism if it means 15 more agents. Agents are prompts in one account: more of them = more tokens
and more hand-offs, not more skill. Daily "self-updating" is possible only as a scheduled research job that writes a file others read.
The real growth limits are creative volume (Founder makes it) and store conversion (organic CVR 0.57%), not management layers.

## Desks (9). One metric, one daily output, one folder `ops/seats/<seat>/` (CHARTER.md <=60 lines, STATE.md, LOG.md)
| Seat | Owns (ONE metric) | Daily/weekly output | Model | Alone | Needs Founder |
|---|---|---|---|---|---|
| Paid Media (Meta) | Shopify CPA vs per-product ceiling, total 5,000/day | daily ads log 13:17 + 08:00 brief | Sonnet | pause per kill rule, +-20% inside cap | new campaigns, budget total, new audiences |
| Creative Director | concepts shipped/wk and % graduating | weekly batch: self-contained prompt PDF + brief | Sonnet | drafts | all publishing |
| SEO + Search Console | non-brand GSC clicks, organic CVR | daily SEO task + GSC read | Sonnet | new-article publish (standing OK) | edits to live pages |
| Content/Blog | Top-10 rankings from articles | weekly blog Wed | Sonnet | publish new article after CQRO | refreshes |
| Store CRO | sessions->order CVR (PDP/cart/checkout) | weekly teardown + test queue | Sonnet | mockups | theme deploys |
| Finance | real ROAS, margin floor, weekly P&L | Monday numbers (with Mr. Tahir) | Haiku pulls | reports | any price/discount |
| Ops | stock accuracy, RTO, COD refusal | nightly 23:30 | Haiku | stock writes from sales reports | restock orders |
| Analytics + Market Intel | scorecard accuracy | Monday one-page scorecard + daily intel file | Haiku/Sonnet | reports | none |
| CQRO (gate) | 0 rule breaches | check before any L2 item | Haiku | block | override |
Not yet: GA4 person (GA4 not connected: Founder connects it free, then Analytics seat reads it) . CHRO stays parked . CTO on demand only . Retention/email only after a list exists.
Merges: CRO agent splits into Paid Media + Store CRO. CMO splits into Creative + SEO + Content. ad-director becomes part of Creative.

## Market Intel desk (free sources only)
One scheduled task 07:30 PKT. WebSearch/WebFetch a fixed list: Meta for Business / ads release notes, Search Engine Land + Search Central blog,
Shopify changelog, Pakistan e-commerce news. Writes <=10 lines to `ops/intel/YYYY-MM-DD.md`, each line tagged with the seat it affects and "act / watch / ignore".
Seats read ONLY their tagged lines (and `ops/intel/LATEST_<seat>.md`). Weekly digest on Monday. No seat searches the web on its own = no bloat.

## Operating system
- CLAUDE.md shrinks to hard rules + index (target <80 lines). Per-domain state moves into each seat's STATE.md; history stays in the archive.
- Single writer per surface: only Paid Media writes to Meta; only SEO to seo fields; only CRO to theme branch. Others request via a file.
- Monday scorecard (1 page): orders/day, spend, Shopify CPA, CVR, GSC clicks, RTO/refusal, stock-outs, real ROAS, priorities for the week set by CEO.
- Disagreement: metric owner decides inside own domain; cross-domain = CEO with Alex lens; money/irreversible = Founder. Both views shown side by side.
- CEO session stays thin: reads scorecard + escalations only; never re-derives seat work.
- Check-in task: stop "pick the highest-impact task"; it becomes "read scorecard + escalations, brief Founder".

## 30 days
Week 1: write 3 charters (Paid Media, Creative, SEO/Analytics) + Market Intel task; Founder connects GA4. Week 2: Finance, Ops, Store CRO charters; slim CLAUDE.md.
Week 3-4: Monday scorecard live; retire duplicate scheduled tasks. Kill: open-ended check-in picking, overlapping CRO/CMO scopes.
Effect: fewer collisions and less idle token use; orders only move through the levers (creative volume, CVR 0.57->1.0%, warm). Do not expect the structure alone to double orders.
Risk: coordination overhead / seats overwriting each other; fix = single-writer rule + file hand-offs.
Highest-leverage human move: a part-time creative person (shooter/editor) in Pakistan, or paid filming time for Ahsan. Second: a COD confirmation caller (lost-order rate ~15%).
