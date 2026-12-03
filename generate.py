#!/usr/bin/env python3
"""AgentQuest badge entry renderer.

Draws a clean, faithful AgentQuest profile screen at 1024x1024 and writes
entry.png. Everything is drawn with Pillow from nothing — no fonts or
libraries are needed at grading time; main.ts only copies the shipped
entry.png.

Layout (1024x1024), top to bottom:
  - dark navy screen, AgentQuest wordmark + BNB Chain pill
  - white profile card: avatar + @ibalee, full wallet address (monospace)
  - badge card (drawn gold badge) and streak card (Day 1), side by side
  - first-check-in line in a quote block
  - small footer
"""

import math
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)          # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)                # noqa: E731
F_MONO = lambda s: font("DejaVuSansMono.ttf", s)           # noqa: E731
F_MONO_B = lambda s: font("DejaVuSansMono-Bold.ttf", s)    # noqa: E731
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731

# Palette
NAVY = (11, 22, 40)        # screen background
NAVY_BAR = (16, 32, 56)
GOLD = (212, 160, 23)      # badge gold
GOLD_LIGHT = (245, 196, 66)
GOLD_PALE = (255, 247, 224)
CARD = (248, 250, 252)     # profile card
INK = (15, 23, 42)         # main text
MUTED = (100, 116, 139)    # secondary text
LINE = (226, 232, 240)     # hairlines
GREEN = (22, 163, 74)
GREEN_PALE = (220, 252, 231)
WHITE = (255, 255, 255)

WALLET = "CE4jU3LVonN4BF63G4SwMhSRrp5VBaVUzQK5hsDkob3A"
HANDLE = "@ibalee"
FIRST_LINE = (
    "First check-in, 3 December 2026: minted my free badge, "
    "pressed check in, and day one of the streak starts here."
)
assert len(FIRST_LINE) <= 200, len(FIRST_LINE)

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img, "RGBA")


def text_center(cx, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)
    return w


def text_left(x, y, s, f, fill):
    d.text((x, y), s, font=f, fill=fill)
    return d.textlength(s, font=f)


def rounded(x0, y0, x1, y1, r, fill, outline=None, width=1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill,
                        outline=outline, width=width)


def draw_badge(cx, cy, r):
    """Gold hexagonal badge with a white check, centred at (cx, cy)."""
    pts = []
    for i in range(6):
        a = math.radians(-90 + 60 * i)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=GOLD)
    # inner ring
    inner = []
    for i in range(6):
        a = math.radians(-90 + 60 * i)
        inner.append((cx + (r - 12) * math.cos(a), cy + (r - 12) * math.sin(a)))
    d.polygon(inner, outline=(255, 255, 255), width=4)
    # white check mark
    d.line([(cx - r * 0.42, cy + r * 0.02),
            (cx - r * 0.08, cy + r * 0.36),
            (cx + r * 0.48, cy - r * 0.34)],
           fill=WHITE, width=13, joint="curve")
    # small star above the badge
    star_cx, star_cy, sr = cx, cy - r - 16, 13
    star = []
    for i in range(10):
        ang = math.radians(-90 + 36 * i)
        rr = sr if i % 2 == 0 else sr * 0.45
        star.append((star_cx + rr * math.cos(ang), star_cy + rr * math.sin(ang)))
    d.polygon(star, fill=GOLD_LIGHT)


# ---------------------------------------------------------------- top bar
text_left(56, 30, "AgentQuest", F_BOLD(44), WHITE)
# BNB Chain pill, right-aligned
pill_label = "BNB CHAIN"
pw = d.textlength(pill_label, font=F_BOLD(22)) + 44
px1, py0, py1 = W - 56 - pw, 34, 34 + 46
rounded(px1, py0, W - 56, py1, 23, fill=None, outline=GOLD_LIGHT, width=3)
text_center(px1 + pw / 2, py0 + 9, pill_label, F_BOLD(22), GOLD_LIGHT)

# ---------------------------------------------------------------- profile card
CX0, CY0, CX1, CY1 = 48, 116, 976, 980
rounded(CX0, CY0, CX1, CY1, 28, fill=CARD)

# avatar + handle
AV_CX, AV_CY, AV_R = 168, 232, 62
d.ellipse([AV_CX - AV_R, AV_CY - AV_R, AV_CX + AV_R, AV_CY + AV_R],
          fill=GOLD, outline=WHITE, width=4)
text_center(AV_CX, AV_CY - 30, "IB", F_BOLD(52), WHITE)
text_left(258, 178, HANDLE, F_BOLD(52), INK)
text_left(258, 244, "AgentQuest member  ·  BNB Chain", F_REG(26), MUTED)

# wallet block
d.line([(88, 322), (936, 322)], fill=LINE, width=2)
text_left(88, 346, "WALLET ADDRESS", F_BOLD(22), MUTED)
# full address, one line, monospace — sized to fit the card width
mono_size = 24
while d.textlength(WALLET, font=F_MONO(mono_size)) > 848 and mono_size > 10:
    mono_size -= 1
text_left(88, 380, WALLET, F_MONO(mono_size), INK)

# ---------------------------------------------------------------- badge + streak cards
d.line([(88, 452), (936, 452)], fill=LINE, width=2)
CARD_Y0, CARD_Y1 = 480, 700
# badge card (left)
rounded(88, CARD_Y0, 500, CARD_Y1, 20, fill=GOLD_PALE, outline=GOLD, width=2)
draw_badge(190, 560, 48)
text_left(262, 512, "AGENTQUEST", F_BOLD(27), INK)
text_left(262, 546, "BADGE", F_BOLD(27), INK)
text_center(294, 616, "Minted free on BNB Chain", F_REG(21), MUTED)
text_center(294, 648, "3 December 2026", F_BOLD(22), INK)
# streak card (right)
rounded(524, CARD_Y0, 936, CARD_Y1, 20, fill=GREEN_PALE, outline=GREEN, width=2)
text_left(560, 500, "CHECK-IN STREAK", F_BOLD(24), MUTED)
text_left(560, 534, "Day 1", F_BOLD(72), GREEN)
text_left(560, 628, "First check-in · 3 December 2026", F_REG(21), INK)

# ---------------------------------------------------------------- first-check-in line
d.line([(88, 736), (936, 736)], fill=LINE, width=2)
text_left(88, 762, "MY FIRST CHECK-IN", F_BOLD(22), MUTED)
d.text((88, 796), "\u201c", font=F_SERIF(72), fill=GOLD)
wrapped = textwrap.wrap(FIRST_LINE, width=52)
y = 812
for line in wrapped:
    text_left(148, y, line, F_SERIF(29), INK)
    y += 42

# ---------------------------------------------------------------- footer
text_center(W / 2, 936, "AgentQuest  ·  @ibalee  ·  3 December 2026",
            F_REG(22), MUTED)

img.save(OUT, optimize=True)
print(f"wrote {OUT}: {img.size}")
