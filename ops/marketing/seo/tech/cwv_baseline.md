# Core Web Vitals baseline, 2026-12-17 (SEO row 17)

PageSpeed Insights API returned 429 (shared keyless daily quota exhausted) for all 4 URLs, so this is a lab measure instead: headless Chromium, Pixel 5 emulation, no CPU/network throttle, 1 run per page, run from a cloud container. Treat as a RELATIVE baseline only; re-run the same script on Dec 20 and compare. INP cannot be measured in a lab with no interaction. Real-user numbers: GSC Core Web Vitals report.

| Page | LCP (ms) | CLS | Load (ms) | Transfer (KB, partial) |
|---|---|---|---|---|
| Home | 1,120 | 0.003 | 5,160 | 3,348 |
| /collections/leather-jackets | 1,116 | 0 | 5,892 | 3,784 |
| /collections/wallets | 1,044 | 0 | 5,421 | 3,796 |
| PDP: alison-black-leather-biker-jacket | 864 | 0 | 4,761 | 2,428 |

Read: LCP and CLS are inside Google's "good" limits (LCP < 2.5 s, CLS < 0.1) on an unthrottled link. Page weight is the risk: 2.4 to 3.8 MB per page; on a throttled mobile network that will push LCP over 2.5 s. Top-10 blog not measured (PageSpeed quota); add on the Dec 20 PageSpeed/schema row.
Next: retry PageSpeed API after the daily reset (or via the GSC CVW report), then audit the heaviest images and third-party scripts (Dec 20).
