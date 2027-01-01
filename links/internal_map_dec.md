# Internal-link audit, Fri Jan 1 2027 (plan row 32, L0 analysis, no live change)
Sources: Shopify collection/product membership (read Jan 1), live sitemap crawl of articles, pages and home.
Limits: the crawl read only the 7 articles and 21 pages in the sitemap index, and the collection pages render products with scripts so their HTML gave no product counts. The inbound counts below are therefore a floor, not a full map. Collection membership comes from Shopify and is reliable.

## The 6 money collections (active product count)
| Collection | Products | Note |
|---|---|---|
| mens-leather-jackets | 28 | core #1 campaign; almost all sold out / made to order |
| mens-leather-wallets | 21 | healthy |
| smart-wallets | 6 | feeds the new smart-wallet article |
| leather-gloves | **3** | thinnest collection for the best-selling product; 2 of 3 are men's, 1 women's |
| leather-caps | 4 | 2 of 4 nearly out of stock |
| cowboy-hats | 6 | 3 near zero stock |
| leather-bags (parent) | 29 | sub-collections laptop 19, office 6, travel 7 |

## Findings
1. Every money collection is linked from the main navigation (29 of 29 crawled pages/articles link to each of the main ones). The exceptions with no crawled inbound link at all: `/collections/leather-bags` and `/collections/nevara-wallets`.
2. Only the crawled articles link contextually to products, and very few. In the crawl 157 of 161 products had no link from any article, page or the home page. They are reachable only through collection pages. Weakest commercially: the best-sellers (both men's gloves, KODO, Mocha Mate) should get contextual links from their matching guide articles.
3. Products sitting only in broad collections (latest-arrivals, leather-accessories) and not in a topic collection: The Elite Passport Holder (no topic collection), Mini Leather Folio, Leather Tray Organizer and Tissue Box (miscellaneous). Low priority.
4. Gloves: 3 products in the collection, and the brown pair (10-11 left) is the top seller. An internal link from the gloves collection to the black pair (24 in stock) would catch the demand the brown stock-out will create.
5. Duplicate collection families (kv2-*, kdv-*, sale-1111-*) hold the same products. They dilute crawling but are invisible to customers; leave alone (changing collections is a live change).

## Recommended next steps (all need Founder yes or the weekly bundle; none done today)
- Add a "buy the gloves" link block from the gloves guide article(s) to both men's glove products and the collection.
- Add links from the wallet price and bifold-vs-slim articles to the smart-wallet vs normal-wallet article (already in seo-analytics INBOX).
- Link `/collections/leather-bags` from the home page or the bags sub-collection intros.
- Expand the gloves collection when the restock lands (more colours/sizes).
