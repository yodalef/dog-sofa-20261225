import os, math, random
from PIL import Image, ImageDraw

W = H = 1024
random.seed(7)
img = Image.new("RGB", (W, H), (246, 238, 222))
d = ImageDraw.Draw(img, "RGBA")

# wall / floor
d.rectangle([0, 700, W, H], fill=(196, 160, 120))
for x in range(0, W, 128):
    d.line([(x, 700), (x - 60, H)], fill=(175, 140, 100), width=4)
d.rectangle([0, 692, W, 706], fill=(170, 135, 95))
# rug
d.ellipse([90, 760, 934, 1010], fill=(168, 74, 74))
d.ellipse([140, 790, 884, 985], outline=(230, 200, 160), width=8)

# sofa behind: back, arms, torn cushion
d.rounded_rectangle([110, 330, 914, 760], 60, fill=(74, 110, 128), outline=(52, 82, 98), width=8)
d.rounded_rectangle([110, 330, 914, 520], 60, fill=(86, 124, 142))
d.rounded_rectangle([70, 470, 230, 790], 55, fill=(64, 98, 116), outline=(52, 82, 98), width=7)
d.rounded_rectangle([794, 470, 954, 790], 55, fill=(64, 98, 116), outline=(52, 82, 98), width=7)
# intact left cushion, exploded right cushion shell
d.rounded_rectangle([235, 545, 505, 735], 35, fill=(96, 136, 154), outline=(52, 82, 98), width=6)
d.rounded_rectangle([520, 545, 790, 735], 35, fill=(80, 118, 136), outline=(52, 82, 98), width=6)
# big tear in right cushion: jagged dark hole with stuffing bursting
tear = [(560, 600), (620, 565), (660, 615), (720, 575), (765, 640), (705, 665), (730, 715), (640, 700), (600, 725), (575, 660)]
d.polygon(tear, fill=(40, 58, 68))

def fluff(cx, cy, r, tone=0):
    base = [(255, 252, 245), (248, 243, 230), (240, 233, 216)][tone % 3]
    for dx, dy, rr in [(0, 0, r), (-r*0.6, r*0.2, r*0.7), (r*0.6, r*0.15, r*0.75), (-r*0.25, -r*0.45, r*0.65), (r*0.35, -r*0.4, r*0.6)]:
        d.ellipse([cx+dx-rr, cy+dy-rr*0.8, cx+dx+rr, cy+dy+rr*0.8], fill=base, outline=(215, 205, 185), width=3)

# stuffing erupting from tear
for cx, cy, r in [(640, 610, 62), (705, 640, 55), (590, 655, 48), (665, 690, 50), (745, 600, 40)]:
    fluff(cx, cy, r)
# fluff everywhere: sofa, floor, air
spots = [(180, 500, 34), (850, 480, 38), (300, 430, 28), (760, 400, 30), (150, 820, 52),
         (880, 850, 58), (250, 930, 46), (700, 945, 50), (480, 965, 42), (120, 680, 36),
         (920, 660, 40), (390, 780, 34), (620, 820, 36), (200, 300, 26), (830, 270, 28),
         (520, 250, 24), (90, 420, 30), (950, 380, 32)]
for i, (cx, cy, r) in enumerate(spots):
    fluff(cx, cy, r, i)
for _ in range(46):  # small airborne tufts
    cx, cy, r = random.randint(40, 984), random.randint(120, 900), random.randint(9, 22)
    fluff(cx, cy, r, random.randint(0, 2))

GOLD = (232, 178, 92); GOLD_D = (205, 146, 64); CREAM = (250, 228, 182); LINE = (120, 80, 38)
cx = 470  # dog centre, sitting proudly left-of-centre, in front of sofa
# tail sweeping, tip with fluff stuck
d.arc([cx+120, 700, cx+330, 880], start=300, end=110, fill=GOLD_D, width=52)
fluff(cx+300, 745, 30)
# haunches + body (upright, chest out)
d.ellipse([cx-185, 640, cx+185, 905], fill=GOLD, outline=LINE, width=6)
d.ellipse([cx-140, 470, cx+140, 810], fill=GOLD, outline=LINE, width=6)
d.ellipse([cx-88, 540, cx+88, 800], fill=CREAM)  # proud chest
# front legs straight, neat paws
for s in (-1, 1):
    d.rounded_rectangle([cx+s*95-34, 690, cx+s*95+34, 905], 30, fill=GOLD, outline=LINE, width=6)
    d.ellipse([cx+s*95-48, 868, cx+s*95+48, 922], fill=CREAM, outline=LINE, width=5)
    for t in (-18, 0, 18):
        d.line([(cx+s*95+t, 892), (cx+s*95+t, 912)], fill=LINE, width=4)
# one paw has fluff stuck to it (evidence)
fluff(cx+95, 885, 26)
# ears flopped
for s in (-1, 1):
    d.ellipse([cx+s*150-62, 250, cx+s*150+62, 480], fill=GOLD_D, outline=LINE, width=6)
# head held high
d.ellipse([cx-158, 205, cx+158, 505], fill=GOLD, outline=LINE, width=7)
d.ellipse([cx-92, 368, cx+92, 512], fill=CREAM)  # muzzle
# nose + smug innocent smile
d.ellipse([cx-36, 385, cx+36, 435], fill=(70, 45, 40))
d.ellipse([cx-22, 392, cx-4, 406], fill=(150, 120, 110))
d.arc([cx-58, 405, cx+2, 478], start=15, end=120, fill=LINE, width=7)
d.arc([cx-2, 405, cx+58, 478], start=60, end=165, fill=LINE, width=7)
# tongue tip peeking (sheepish)
d.rounded_rectangle([cx+8, 452, cx+52, 505], 20, fill=(238, 140, 150), outline=(190, 90, 105), width=4)
# big innocent eyes looking up-sideways, raised brows
for s in (-1, 1):
    ex = cx + s*78
    d.ellipse([ex-40, 288, ex+40, 372], fill=(255, 255, 255), outline=LINE, width=5)
    d.ellipse([ex-16, 296, ex+24, 346], fill=(60, 38, 26))       # pupil glancing up-right
    d.ellipse([ex+2, 300, ex+18, 318], fill=(255, 255, 255))      # sparkle
    d.arc([ex-52, 248, ex+52, 312], start=200, end=340, fill=LINE, width=9)  # raised brow
# rosy cheeks
d.ellipse([cx-150, 380, cx-92, 424], fill=(244, 170, 140, 160))
d.ellipse([cx+92, 380, cx+150, 424], fill=(244, 170, 140, 160))
# fluff stuck on head + crooked halo = "who, me?"
fluff(cx-70, 215, 34); fluff(cx+95, 235, 26)
d.ellipse([cx-95, 118, cx+95, 172], outline=(250, 205, 70), width=14)
d.ellipse([cx-95, 118, cx+95, 172], outline=(255, 230, 140), width=5)
# torn fabric scraps on the rug
for sx, sy, a in [(210, 880, 20), (820, 920, -30), (760, 800, 45)]:
    pts = [(sx + 55*math.cos(math.radians(a+t)), sy + 26*math.sin(math.radians(a+t))) for t in (0, 90, 180, 270)]
    d.polygon(pts, fill=(86, 124, 142), outline=(52, 82, 98), width=4)
# paw prints of fluff trailing from cushion to dog
for px, py in [(640, 880), (585, 915), (700, 925)]:
    fluff(px, py, 20)

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
img.save(os.path.join(out, "entry.png"))
print("wrote entry.png", img.size)
