# Reel pipeline (Founder Dec 6: a reel with every blog, posted to Instagram + YouTube Shorts)
Style kit: docs/brand/VIDEO_KIT.md (Frontier Sign intro -> Workshop Blueprint body -> Mid-Century Poster end card). Voice: Deepgram Aura-2 'hyperion' via Cloudflare Workers AI (free; Chatterbox fallback) | Music: Sappheiros "Perspective" CC BY 3.0 (credit line is auto-added to captions). All free/open source.
## Run
1. Once per fresh container: `tools/reel/setup.sh` (torch CPU + chatterbox, ~6 min; needs ffmpeg + node playwright, preinstalled).
2. Write `tools/reel/specs/<slug>.json` (copy jacket-price-bands.json): hook (h1 with | line breaks, h2, say), 3-5 points (title, big, sub, say), end (h1, h2, product image URL from Shopify CDN, caption, cta, say), captions (instagram, youtube_title/desc/tags).
3. `python3 tools/reel/build_reel.py tools/reel/specs/<slug>.json` -> ops/marketing/video/reels/<date>_<slug>/ (9x16 mp4, 4x5 mp4, CAPTIONS.txt). ~10-12 min.
## Rules for the spec
- Every sentence must be provable from the live article or Shopify. Competitor/market prices = rough bands only, labelled. No Karachi, coins, discounts, COD, delivery promises, invented stats/reviews.
- Narration total <= ~50 words (the script warns if > 28.6 s). Numbers spelled out in `say` ("twenty-two thousand").
- End image = real product photo from Shopify CDN, never a drawing. Text must fit inside the centre 4:5 band (the template already does).
- CQRO check the spec + captions before sending. Founder posts manually (nothing auto-posts).
