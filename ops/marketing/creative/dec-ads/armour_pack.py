import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from build import canvas, A4, cover, prompt_page, OUT
from data import SZ, COMMON_DONT, REAL
LOGO="LOGO: the uploaded Kordovan horse-head logo PNG exactly as supplied (do not redraw it), {c}, 110 px wide, {pos}."
FACTS=("PRODUCT FACTS (only these may appear or be implied): long-format genuine cow leather organiser wallet in brown; two exterior phone slots; built-in glasses case on the front flap; "
 "notepad pocket with pen loop; interior card slots and ID window; snap-tab closure; Kordovan logo embossed on the front. The largest phone that fits is the iPhone 17 Pro Max (Founder confirmed); that is the only phone model that may be named. Do NOT show or imply a card count or a refillable notepad, "
 "and do not mention PTA or any phone legality.")
COLD=("Create one photorealistic advertising image in the style of a high-performing cold social-media comparison ad. "+SZ+" "
 "LAYOUT (top to bottom): (1) top band 1080x300 px solid espresso #241C16: small wordmark \"KORDOVAN\" in Inter Medium 28 px, letter-spaced, cream #F7F2EA, left at x=90, y=70, with a thin 140 px brass #C08B5C line under it; "
 "uploaded logo recoloured cream, 90 px wide, top-right at x=900, y=50. Headline in Fraunces SemiBold 78 px, cream #F7F2EA, left-aligned at x=90, y=120, exactly two lines: \"TWO PHONES.\" then \"ONE POCKET.\" with the second line in saddle tan #C08B5C; below it in Fraunces Italic 34 px cream: \"Which man looks organised?\" "
 "(2) middle band 1080x640 px (y=300 to 940) split vertically into two equal panels with a 4 px cream divider line. LEFT PANEL, background rough grey concrete #7A766F: a messy overhead flat-lay of an everyday man's carry: two smartphones (plain black, no logos), a pair of folded reading glasses, a loose spiral notebook, a plain steel pen, a thin generic black card wallet, a few loose bank cards and folded notes, all scattered untidily; "
 "a rounded red #A31621 pill label centred at the bottom of the panel, white Inter Bold 34 px uppercase, two lines: \"POCKETS FULL\" / \"OF STUFF\". RIGHT PANEL, background dark walnut wood #4A2E1D with grain, warm light from the left: the Kordovan Armour wallet from the uploaded product photo EXACTLY as it is (same brown colour, front glasses-case flap, snap tab, embossed logo), standing upright slightly angled and open just enough to show a phone slot, with ONE smartphone (plain black, no logo) half-inserted in a front slot, and the pen and notepad neatly visible; calm, ordered, premium; "
 "a rounded cream #F7F2EA pill label at the bottom of the panel, espresso #241C16 Inter Bold 34 px uppercase, two lines: \"THE ARMOUR\" / \"ONE WALLET\". "
 "(3) bottom band 1080x410 px solid espresso #241C16: product name line in Inter Semibold 40 px cream, left x=90, y=980: \"The Armour | Dual Mobile Wallet with Notepad\"; under it a benefit row in Inter Regular 26 px cream with brass #C08B5C dots between items, y=1040: \"2 phone slots  •  Glasses case  •  Notepad + pen loop\"; under it in Inter Regular 24 px cream at 85% opacity, y=1085: \"Fits up to iPhone 17 Pro Max  •  Genuine cow leather  •  Cash on delivery\"; "
 "bottom-left a solid saddle-tan #C08B5C rounded pill 360x100 px at x=90, y=1170 with espresso Inter Bold 56 px text \"PKR 5,850\"; bottom-right an outlined cream pill 360x100 px at x=630, y=1170 (2 px cream stroke, transparent fill) with cream Inter Semibold 40 px text \"SHOP NOW ▶\". "
 +FACTS+" CAMERA/LIGHT: left panel soft overcast light 5600K from above, flat and untidy; right panel warm 3200K key from the left with a soft shadow falling right, shallow depth of field. MOOD: confident, a clear before and after, premium not cheap, no humour at the buyer's expense. "
 +REAL+" "+COMMON_DONT)
