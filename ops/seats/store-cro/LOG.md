# Store CRO LOG (append only)
- 2026-12-03 seat created (Org v2 Week 2).

## Dec 4 2026: jackets trust draft (on branch claude/hopeful-mccarthy-grntwn, NOT deployed to `kordovan`)
Why: jackets collection ~1,270 sessions / 0 orders in 2 weeks (ops/intel/2026-12-04_growth_study.md).
Changes (3 files, +36 lines, additive only):
- `snippets/pdp-main.liquid`: for MTO pieces, a 3-step "what happens after you pay" block; for jackets only, a prefilled WhatsApp "send your measurements" button. Inside the existing `{%- if mto -%}` branch, so non-MTO PDPs are untouched.
- `sections/main-collection.liquid`: 3-fact strip under the hero on collections whose handle contains "jacket" (not on tag-filtered URLs).
- `assets/home.css`: styles for the above (appended).
Rules checked: no reviews/counts/guarantees added; every fact already on the PDP (about 3 weeks, paid online WITH the reason, cut for one customer, lifetime warranty, free delivery over 5,500); no COD promise; no "our workshop" (says "skilled leather artisans in Pakistan"); no Karachi.
Not verified: no local Shopify renderer here. Liquid tags are balanced; the available linter cannot parse Shopify tags (same errors on HEAD). Verify after deploy: load a jacket PDP + /collections/mens-leather-jackets on mobile, then read back.
Before-value: files at HEAD of this branch before this commit (git history is the before-file).
Needs: Founder deploy yes (one deploy), CQRO check.
