# KORDOVAN Video Kit (DRAFT v1, Dec 6 2026). Founder picked: Mid-Century Poster + Workshop Blueprint + Frontier Sign.
Previews: ops/marketing/video/cartoon_styles_2026-12-06/index.html

## Three styles, three jobs (every reel uses all three in this order)
1. INTRO (0-1.5s) Frontier Sign: espresso 3A2A1D ground, painted sign swings in, "KORDOVAN", small line "Rugged luxury - made in Pakistan". Same every reel.
2. BODY (about 15-22s) Workshop Blueprint: espresso 241C16 ground, faint cream grid, cream F7F2EA line drawing that draws itself, Cognac C98458 accent for labels/measurements. Used for size guides, how-to, how-it's-made, comparisons.
3. PAYOFF + END CARD (3-4s) Mid-Century Poster: alabaster/sand ground, big Cognac A0623A sun circle, flat offset-shadow product (REAL product photo cut out, never a drawing), one italic Fraunces line, then "Read the guide: link in bio".
Static posts/covers: Mid-Century Poster only.

## Rules
- Palette only: Alabaster F7F2EA, Espresso 241C16, Cognac A0623A (C98458 on dark), sand E9DCC3. Fraunces headlines, Inter small caps labels.
- Line weight: blueprint 2px at 240-wide frame; poster outline 4px. Characters: simple, masculine, no faces beyond a profile; hands and tape measures preferred.
- Product shown = real photo only. Cartoon = hands, tape, diagrams, backgrounds.
- Formats: 9:16 and 4:5, all on-screen text inside both safe frames. 25-35s total.
- Hard rules still apply: no Karachi, no coins, no policy words, no invented claims/numbers/reviews.
- Every reel links to its article with UTM: utm_source=ig_reel|fb_reel&utm_campaign=<article-slug>. IG: link in bio + pinned comment; FB: link in caption.
- Free tools only (HyperFrames/Remotion render, Kokoro voice).

## STILL OPEN (Founder decisions)
- Sound: allow synthesised voice (Kokoro) and licensed music/SFX? Current CLAUDE.md rule says no synthesised music/SFX. Do not change until Founder says.
- Narration language: English, Roman Urdu on-screen, or both versions. Voice: calm male (default) or other.
- Sound effects: real recorded/licensed only (leather creak, zip, tape click).

## DECISIONS Dec 6
- Music: LOCKED Dec 6. Lo-fi, Sappheiros "Perspective (Lofi Hip Hop)", CC BY 3.0. Credit line is REQUIRED in every caption (build_reel.py adds it). Music ducks under the voice (sidechain).
- Voice: SUPERSEDED Dec 11 by Aura-2 hyperion (Founder: reels too). Old lock was Chatterbox (MIT, CPU, seed 4, exaggeration 0.3, cfg_weight 0.3), post-processed slower and deeper: asetrate=24000*0.90, aresample=44100, atempo=0.94, highpass=60, bass +3. Kokoro and Piper rejected.

## LO-FI CANDIDATES (sources: Wikimedia Commons, licence shown on each file page; checked Dec 6)
- Loyalty Freak Music - "Softly" (CC0, no credit needed): https://commons.wikimedia.org/wiki/File:Loyalty_Freak_Music_-_06_-_Softly.ogg
- Sappheiros - "Perspective (Lofi Hip Hop)" (CC BY 3.0, credit required): https://commons.wikimedia.org/wiki/File:Sappheiros_-_Perspective_(Lofi_Hip_Hop).ogg
- Raspberrymusic - "Lofi Hip Hop Upbeat" (CC BY 4.0, credit required): https://commons.wikimedia.org/wiki/File:Raspberrymusic_-_Lofi_Hip_Hop_Upbeat.ogg
- Rejected: Purrple Cat and similar NC/SA licences. Credit line for CC BY goes in the reel caption.
- Voice: Chatterbox, slowed 0.94 and pitched down (see LOCKED line above). Pipeline: tools/reel/README.md.

## 2026-12-11 BRAND FILM (Founder picks)
- Style: B, Blender clay stop-motion (tools/claymation/, claylib MIT). Scene: tools/claymation/kordovan_bench.py.
- Music: Peter Bille Larsen "Piano Nocturne No. 2 (A Loving Venus Brought You Stars)", CC0 (archive.org id Peter-Bille-Larsen-nocturne-no-2-A-Loving-Venus-Brought-You-Stars). No credit needed.
- Narration: Deepgram Aura-2 voice "hyperion" via Cloudflare Workers AI (free 10,000 neurons/day; ~2,727 neurons per 1,000 characters). Founder liked it Dec 11 after negative feedback on the Chatterbox voice. OPEN: confirm Deepgram terms for commercial/ad use; whether reels also switch from Chatterbox (Founder to say).
- Image model for any stills: @cf/black-forest-labs/flux-1-schnell (no seed param).