WARM=("Create one photorealistic cinematic advertising image in the style of a high-performing warm retargeting ad: a world scene with a bold statement headline. "+SZ+" "
 "SCENE: a dark walnut office desk at night in a quiet study, one warm brass desk lamp at upper right casting a pool of light (3000K), deep espresso shadows, a blurred bookshelf behind. On the desk, in the light, the Kordovan Armour wallet from the uploaded product photo EXACTLY as it is (same brown leather, front glasses-case flap, snap tab, embossed logo), standing slightly open at a 3/4 angle at the centre-lower part of the frame, filling about 40% of the image width; "
 "around it, arranged neatly: two smartphones (plain black, no logos) lying side by side, a pair of reading glasses folded, a plain steel pen, and a small glass of chai with a thin thread of steam. Nothing else. "
 "CAMERA: eye-level, slightly low 3/4 angle, 50 mm lens look, f/2.2, shallow depth of field with the wallet sharpest, gentle falloff and vignette. COLOUR: cinematic warm-amber highlights, deep brown-teal shadows, rich but natural leather tones, subtle film grain. "
 "TEXT (all centred horizontally, 90 px safe margin): headline in Fraunces SemiBold 96 px, cream #F7F2EA, centred, top at y=110, exactly two lines: \"Messy pockets\" / \"are a choice.\" with the second line in saddle tan #C08B5C italic; "
 "below the headline in Inter Medium 34 px cream at 90% opacity, y=360, one line: \"Two phones. Glasses. A notepad. One piece.\"; "
 "bottom band over a soft dark gradient: in Inter Semibold 44 px cream, centred, y=1180: \"The Armour  •  Rs 5,850\"; under it in Inter Regular 28 px cream at 85% opacity, y=1245: \"Fits up to iPhone 17 Pro Max  •  Cash on delivery all over Pakistan\". "
 +LOGO.format(c="recoloured cream #F7F2EA", pos="bottom-centre at y=1290")+" "+FACTS+" MOOD: quiet confidence, premium, a statement not a brag; the headline challenges the other choice, never the buyer. "
 +REAL+" "+COMMON_DONT)
PROMPTS=[
 dict(n=1,title="ARMOUR · COLD: split-screen 'TWO PHONES. ONE POCKET.' (the proven cold format: loud comparison, question headline, pills, benefit row, price pill, Shop Now)",
  meta=["ANGLE: the two-phone man (attitude angle: the OTHER choice looks messy, the buyer looks organised). Format copied from W01 gloves and H1 Mocha.","UPLOAD: a clean photo of YOUR Armour (front view, brown, from your video stills) + Kordovan horse-head logo PNG","SAVE AS: ARM01_tof_armour_compare_split_twophones_v1.jpg","USED FOR: TOF Prospecting or the weekly test slot. Link: /products/the-armour-dual-mobile-wallet-with-notepad. utm_content = file name without .jpg"],p=COLD),
 dict(n=2,title="ARMOUR · WARM: cinematic desk scene 'Messy pockets are a choice.' (the proven warm format: world scene + provocative statement + price)",
  meta=["ANGLE: same two-phone man, shown to people who already visited. Statement headline in the style of the Clifford winner.","UPLOAD: the same Armour photo + logo PNG","SAVE AS: ARM02_warm_armour_static_messypockets_v1.jpg","USED FOR: Retarget / warm ad set after the cold test shows a signal. utm_content = file name without .jpg"],p=WARM)]
def build():
    path=os.path.join(OUT,"Kordovan_Armour_Ad_Prompts.pdf"); c=canvas.Canvas(path,pagesize=A4)
    cover(c,"Kordovan: Armour ad prompts (1 cold + 1 warm)",["Angle: 'The two-phone man'. Facts used come only from the live product page and the Founder's walkthrough video. Confirmed by the Founder Nov 30: the largest phone that fits is the iPhone 17 Pro Max. Still unconfirmed and left out: card count, refillable notepad, colours.","One prompt per page. Each is one self-contained block: paste the whole block into the image tool, upload the product photo + logo PNG, then check text spelling and that the wallet matches your real one.",
      "Cinematic video ads (4:5 and 9:16) were delivered separately."])
    for a in PROMPTS: prompt_page(c,f"Prompt {a['n']} · {a['title']}",a["meta"],a["p"])
    c.save(); return path
if __name__=="__main__":
    p=build(); print(p)
    dump=" ".join(a["p"] for a in PROMPTS)
    banned=re.compile(r"croc|snake|ostrich|exotic|\bfur\b|cigar|smok|tobacco|karachi|lahore|islamabad|workshop|black friday|\bcoin|full-grain|only \d+ left|PTA",re.I)
    scrub=dump.replace("no coins anywhere","").replace("no city names","").replace('no word "workshop"','').replace('no "Black Friday"','').replace("do not mention PTA or any phone legality","")
    print("BANNED HITS:",sorted(set(m.group(0).lower() for m in banned.finditer(scrub))))
