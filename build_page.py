#!/usr/bin/env python3
"""
THE FRIDAY RECKONING - a one-page world newspaper for Friday 4 December 2026.
Original PIL front-page generator, written for the make.fun
news-image-20261204 competition. All artwork is drawn programmatically in
this file; all news content was verified against wire and briefing reporting
dated 4 Dec 2026 (see stories.md). Layout modelled on the classic one-page
world summary the user supplied as a reference: navy masthead, a numbers
strip, three hero stories, ten numbered cards, a pinned world map and a
briefs column - 29 sourced stories in all.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1024, 1024
PAPER   = (246, 241, 228)
INK     = (26, 23, 18)
FAINT   = (92, 84, 70)
RED     = (163, 22, 33)
DRED    = (120, 20, 30)
BLUE    = (29, 66, 120)
NAVY    = (16, 28, 50)
GOLD    = (196, 152, 52)
SKY     = (168, 196, 222)
SEA     = (120, 165, 205)
SAND    = (222, 198, 150)
GREEN   = (74, 120, 62)
GREY    = (120, 116, 108)
CREAM   = (250, 246, 232)
ORANGE  = (226, 110, 40)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"
def F(path, size):
    return ImageFont.truetype(path, size)

SERIF_B   = lambda s: F(FL + "LiberationSerif-Bold.ttf", s)
SERIF     = lambda s: F(FL + "LiberationSerif-Regular.ttf", s)
SERIF_I   = lambda s: F(FL + "LiberationSerif-Italic.ttf", s)
SANS      = lambda s: F(FD + "DejaVuSans.ttf", s)
SANS_B    = lambda s: F(FD + "DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def tw(font, s):
    return d.textlength(s, font=font)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(font, t) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, font, width, leading, color=INK, max_lines=None):
    lines = wrap(text, font, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and tw(font, last + "…") > width:
            last = last[:-1]
        lines[-1] = last + "…"
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=font, fill=color)
    return y + len(lines) * leading

def hline(x0, x1, y, color=INK, wdt=1):
    d.line([(x0, y), (x1, y)], fill=color, width=wdt)

def vline(x, y0, y1, color=INK, wdt=1):
    d.line([(x, y0), (x, y1)], fill=color, width=wdt)

def panel(x, y, w, h, fill=None, outline=INK, wdt=1):
    if fill:
        d.rectangle([x, y, x + w, y + h], fill=fill)
    d.rectangle([x, y, x + w, y + h], outline=outline, width=wdt)

def kicker(x, y, s, color=RED, font=None):
    d.text((x, y), s, font=font or SANS_B(8.5), fill=color)

def chip(x, y, s, fill=RED, fg=(255, 255, 255), font=None):
    f = font or SANS_B(8.5)
    wdt = tw(f, s) + 10
    d.rectangle([x, y, x + wdt, y + 13], fill=fill)
    d.text((x + 5, y + 2), s, font=f, fill=fg)
    return wdt

def tag(x_right, y, s, kind):
    fills = {"CONFIRMED": (46, 110, 62), "OFFICIAL": (29, 66, 120),
             "REPORTED": (196, 132, 30), "CLAIM": (150, 60, 130)}
    f = SANS_B(7.5)
    wdt = tw(f, s) + 8
    d.rectangle([x_right - wdt, y, x_right, y + 11], fill=fills[kind])
    d.text((x_right - wdt + 4, y + 1.5), s, font=f, fill=(255, 255, 255))

def num_badge(x, y, n, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY)
    s = str(n)
    f = SANS_B(10 if n < 10 else 8.5)
    d.text((x - tw(f, s) / 2, y - 6), s, font=f, fill=CREAM)

# ---------------------------------------------------------------- scenes ----
# Every scene is drawn inside a box (x, y, w, h) with simple flat shapes.

def scene_kyiv(x, y, w, h):
    # Dawn sky over Kyiv, flag at half-mast, candles of mourning in front.
    d.rectangle([x, y, x + w, y + h], fill=(196, 178, 158))
    d.rectangle([x, y, x + w, y + h * 0.30], fill=(150, 132, 120))
    # damaged rooftops silhouette
    for bx, bw, bh in [(0.02, 0.20, 0.34), (0.26, 0.16, 0.26), (0.68, 0.18, 0.30), (0.88, 0.12, 0.24)]:
        d.rectangle([x + w * bx, y + h * (0.66 - bh), x + w * (bx + bw), y + h * 0.66], fill=(104, 94, 86))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(88, 80, 74))
    # flagpole with Ukrainian flag lowered
    px = x + w * 0.52
    d.line([(px, y + h * 0.06), (px, y + h * 0.66)], fill=(40, 38, 36), width=2)
    d.rectangle([px, y + h * 0.30, px + w * 0.17, y + h * 0.42], fill=(52, 96, 178))
    d.rectangle([px, y + h * 0.42, px + w * 0.17, y + h * 0.54], fill=(240, 204, 60))
    # smoke column
    for i, (sx, sy, r) in enumerate([(0.76, 0.30, 6), (0.80, 0.20, 8), (0.85, 0.10, 11)]):
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r, y + h * sy + r], fill=(110, 104, 98))
    # candles
    for i in range(7):
        cx = x + w * (0.08 + i * 0.13)
        cy = y + h * 0.86
        d.rectangle([cx - 2, cy, cx + 2, cy + h * 0.10], fill=(238, 234, 224))
        d.ellipse([cx - 2.5, cy - 6, cx + 2.5, cy + 1], fill=(246, 178, 60))
        d.ellipse([cx - 1, cy - 4, cx + 1, cy], fill=(252, 226, 140))

def scene_venezuela(x, y, w, h):
    # Airliner on final approach over Caracas hills, crowd with flags below.
    d.rectangle([x, y, x + w, y + h], fill=(168, 200, 228))
    d.polygon([(x, y + h * 0.62), (x + w * 0.30, y + h * 0.38), (x + w * 0.58, y + h * 0.62)], fill=(110, 148, 96))
    d.polygon([(x + w * 0.44, y + h * 0.62), (x + w * 0.74, y + h * 0.42), (x + w, y + h * 0.62)], fill=(96, 136, 86))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(196, 182, 140))
    # plane
    px, py = x + w * 0.50, y + h * 0.22
    d.polygon([(px - w * 0.20, py), (px + w * 0.16, py - h * 0.05), (px + w * 0.22, py + h * 0.03), (px + w * 0.16, py + h * 0.08), (px - w * 0.18, py + h * 0.07)], fill=(248, 248, 250), outline=(52, 60, 76))
    d.line([(px - w * 0.18, py + h * 0.055), (px + w * 0.17, py + h * 0.055)], fill=(52, 60, 76), width=1)
    d.polygon([(px - w * 0.20, py), (px - w * 0.27, py - h * 0.12), (px - w * 0.15, py - h * 0.11), (px - w * 0.10, py)], fill=(200, 52, 60))
    d.polygon([(px + w * 0.01, py + h * 0.06), (px + w * 0.09, py + h * 0.20), (px + w * 0.15, py + h * 0.20), (px + w * 0.09, py + h * 0.05)], fill=(214, 218, 226), outline=(110, 116, 128))
    for i in range(5):
        wx = px - w * 0.10 + i * w * 0.05
        d.ellipse([wx, py + h * 0.015, wx + 3.5, py + h * 0.015 + 3.5], fill=(70, 100, 150))
    # crowd: heads + small tricolour flags
    for i in range(9):
        hx = x + w * (0.06 + i * 0.105)
        hy = y + h * 0.78
        d.ellipse([hx, hy, hx + 6, hy + 6], fill=(120, 82, 54))
        d.line([(hx + 3, hy - 8), (hx + 3, hy)], fill=(60, 56, 50), width=1)
        fx, fy = hx + 3, hy - 8
        d.rectangle([fx, fy - 5, fx + 11, fy - 2.6], fill=(244, 200, 44))
        d.rectangle([fx, fy - 2.6, fx + 11, fy - 0.2], fill=(44, 78, 160))
        d.rectangle([fx, fy - 0.2, fx + 11, fy + 2.2], fill=(206, 44, 52))

def scene_gaia(x, y, w, h):
    # Gaia telescope before a spiral galaxy map of the Milky Way.
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 32))
    cx, cy = x + w * 0.66, y + h * 0.50
    for arm in range(3):
        base = arm * 2.1
        pts = []
        for i in range(26):
            t = i / 25.0
            a = base + t * 3.4
            r = 3 + t * w * 0.26
            pts.append((cx + r * math.cos(a), cy + r * 0.52 * math.sin(a)))
        for j in range(len(pts) - 1):
            d.line([pts[j], pts[j + 1]], fill=(196, 178, 240) if arm == 0 else (150, 170, 235), width=2)
    d.ellipse([cx - 5, cy - 3, cx + 5, cy + 3], fill=(252, 240, 200))
    for i, (sx, sy) in enumerate([(0.06, 0.14), (0.20, 0.70), (0.90, 0.10), (0.38, 0.10), (0.12, 0.42), (0.94, 0.66)]):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2.5, y + h * sy + 2.5], fill=(240, 240, 250))
    # Gaia craft: sunshield disc + bus
    gx, gy = x + w * 0.20, y + h * 0.46
    d.ellipse([gx - w * 0.10, gy - h * 0.10, gx + w * 0.10, gy + h * 0.10], fill=(206, 196, 170), outline=(150, 140, 116))
    d.rectangle([gx - w * 0.035, gy - h * 0.30, gx + w * 0.035, gy - h * 0.06], fill=(228, 226, 218), outline=(120, 118, 110))
    d.text((x + w * 0.05, y + h * 0.82), "GAIA · ESA", font=SANS_B(7.5), fill=(200, 208, 235))

def scene_ballot(x, y, w, h):
    # Ballot box with a crossed-out party card and an empty chair.
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    bx, by, bw, bh = x + w * 0.30, y + h * 0.44, w * 0.40, h * 0.44
    d.rectangle([bx, by, bx + bw, by + bh], fill=(240, 238, 230), outline=INK)
    d.rectangle([bx + bw * 0.18, by + bh * 0.10, bx + bw * 0.82, by + bh * 0.20], fill=(30, 30, 34))
    # slipping-in ballot, stamped BOYCOTT diagonally
    d.rectangle([bx + bw * 0.28, by - h * 0.30, bx + bw * 0.72, by + h * 0.06], fill=(250, 248, 240), outline=INK)
    d.line([(bx + bw * 0.30, by - h * 0.06), (bx + bw * 0.70, by - h * 0.24)], fill=RED, width=3)
    d.line([(bx + bw * 0.30, by - h * 0.24), (bx + bw * 0.70, by - h * 0.06)], fill=RED, width=3)
    d.text((x + w * 0.05, y + h * 0.84), "27 DEC", font=SANS_B(9), fill=FAINT)
    d.text((x + w * 0.80, y + h * 0.84), "VOTE", font=SANS_B(9), fill=FAINT)

def scene_eu(x, y, w, h):
    # Circle of EU stars over a pool of relocation arrows.
    d.rectangle([x, y, x + w, y + h], fill=(26, 50, 104))
    cx, cy = x + w * 0.50, y + h * 0.42
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + w * 0.26 * math.cos(a), cy + h * 0.26 * math.sin(a)
        d.polygon([(sx, sy - 4), (sx + 1.2, sy - 1.2), (sx + 4, sy - 1.2), (sx + 1.8, sy + 0.8),
                   (sx + 2.6, sy + 4), (sx, sy + 2), (sx - 2.6, sy + 4), (sx - 1.8, sy + 0.8),
                   (sx - 4, sy - 1.2), (sx - 1.2, sy - 1.2)], fill=GOLD)
    for i, fx in enumerate((0.16, 0.38, 0.62, 0.84)):
        ax = x + w * fx
        d.line([(ax, y + h * 0.80), (ax, y + h * 0.66)], fill=(220, 228, 244), width=2)
        d.polygon([(ax - 3.5, y + h * 0.70), (ax + 3.5, y + h * 0.70), (ax, y + h * 0.60)], fill=(220, 228, 244))
    d.text((x + w * 0.06, y + h * 0.86), "OR €600M IN SUPPORT", font=SANS_B(7.5), fill=(220, 228, 244))

def scene_irist(x, y, w, h):
    # IRIS-T launcher under a shielded embassy roofline in Berlin colours.
    d.rectangle([x, y, x + w, y + h], fill=(186, 202, 220))
    d.rectangle([x, y + h * 0.74, x + w, y + h], fill=(140, 148, 138))
    # launcher vehicle
    vx, vy = x + w * 0.10, y + h * 0.56
    d.rectangle([vx, vy + h * 0.10, vx + w * 0.52, vy + h * 0.20], fill=(84, 96, 74), outline=(50, 58, 44))
    for i in range(3):
        wx = vx + w * (0.06 + i * 0.17)
        d.ellipse([wx, vy + h * 0.17, wx + w * 0.09, vy + h * 0.17 + w * 0.09], fill=(30, 32, 30))
    # raised missile tubes
    for i in range(3):
        ox = vx + w * (0.30 + i * 0.07)
        d.line([(ox, vy + h * 0.12), (ox + w * 0.16, vy - h * 0.20)], fill=(70, 80, 64), width=5)
        d.polygon([(ox + w * 0.16, vy - h * 0.20), (ox + w * 0.185, vy - h * 0.16), (ox + w * 0.145, vy - h * 0.145)], fill=(52, 60, 48))
    # embassy block at right with flag
    ex = x + w * 0.72
    d.rectangle([ex, y + h * 0.30, ex + w * 0.22, y + h * 0.74], fill=(232, 228, 216), outline=INK)
    d.line([(ex + w * 0.11, y + h * 0.10), (ex + w * 0.11, y + h * 0.30)], fill=INK, width=1)
    d.rectangle([ex + w * 0.11, y + h * 0.10, ex + w * 0.20, y + h * 0.155], fill=(30, 30, 30))
    d.rectangle([ex + w * 0.11, y + h * 0.155, ex + w * 0.20, y + h * 0.21], fill=(208, 44, 52))
    d.rectangle([ex + w * 0.11, y + h * 0.21, ex + w * 0.20, y + h * 0.265], fill=(244, 200, 44))

def scene_phone(x, y, w, h):
    # Two leaders on a "leaked" call, a big FAKE stamp across the transcript.
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 44))
    for fx, col in [(0.16, (52, 84, 150)), (0.70, (150, 52, 60))]:
        px = x + w * fx
        d.rectangle([px, y + h * 0.16, px + w * 0.15, y + h * 0.78], fill=(36, 44, 62), outline=(140, 150, 175))
        d.ellipse([px + w * 0.035, y + h * 0.26, px + w * 0.115, y + h * 0.52], fill=(214, 178, 148))
        d.rectangle([px + w * 0.05, y + h * 0.52, px + w * 0.10, y + h * 0.78], fill=col)
    # sound-wave dashes between them
    for i in range(4):
        sx = x + w * (0.36 + i * 0.07)
        d.line([(sx, y + h * 0.40), (sx + w * 0.035, y + h * 0.40)], fill=(240, 200, 90), width=2)
    d.rectangle([x + w * 0.30, y + h * 0.60, x + w * 0.70, y + h * 0.84], outline=RED, width=3)
    s = "FAKE"
    d.text((x + w * 0.50 - tw(SANS_B(13), s) / 2, y + h * 0.635), s, font=SANS_B(13), fill=RED)

def scene_base(x, y, w, h):
    # Desert base at dusk, missile streak intercepted overhead.
    d.rectangle([x, y, x + w, y + h], fill=(216, 168, 110))
    d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(178, 138, 88))
    d.polygon([(x, y + h * 0.70), (x + w * 0.34, y + h * 0.52), (x + w * 0.66, y + h * 0.70)], fill=(190, 150, 96))
    for bx, bw in [(0.10, 0.20), (0.42, 0.16), (0.68, 0.22)]:
        d.rectangle([x + w * bx, y + h * 0.60, x + w * (bx + bw), y + h * 0.72], fill=(150, 122, 84), outline=(110, 88, 60))
    pts = [(x + w * 0.06, y + h * 0.10), (x + w * 0.42, y + h * 0.30), (x + w * 0.80, y + h * 0.16)]
    d.line(pts, fill=(250, 244, 220), width=2)
    bx, by = x + w * 0.46, y + h * 0.30
    for a in (0.2, 1.1, 2.0, 3.0, 4.1, 5.2):
        d.line([(bx, by), (bx + 11 * math.cos(a), by + 9 * math.sin(a))], fill=ORANGE, width=2)
    d.ellipse([x + w * 0.86, y + h * 0.06, x + w * 0.97, y + h * 0.06 + w * 0.11], fill=(244, 196, 96))

def scene_iran(x, y, w, h):
    # Tehran rooftops in a blackout, one lit window, a falling pay line.
    d.rectangle([x, y, x + w, y + h], fill=(16, 20, 34))
    for bx, bw, bh, lit in [(0.04, 0.20, 0.44, 0), (0.28, 0.16, 0.56, 1), (0.48, 0.22, 0.38, 0), (0.74, 0.18, 0.50, 0)]:
        X = x + w * bx
        d.rectangle([X, y + h * (0.86 - bh), X + w * bw, y + h * 0.86], fill=(38, 44, 62), outline=(70, 78, 100))
        if lit:
            d.rectangle([X + w * 0.05, y + h * 0.48, X + w * 0.10, y + h * 0.58], fill=(246, 196, 88))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(10, 12, 22))
    pts = [(x + w * 0.06, y + h * 0.16), (x + w * 0.36, y + h * 0.26), (x + w * 0.62, y + h * 0.40), (x + w * 0.92, y + h * 0.58)]
    d.line(pts, fill=(236, 96, 84), width=2)
    d.polygon([(x + w * 0.92, y + h * 0.58), (x + w * 0.86, y + h * 0.55), (x + w * 0.885, y + h * 0.635)], fill=(236, 96, 84))
    d.text((x + w * 0.62, y + h * 0.05), "PAY −30%", font=SANS_B(8), fill=(240, 210, 170))

def scene_gazaforce(x, y, w, h):
    # Blue-helmet peacekeepers arriving by sea toward a tent coast.
    d.rectangle([x, y, x + w, y + h], fill=(168, 198, 224))
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=SEA)
    d.rectangle([x, y + h * 0.50, x + w * 0.52, y + h * 0.58], fill=SAND)
    # ship
    sx, sy = x + w * 0.60, y + h * 0.52
    d.polygon([(sx, sy), (sx + w * 0.34, sy), (sx + w * 0.28, sy + h * 0.13), (sx + w * 0.05, sy + h * 0.13)], fill=(90, 100, 116), outline=(50, 56, 68))
    d.rectangle([sx + w * 0.10, sy - h * 0.12, sx + w * 0.22, sy], fill=(226, 228, 232), outline=(90, 96, 108))
    d.rectangle([sx + w * 0.145, sy - h * 0.20, sx + w * 0.175, sy - h * 0.12], fill=(226, 228, 232), outline=(90, 96, 108))
    # tents + blue helmets on shore
    for tx_, col in [(0.05, (226, 220, 200)), (0.24, (206, 200, 184))]:
        X, Y = x + w * tx_, y + h * 0.50
        d.polygon([(X, Y), (X + w * 0.09, Y - h * 0.16), (X + w * 0.18, Y)], fill=col, outline=(90, 88, 80))
    for i in range(3):
        hx = x + w * (0.40 + i * 0.055)
        hy = y + h * 0.40
        d.ellipse([hx, hy, hx + 6, hy + 6], fill=(120, 82, 54))
        d.pieslice([hx - 1, hy - 2, hx + 7, hy + 4], 180, 360, fill=(70, 120, 200))

def scene_climatecost(x, y, w, h):
    # Sun-baked cracked field, a euro coin cracking beside a rising bar.
    d.rectangle([x, y, x + w, y + h], fill=(240, 196, 110))
    d.ellipse([x + w * 0.78, y + h * 0.06, x + w * 0.95, y + h * 0.06 + w * 0.17], fill=(248, 160, 52))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(196, 142, 84))
    for i in range(5):
        sx = x + w * (0.06 + i * 0.19)
        pts = [(sx, y + h * 0.66), (sx + w * 0.05, y + h * 0.76), (sx + w * 0.02, y + h * 0.86), (sx + w * 0.07, y + h * 0.97)]
        d.line(pts, fill=(130, 92, 52), width=2)
    # rising cost bars
    for i, v in enumerate((0.20, 0.34, 0.52)):
        bx = x + w * (0.10 + i * 0.13)
        d.rectangle([bx, y + h * 0.62 - v * h * 0.5, bx + w * 0.09, y + h * 0.62], fill=(206, 84, 44))
    d.text((x + w * 0.50, y + h * 0.08), "€112bn", font=SANS_B(12), fill=(150, 44, 30))
    d.text((x + w * 0.50, y + h * 0.24), "×2 IN A YEAR", font=SANS_B(7.5), fill=(150, 44, 30))

def scene_sarov(x, y, w, h):
    # Snowy research-city skyline, one building with smoke, radiation trefoil calm.
    d.rectangle([x, y, x + w, y + h], fill=(198, 212, 226))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(238, 242, 246))
    for bx, bw, bh in [(0.06, 0.20, 0.40), (0.32, 0.24, 0.52), (0.62, 0.18, 0.36), (0.84, 0.13, 0.46)]:
        X = x + w * bx
        d.rectangle([X, y + h * (0.78 - bh), X + w * bw, y + h * 0.78], fill=(214, 218, 224), outline=(130, 138, 150))
        for r_ in range(2):
            for c_ in range(2):
                d.rectangle([X + 4 + c_ * w * bw * 0.42, y + h * (0.78 - bh) + 5 + r_ * 9, X + 9 + c_ * w * bw * 0.42, y + h * (0.78 - bh) + 11 + r_ * 9], fill=(150, 172, 198))
    for i, (sx, sy, r) in enumerate([(0.42, 0.18, 5), (0.46, 0.11, 7), (0.50, 0.05, 9)]):
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r, y + h * sy + r], fill=(104, 108, 114))
    # trefoil badge
    cx, cy = x + w * 0.86, y + h * 0.16
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(246, 204, 60), outline=(90, 84, 40))
    for a0 in (270, 30, 150):
        d.pieslice([cx - 7, cy - 7, cx + 7, cy + 7], a0, a0 + 60, fill=(30, 30, 30))
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(30, 30, 30))

def scene_golf(x, y, w, h):
    # Golfer mid-swing on a Bahamas fairway, comeback flag.
    d.rectangle([x, y, x + w, y + h], fill=(170, 206, 232))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(96, 156, 84))
    d.polygon([(x, y + h * 0.60), (x + w * 0.4, y + h * 0.52), (x + w, y + h * 0.60), (x + w, y + h * 0.68), (x, y + h * 0.68)], fill=(110, 168, 94))
    # golfer silhouette
    gx, gy = x + w * 0.34, y + h * 0.58
    d.ellipse([gx - 4, gy - h * 0.30, gx + 4, gy - h * 0.30 + 8], fill=(110, 76, 50))
    d.line([(gx, gy - h * 0.22), (gx - 3, gy - h * 0.02)], fill=(206, 44, 52), width=4)
    d.line([(gx - 3, gy - h * 0.02), (gx - 8, gy + h * 0.16)], fill=(34, 34, 40), width=3)
    d.line([(gx - 3, gy - h * 0.02), (gx + 6, gy + h * 0.16)], fill=(34, 34, 40), width=3)
    d.line([(gx, gy - h * 0.20), (gx + w * 0.10, gy - h * 0.34)], fill=(110, 76, 50), width=3)
    d.line([(gx + w * 0.10, gy - h * 0.34), (gx + w * 0.155, gy - h * 0.22)], fill=(40, 40, 44), width=2)
    d.ellipse([gx + w * 0.03, gy + h * 0.13, gx + w * 0.03 + 4, gy + h * 0.13 + 4], fill=(250, 250, 250))
    # flagstick
    fx = x + w * 0.80
    d.line([(fx, y + h * 0.52), (fx, y + h * 0.86)], fill=(240, 240, 240), width=2)
    d.polygon([(fx, y + h * 0.52), (fx + w * 0.11, y + h * 0.575), (fx, y + h * 0.63)], fill=RED)
    d.ellipse([fx - 5, y + h * 0.85, fx + 5, y + h * 0.85 + 3], fill=(60, 110, 56))

# ------------------------------------------------------------- world map ----
MAP_POLYS = [
    [(18, 26), (52, 12), (104, 10), (150, 18), (168, 30), (150, 40), (128, 36), (118, 48), (100, 52), (84, 44), (70, 54), (54, 40), (40, 30)],
    [(104, 56), (124, 52), (140, 60), (136, 78), (122, 88), (110, 76), (102, 64)],
    [(296, 22), (318, 14), (338, 22), (334, 34), (316, 36), (300, 32)],
    [(300, 42), (330, 40), (352, 48), (356, 68), (344, 86), (322, 88), (306, 66), (298, 52)],
    [(356, 26), (392, 18), (448, 14), (520, 16), (566, 28), (560, 42), (520, 40), (492, 48), (452, 44), (420, 50), (392, 44), (366, 38)],
    [(452, 52), (478, 50), (496, 58), (486, 68), (462, 66), (450, 60)],
    [(520, 66), (556, 62), (574, 72), (560, 84), (532, 82), (520, 74)],
]
MAP_PINS = [  # (story no, fx, fy) on the 640x92 stylised map
    (1, 0.545, 0.24), (2, 0.205, 0.66), (3, 0.500, 0.10), (4, 0.520, 0.30),
    (5, 0.487, 0.235), (6, 0.500, 0.20), (7, 0.470, 0.18), (8, 0.590, 0.42),
    (9, 0.615, 0.40), (10, 0.565, 0.36), (11, 0.480, 0.28), (12, 0.580, 0.20),
    (13, 0.190, 0.42),
]

def world_map(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(203, 218, 231))
    sx, sy = w / 640.0, h / 92.0
    for poly in MAP_POLYS:
        pts = [(x + px * sx, y + py * sy) for px, py in poly]
        d.polygon(pts, fill=(166, 186, 156), outline=(108, 128, 98))
    for n, fx, fy in MAP_PINS:
        px, py = x + w * fx, y + h * fy
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=NAVY, outline=(255, 255, 255))
        s = str(n)
        f = SANS_B(8 if n < 10 else 7)
        d.text((px - tw(f, s) / 2, py - 4.5), s, font=f, fill=CREAM)

# ------------------------------------------------------------ top strip -----
d.rectangle([0, 0, W, 20], fill=INK)
d.text((18, 5), "FRIDAY · 4 DECEMBER 2026 · ALL TIMES UTC", font=SANS_B(8.5), fill=CREAM)
_r = "29 SOURCED STORIES · 13 DRAWN SCENES · 16 IN BRIEF"
d.text((W - 18 - tw(SANS_B(8.5), _r), 5), _r, font=SANS_B(8.5), fill=GOLD)

# -------------------------------------------------------------- masthead ----
d.rectangle([0, 20, W, 96], fill=NAVY)
d.text((18, 28), "ONE PAGE · THE WHOLE WORLD", font=SANS_B(9.5), fill=GOLD)
TITLE = "The Friday Reckoning"
tf = SERIF_B(44)
d.text((16, 40), TITLE, font=tf, fill=CREAM)
cx, cy = W - 46, 60
for ang, ln in [(0, 17), (90, 17), (180, 17), (270, 17), (45, 10), (135, 10), (225, 10), (315, 10)]:
    a = math.radians(ang)
    d.line([(cx, cy), (cx + ln * math.cos(a), cy - ln * math.sin(a))], fill=GOLD if ang % 90 == 0 else (150, 160, 185), width=2)
d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=CREAM)
d.text((cx - 3, cy - 33), "N", font=SANS_B(9), fill=CREAM)

# --------------------------------------------------------- headline strip ---
d.rectangle([0, 96, W, 118], fill=RED)
hs = "Kyiv mourns after three-day assault  ·  González flies home to Venezuela  ·  Gaia redraws the Milky Way"
hf = SANS_B(11)
d.text(((W - tw(hf, hs)) / 2, 101), hs, font=hf, fill=(255, 255, 255))

# ------------------------------------------------------------ numbers strip -
NY = 124
d.text((18, NY + 2), "FRIDAY", font=SERIF_B(13), fill=INK)
d.text((18, NY + 17), "IN NUMBERS", font=SERIF_B(13), fill=INK)
NUMS = [
    ("33", "1", "killed in three days of", "strikes across Ukraine"),
    ("217", "1", "injured in Kyiv, Kharkiv", "and Zaporizhzhia attacks"),
    ("2 yrs", "2", "of Spanish exile ended", "for González Urrutia, 77"),
    ("23", "3", "dormant black holes in", "Gaia's new galaxy map"),
    ("30,000", "5", "asylum relocations in the", "EU solidarity pool, 2027"),
    ("€112bn", "11", "EU extreme-weather cost,", "double last year's bill"),
]
nx = 118
for val, sup, l1, l2 in NUMS:
    vf = SERIF_B(21)
    d.text((nx, NY), val, font=vf, fill=RED)
    d.text((nx + tw(vf, val) + 1, NY), sup, font=SANS_B(9), fill=INK)
    d.text((nx, NY + 26), l1, font=SANS(8), fill=INK)
    d.text((nx, NY + 36), l2, font=SANS(8), fill=INK)
    nx += 152
hline(18, W - 18, NY + 50, INK, 2)

# ----------------------------------------------------------------- heroes ---
HY = 182
HW3 = 322
def hero(x, n, scene, chip_txt, kick, head, deck, why, src, kind):
    panel(x, HY, HW3, 196, fill=(250, 247, 238))
    scene(x + 8, HY + 8, HW3 - 16, 66)
    num_badge(x + 16, HY + 16, n)
    chip(x + HW3 - 8 - (tw(SANS_B(8.5), chip_txt) + 10), HY + 8, chip_txt)
    kicker(x + 8, HY + 80, kick)
    yy = text_block(x + 8, HY + 92, head, SERIF_B(16.5), HW3 - 16, 19, max_lines=2)
    yy = text_block(x + 8, yy + 2, deck, SANS(9.5), HW3 - 16, 12, max_lines=3)
    d.text((x + 8, yy + 2), "WHY IT MATTERS: ", font=SANS_B(8.5), fill=RED)
    w1 = tw(SANS_B(8.5), "WHY IT MATTERS: ")
    wl = wrap(why, SANS(8.5), HW3 - 16 - w1)
    if wl:
        d.text((x + 8 + w1, yy + 2), wl[0], font=SANS(8.5), fill=INK)
        for i, ln in enumerate(wl[1:2], 1):
            d.text((x + 8, yy + 2 + i * 10.5), ln, font=SANS(8.5), fill=INK)
    d.text((x + 8, HY + 182), src, font=SERIF_I(8.5), fill=FAINT)
    tag(x + HW3 - 8, HY + 180, kind, kind)

hero(18, 1, scene_kyiv, "DAY OF MOURNING", "UKRAINE · WAR",
     "Kyiv mourns as three-day strike toll reaches 33 dead",
     "UN monitors count at least 33 killed and 217 injured in three days; flags fly at half-mast and theatres stay shut.",
     "The winter assault on power and transport is now among the most intense on Kyiv since 2022.",
     "UN HRMMU · Reuters · Save the Children", "CONFIRMED")
hero(351, 2, scene_venezuela, "EXILE ENDS", "VENEZUELA · POLITICS",
     "González returns home after two years of exile",
     "The 77-year-old opposition leader flew back from Spain after Maduro's removal, greeted by crowds chanting for elections.",
     "Nobel laureate Machado is pushing for a vote next year to settle the transition.",
     "8to5 Briefing · Agencies", "REPORTED")
hero(684, 3, scene_gaia, "NEW MAP", "SPACE · SCIENCE",
     "Gaia draws the most detailed Milky Way map yet",
     "ESA's telescope charts thousands of exoplanet candidates and 23 dormant black holes in its richest release so far.",
     "A sharper galaxy map rewrites what astronomers can hunt for next.",
     "ESA · Gaia Collaboration", "OFFICIAL")

# ------------------------------------------------------------------ cards ---
CARDS = [
    (4, scene_ballot, "BOYCOTT", "SERBIA · POLITICS",
     "Ruling party boycotts 27 December election",
     "Vučić's SNS votes to sit out the presidential race, leaving Student List nominee Saičić as favourite.",
     "8to5 Briefing", "REPORTED"),
    (5, scene_eu, "30,000 PLACES", "EU · MIGRATION",
     "EU agrees 30,000-place asylum solidarity pool",
     "Member states settle on 30,000 relocations or €600m for 2027, below the Commission's first ask.",
     "EU Council · 8to5", "OFFICIAL"),
    (6, scene_irist, "IRIS-T PLEDGE", "GERMANY · UKRAINE",
     "Berlin summons envoy, pledges more air defence",
     "After a drone damaged its Kyiv embassy, Germany promises extra IRIS-T SLM missiles to Ukraine.",
     "8to5 Briefing · Berlin", "REPORTED"),
    (7, scene_phone, "DENIED", "KREMLIN · CLAIM",
     "Kremlin airs 'leaked call'; Paris, London cry fake",
     "Moscow reads out a purported Burnham–Macron call on Ukraine; both capitals denounce it as fabricated.",
     "Just Security · Agencies", "CLAIM"),
    (8, scene_base, "4 KILLED", "YEMEN · SAUDI ARABIA",
     "Houthi strike on Saudi base kills Syrian navy chief",
     "Syria's navy commander and three other Syrian officers die in the attack, AP reports.",
     "AP · Just Security", "REPORTED"),
    (9, scene_iran, "PAY −30%", "IRAN · ECONOMY",
     "US hails pressure as Iran pay falls, lights dim",
     "Bessent calls the campaign historic; Tehran salaries are cut 30% and blackouts run two hours a day.",
     "US Treasury · Just Security", "REPORTED"),
    (10, scene_gazaforce, "500 TROOPS", "GAZA · SECURITY",
     "500-strong Gaza force could deploy in 60 days",
     "An international stabilisation force of about 500 troops may be on the ground within two months.",
     "Al Jazeera · Briefings", "REPORTED"),
    (11, scene_climatecost, "€112BN", "EU · CLIMATE",
     "Extreme summer weather cost the EU €112bn",
     "The bill for this summer's extremes is double last year's, a new tally of the damage finds.",
     "Climate Briefings", "REPORTED"),
    (12, scene_sarov, "5 KILLED", "RUSSIA · NUCLEAR",
     "Fire kills five at Sarov nuclear research centre",
     "Five staff die in a blaze during a serious incident; officials say radiation levels stayed normal.",
     "Just Security · Agencies", "REPORTED"),
    (13, scene_golf, "HE'S BACK", "SPORT · GOLF",
     "Tiger Woods returns at the Hero World Challenge",
     "Woods tees it up in the Bahamas for his first competitive start of his comeback bid.",
     "Agencies · PGA Tour", "REPORTED"),
]
CY0 = 388
CW5, CH5, GAP = 191, 148, 8
for idx, (n, scene, chip_txt, kick, head, deck, src, kind) in enumerate(CARDS):
    cx = 18 + (idx % 5) * (CW5 + GAP)
    cy = CY0 + (idx // 5) * (CH5 + 8)
    panel(cx, cy, CW5, CH5, fill=(250, 247, 238))
    scene(cx + 5, cy + 5, CW5 - 10, 40)
    num_badge(cx + 13, cy + 13, n)
    chip(cx + CW5 - 5 - (tw(SANS_B(8), chip_txt) + 9), cy + 5, chip_txt, font=SANS_B(8))
    kicker(cx + 6, cy + 49, kick, font=SANS_B(7.5))
    yy = text_block(cx + 6, cy + 60, head, SERIF_B(12.5), CW5 - 12, 14.5, max_lines=2)
    text_block(cx + 6, yy + 1, deck, SANS(8.5), CW5 - 12, 10.5, max_lines=3)
    d.text((cx + 6, cy + CH5 - 13), src, font=SERIF_I(7.5), fill=FAINT)
    tag(cx + CW5 - 6, cy + CH5 - 14, kind, kind)

# ------------------------------------------------------------- bottom band --
BY = 712
panel(18, BY, 494, 218, fill=(250, 247, 238))
d.text((26, BY + 7), "THE DAY ON THE MAP", font=SANS_B(10.5), fill=INK)
d.text((26 + tw(SANS_B(10.5), "THE DAY ON THE MAP") + 10, BY + 8), "PINS 1–13", font=SANS(8.5), fill=FAINT)
world_map(26, BY + 26, 478, 150)
text_block(26, BY + 182, "Pins match stories 1–13. Pin 3 marks Gaia above Earth; pin 13 the Bahamas fairways.", SANS(8.5), 478, 11, max_lines=2)
text_block(26, BY + 204, "Map is a stylised sketch, not to scale.", SERIF_I(8), 478, 10, color=FAINT, max_lines=1)

panel(524, BY, 482, 218, fill=(250, 247, 238))
d.text((532, BY + 7), "ALSO ON FRIDAY 4 DECEMBER", font=SANS_B(10.5), fill=INK)
_r2 = "16 MORE STORIES · ALL SOURCED"
d.text((524 + 482 - 8 - tw(SANS_B(8), _r2), BY + 8), _r2, font=SANS_B(8), fill=RED)
BRIEFS = [
    ("US · NATO", "Rubio: Moscow not serious about a peace deal", "WSJ"),
    ("DIPLOMACY", "Witkoff, Kushner meet UK, French, German advisers", "AGENCIES"),
    ("BLACK SEA", "Russia claims cargo ship, 2 substations hit", "CLAIM"),
    ("BLACK SEA", "Moscow says 332 Ukrainian drones intercepted", "CLAIM"),
    ("HORMUZ", "LNG carrier with two Indians hit by projectile", "AGENCIES"),
    ("OMAN", "Attacks near Musandam Peninsula surge", "BRIEFINGS"),
    ("SENEGAL", "TikTok cuts migration posts at police request", "AGENCIES"),
    ("MANCHESTER", "Co-op Live evacuated; suspected CS spray probed", "POLICE"),
    ("IRELAND", "November corporate tax hits €10.8bn on top-up", "REVENUE"),
    ("ISRAEL", "Eisenkot seals coalition deals with Bennett allies", "AGENCIES"),
    ("CHINA", "Kim meets Xi in Beijing on first state visit", "KCNA"),
    ("HAITI", "Forces secure power plant, coast guard HQ", "BUKELE"),
    ("US POLITICS", "Trump rejects report he plans to replace Hegseth", "WHITE HOUSE"),
    ("KYIV", "Opera bassist Oleksandr Melnyk killed in strikes", "BRIEFINGS"),
    ("KYIV", "Kindergarten hit; children safe in the shelter", "SAVE THE CHILDREN"),
    ("UKRAINE", "1,144 children killed or hurt in 2026 to October", "SAVE THE CHILDREN"),
]
def brief_col(x, y, w, items):
    for lab, txt, src in items:
        d.text((x, y), lab, font=SANS_B(8), fill=RED)
        lw = tw(SANS_B(8), lab + " ")
        lines = wrap(txt, SANS(8.5), w - lw)
        if lines:
            d.text((x + lw, y), lines[0], font=SANS(8.5), fill=INK)
            for i, ln in enumerate(lines[1:], 1):
                d.text((x, y + i * 10.5), ln, font=SANS(8.5), fill=INK)
        yy = y + max(1, len(lines)) * 10.5
        sw = tw(SERIF_I(7), src)
        if lines and len(lines) > 1:
            last_w = tw(SANS(8.5), lines[-1])
        elif lines:
            last_w = lw + tw(SANS(8.5), lines[0])
        else:
            last_w = 0
        if last_w + sw + 8 <= w:
            d.text((x + w - sw, yy - 9.5), src, font=SERIF_I(7), fill=FAINT)
            y = yy + 3.5
        else:
            d.text((x + w - sw, yy + 0.5), src, font=SERIF_I(7), fill=FAINT)
            y = yy + 12
    return y
brief_col(532, BY + 28, 232, BRIEFS[:8])
brief_col(772, BY + 28, 226, BRIEFS[8:])
vline(766, BY + 28, BY + 208, FAINT, 1)

# ----------------------------------------------------------------- footer ---
FY = 940
hline(18, W - 18, FY, INK, 1)
d.rectangle([18, FY + 8, 126, FY + 22], fill=RED)
d.text((23, FY + 11), "EXCLUDED · NOT 4 DEC", font=SANS_B(7), fill=(255, 255, 255))
d.text((132, FY + 10), "3 Dec: Brent settles $92.94 as US stocks build · Trump signs the permitting overhaul · Nepal declares its flood missing dead · Nvidia's Huang faces the Senate", font=SANS(8.5), fill=INK)
d.text((18, FY + 30), "Sources: UN HRMMU · Reuters · AP · AFP · ESA · Save the Children · US Treasury · Al Jazeera · WSJ · EU Council and the 4 Dec morning briefings. Full citations in stories.md.", font=SERIF_I(9), fill=FAINT)
d.text((18, FY + 44), "All 29 stories occurred or broke on Friday 4 December 2026 (any time zone). Illustrations are drawn editorial artwork.", font=SERIF_I(9), fill=FAINT)
key = "CONFIRMED 2+ outlets · OFFICIAL agency/data · REPORTED aid/local tally · CLAIM unverified"
d.text((W - 18 - tw(SANS_B(8), key), FY + 62), key, font=SANS_B(8), fill=FAINT)

# Newsprint grain (fixed seed -> deterministic output)
import random as _rnd
_rng = _rnd.Random(20261204)
_px = img.load()
for _yy in range(H):
    for _xx in range(W):
        _n = _rng.randint(-1, 1)
        _r, _g, _b = _px[_xx, _yy]
        _px[_xx, _yy] = (max(0, min(255, _r + _n)), max(0, min(255, _g + _n)), max(0, min(255, _b + _n)))

_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(_out, optimize=True)
print("saved entry.png", os.path.getsize(_out), "bytes")
