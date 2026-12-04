#!/usr/bin/env python3
"""Render the news-image-20261204 front page (local tool only).

Draws THE WORLD TODAY, a one-page broadsheet summing up Friday
4 December 2026, with Pillow. The scorer never runs this file:
main.py only copies the pre-rendered entry.png.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (24, 22, 20)
RED = (163, 30, 34)
GREY = (96, 90, 82)
PANEL = (233, 226, 210)
SKY = (214, 226, 232)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped text, return the y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, x0=28, x1=996, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def fit_size(draw, text, name, start, max_w):
    """Largest font size at or below start whose text fits max_w."""
    size = start
    while size > 10 and draw.textlength(text, font=font(name, size)) > max_w:
        size -= 2
    return size


def capitol(draw, x0, y0, x1, y1):
    """A flat ink drawing of the US Capitol dome."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=2)
    cx = (x0 + x1) // 2
    draw.pieslice([cx - 40, y0 + 14, cx + 40, y0 + 90], 180, 360, fill=INK)
    draw.rectangle([cx - 40, y0 + 50, cx + 40, y0 + 58], fill=INK)
    draw.rectangle([cx - 3, y0 + 6, cx + 3, y0 + 16], fill=INK)
    draw.ellipse([cx - 6, y0 + 2, cx + 6, y0 + 10], fill=INK)
    draw.rectangle([cx - 44, y0 + 58, cx + 44, y0 + 74], fill=PAPER,
                   outline=INK, width=2)
    for i in range(-2, 3):
        draw.rectangle([cx + i * 17 - 4, y0 + 60, cx + i * 17 + 4, y0 + 72],
                       fill=INK)
    draw.rectangle([x0 + 12, y0 + 74, cx - 48, y0 + 92], fill=PAPER,
                   outline=INK, width=2)
    draw.rectangle([cx + 48, y0 + 74, x1 - 12, y0 + 92], fill=PAPER,
                   outline=INK, width=2)
    draw.rectangle([x0 + 6, y0 + 92, x1 - 6, y0 + 100], fill=INK)


