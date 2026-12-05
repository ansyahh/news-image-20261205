#!/usr/bin/env python3
"""Draw "The World Today" — a one-page newspaper front page summing up the
world news of Saturday 5 December 2026.

Pure Pillow drawing: no photos, no network, no fonts beyond the DejaVu
family shipped with the system. Deterministic: the same input always
produces the same PNG bytes. Run: python3 draw_poster.py  (writes entry.png
next to this file, 1024x1024, under the 1 MiB gate limit).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 40
PAPER = (248, 244, 232)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
RED = (176, 42, 32)
BLUE = (31, 78, 121)
GREEN = (34, 110, 72)
RULE = (60, 58, 50)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped paragraph; return y just below the last line."""
    x, y = xy
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, y, x0=MARGIN, x1=W - MARGIN, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, xy, text, color=RED):
    x, y = xy
    f = font(SANS_B, 15)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 22


def headline(draw, xy, text, size, width, color=INK, face=SERIF_B):
    x, y = xy
    f = font(face, size)
    return para(draw, (x, y), text, f, width, fill=color,
                leading=int(size * 1.12))


def draw_chart(draw, box):
    """A falling Bitcoin price chart: dark panel, grid, red downtrend."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=(24, 28, 34),
                           outline=(24, 28, 34))
    # faint grid
    for gx in range(x0 + 40, x1 - 10, 52):
        draw.line([(gx, y0 + 14), (gx, y1 - 40)], fill=(48, 54, 62), width=1)
    for gy in range(y0 + 24, y1 - 40, 34):
        draw.line([(x0 + 14, gy), (x1 - 14, gy)], fill=(48, 54, 62), width=1)
    # price line: high left, plunging through the $50k line, low right
    pts = [
        (x0 + 24, y0 + 46), (x0 + 70, y0 + 52), (x0 + 116, y0 + 44),
        (x0 + 162, y0 + 66), (x0 + 208, y0 + 96), (x0 + 254, y0 + 132),
    ]
    draw.line(pts, fill=(232, 84, 62), width=5, joint="curve")
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(232, 84, 62))
    # $50,000 threshold line
    ty = y0 + 108
    draw.line([(x0 + 14, ty), (x1 - 14, ty)], fill=(240, 200, 80), width=2)
    f = font(SANS_B, 15)
    draw.text((x0 + 20, ty - 22), "$50,000", font=f, fill=(240, 200, 80))
    # labels
    f2 = font(SANS_B, 30)
    label = "BTC"
    tw = draw.textlength(label, font=f2)
    draw.text(((x0 + x1 - tw) / 2, y0 + 10), label, font=f2,
              fill=(240, 200, 80))
    f3 = font(SANS_B, 17)
    sub = "BELOW $50,000"
    tw3 = draw.textlength(sub, font=f3)
    draw.text(((x0 + x1 - tw3) / 2, y1 - 30), sub, font=f3,
              fill=(232, 84, 62))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    f_mast = font(SERIF_B, 60)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 26), title, font=f_mast, fill=INK)
    f_date = font(SANS_B, 22)
    date = "SATURDAY, 5 DECEMBER 2026"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 100), date, font=f_date, fill=RED)
    f_tag = font(SANS, 15)
    tag = "One day's world news in one image  ·  No. 5"
    tw = d.textlength(tag, font=f_tag)
    d.text(((W - tw) / 2, 130), tag, font=f_tag, fill=MUTED)
    rule(d, 156, width=3)
    rule(d, 161, width=1)

    # ---- Lead story -----------------------------------------------------
    y = 178
    y = kicker(d, (MARGIN, y), "Markets  ·  Crypto  ·  Worldwide")
    y = headline(d, (MARGIN, y + 2),
                 "Bitcoin crashes below $50,000 on encryption fears",
                 40, 600)
    y = para(d, (MARGIN, y + 8),
             "Bitcoin slides under $50,000 as mounting encryption-security "
             "concerns rattle crypto markets, with fear gauges at a record "
             "low and traders asking what comes next.",
             font(SANS, 18), 600, leading=24)
    # chart illustration, right of the lead
    draw_chart(d, (688, 190, 984, 396))
    d.text((688, 404), "Bitcoin's slide through the $50,000 line.",
           font=font(SANS, 13), fill=MUTED)

    rule(d, 448, width=2)

    # ---- Second row: two stories ----------------------------------------
    col_w = (W - 2 * MARGIN - 28) // 2
    y2 = 466
    # Bolton (left)
    yy = kicker(d, (MARGIN, y2), "United States  ·  Justice  ·  Washington")
    yy = headline(d, (MARGIN, yy + 2),
                  "Bolton jailed for six months over classified papers",
                  25, col_w)
    para(d, (MARGIN, yy + 6),
         "Former Trump national security adviser John Bolton is sentenced "
         "to six months in prison for mishandling classified information.",
         font(SANS, 15), col_w, leading=20)
    # Lebanon (right)
    x2 = MARGIN + col_w + 28
    yy = kicker(d, (x2, y2), "Lebanon  ·  Security  ·  Beirut", color=BLUE)
    yy = headline(d, (x2, yy + 2),
                  "Grenade attack wounds soldiers amid Hezbollah protests",
                  25, col_w)
    para(d, (x2, yy + 6),
         "A grenade attack injures Lebanese soldiers as protests linked to "
         "Hezbollah flare in the capital.",
         font(SANS, 15), col_w, leading=20)

    rule(d, 636, width=2)

    # ---- Grid: six short stories, 2 columns x 3 rows --------------------
    stories = [
        ("Indonesia  ·  Papua", RED,
         "Papua unrest toll rises to 62",
         "The death toll in Papua unrest climbs to 62 after the "
         "independence anniversary."),
        ("United Kingdom  ·  AI", BLUE,
         "King Charles sets out AI-risk principles",
         "King Charles III and tech leaders unveil principles on the "
         "existential risks of artificial intelligence."),
        ("India  ·  Economy", RED,
         "India lifts key rate to 6%",
         "India's central bank raises its key interest rate by 50 basis "
         "points to 6%."),
        ("China  ·  Technology", BLUE,
         "Tesla FSD launches in China",
         "Tesla's Full Self-Driving officially launches in China as a "
         "Level 2 driver-assistance system."),
        ("Middle East  ·  Military", RED,
         "US jet down in Strait of Hormuz",
         "A US fighter jet crashes in the Strait of Hormuz; the pilot is "
         "rescued by a drone boat."),
        ("Chess  ·  Geneva", BLUE,
         "Gukesh draws game nine",
         "Defending champion D Gukesh and Javokhir Sindarov draw again at "
         "the World Chess Championship; Sindarov keeps the lead."),
    ]
    gy = 652
    row_h = 100
    for i, (kick, color, head, body) in enumerate(stories):
        col = i % 2
        row = i // 2
        x = MARGIN + col * (col_w + 28)
        y = gy + row * row_h
        kicker(d, (x, y), kick, color=color)
        y = headline(d, (x, y + 22), head, 19, col_w, face=SANS_B)
        para(d, (x, y + 2), body, font(SANS, 14), col_w, fill=MUTED,
             leading=18)
        if row < 2:
            rule(d, gy + (row + 1) * row_h - 12, x0=x, x1=x + col_w,
                 width=1, fill=(200, 196, 182))

    # ---- Footer ---------------------------------------------------------
    rule(d, 962, width=2)
    f_foot = font(SANS, 13)
    foot = ("Also: World Soil Day today  ·  Fort Hood execution today  ·  "
            "Norway ousts Nobel Peace chair  ·  Iran open to US talks")
    d.text((MARGIN, 972), foot, font=f_foot, fill=MUTED)
    src = "Sources: Wall Street Journal; BBC; Al Jazeera; The Hindu; reports of 5 Dec 2026."
    d.text((MARGIN, 994), src, font=font(SANS, 11), fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
