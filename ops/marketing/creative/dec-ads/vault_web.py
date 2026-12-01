# THE VAULT website image prompts, built on the Kordovan jacket shot-sheet system (tools/jacket-shotsheet/build.py):
# same FIXED / PROTECT / FRAMING / BACKGROUND / LIGHT / CAMERA / PALETTE / OUTPUT / NEVER blocks, 5 shots per colourway,
# matching the live wallet pages (front on cream, in hand, open, texture macro, lifestyle scene).
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import canvas, A4, cover, prompt_page, OUT
PALETTE=("PALETTE: Quiet Heritage only: Alabaster #F7F2EA, Parchment #ECE3D4, Espresso #241C16, Walnut #4A3528, Cognac #A0623A. Warm neutral tones throughout, never a cool or blue cast on the backdrop or the props.")
NEVER=("NEVER: no text, no captions, no watermarks, no added branding. Do not add, remove, redraw or alter the embossed Kordovan mark on the lining. No glossy or plastic sheen on the leather. No coins anywhere. No city names. No props beyond those named above. No readable brand names on any card, note or object (cards are plain and unbranded, notes show no readable denominations). Do not crop any part of the wallet out of frame unless the shot is a macro.")
FIXED=("THE WALLET IS FIXED. Keep its cut, proportions, two-tone colour layout, stripe position, pebbled grain, stitching, edge finish, slot layout, ID window and lining 100% identical to the uploaded photos. Do not restyle it, do not redesign it, do not tidy it up, do not add or remove slots.")
HAND=("THE HAND IS FIXED. A man's right hand, 32 years old, warm medium-brown skin, short clean nails, light natural hair on the back of the hand, wrist cropped by the frame, a plain dark-brown leather-strap watch with a simple cream dial and no visible brand. No rings. This exact hand appears in every Kordovan wallet photograph: keep it identical every time.")
COL={
 "navy":dict(name="Midnight Navy",short="midnight-navy",desc="navy pebbled cow leather outside with a narrow tan stripe along the spine edge, tan-and-navy lining",
  lock="the deep navy pebbled grain; the tan stripe on the spine edge and its stitched ends; the tan stripes inside the card panels; the flip-up ID window with its navy flap; the Kordovan emboss on the lining; the exact thread colour",
  macro="the corner where the tan spine stripe meets the navy pebbled grain, the edge paint, the stitched end of the stripe and the pebbled texture rising into relief",
  inhand="a quiet leather-goods shop interior, shelves of hides and hanging belts softly blurred behind, warm tungsten and window light",
  scene="a round marble café table in soft morning window light, a small white espresso cup on a saucer with a steel spoon, a folded newspaper at the edge, the wallet lying slightly open with two plain unbranded cards half out of its slots"),
 "tan":dict(name="Saddle Tan",short="saddle-tan",desc="saddle-tan pebbled cow leather outside with a narrow navy stripe along the spine edge, navy-and-tan lining",
  lock="the warm saddle-tan pebbled grain; the navy stripe on the spine edge and its stitched ends; the navy stripes inside the card panels; the flip-up ID window with its tan flap; the Kordovan emboss on the lining; the exact thread colour",
  macro="the corner where the navy spine stripe meets the tan pebbled grain, the edge paint, the stitched end of the stripe and the pebbled texture rising into relief",
  inhand="a calm tea-stall corner at dusk, string lights and a steel kettle softly blurred behind, warm light on the hand",
  scene="a dark walnut writing desk in the glow of one brass lamp, a closed leather notebook, a small glass of chai with a thin thread of steam, a steel pen, the wallet lying slightly open with two plain unbranded cards half out of its slots")}