def skyline_smoke(draw, x0, y0, x1, y1):
    """City blocks under rising smoke."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 220, 208), outline=INK, width=2)
    base = y1 - 26
    heights = [36, 48, 40, 55, 44, 52, 38, 50]
    bw = (x1 - x0 - 16) // len(heights)
    for i, h in enumerate(heights):
        bx = x0 + 8 + i * bw
        draw.rectangle([bx, base - h, bx + bw - 4, base], fill=INK)
        for wy in range(base - h + 8, base - 6, 12):
            draw.rectangle([bx + 5, wy, bx + 9, wy + 6], fill=PAPER)
            draw.rectangle([bx + bw - 13, wy, bx + bw - 9, wy + 6], fill=PAPER)
    for (sx, sy, r) in [(x0 + 70, y0 + 52, 14), (x0 + 105, y0 + 40, 16),
                        (x0 + 145, y0 + 50, 12), (x0 + 200, y0 + 38, 14)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 144, 134))
    draw.rectangle([x0, base, x1, base + 4], fill=INK)
    draw.text((x0 + 10, y1 - 16), "KYIV AFTER THE STRIKE",
              font=font(SANS_B, 12), fill=GREY)


def parliament(draw, x0, y0, x1, y1):
    """A colonnaded parliament house."""
    draw.rectangle([x0, y0, x1, y1], fill=PANEL, outline=INK, width=2)
    cx = (x0 + x1) // 2
    draw.polygon([(cx - 110, y0 + 26), (cx + 110, y0 + 26), (cx, y0 + 6)],
                 fill=INK)
    draw.rectangle([x0 + 22, y0 + 26, x1 - 22, y0 + 32], fill=INK)
    for i in range(6):
        px = x0 + 34 + i * 62
        draw.rectangle([px, y0 + 32, px + 16, y0 + 62], fill=INK)
    draw.rectangle([x0 + 22, y0 + 62, x1 - 22, y0 + 68], fill=INK)
    draw.text((x0 + 10, y1 - 14), "PARLIAMENT HOUSE, NEW DELHI",
              font=font(SANS_B, 12), fill=GREY)


def el_nino(draw, x0, y0, x1, y1):
    """Sun over heavy waves: the El Nino story."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=2)
    cx = x0 + 64
    cy = y0 + 44
    draw.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=(226, 150, 52))
    for k in range(8):
        a = k * math.pi / 4
        draw.line([(cx + int(32 * math.cos(a)), cy + int(32 * math.sin(a))),
                   (cx + int(40 * math.cos(a)), cy + int(40 * math.sin(a)))],
                  fill=(226, 150, 52), width=4)
    for wy in [y0 + 70, y0 + 82, y0 + 94]:
        for wx in range(x0 + 12, x1 - 12, 46):
            draw.arc([wx, wy, wx + 44, wy + 16], 180, 360, fill=INK, width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)

    # ---- masthead ----
    size = fit_size(d, "THE WORLD TODAY", SERIF, 88, 950)
    d.text((W // 2, 34), "THE WORLD TODAY", font=font(SERIF, size),
           fill=INK, anchor="ma")
    rule(d, 132, width=4)
    rule(d, 140, width=1)
    d.text((W // 2, 148), "FRIDAY  •  4 DECEMBER 2026  •  ONE DAY, ONE PAGE",
           font=font(SANS_B, 20), fill=RED, anchor="ma")

    # ---- lead story: Epstein files bill ----
    y = 186
    d.text((28, y), "WASHINGTON  —  THE SENATE ACTS", font=font(SANS_B, 19),
           fill=RED)
    y = para(d, (28, 216), "Senate clears Epstein files bill; measure goes to Trump",
             font(SERIF, 50), 960, 58)
    y += 4
    d.text((28, y), "Victims could sue over withheld records as the bill passes the Senate",
           font=font(SERIF_R, 24), fill=INK)
    y += 38
    body_top = y
    para(d, (28, body_top),
         "The US Senate cleared a bill to open more of the Epstein files and "
         "let victims sue over records still withheld, sending the measure "
         "to President Trump.",
         font(SANS, 21), 600, 28)
    capitol(d, 652, body_top, 996, 480)

    # ---- divider ----
    rule(d, 496, width=3)

    # ---- middle row: Kyiv + India ----
    y = para(d, (28, 512), "KYIV MOURNS AS MALL BURNS",
             font(SERIF, 26), 460, 32)
    y = para(d, (28, y + 6),
             "A Russian strike hit a shopping centre in Kyiv, killing four "
             "people as attacks across Ukraine intensified.",
             font(SANS, 20), 460, 27)
    skyline_smoke(d, 28, y + 8, 488, 756)

    y2 = para(d, (524, 512), "INDIA PASSES WOMEN'S QUOTA BILL",
              font(SERIF, 26), 460, 32)
    y2 = para(d, (524, y2 + 6),
              "Parliament cleared the women's reservation and delimitation "
              "bills, opening the way to reserved seats in legislatures.",
              font(SANS, 20), 460, 27)
    parliament(d, 524, y2 + 8, 996, 756)

    # ---- divider ----
    rule(d, 772, width=3)

    # ---- El Nino row ----
    y = para(d, (28, 788), "STRONGEST EL NIÑO ON RECORD",
             font(SERIF, 28), 660, 34)
    para(d, (28, y + 6),
         "The UN says the strongest El Niño ever recorded peaks in December–"
         "January, and a storm charged by it threatens deadly floods in Los "
         "Angeles.",
         font(SANS, 18), 660, 26)
    el_nino(d, 700, 788, 996, 900)

    # ---- briefs ----
    rule(d, 914, width=3)
    d.text((28, 924), "THE WORLD IN BRIEF", font=font(SANS_B, 17), fill=RED)
    left = [
        "Hasina delays return to Bangladesh, vowing to be home by year-end.",
        "Nepal declares 3,915 missing in the August floods dead.",
        "Germany plans a €6.7bn space-weapons programme.",
    ]
    right = [
        "Nvidia chief Jensen Huang grilled in the US Senate.",
        "Gukesh draws game seven of the world chess title in Geneva.",
    ]
    y = 950
    for b in left:
        d.text((28, y), "•  " + b, font=font(SANS, 13), fill=INK)
        y += 19
    y = 950
    for b in right:
        d.text((524, y), "•  " + b, font=font(SANS, 13), fill=INK)
        y += 19

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
