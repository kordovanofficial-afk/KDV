"""Razor angle-test STATIC creatives from the live website photos (no AI). Blurs the readable ID-card areas.
usage: python3 tools/ads/razor_static.py SRC_DIR OUT_DIR   (SRC_DIR holds the product PNGs)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
FONT = os.environ.get('FONTS', '/tmp/samples/fonts')
ESP, ALA, COG = (0x24, 0x1C, 0x16), (0xF7, 0xF2, 0xEA), (0xA0, 0x62, 0x3A)
fr = lambda s: ImageFont.truetype(f'{FONT}/fraunces.ttf', s)
it = lambda s: ImageFont.truetype(f'{FONT}/inter.ttf', s)
BLUR = [(150, 300, 310, 800), (690, 350, 860, 620)]   # readable ID-card areas on the 1121x1403 front shots

def prep(name, extra=()):
    im = Image.open(f'{SRC}/{name}.png').convert('RGB')
    bl = im.filter(ImageFilter.GaussianBlur(26))
    m = Image.new('L', im.size, 0); md = ImageDraw.Draw(m)
    for box in list(BLUR) + list(extra): md.rectangle(box, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14))
    im = Image.composite(bl, im, m)
    # feather photo edges so it blends into the page colour
    bg = im.getpixel((6, 6))
    f = Image.new('L', im.size, 0); ImageDraw.Draw(f).rectangle((40, 40, im.width - 40, im.height - 40), fill=255)
    f = f.filter(ImageFilter.GaussianBlur(30))
    im = Image.composite(im, Image.new('RGB', im.size, bg), f)
    im.info['bg'] = bg
    return im

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def card(im, head, sub, foot, size, text_top, img_box, fname):
    W, H = size
    c = Image.new('RGB', size, im.info.get('bg', ALA)); d = ImageDraw.Draw(c)
    x0, y0, x1, y1 = img_box
    ph = im.copy(); r = min((x1 - x0) / ph.width, (y1 - y0) / ph.height); ph = ph.resize((int(ph.width * r), int(ph.height * r)), Image.LANCZOS); c.paste(ph, (x0 + (x1 - x0 - ph.width) // 2, y0 + (y1 - y0 - ph.height) // 2))
    y = text_top
    for ln in wrap(d, head, fr(66 if W == 1080 else 60), W - 160):
        d.text((80, y), ln, font=fr(66 if W == 1080 else 60), fill=ESP); y += 78
    y += 8
    for ln in wrap(d, sub, it(32), W - 160):
        d.text((80, y), ln, font=it(32), fill=(0x5a, 0x4a, 0x3c)); y += 44
    d.text((80, H - (60 if H == 1350 else 360)), foot, font=it(28), fill=COG)
    c.save(f'{OUT}/{fname}.jpg', quality=92)

FOOT = 'The Razor  ·  Rs 2,450  ·  Top-grain leather  ·  Handcrafted in Pakistan'
ads = [
 ('a1_bulkkiller_allblack', 'KODO2AllBlack1', 'Your wallet should not show through your jeans.', 'Slim as a card. Cash, cards and ID in one thin frame.'),
 ('a2_thumbpush_redblack', 'KODO2RedBlack1', 'One thumb. Cards out.', 'The frame pushes your cards out. No digging at the counter.'),
 ('a3_staysin_blackbrown_cash', 'KODO_2_Black_brown_3', 'Cash in the band. Cards in the slot. Nothing slips.', 'Built to hold, so you can stop checking your pocket.'),
 ('a5_jacketpocket_allbrown', 'KODO2AllBrown1', 'Winter jackets have pockets. Wallets should not fill them.', 'A card-sized wallet that disappears into any jacket pocket.'),
 ('a6_rfid_brownblack', 'KODO2BrownBlack1', 'Your cards, silent to scanners.', 'Inner RFID lining under slim top-grain leather.'),
 ('a7_gift_allred', 'KODO2AllRed1', 'The smart gift for the guy who hates bulky wallets.', 'Pick his colour. Message us on WhatsApp for gift help.'),
]
for fname, src, head, sub in ads:
    im = prep(src)
    card(im, head, sub, FOOT, (1080, 1350), 70, (60, 440, 1020, 1300) if len(head) < 60 else (60, 520, 1020, 1310), fname + '_4x5')
    card(im, head, sub, FOOT, (1080, 1920), 260, (60, 700, 1020, 1560), fname + '_9x16')
# A4 carousel: six colours, one per card
names = [('KODO2Blackbrown1', 'Black Brown'), ('KODO2RedBlack1', 'Red Black'), ('KODO2AllBlack1', 'All Black'),
         ('KODO2BrownBlack1', 'Brown Black'), ('KODO2AllBrown1', 'All Brown'), ('KODO2AllRed1', 'All Red')]
for i, (src, nm) in enumerate(names, 1):
    im = prep(src); c = Image.new('RGB', (1080, 1080), im.info.get('bg', ALA)); d = ImageDraw.Draw(c)
    ph = im.copy(); ph.thumbnail((760, 900)); c.paste(ph, ((1080 - ph.width) // 2, 120))
    d.text((60, 36), 'Which one is yours?' if i == 1 else nm, font=fr(52), fill=ESP)
    d.text((60, 1020), f'The Razor  ·  {nm}  ·  Rs 2,450', font=it(28), fill=COG)
    if i == 1: d.text((60, 96), nm, font=it(28), fill=COG)
    c.save(f'{OUT}/a4_sixcolours_card{i}_{nm.replace(" ", "").lower()}.jpg', quality=92)
print('done', len(os.listdir(OUT)))
