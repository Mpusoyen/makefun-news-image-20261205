#!/usr/bin/env python3
"""Draw 'The Saturday Briefing — 5 December 2026', a 1024x1024 news broadsheet.
Authored in-session for make.fun news-image-20261205. All 36 stories from the
verified set; nothing fabricated. Deep teal + warm paper + vermilion identity.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)

# ---- palette: deep teal + warm paper + vermilion ----
TEAL_D = (10, 61, 58)      # deep teal (masthead)
TEAL = (14, 79, 74)        # teal
TEAL_L = (94, 139, 132)    # muted teal
PAPER = (247, 240, 223)    # warm paper
PAPER_D = (238, 228, 203)  # darker paper
INK = (28, 38, 36)         # near-black ink
VERM = (201, 67, 31)       # vermilion accent
VERM_D = (168, 52, 22)
GOLD = (201, 162, 39)
GREY = (92, 102, 98)
WHITE = (255, 253, 247)
SKY = (178, 214, 205)      # pale teal sky for scenes
SEA = (38, 110, 102)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def chip(x, y, label, bg, fg=WHITE):
    """Verification chip; returns width used."""
    f = SANS_B(9)
    w = int(d.textlength(label, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=bg)
    d.text((x + 6, y + 2), label, font=f, fill=fg)
    return w

CHIP_C = {"CONFIRMED": (18, 110, 74), "OFFICIAL": TEAL, "REPORTED": (120, 92, 30),
          "CLAIM": (120, 92, 30)}

def rule(x, y, w, color=VERM, h=3):
    d.rectangle([x, y, x + w, y + h], fill=color)

def sun(x, y, r, color=(232, 178, 60)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=color)
    for a in range(0, 360, 45):
        import math
        x2 = x + int((r + 7) * math.cos(math.radians(a)))
        y2 = y + int((r + 7) * math.sin(math.radians(a)))
        d.line([x + int(r * 0.9 * math.cos(math.radians(a))),
                y + int(r * 0.9 * math.sin(math.radians(a))), x2, y2], fill=color, width=2)

def person(x, y, s, shirt, pants):
    """Simple standing figure, s = height in px."""
    d.ellipse([x - s * 0.14, y, x + s * 0.14, y + s * 0.28], fill=(222, 184, 150))  # head
    d.rectangle([x - s * 0.16, y + s * 0.28, x + s * 0.16, y + s * 0.62], fill=shirt)  # torso
    d.rectangle([x - s * 0.14, y + s * 0.62, x - s * 0.02, y + s], fill=pants)
    d.rectangle([x + s * 0.02, y + s * 0.62, x + s * 0.14, y + s], fill=pants)

def tree(x, y, s, trunk=(90, 60, 35), leaf=(46, 110, 58)):
    d.rectangle([x - s * 0.05, y - s * 0.4, x + s * 0.05, y], fill=trunk)
    d.ellipse([x - s * 0.45, y - s * 1.1, x + s * 0.45, y - s * 0.3], fill=leaf)
    d.ellipse([x - s * 0.3, y - s * 0.9, x + s * 0.3, y - s * 0.25], fill=leaf)

def building(x, y, w, h, color, win=(250, 244, 224)):
    d.rectangle([x, y - h, x + w, y], fill=color)
    for wx in range(3):
        for wy in range(max(1, h // 16)):
            d.rectangle([x + 4 + wx * (w // 3), y - h + 5 + wy * 16,
                         x + 4 + wx * (w // 3) + 6, y - h + 13 + wy * 16], fill=win)

# ================= MASTHEAD =================
d.rectangle([0, 0, W, 128], fill=TEAL_D)
rule(0, 128, W, VERM, 4)
text(14, 10, "THE SATURDAY BRIEFING", SERIF_B(21), WHITE)
text(1010, 16, "make.fun  ·  DAILY NEWS IMAGE", SANS_B(10), (178, 214, 205), anchor="ra")
text(14, 38, "SATURDAY, 5 DECEMBER 2026", SERIF_B(44), WHITE)
rule(14, 92, 560, GOLD, 3)
text(14, 100, "36 STORIES  ·  10 REGIONS  ·  16 FIELDS  ·  EVERY STORY HAPPENED OR WAS FIRST REPORTED TODAY",
     SANS_B(11), (232, 220, 180))
text(1010, 100, "ALL TIMES UTC", SANS_B(10), (178, 214, 205), anchor="ra")

# ================= LEAD SCENE: CUBA AIRSPACE (x14..614, y132..352) =================
LX, LY, LW, LH = 14, 132, 600, 208
d.rectangle([LX, LY, LX + LW, LY + LH], fill=SKY)
sun(LX + 520, LY + 42, 22)
# clouds
for cx, cy, cw in [(90, 40, 90), (300, 28, 110), (430, 60, 80)]:
    d.ellipse([LX + cx, LY + cy, LX + cx + cw, LY + cy + 22], fill=WHITE)
    d.ellipse([LX + cx + 18, LY + cy - 8, LX + cx + cw - 10, LY + cy + 14], fill=WHITE)
# military jet crossing the sky (slim side profile + short contrail)
jx, jy = LX + 320, LY + 52
d.line([jx - 118, jy + 6, jx - 56, jy + 4], fill=WHITE, width=3)
d.polygon([(jx - 52, jy), (jx + 46, jy - 3), (jx + 56, jy + 1), (jx + 44, jy + 5),
           (jx - 48, jy + 5)], fill=(64, 74, 82))
d.polygon([(jx - 8, jy - 2), (jx + 10, jy - 18), (jx + 18, jy - 17), (jx + 12, jy - 1)],
          fill=(48, 58, 66))
d.polygon([(jx - 46, jy + 1), (jx - 56, jy - 12), (jx - 48, jy - 13), (jx - 40, jy)],
          fill=(48, 58, 66))
# Havana skyline: colonial buildings along the Malecon
d.rectangle([LX, LY + 168, LX + LW, LY + LH], fill=(58, 122, 112))  # sea band
for i in range(14):
    wx = LX + 6 + i * 20
    d.line([wx, LY + 176, wx + 14, LY + 176], fill=WHITE, width=2)
    d.line([wx, LY + 184, wx + 14, LY + 184], fill=(200, 230, 222), width=2)
for bx, bw, bh, col in [(20, 70, 58, (214, 138, 74)), (100, 55, 78, (176, 96, 66)),
                        (165, 80, 62, (232, 196, 120)), (255, 60, 86, (150, 84, 96)),
                        (325, 75, 66, (214, 138, 74)), (410, 60, 80, (96, 140, 120)),
                        (480, 70, 60, (176, 96, 66))]:
    building(LX + bx, LY + 168, bw, bh, col)
    # arched roofline
    d.pieslice([LX + bx - 2, LY + 168 - bh - 8, LX + bx + bw + 2, LY + 168 - bh + 8],
               180, 360, fill=col)
# palm trees
for px in [LX + 150, LX + 400, LX + 545]:
    d.line([px, LY + 168, px + 4, LY + 128], fill=(90, 60, 35), width=4)
    for ang in [-50, -20, 10, 40]:
        import math
        d.line([px + 4, LY + 128, px + 4 + int(22 * math.cos(math.radians(ang - 90))),
                LY + 128 + int(12 * math.sin(math.radians(ang - 90)))], fill=(46, 110, 58), width=3)
# seawall + caption strip (solid, so waves never cross the text)
d.rectangle([LX, LY + 164, LX + LW, LY + 172], fill=(240, 234, 214))
d.rectangle([LX, LY + LH - 22, LX + LW, LY + LH], fill=TEAL_D)
text(LX + 8, LY + LH - 18, "HAVANA — A MILITARY JET FLIES OVER THE CITY", SANS_B(10), WHITE)

# ================= LEAD TEXT (x626..1010) =================
TX = 626
text(TX, 140, "1  ·  CARIBBEAN  ·  DIPLOMACY", SANS_B(11), VERM)
text(TX, 160, "CUBA CONDEMNS", SERIF_B(30), INK)
text(TX, 192, "AIRSPACE VIOLATION", SERIF_B(30), INK)
rule(TX, 228, 120, VERM, 3)
lead_body = ("Cuba condemns a \u201cflagrant\u201d airspace violation after a "
             "military jet flies over Havana \u2014 the day\u2019s most widely "
             "reported world story.")
for i, ln in enumerate(wrap(lead_body, SANS(13), 384)):
    text(TX, 240 + i * 18, ln, SANS(13), INK)
chip(TX, 312, "REPORTED", CHIP_C["REPORTED"])
text(TX + 92, 313, "The Times of India + 4 outlets", SANS(10), GREY)
text(TX, 336, "As of 04:30 IST, 5 December 2026", SANS(9), GREY)

# ================= PICTURED SCENES 2–13 =================
# Each scene draws inside box (x, y, w, h): sky top ~55%, ground bottom.

def sc_putin(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 214, 226))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(226, 232, 236))
    # Kremlin-style towers with onion domes (heights relative to scene h)
    for tx, tw, thf, col in [(6, 26, 0.42, (150, 60, 52)), (44, 34, 0.58, (176, 96, 66)),
                            (92, 26, 0.46, (120, 60, 60)), (130, 34, 0.54, (150, 60, 52)),
                            (176, 26, 0.42, (176, 96, 66))]:
        th = h * thf
        d.rectangle([x + tx, y + h * 0.72 - th, x + tx + tw, y + h * 0.72], fill=col)
        d.ellipse([x + tx - 3, y + h * 0.72 - th - 10, x + tx + tw + 3, y + h * 0.72 - th + 3],
                  fill=GOLD)
        d.line([x + tx + tw / 2, y + h * 0.72 - th - 14, x + tx + tw / 2, y + h * 0.72 - th - 9],
               fill=INK, width=2)
    # red banner
    d.rectangle([x + 150, y + 4, x + w - 8, y + 16], fill=VERM)
    d.text((x + 154, y + 5), "MOSCOW", font=SANS_B(8), fill=WHITE)

def sc_stavropol(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 170))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(120, 110, 96))
    # chemical plant: tanks + chimneys + flame
    d.rectangle([x + 10, y + h * 0.5, x + 60, y + h * 0.66], fill=(140, 140, 132))
    d.ellipse([x + 66, y + h * 0.42, x + 106, y + h * 0.66], fill=(168, 168, 158))
    for cx in [120, 142, 164]:
        d.polygon([(x + cx, y + 8), (x + cx + 12, y + 8), (x + cx + 10, y + h * 0.66),
                   (x + cx + 2, y + h * 0.66)], fill=(96, 96, 90))
        d.ellipse([x + cx - 4, y + 2, x + cx + 16, y + 14], fill=(120, 120, 114))
    # flame burst + smoke
    d.polygon([(x + 130, y + 26), (x + 138, y + 8), (x + 146, y + 24), (x + 154, y + 10),
               (x + 162, y + 28), (x + 146, y + 34)], fill=(232, 120, 30))
    d.ellipse([x + 180, y + 6, x + 210, y + 22], fill=(200, 200, 196))
    d.ellipse([x + 196, y + 14, x + 224, y + 30], fill=(180, 180, 176))

def sc_lebanon(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 182))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(150, 138, 116))
    building(x + 8, y + h * 0.7, 52, 18, (176, 150, 110))
    building(x + 70, y + h * 0.7, 60, 24, (150, 120, 88))
    building(x + 140, y + h * 0.7, 56, 16, (190, 164, 124))
    # blast star + smoke over the street
    bx, by = x + 108, y + 18
    for k in range(8):
        import math
        a = k * 45
        d.line([bx, by, bx + int(16 * math.cos(math.radians(a))),
                by + int(16 * math.sin(math.radians(a)))], fill=(232, 140, 30), width=4)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(240, 190, 60))
    d.ellipse([x + 150, y + 4, x + 180, y + 18], fill=(160, 160, 156))
    d.ellipse([x + 168, y + 12, x + 196, y + 26], fill=(140, 140, 136))
    person(x + 30, y + h * 0.72, 14, (60, 90, 60), (40, 44, 48))
    person(x + 200, y + h * 0.72, 14, (90, 60, 60), (40, 44, 48))

def sc_rbi(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 190))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(120, 130, 110))
    # Mumbai skyline + bank with columns
    for bx, bw, bh in [(6, 26, 14), (36, 20, 18), (60, 30, 12)]:
        building(x + bx, y + h * 0.7, bw, bh, (150, 140, 120))
    d.rectangle([x + 100, y + h * 0.7 - 20, x + 196, y + h * 0.7], fill=(176, 140, 84))
    d.polygon([(x + 96, y + h * 0.7 - 20), (x + 148, y + h * 0.7 - 28), (x + 200, y + h * 0.7 - 20)],
              fill=(140, 104, 60))
    for cx in [110, 130, 150, 170]:
        d.rectangle([x + cx, y + h * 0.7 - 17, x + cx + 8, y + h * 0.7], fill=(240, 234, 214))
    # rising rate chart + 6%
    d.line([(x + 8, y + 26), (x + 40, y + 20), (x + 66, y + 22), (x + 92, y + 10)],
           fill=VERM, width=3)
    d.polygon([(x + 92, y + 10), (x + 84, y + 10), (x + 92, y + 2)], fill=VERM)
    d.text((x + 150, y + 6), "6%", font=SERIF_B(20), fill=VERM_D)

def sc_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    # chessboard, scaled to fit the scene
    bs = h * 0.92 / 8
    ox, oy = x + 6, y + h * 0.04
    for r in range(8):
        for c in range(8):
            col = PAPER if (r + c) % 2 == 0 else (60, 52, 44)
            d.rectangle([ox + c * bs, oy + r * bs, ox + (c + 1) * bs, oy + (r + 1) * bs], fill=col)
    d.rectangle([ox, oy, ox + 8 * bs, oy + 8 * bs], outline=INK, width=1)
    # two kings facing off
    for kx, col in [(x + 78, WHITE), (x + 108, (40, 40, 44))]:
        d.ellipse([kx - 9, y + h * 0.42, kx + 9, y + h * 0.42 + 18], fill=col, outline=INK)
        d.polygon([(kx - 7, y + h * 0.42), (kx, y + h * 0.42 - 9), (kx + 7, y + h * 0.42)],
                  fill=col, outline=INK)
    # clock chip
    d.rounded_rectangle([x + 140, y + 4, x + w - 6, y + 20], radius=4, fill=INK)
    d.text((x + 147, y + 7), "41 MOVES", font=SANS_B(9), fill=WHITE)
    # a pawn pair on the table
    for px, col in [(x + 150, WHITE), (x + 168, (40, 40, 44))]:
        d.ellipse([px - 6, y + h * 0.62, px + 6, y + h * 0.62 + 12], fill=col, outline=INK)

def sc_horn(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 214, 150))
    sun(x + w - 34, y + 16, 13)
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(198, 158, 92))
    # acacia tree
    d.line([x + 30, y + h * 0.68, x + 30, y + h * 0.4], fill=(90, 60, 35), width=4)
    d.ellipse([x + 8, y + h * 0.28, x + 52, y + h * 0.44], fill=(70, 110, 52))
    # aid sacks + grain + UN flag
    for sx in [90, 118, 146]:
        d.ellipse([x + sx, y + h * 0.62, x + sx + 24, y + h * 0.78], fill=(232, 222, 190),
                  outline=(150, 130, 90))
    d.line([x + 180, y + h * 0.68, x + 180, y + h * 0.3], fill=INK, width=2)
    d.rectangle([x + 180, y + h * 0.3, x + 212, y + h * 0.46], fill=(40, 90, 160))
    d.ellipse([x + 190, y + h * 0.33, x + 202, y + h * 0.43], fill=WHITE)
    d.text((x + 8, y + 4), "$2.8bn", font=SERIF_B(13), fill=(30, 70, 50))

def sc_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 178, 182))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(120, 118, 104))
    # grey rain clouds
    for cx in [10, 70, 140]:
        d.ellipse([x + cx, y + 2, x + cx + 60, y + 16], fill=(110, 118, 122))
        d.ellipse([x + cx + 12, y - 2, x + cx + 48, y + 10], fill=(128, 136, 140))
    # rain streaks
    for rx in range(6, w, 18):
        d.line([x + rx, y + 18, x + rx - 4, y + 34], fill=(90, 120, 140), width=2)
    # tents
    for tx, col in [(10, (226, 214, 182)), (80, (200, 190, 160)), (150, (226, 214, 182))]:
        d.polygon([(x + tx, y + h * 0.7), (x + tx + 30, y + h * 0.42),
                   (x + tx + 60, y + h * 0.7)], fill=col, outline=(120, 110, 90))
        d.polygon([(x + tx + 24, y + h * 0.7), (x + tx + 30, y + h * 0.58),
                   (x + tx + 36, y + h * 0.7)], fill=(90, 80, 60))
    # puddles
    for px in [20, 110, 180]:
        d.ellipse([x + px, y + h * 0.82, x + px + 34, y + h * 0.92], fill=(90, 130, 150))

def sc_vance(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 228))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(150, 140, 120))
    # three flags on poles: US, Qatar (maroon), UAE
    def flag(fx, cols):
        d.line([x + fx, y + 4, x + fx, y + h * 0.8], fill=INK, width=2)
        for i, c in enumerate(cols):
            d.rectangle([x + fx + 2, y + 4 + i * 6, x + fx + 34, y + 4 + (i + 1) * 6], fill=c)
    flag(14, [(176, 40, 40), WHITE, (40, 60, 120)])
    flag(66, [(140, 40, 70), (140, 40, 70), (140, 40, 70)])
    flag(118, [(30, 120, 60), WHITE, (30, 30, 30)])
    # meeting table + handshake figures
    d.rectangle([x + 150, y + h * 0.62, x + w - 8, y + h * 0.72], fill=(120, 84, 52))
    person(x + 168, y + h * 0.42, 18, (30, 60, 100), (30, 34, 40))
    person(x + 196, y + h * 0.42, 18, (140, 40, 70), (30, 34, 40))
    d.line([x + 176, y + h * 0.55, x + 190, y + h * 0.55], fill=(222, 184, 150), width=3)

def sc_bolton(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 214, 196))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(150, 142, 126))
    # courthouse facade
    d.rectangle([x + 30, y + h * 0.72 - 20, x + 190, y + h * 0.72], fill=(232, 226, 210))
    d.polygon([(x + 24, y + h * 0.72 - 20), (x + 110, y + h * 0.72 - 28),
               (x + 196, y + h * 0.72 - 20)], fill=(200, 188, 160))
    for cx in [44, 74, 104, 134, 164]:
        d.rectangle([x + cx, y + h * 0.72 - 17, x + cx + 8, y + h * 0.72], fill=(180, 168, 140))
    # gavel + bars
    d.line([x + 200, y + 10, x + 214, y + 24], fill=(90, 60, 35), width=5)
    d.rectangle([x + 196, y + 6, x + 212, y + 14], fill=(120, 84, 52))
    for bx in [8, 18]:
        d.line([x + bx, y + 6, x + bx, y + 34], fill=(60, 60, 64), width=3)

def sc_forthood(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 216, 226))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(140, 148, 138))
    # supreme court style building + flag at half staff
    d.rectangle([x + 40, y + h * 0.72 - 20, x + 180, y + h * 0.72], fill=(238, 236, 228))
    d.polygon([(x + 34, y + h * 0.72 - 20), (x + 110, y + h * 0.72 - 28),
               (x + 186, y + h * 0.72 - 20)], fill=(210, 204, 186))
    for cx in [56, 86, 116, 146]:
        d.rectangle([x + cx, y + h * 0.72 - 17, x + cx + 9, y + h * 0.72], fill=(186, 176, 152))
    d.line([x + 14, y + 4, x + 14, y + h * 0.72], fill=INK, width=2)
    d.rectangle([x + 16, y + 16, x + 44, y + 30], fill=(176, 40, 40))
    d.rectangle([x + 16, y + 16, x + 44, y + 30], outline=WHITE)
    # scales of justice
    d.line([x + 196, y + 20, x + 196, y + 44], fill=INK, width=2)
    d.line([x + 182, y + 22, x + 210, y + 22], fill=INK, width=2)
    d.polygon([(x + 182, y + 22), (x + 176, y + 32), (x + 188, y + 32)], fill=GOLD)
    d.polygon([(x + 210, y + 22), (x + 204, y + 32), (x + 216, y + 32)], fill=GOLD)

def sc_cheetah(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 214, 150))
    sun(x + w - 30, y + 14, 12)
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(198, 158, 92))
    # mother cheetah: body, head, tail, spots
    d.ellipse([x + 66, y + h * 0.52, x + 136, y + h * 0.72], fill=(214, 164, 92))
    d.ellipse([x + 132, y + h * 0.44, x + 156, y + h * 0.6], fill=(214, 164, 92))
    d.polygon([(x + 68, y + h * 0.58), (x + 46, y + h * 0.5), (x + 50, y + h * 0.6),
               (x + 70, y + h * 0.66)], fill=(214, 164, 92))
    for sx, sy in [(84, 0.58), (102, 0.56), (120, 0.6), (80, 0.64), (112, 0.66), (142, 0.5)]:
        d.ellipse([x + sx, y + h * sy, x + sx + 5, y + h * sy + 5], fill=(60, 44, 30))
    for lx in [80, 98, 116, 130]:
        d.line([x + lx, y + h * 0.7, x + lx, y + h * 0.86], fill=(214, 164, 92), width=5)
    # four cubs
    for cx in [162, 174, 186, 198]:
        d.ellipse([x + cx, y + h * 0.72, x + cx + 12, y + h * 0.82], fill=(226, 182, 110))
        d.ellipse([x + cx + 9, y + h * 0.68, x + cx + 16, y + h * 0.75], fill=(226, 182, 110))
    d.text((x + 8, y + 4), "4 CUBS · 66 TOTAL", font=SANS_B(10), fill=(30, 70, 50))

def sc_elnino(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 52, 78))
    d.text((x + 6, y + 3), "INTO 2027", font=SANS_B(9), fill=(240, 200, 120))
    # globe, scaled to the scene
    cx, cy, r = x + w / 2, y + h * 0.54, h * 0.36
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 140, 180))
    d.ellipse([cx - r + 4, cy - r + 5, cx - r + 14, cy - r + 12], fill=(90, 150, 90))
    d.ellipse([cx + 1, cy + 2, cx + 11, cy + 9], fill=(90, 150, 90))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 220, 230), width=2)
    # warm band across the Pacific
    d.arc([cx - r + 1, cy - 6, cx + r - 1, cy + 6], 0, 360, fill=(232, 120, 40), width=3)
    # storm clouds + waves + sun
    d.ellipse([x + 168, y + 4, x + 210, y + 14], fill=(200, 210, 220))
    sun(x + 22, y + h * 0.8, 6)
    for wy in [0.88]:
        for wx in range(0, w, 26):
            d.arc([x + wx, y + h * wy, x + wx + 24, y + h * wy + 8], 180, 360,
                  fill=(120, 190, 210), width=2)

SCENES = {2: sc_putin, 3: sc_stavropol, 4: sc_lebanon, 5: sc_rbi, 6: sc_chess,
          7: sc_horn, 8: sc_gaza, 9: sc_vance, 10: sc_bolton, 11: sc_forthood,
          12: sc_cheetah, 13: sc_elnino}

CARDS = [
    (2, "PUTIN: TAKE DONBAS BY FORCE", "Europe · Conflict", "REPORTED", "RSOE-EDIS"),
    (3, "UKRAINE HITS STAVROPOL PLANT", "Europe · Conflict", "REPORTED", "RSOE-EDIS"),
    (4, "GRENADE BLAST WOUNDS 3 IN LEBANON", "Middle East · Conflict", "CONFIRMED", "Al Jazeera"),
    (5, "RBI HIKES RATE TO 6%", "South Asia · Markets", "OFFICIAL", "Reserve Bank of India"),
    (6, "GUKESH–SINDAROV: 41-MOVE DRAW", "Europe · Sport", "REPORTED", "The Hindu"),
    (7, "UN APPEALS $2.8BN: HORN OF AFRICA", "Africa · Humanitarian", "OFFICIAL", "United Nations"),
    (8, "GAZA RAINS FLOOD DISPLACED CAMPS", "Middle East · Humanitarian", "REPORTED", "JagranJosh"),
    (9, "VANCE MEETS QATAR, UAE ON IRAN", "North America · Diplomacy", "REPORTED", "Newsmriti"),
    (10, "BOLTON SENTENCED TO SIX MONTHS", "North America · Law", "REPORTED", "Newsmriti"),
    (11, "FORT HOOD EXECUTION GOES AHEAD", "North America · Law", "REPORTED", "BBC"),
    (12, "CHEETAH CUBS AT KUNO", "South Asia · Science", "REPORTED", "JagranJosh"),
    (13, "WMO: EL NINO TO PERSIST INTO 2027", "Global · Climate", "OFFICIAL", "WMO"),
]

# ================= PICTURED GRID 2–13 =================
GX, GY, CW, CH, CGAP, RGAP = 14, 344, 240, 84, 8, 4
for i, (num, head, region, ver, src) in enumerate(CARDS):
    cx = GX + (i % 4) * (CW + CGAP)
    cy = GY + (i // 4) * (CH + RGAP)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=WHITE, outline=(200, 190, 164))
    d.rectangle([cx, cy, cx + 26, cy + 14], fill=VERM)
    d.text((cx + 4, cy + 1), str(num), font=SANS_B(10), fill=WHITE)
    SCENES[num](cx + 3, cy + 16, CW - 6, 40)
    lines = wrap(head, SANS_B(10), CW - 8)
    ly = cy + 58
    for ln in lines[:1]:
        text(cx + 4, ly, ln, SANS_B(10), INK)
    meta = f"{region} — {ver} · {src}"
    text(cx + 4, cy + CH - 13, meta, SANS(7), GREY)

# ================= UTC TIMELINE =================
TY = 608
text(14, TY, "THE DAY IN UTC", SANS_B(11), VERM)
rule(14, TY + 15, 996, TEAL_L, 2)
STOPS = [
    ("00:37", "Lebanon blast reported;\nchess Game 9 draw"),
    ("03:00", "Bitcoin $49,681\n(overnight reading)"),
    ("MORNING", "RBI hikes to 6%;\nKuno cubs born"),
    ("MIDDAY", "UN $2.8bn appeal;\nGambia votes"),
    ("AFTERNOON", "Vance meets Qatar,\nUAE on Iran"),
    ("EVENING", "Cuba condemns\nthe airspace violation"),
]
for i, (t, lab) in enumerate(STOPS):
    sx = 70 + i * 176
    d.ellipse([sx - 5, TY + 22, sx + 5, TY + 32], fill=VERM, outline=WHITE, width=2)
    text(sx, TY + 36, t, SANS_B(10), INK, anchor="ma")
    for j, ln in enumerate(lab.split("\n")):
        text(sx, TY + 48 + j * 10, ln, SANS(8), GREY, anchor="ma")

# ================= MAP + RAIL =================
MY = 678
text(14, MY, "WHERE IT HAPPENED", SANS_B(11), VERM)
text(356, MY, "ALSO ON\u2026  (14\u201336)", SANS_B(11), VERM)
rule(14, MY + 15, 996, TEAL_L, 2)

# --- schematic world map (x14..344, y698..916) ---
MX, MY2, MW, MH = 14, 698, 330, 218
d.rectangle([MX, MY2, MX + MW, MY2 + MH], fill=(214, 232, 226), outline=(180, 196, 186))
# rough continents (equirectangular sketch, offset into the map box)
def mp(pts):
    return [(MX + px, MY2 + py) for px, py in pts]
d.polygon(mp([(24, 30), (70, 18), (120, 26), (128, 52), (96, 66), (60, 78), (30, 62)]),
          fill=(150, 178, 140))  # N America
d.polygon(mp([(96, 96), (128, 92), (138, 122), (120, 152), (104, 128)]), fill=(130, 168, 122))  # S America
d.polygon(mp([(168, 30), (196, 22), (214, 34), (206, 52), (182, 56), (168, 46)]), fill=(150, 178, 140))  # Europe
d.polygon(mp([(168, 74), (206, 70), (224, 92), (212, 138), (192, 156), (176, 118)]),
          fill=(150, 178, 140))  # Africa
d.polygon(mp([(216, 26), (300, 20), (322, 48), (300, 84), (258, 96), (232, 66), (214, 52)]),
          fill=(150, 178, 140))  # Asia
d.polygon(mp([(286, 140), (312, 138), (318, 154), (296, 162), (284, 152)]), fill=(150, 178, 140))  # Australia
d.text((MX + 8, MY2 + MH - 16), "ATLANTIC", font=SANS(7), fill=(90, 120, 116))
d.text((MX + 240, MY2 + 120), "PACIFIC", font=SANS(7), fill=(90, 120, 116))

def lonlat(lon, lat):
    return MX + (lon + 170) / 360 * MW, MY2 + (82 - lat) / 164 * MH

PINS = {1: (-82, 23, "HAVANA"), 2: (37, 55, "MOSCOW"), 3: (42, 45, "STAVROPOL"),
        4: (36, 34, "LEBANON"), 5: (73, 19, "MUMBAI"), 6: (6, 46, "GENEVA"),
        7: (46, 4, "HORN OF AFRICA"), 8: (34, 31, "GAZA"), 9: (-77, 39, "WASHINGTON"),
        10: (-77, 39, "WASHINGTON"), 11: (-98, 31, "FORT HOOD"), 12: (78, 23, "KUNO"),
        13: (-140, 0, "PACIFIC")}
PIN_OFF = {1: (-4, -26), 2: (6, -26), 3: (8, -8), 4: (8, -26), 5: (6, 4), 6: (-30, -26),
           7: (6, 2), 8: (-14, -26), 9: (-6, -26), 10: (10, 6), 11: (-46, 12), 12: (-30, 8),
           13: (-10, -26)}
for n, (lon, lat, _lab) in PINS.items():
    px, py = lonlat(lon, lat)
    if n == 10:  # same city as 9 (Washington): offset with a connector line
        wx, wy = lonlat(-77, 39)
        px, py = wx + 20, wy + 16
        d.line([wx, wy, px, py], fill=VERM, width=1)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=VERM, outline=WHITE, width=2)
    d.text((px, py - 6), str(n), font=SANS_B(9), fill=WHITE, anchor="mm")
# pin labels (small, offset to avoid collisions; pin 10 shares Washington with 9)
for n, (lon, lat, lab) in PINS.items():
    if n == 10:
        continue
    px, py = lonlat(lon, lat)
    ox, oy = PIN_OFF[n]
    text(px + ox, py + oy, lab, SANS_B(7), INK)

# Europe zoom inset (bottom-right of map)
IX, IY, IW, IH = 224, 830, 120, 82
d.rectangle([IX, IY, IX + IW, IY + IH], fill=(232, 240, 234), outline=INK, width=1)
text(IX + 4, IY + 3, "EUROPE — ZOOM", SANS_B(8), TEAL_D)
d.polygon([(IX + 18, IY + 22), (IX + 70, IY + 18), (IX + 96, IY + 34), (IX + 80, IY + 62),
           (IX + 40, IY + 66), (IX + 20, IY + 46)], fill=(150, 178, 140))
for n, (lx, ly) in {6: (34, 52), 2: (92, 26), 3: (100, 44)}.items():
    px, py = IX + lx, IY + ly
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=VERM, outline=WHITE, width=2)
    d.text((px, py - 5), str(n), font=SANS_B(8), fill=WHITE, anchor="mm")
d.text((IX + 4, IY + IH - 12), "2 Moscow · 3 Stavropol · 6 Geneva", font=SANS(7), fill=GREY)

# --- rail 14–36 (x356..1010, two columns) ---
RAIL = [
    (14, "SAROV NUCLEAR CENTRE FIRE KILLS FIVE", "Europe · Energy", "REPORTED", "JagranJosh"),
    (15, "SYRIA WON'T PAY ASSAD-ERA DEBTS", "Middle East · Politics", "REPORTED", "JagranJosh"),
    (16, "JOSHUA WONG APPEALS 10-YEAR TERM", "East Asia · Law", "REPORTED", "JagranJosh"),
    (17, "CHINA JAILS US RESEARCHER MIN ZIN", "East Asia · Diplomacy", "REPORTED", "JagranJosh"),
    (18, "HASINA PLANS DECEMBER RETURN", "South Asia · Politics", "REPORTED", "JagranJosh"),
    (19, "DUTERTE BLASTS 'PERSECUTION'", "Southeast Asia · Politics", "REPORTED", "The Times of India"),
    (20, "ADB APPROVES $350M FOR BANGLADESH SCHOOLS", "South Asia · Development", "OFFICIAL", "Asian Development Bank"),
    (21, "MACRON: HIRE THE YOUNG DESPITE AI", "Europe · Politics", "REPORTED", "Studmentor"),
    (22, "GERMANY SUMMONS RUSSIAN AMBASSADOR", "Europe · Diplomacy", "REPORTED", "Studmentor"),
    (23, "GAGAN NARANG LEADS IOA UNOPPOSED", "South Asia · Sport", "REPORTED", "JagranJosh"),
    (24, "BARODA, ANDHRA REACH SMAT FINAL", "South Asia · Sport", "REPORTED", "Cricbuzz"),
    (25, "TRUMP DEFENDS HUANG AFTER GRILLING", "North America · Tech", "REPORTED", "Newsmriti"),
    (26, "SPICEJET GROUNDS FLIGHTS DEC 5–10", "South Asia · Transport", "REPORTED", "The Indian Express"),
    (27, "AMARINDER BACK IN CONGRESS", "South Asia · Politics", "REPORTED", "Newsmriti"),
    (28, "MAMATA APOLOGISES TO BENGAL VOTERS", "South Asia · Politics", "REPORTED", "Newsmriti"),
    (29, "KASHMIR RAINS END DRY SPELL", "South Asia · Weather", "REPORTED", "Newsmriti"),
    (30, "ONE RAISES LATAM FUEL SURCHARGES", "Latin America · Trade", "OFFICIAL", "Ocean Network Express"),
    (31, "87 FOSSIL SKULLS TEST HUMAN EVOLUTION", "Global · Science", "REPORTED", "Newsmriti"),
    (32, "GAMBIA VOTES FOR PRESIDENT", "Africa · Politics", "REPORTED", "Ukumbi Afrika"),
    (33, "TRUMP LOSES BID TO SELL SEIZED TANKER", "North America · Law", "REPORTED", "Newsmriti"),
    (34, "CHANCELLOR CONFIRMS £1.2BN MINERS' PENSION MOVE", "Europe · Markets", "REPORTED", "Newsmriti"),
    (35, "UPPSC CANDIDATES' CANDLE MARCH", "South Asia · Education", "REPORTED", "Newsmriti"),
    (36, "NAIDU HAILS WOMEN'S QUOTA BILL", "South Asia · Politics", "REPORTED", "Newsmriti"),
]
for i, (num, head, region, ver, src) in enumerate(RAIL):
    col = i // 12
    row = i % 12
    rx = 356 + col * 332
    ry = 696 + row * 18.5
    text(rx, ry, f"{num}", SANS_B(10), VERM)
    text(rx + 22, ry, head, SANS_B(9), INK)
    text(rx + 22, ry + 10, f"{region} — {ver} · {src}", SANS(7), GREY)

# ================= DAY IN NUMBERS + REGION TALLY =================
NY = 922
d.rectangle([0, NY, W, NY + 34], fill=TEAL)
text(14, NY + 4, "DAY IN NUMBERS:", SANS_B(10), GOLD)
text(14, NY + 18, "4 cubs  ·  66 cheetahs  ·  6% RBI rate  ·  $2.8bn appeal  ·  41 moves  ·  3 soldiers hurt",
     SANS(10), WHITE)
text(1010, NY + 4, "REGIONS:", SANS_B(10), GOLD, anchor="ra")
text(1010, NY + 18, "S. Asia 12 · Europe 7 · N. Am. 5 · M. East 3 · E. Asia 2 · Africa 2 · "
                     "Global 2 · Carib. 1 · Lat. Am. 1 · SE Asia 1",
     SANS(9), WHITE, anchor="ra")

# ================= FOOTER: DATE CHECK + LEGEND =================
FY = 962
d.rectangle([0, FY, W, H], fill=PAPER_D)
rule(0, FY, W, VERM, 3)
text(14, FY + 8, "DATE CHECK — NOT 5 DECEMBER, LEFT OUT:", SANS_B(9), VERM_D)
dc = ("Bitcoin below $50,000 (Fri 4 Dec) · Kyiv day of mourning (Fri 4 Dec) · Kim Jong Un heads home "
      "from China (Thu 3 Dec) · NSA post-quantum plea (Wed 2 Dec) · China space-weapon test (Thu 4 Dec) · "
      "Kenya pumps crude (Wed 3 Dec) · Dangote shares −10% (Wed 3 Dec) · Ghana inflation 5.4% (Wed 3 Dec) · "
      "Buffett & Caine deaths (Mon 1 Dec) · Aleutian 7.5 quake (Sun 29 Nov)")
for i, ln in enumerate(wrap(dc, SANS(8), 996)):
    text(14, FY + 21 + i * 11, ln, SANS(8), INK)
ly = FY + 21 + len(wrap(dc, SANS(8), 996)) * 11 + 2
text(14, ly, "CHIPS:  CONFIRMED = officially confirmed  ·  OFFICIAL = from the institution  ·  "
             "REPORTED = as reported today  ·  CLAIM = as claimed", SANS_B(8), TEAL_D)
text(1010, ly, "THE SATURDAY BRIEFING · 5 DEC 2026", SANS_B(8), TEAL_D, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png")
