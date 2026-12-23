"""A cat secretly running a Christmas bakery, drawn deterministically with PIL.

Rendered at 2x and downscaled to 1024x1024 for clean edges. No randomness:
every snowflake, bulb and flour print sits at a fixed coordinate, so two
runs produce byte-identical PNGs. The cat is caught mid-shift: chef hat,
apron, tray of gingerbread men, flour paw prints leading away.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024 * S
img = Image.new("RGB", (W, H), (246, 226, 196))
d = ImageDraw.Draw(img, "RGBA")


def sc(box):
    return tuple(v * S for v in box)


def rect(box, **kw):
    d.rectangle(sc(box), **kw)


def rrect(box, r, **kw):
    d.rounded_rectangle(sc(box), radius=r * S, **kw)


def ell(box, **kw):
    d.ellipse(sc(box), **kw)


def line(pts, fill, width=4):
    d.line([ (x * S, y * S) for x, y in pts ], fill=fill, width=width * S, joint="curve")


def poly(pts, **kw):
    d.polygon([ (x * S, y * S) for x, y in pts ], **kw)


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size * S)


def text(xy, s, size, fill, anchor="mm"):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size), fill=fill, anchor=anchor)


# --- room: warm wall, wooden floor -------------------------------------------
for i in range(64):  # soft vertical warmth gradient
    t = i / 63
    rect((0, i * 12, 1024, i * 12 + 12),
         fill=(int(250 - 26 * t), int(231 - 38 * t), int(198 - 48 * t)))
rect((0, 768, 1024, 1024), fill=(146, 96, 58))
for y in range(800, 1024, 44):
    line([(0, y), (1024, y)], (116, 72, 40), 3)
for x in range(60, 1024, 170):
    line([(x, 768), (x - 40, 1024)], (122, 78, 44), 3)

# --- window (left): snowy night, moon, wreath --------------------------------
rrect((56, 120, 316, 470), 18, fill=(38, 52, 92), outline=(96, 58, 34), width=14 * S)
line([(186, 120), (186, 470)], (96, 58, 34), 10)
line([(56, 295), (316, 295)], (96, 58, 34), 10)
ell((238, 148, 292, 202), fill=(250, 240, 200))  # moon
ell((224, 140, 274, 196), fill=(38, 52, 92))
for i in range(46):  # fixed snow
    x = 70 + (i * 97 + (i * i) * 13) % 232
    y = 138 + (i * 61 + (i * i) * 7) % 314
    r = 3 + (i % 3)
    ell((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 220))
# wreath on the window
ell((118, 330, 254, 466), outline=(42, 110, 58), width=30 * S)
for i in range(12):
    a = i * math.pi / 6
    x, y = 186 + 62 * math.cos(a), 398 + 62 * math.sin(a)
    ell((x - 9, y - 9, x + 9, y + 9), fill=(198, 44, 48))
poly([(186, 452), (160, 492), (186, 482), (212, 492)], fill=(198, 44, 48))  # bow tails
ell((172, 442, 200, 466), fill=(220, 60, 62))

# --- shelves (right) with jars and gingerbread houses ------------------------
for sy in (196, 330):
    rect((700, sy, 980, sy + 16), fill=(110, 68, 38))
for i, (jx, col) in enumerate([(724, (214, 90, 70)), (786, (240, 200, 110)),
                               (848, (120, 170, 90)), (910, (200, 140, 190))]):
    rrect((jx, 140, jx + 44, 196), 8, fill=col, outline=(120, 80, 50), width=3 * S)
    rect((jx + 4, 128, jx + 40, 142), fill=(150, 96, 54))
for hx in (716, 820, 918):  # gingerbread houses on lower shelf
    rect((hx, 282, hx + 56, 330), fill=(166, 104, 58))
    poly([(hx - 6, 284), (hx + 28, 248), (hx + 62, 284)], fill=(120, 70, 36))
    line([(hx - 6, 284), (hx + 28, 248), (hx + 62, 284)], (255, 250, 240), 6)
    rect((hx + 20, 302, hx + 36, 330), fill=(90, 52, 28))
    ell((hx + 8, 292, hx + 20, 304), fill=(255, 214, 120))
    ell((hx + 38, 292, hx + 50, 304), fill=(255, 214, 120))

# --- oven (right): glowing, tray of mince pies inside ------------------------
rrect((716, 470, 976, 800), 16, fill=(70, 74, 86), outline=(40, 42, 52), width=6 * S)
rrect((748, 540, 944, 716), 12, fill=(255, 150, 52), outline=(30, 30, 38), width=8 * S)
rrect((748, 540, 944, 716), 12, fill=(255, 190, 80, 90))
for px in (786, 846, 906):  # pies glowing in the oven
    ell((px - 24, 636, px + 24, 668), fill=(196, 116, 52))
    ell((px - 14, 628, px + 14, 650), fill=(226, 156, 80))
line([(748, 612), (944, 612)], (120, 60, 30), 6)
for kx in (772, 846, 920):  # knobs
    ell((kx - 16, 492, kx + 16, 524), fill=(200, 204, 214), outline=(40, 42, 52), width=3 * S)
    line([(kx, 508), (kx + 10, 498)], (40, 42, 52), 4)
rect((748, 736, 944, 752), fill=(52, 54, 64))  # handle bar
text((846, 780), "BAKING…", 26, (255, 214, 140))

# --- string lights across the top --------------------------------------------
bulb_cols = [(230, 60, 60), (250, 190, 60), (70, 180, 90), (70, 140, 230), (240, 130, 190)]
for strand, (y0, sag) in enumerate([(36, 70), (86, 56)]):
    pts = []
    for i in range(41):
        x = i * 1024 / 40
        y = y0 + sag * math.sin(math.pi * (x / 1024) * 3 + strand)
        pts.append((x, y))
    line(pts, (60, 90, 60), 3)
    for i in range(15):
        x = 34 + i * 68
        y = y0 + sag * math.sin(math.pi * (x / 1024) * 3 + strand)
        ell((x - 26, y - 6, x + 26, y + 46), fill=bulb_cols[(i + strand) % 5] + (60,))
        ell((x - 11, y + 2, x + 11, y + 30), fill=bulb_cols[(i + strand) % 5])
        rect((x - 5, y - 8, x + 5, y + 4), fill=(60, 60, 60))

# --- chalkboard sign ----------------------------------------------------------
rrect((48, 496, 324, 592), 10, fill=(44, 62, 54), outline=(110, 68, 38), width=8 * S)
text((186, 532), "MIDNIGHT BAKERY", 25, (255, 244, 214))
text((186, 566), "shhh… nobody's here", 19, (190, 220, 190))

# --- the cat: caught in charge, centre stage ---------------------------------
# tail curling out from behind the counter
line([(648, 700), (716, 716), (742, 664), (714, 622)], (232, 138, 54), 34)
line([(714, 622), (700, 600)], (250, 240, 226), 30)
# body in a red apron
ell((392, 470, 632, 790), fill=(240, 150, 64))
poly([(452, 560), (572, 560), (604, 790), (420, 790)], fill=(186, 44, 52))  # apron
line([(452, 560), (512, 500), (572, 560)], (186, 44, 52), 16)  # apron straps
rrect((472, 676, 552, 740), 10, outline=(255, 226, 200), width=5 * S)  # pocket
# head
ell((382, 252, 642, 512), fill=(244, 158, 70))
poly([(404, 300), (420, 196), (486, 262)], fill=(244, 158, 70))  # ears
poly([(620, 300), (604, 196), (538, 262)], fill=(244, 158, 70))
poly([(422, 282), (432, 228), (468, 262)], fill=(250, 196, 178))
poly([(602, 282), (592, 228), (556, 262)], fill=(250, 196, 178))
for sx in (462, 512, 562):  # tabby stripes
    line([(sx, 262), (sx, 300)], (206, 110, 40), 10)
# chef hat, slightly askew
ell((420, 150, 604, 262), fill=(255, 252, 246))
ell((452, 112, 572, 212), fill=(255, 252, 246))
rrect((428, 228, 596, 276), 12, fill=(255, 252, 246), outline=(214, 204, 190), width=4 * S)
ell((560, 196, 584, 220), fill=(246, 226, 196))  # flour smudge on hat
# caught! wide eyes glancing at the viewer
for ex in (462, 562):
    ell((ex - 34, 340, ex + 34, 412), fill=(255, 255, 255))
    ell((ex - 17, 356, ex + 17, 404), fill=(52, 120, 70))
    ell((ex - 8, 364, ex + 8, 398), fill=(24, 24, 24))
    ell((ex - 12, 360, ex - 2, 374), fill=(255, 255, 255))
line([(416, 330), (492, 318)], (160, 84, 32), 8)  # raised brows
line([(608, 330), (532, 318)], (160, 84, 32), 8)
poly([(496, 424), (528, 424), (512, 444)], fill=(226, 110, 120))  # nose
ell((488, 448, 536, 482), fill=(120, 52, 44))  # little "o" of surprise
ell((500, 462, 524, 480), fill=(240, 140, 150))
for side in (-1, 1):  # whiskers, one dusted with flour
    for i, dy in enumerate((-14, 0, 14)):
        line([(512 + side * 56, 432 + dy),
              (512 + side * 168, 420 + dy * 2)], (255, 250, 240), 4)
ell((404, 420, 452, 456), fill=(255, 252, 246, 200))  # flour on cheek
ell((580, 452, 622, 484), fill=(255, 252, 246, 160))

# --- arms holding a tray of gingerbread men ----------------------------------
line([(428, 580), (330, 640)], (240, 150, 64), 52)
line([(596, 580), (694, 640)], (240, 150, 64), 52)
rrect((268, 624, 756, 656), 12, fill=(176, 182, 196), outline=(110, 116, 132), width=4 * S)
for gx in (352, 452, 552, 652):  # gingerbread men on the tray
    ell((gx - 22, 540, gx + 22, 584), fill=(176, 110, 58))  # head
    rrect((gx - 20, 580, gx + 20, 632), 14, fill=(176, 110, 58))  # body
    line([(gx - 18, 596), (gx - 46, 578)], (176, 110, 58), 16)  # arms
    line([(gx + 18, 596), (gx + 46, 578)], (176, 110, 58), 16)
    ell((gx - 12, 556, gx - 4, 564), fill=(255, 250, 240))
    ell((gx + 4, 556, gx + 12, 564), fill=(255, 250, 240))
    for by in (592, 608):
        ell((gx - 5, by, gx + 5, by + 10), fill=(220, 60, 62))
ell((300, 616, 372, 664), fill=(250, 240, 226))  # paws gripping tray
ell((652, 616, 724, 664), fill=(250, 240, 226))
for tx in (322, 344, 674, 696):
    line([(tx, 626), (tx, 650)], (214, 188, 160), 4)

# --- counter with flour, rolling pin, cupcakes, milk -------------------------
rect((120, 742, 700, 776), fill=(128, 80, 46))
rect((140, 776, 680, 946), fill=(104, 62, 36))
for px in range(190, 680, 120):
    rrect((px, 806, px + 84, 922), 8, outline=(84, 48, 26), width=5 * S)
for i in range(26):  # flour dust on the counter
    x = 150 + (i * 83) % 520
    y = 748 + (i * 29) % 22
    ell((x - 16, y - 5, x + 16, y + 5), fill=(255, 252, 246, 190))
line([(176, 724), (300, 724)], (226, 190, 140), 26)  # rolling pin
line([(146, 724), (176, 724)], (160, 104, 58), 14)
line([(300, 724), (330, 724)], (160, 104, 58), 14)
ell((352, 700, 446, 742), fill=(250, 240, 220))  # dough blob
for cx, col in [(512, (240, 130, 170)), (576, (140, 210, 160)), (640, (250, 210, 110))]:
    poly([(cx - 26, 742), (cx + 26, 742), (cx + 18, 700), (cx - 18, 700)], fill=(214, 150, 90))
    ell((cx - 28, 672, cx + 28, 706), fill=col)
    ell((cx - 8, 654, cx + 8, 672), fill=(204, 40, 52))  # cherry
rrect((196, 648, 252, 742), 8, fill=(250, 250, 246), outline=(190, 190, 200), width=3 * S)
rect((196, 648, 252, 680), fill=(70, 140, 220))  # milk bottle label
text((224, 700), "MILK", 20, (70, 90, 120))

# --- flour paw prints sneaking across the floor -------------------------------
def paw(x, y, s=1.0, alpha=215):
    ell((x - 16 * s, y - 10 * s, x + 16 * s, y + 14 * s), fill=(255, 252, 246, alpha))
    for dx, dy in [(-20, -18), (-7, -24), (7, -24), (20, -18)]:
        ell((x + dx * s - 7 * s, y + dy * s - 8 * s,
             x + dx * s + 7 * s, y + dy * s + 8 * s), fill=(255, 252, 246, alpha))


for px, py, ps in [(84, 972, 0.9), (216, 992, 1.0), (352, 970, 0.9),
                   (492, 994, 1.0), (632, 972, 0.9), (772, 992, 1.0), (904, 970, 0.9)]:
    paw(px, py, ps)

# garland swag under the counter edge
for i in range(17):
    x = 140 + i * 33
    y = 786 + 16 * math.sin(i * math.pi / 4)
    ell((x - 15, y - 11, x + 15, y + 11), fill=(46, 116, 62))
    if i % 3 == 0:
        ell((x - 7, y + 4, x + 7, y + 18), fill=(210, 52, 56))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save("/output/entry.png", format="PNG", optimize=True)
    print("wrote /output/entry.png 1024x1024")


if __name__ == "__main__":
    main()
