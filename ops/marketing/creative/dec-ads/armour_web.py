# THE ARMOUR website image prompts (shot-sheet system, same blocks as vault_web.py / jacket sheet). Brown only.
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import canvas, A4, cover, prompt_page, OUT
from vault_web import PALETTE, HAND
NEVER=("NEVER: no text, no captions, no watermarks, no added branding. Do not add, remove, redraw or alter the embossed Kordovan horse-head mark. No glossy or plastic sheen on the leather. No coins anywhere. No city names. No foreign or readable banknotes (any notes are plain, folded and show no readable denomination or portrait). No readable text on the notepad (it is blank or faintly ruled with no words), cards, pen, glasses or phones: every phone is a plain black smartphone with NO logo and a dark screen, the pen is plain black, the glasses are plain dark frames, cards are plain unbranded with no chip logo or numbers. No watch or other brand marks. No props beyond those named. Do not crop any part of the wallet out of frame unless the shot is a macro.")
FIXED=("THE WALLET IS FIXED. Keep its cut, long format proportions, brown colour, leather grain, stitching, flap, closure, strap tab, edge finish and embossed mark 100% identical to the uploaded photos. Do not restyle it, redesign it, tidy it up, or add or remove any pocket, slot or closure.")
PROTECT=("PROTECT THESE DETAILS ABOVE ALL: the brown cow-leather grain and tone; the stitched edges; the flap and closure and strap tab exactly as uploaded; the embossed Kordovan horse-head mark; the two exterior phone slots; the built-in reading-glasses case; the notepad pocket with pen loop; the card slots and ID window. Show only what the uploaded photos show; do not invent a feature.")
UP="Using the UPLOADED real photos of this exact wallet, THE ARMOUR by Kordovan (long-format brown cow-leather organiser with two exterior phone slots, a built-in glasses case, a notepad pocket with pen loop, card slots and an ID window), produce the {what}."
SH=[]
def add(n,label,fw,alt,body): SH.append(dict(n=n,label=label,save=f"kordovan-the-armour-{fw}.jpg",alt=alt,p=body))
add(1,"Hero: closed, front, on Alabaster","hero","The Armour dual mobile wallet with notepad in brown leather, front view | Kordovan Pakistan",f"""{UP.format(what='CATALOGUE HERO shot')}

{FIXED}

{PROTECT}

IF THE UPLOAD HAS PAPER, A CRATE OR ANY BACKGROUND: remove it completely; only the wallet is kept.

FRAMING: the closed wallet straight-on from the front, upright and centred, standing on its bottom edge. THE WHOLE WALLET IN FRAME with an even margin of about 14% all round. Nothing cropped.

BACKGROUND: seamless warm Alabaster #F7F2EA studio sweep, warm cream, never pure white.
LIGHT: large soft key from the upper left, gentle fill from the right, soft diffused contact shadow beneath the wallet. 5000K, low-to-medium contrast, true-to-life leather tone.
CAMERA: 85mm look, deep focus, sharp throughout.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, high detail.

{NEVER}""")
add(2,"Two phones in the slots (the proof shot)","two-phones","The Armour wallet carrying two large smartphones in its two phone slots | Kordovan Pakistan",f"""{UP.format(what='PROOF shot: TWO PHONES IN THE TWO PHONE SLOTS')}

{FIXED}

{PROTECT}

Place TWO plain black smartphones, one in each exterior phone slot, both of the largest current size (the size of the biggest smartphones on sale, about 160 x 78 mm), sitting naturally in the slots the way the uploaded photos show the slots open. The phones have dark screens and NO logo, camera brand mark or text. The slots must look like they hold the phones with a snug, believable fit, never stretched or bulging, never deformed.

FRAMING: slightly high three-quarter view, 15-degree turn, the wallet standing upright and centred, THE WHOLE WALLET AND BOTH PHONES IN FRAME with an even margin of about 12%.

BACKGROUND: seamless warm Alabaster #F7F2EA sweep.
LIGHT: large soft key from the upper left at 5000K, gentle fill, soft contact shadow, low contrast.
CAMERA: 85mm look, deep focus, sharp throughout.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, high detail.

{NEVER}""")
add(3,"In hand: long-format size reference","in-hand","Brown Armour organiser wallet held in a hand, showing its long format size | Kordovan Pakistan",f"""{UP.format(what='IN-HAND shot')}

{FIXED}

{PROTECT}

{HAND}

FRAMING: the hand holds the CLOSED wallet upright at chest height, thumb on the flap edge, the wallet about 50% of the frame width so its long format reads against the hand, the embossed mark visible. Wallet fully in frame, nothing cropped. Natural, slightly imperfect framing, not posed.

SETTING: a quiet office desk edge in soft window light: a blurred plain walnut desk and a blurred cream wall, nothing else readable.
LIGHT: soft directional window light, warm 4800-5200K, gentle fill, no harsh shadows across the leather.
CAMERA: 50mm look, f/2.8, wallet and hand sharp, background gently blurred.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic.

{NEVER}""")
add(4,"Open: cards, ID window, notepad and pen loop","open","The Armour open: card slots, ID window, notepad pocket and pen loop | Kordovan Pakistan",f"""{UP.format(what='OPEN / INSIDE shot')}

{FIXED}

{PROTECT}

Present the wallet FULLY OPEN, lying flat. Fill the card slots with about five plain unbranded cards (flat colour, no logos, no chip, no numbers), leave the ID window clear, slide a plain black pen into the pen loop and place a small blank notepad (cream paper, faint ruled lines, NO words) in the notepad pocket. Optionally one plain folded note in the cash slot with no readable denomination. Organised, never stuffed.

FRAMING: top-down with a slight 10-degree tilt, THE WHOLE OPEN WALLET IN FRAME with an even margin of about 10%. Nothing cropped.

BACKGROUND: seamless warm Alabaster #F7F2EA sweep.
LIGHT: soft, even, diffused studio light at 5000K so every slot is legible. Low contrast, soft shadows.
CAMERA: 85mm look, deep focus, sharp throughout.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, high detail.

{NEVER}""")
add(5,"Glasses case section","glasses-case","The Armour built-in reading glasses case with plain dark glasses | Kordovan Pakistan",f"""{UP.format(what='GLASSES-CASE shot')}

{FIXED}

{PROTECT}

Show the built-in reading-glasses case section opened as it opens in the uploaded photos, with a pair of plain dark-frame reading glasses (no logo) resting half in, half out of the case. Keep the closure hardware exactly as uploaded.

FRAMING: close three-quarter view, the case section and glasses fill about 60% of the frame, the rest of the wallet softly visible; nothing cropped that is not a macro edge.

BACKGROUND: seamless warm Alabaster #F7F2EA sweep.
LIGHT: soft key from the upper left at 5000K, gentle fill, soft shadows.
CAMERA: 85mm look, f/4, sharp on the case and glasses.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, high detail.

{NEVER}""")
add(6,"Texture macro","macro","Close-up of the brown cow leather grain, stitching and embossed horse mark on The Armour | Kordovan Pakistan",f"""{UP.format(what='TEXTURE MACRO')}

Fill the frame with the stitched edge of the flap where it meets the wallet body and the embossed Kordovan horse-head mark, the leather grain rising into relief.

The colour, grain pattern, thread colour and edge finish must match the uploaded wallet exactly. Do not invent a different texture, colour or mark. This is the same physical wallet photographed close.

{PROTECT}

LIGHT: raking warm side light at 4900K across the surface to lift the grain, pores and stitching into relief. Deep rich espresso shadows, higher local contrast for tactility. Matte finish, no gloss, no specular hotspot.
CAMERA: 100mm macro look, f/4, very shallow depth of field falling off toward the frame edges.
{PALETTE}
OUTPUT: 4:5 portrait, 2048 x 2560 px, sRGB, photorealistic, extreme detail.

{NEVER}""")
add(7,"Editorial lifestyle (3:2)","lifestyle","The Armour organiser wallet on a walnut desk with a notepad and pen, everyday carry by Kordovan","""Using the UPLOADED real photos of this exact wallet, THE ARMOUR by Kordovan, produce the EDITORIAL LIFESTYLE shot.

"""+FIXED+"""

"""+PROTECT+"""

SCENE: a dark walnut writing desk in the glow of one brass lamp, a closed plain leather notebook with no text, a small glass of chai with a thin thread of steam, a plain black pen, a set of plain keys; the Armour lies slightly angled in the lower-centre with ONE plain black smartphone in a phone slot. Nothing else in the scene.

FRAMING: wallet in the lower-centre third at about 32% of the frame width, fully in frame, slightly angled; rule of thirds with calm empty space on the left third for a headline.
LIGHT: soft natural directional light, warm 4800-5200K, medium contrast, deep soft shadows, a gentle pool of light on the desk.
CAMERA: 50mm look, f/2.8, wallet sharp, scene gently blurred.
"""+PALETTE+"""
OUTPUT: 3:2 landscape, 2400 x 1600 px, sRGB, photorealistic, high detail.

"""+NEVER)
def build():
    path=os.path.join(OUT,"Kordovan_The_Armour_Website_Image_Prompts.pdf"); cv=canvas.Canvas(path,pagesize=A4)
    cover(cv,"Kordovan: THE ARMOUR website image prompts (7 shots, brown, shot-sheet system)",[
     "WHY NOW: the current 6 gallery images are AI renders and have problems: image 2 (in hand) shows bank-card chips and loose cards; image 3 shows only a magnet button (no glasses); image 4 (open) shows a US $100 note and a notepad with text; image 6 shows a watch with brand marks and keys; and NONE of the six shows the two phones in the phone slots, which is the product's main claim. Replace 2, 3, 4 and 6 for sure; keep 1 (front) and 5 (macro) only if they match your real photos exactly.",
     "BEST PATH: shoot the real wallet tomorrow (see Kordovan_Armour_Angles_Prompts.pdf for the shot angles), then upload ALL real photos to every prompt here so the generator keeps the real design and only cleans the background and light. A real photo of the largest phone in the slot is better proof than any render: if it looks right, use the real photo as shot 2.",
     "How to use: ChatGPT (GPT image), upload the real photos named on each page, paste the WHOLE box (one self-contained prompt), generate, check the wallet against your photos (flap, closure, strap, slots, emboss), save with the filename shown. Shopify order: 1 hero, 2 two phones, 3 in hand, 4 open, 5 glasses case, 6 macro, 7 lifestyle (3:2).",
     "Sizes: shots 1-6 are 4:5 portrait 2048 x 2560; shot 7 is 3:2 landscape 2400 x 1600. Alt text is printed on each page; paste it in Shopify. One colourway only (Brown)."])
    for s in SH: prompt_page(cv,f"Shot {s['n']} · {s['label']}",[f"SAVE AS: {s['save']}",f"ALT TEXT: {s['alt']}"],s["p"])
    cv.save(); return path
if __name__=="__main__":
    p=build(); print(p,len(SH))
    dump=" ".join(s["p"] for s in SH)
    banned=re.compile(r"croc|snake|ostrich|exotic|\bfur\b|cigar|smok|tobacco|karachi|lahore|islamabad|workshop|black friday|\bcoin|full-grain|only \d+ left|RFID|PTA|military|iphone",re.I)
    scrub=dump.replace("No coins anywhere","").replace("No city names","")
    print("BANNED HITS:",sorted(set(m.group(0).lower() for m in banned.finditer(scrub))))