def head(c,what): return f"Using the UPLOADED photos of this exact wallet, THE VAULT by Kordovan, in {c['name']} ({c['desc']}), produce the {what}."
def s1(c): return f"""{head(c,'CATALOGUE HERO shot')}

{FIXED}

PROTECT THESE DETAILS ABOVE ALL: {c['lock']}.

IF THE UPLOAD HAS PAPER, A CRATE OR ANY BACKGROUND: remove it completely; only the wallet is kept.

FRAMING: the closed wallet straight-on from the front, upright and centred, lying flat or standing on its spine exactly as a catalogue front view. THE WHOLE WALLET IN FRAME with an even margin of about 18% all round. Nothing cropped.

BACKGROUND: seamless warm Alabaster #F7F2EA studio sweep, warm cream, never pure white.
LIGHT: large soft key from the upper left, gentle fill from the right, soft diffused contact shadow beneath the wallet. 5000K, low-to-medium contrast, true-to-life leather tone.
CAMERA: 85mm look, deep focus, sharp throughout.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, high detail.

{NEVER}"""
def s2(c): return f"""{head(c,'IN-HAND shot')}

{FIXED}

PROTECT THESE DETAILS ABOVE ALL: {c['lock']}.

{HAND}

FRAMING: the hand holds the CLOSED wallet naturally between thumb and fingers at chest height, the wallet about 45% of the frame width so its real size reads, the stripe visible. Wallet fully in frame, nothing cropped. Natural, slightly imperfect framing, not posed.

SETTING: {c['inhand']}. The background stays soft and quiet so the wallet is the only thing being read.
LIGHT: soft directional light, warm 4800-5200K, gentle fill, no harsh shadows across the leather.
CAMERA: 50mm look, f/2.8, wallet and hand sharp, background gently blurred.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic.

{NEVER}"""
def s3(c): return f"""{head(c,'OPEN / INSIDE shot')}

{FIXED}

PROTECT THESE DETAILS ABOVE ALL: {c['lock']}; and the 12 card slots, 4 hidden slots, 2 bill slots and the ID compartment exactly as the upload shows them.

Present the wallet FULLY OPEN, lying on the backdrop, with the ID flap raised so the flip-up window is visible. Place plain unbranded cards (no logos, no readable text) in about eight of the card slots so the slots read as slots, two plain cards just visible in the hidden slots, and two folded plain banknotes (no readable denominations) in the bill slots. It must look organised, never stuffed.

FRAMING: slightly high three-quarter view, 15-degree turn so the depth of the slots reads. THE WHOLE OPEN WALLET IN FRAME with an even margin of about 12% all round. Nothing cropped.

BACKGROUND: seamless warm Alabaster #F7F2EA sweep.
LIGHT: soft, even, diffused studio light at 5000K so every slot is legible into the shadows. Low contrast, soft shadows.
CAMERA: 85mm look, deep focus, sharp throughout.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, high detail.

{NEVER}"""
def s4(c): return f"""{head(c,'TEXTURE MACRO')}

Fill the frame with {c['macro']}.

The colour, grain pattern, thread colour and edge finish must match the uploaded wallet exactly. Do not invent a different texture, a different leather or a different colour. This is the same physical wallet, photographed close.

PROTECT: {c['lock']}.

LIGHT: raking warm side light at 4900K running across the surface to lift the grain, the pores and the stitching into relief. Deep rich espresso shadows, higher local contrast for tactility. Matte finish, no gloss, no specular hotspot.
CAMERA: 100mm macro look, f/4, very shallow depth of field falling off toward the frame edges.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, extreme detail.

{NEVER}"""
def s5(c): return f"""{head(c,'EDITORIAL LIFESTYLE shot')}

{FIXED}

PROTECT THESE DETAILS ABOVE ALL: {c['lock']}.

SCENE: {c['scene']}. Nothing else in the scene.

FRAMING: wallet in the lower-centre third at about 30% of the frame width, fully in frame, slightly angled; composition on the rule of thirds with calm empty space on the left third for a headline.
LIGHT: soft natural directional light, warm 4800-5200K, medium contrast, deep soft shadows, a gentle pool of light on the table.
CAMERA: 50mm look, f/2.8, wallet sharp, scene gently blurred.
{PALETTE}
OUTPUT: 3:2 landscape, 2400 x 1600 px, sRGB, photorealistic, high detail.

{NEVER}"""
SH=[("1","Hero: front, on Alabaster","hero",s1),("2","In hand","inhand",s2),("3","Open: slots, ID window, bill slots","open",s3),("4","Texture macro","macro",s4),("5","Editorial lifestyle (3:2)","lifestyle",s5)]
ITEMS=[]
for key in ("navy","tan"):
    c=COL[key]
    for n,label,fw,fn in SH:
        ITEMS.append(dict(c=c,n=n,label=label,save=f"kordovan-the-vault-{c['short']}-{fw}.jpg",p=fn(c)))
def build():
    path=os.path.join(OUT,"Kordovan_The_Vault_Website_Image_Prompts.pdf"); cv=canvas.Canvas(path,pagesize=A4)
    cover(cv,"Kordovan: THE VAULT website image prompts (5 shots x 2 colours = 10, jacket shot-sheet system)",[
     "Built exactly like our product shot sheet and like the live wallet pages (Mocha Mate, Shelby & Thomas, Bastion): 1 front on a warm cream sweep, 2 in hand, 3 open with cards, 4 texture macro, 5 editorial lifestyle scene.",
     "How to use: upload ALL four real photos of the wallet to every prompt (navy closed + open, tan closed + open). The prompt tells the generator to remove the paper and blue crate. One prompt per page; each is self-contained. Save with the filename shown. Shopify order per colour: 1 hero, 2 in hand, 3 open, 4 macro, 5 lifestyle (same as the live pages).",
     "Sizes: shots 1-4 are 4:5 portrait 2048 x 2560; shot 5 is 3:2 landscape 2400 x 1600. Check every image: colours, stripe position and slot layout must match the real wallet; the generated hand and cards must be plain and unbranded.",
     "Alt text for Shopify (copy per image): 'The Vault two-tone leather bifold wallet in {colour}, front view | Kordovan Pakistan' / 'held in hand' / 'open, 12 card slots, hidden slots, ID window and 2 bill slots' / 'close-up of the pebbled cow leather grain and stitching' / '{colour} bifold wallet on a table, everyday carry by Kordovan'."])
    for it in ITEMS:
        prompt_page(cv,f"{it['c']['name']} · Shot {it['n']} · {it['label']}",[f"SAVE AS: {it['save']}"],it["p"])
    cv.save(); return path
if __name__=="__main__":
    p=build(); print(p, len(ITEMS),"prompts")
    dump=" ".join(i["p"] for i in ITEMS)
    banned=re.compile(r"croc|snake|ostrich|exotic|\bfur\b|cigar|smok|tobacco|karachi|lahore|islamabad|workshop|black friday|full-grain|only \d+ left|RFID|PTA",re.I)
    print("BANNED HITS:",sorted(set(m.group(0).lower() for m in banned.finditer(dump))))
