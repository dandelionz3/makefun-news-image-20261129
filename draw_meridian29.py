#!/usr/bin/env python3
"""Draw THE MERIDIAN — Sunday, 29 November 2026.

A newspaper front page that sums up the day's world news: masthead with
the date, one lead story with a photograph, six pictured stories, an
Also Today strip and a footer. All text is drawn here in PIL, so the
image is fully self-explanatory. Layout flows from a cursor, so nothing
overlaps and nothing runs off the page.
"""
import os

from PIL import Image, ImageDraw, ImageFont

BUILD = os.path.dirname(os.path.abspath(__file__))

W, H = 768, 1024
PAPER = (247, 243, 234)
INK = (16, 28, 46)
RED = (163, 22, 33)
MUTED = (90, 100, 114)
RULE = (216, 210, 196)
WHITE = (255, 255, 255)
BODY = (38, 48, 64)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_crop(im, target_w, target_h, top_frac=0.0):
    """Crop an image to a wide box, biased toward the top."""
    w, h = im.size
    need = target_w / target_h
    have = w / h
    if have > need:
        nw = int(h * need)
        x0 = (w - nw) // 2
        box = (x0, 0, x0 + nw, h)
    else:
        nh = int(w / need)
        y0 = int((h - nh) * top_frac)
        box = (0, y0, w, y0 + nh)
    return im.crop(box).resize((target_w, target_h), Image.LANCZOS)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 32
    cw = W - 2 * mx  # 704 content width
    y = 0

    # ---- top red rule -------------------------------------------------
    d.rectangle([0, y, W, y + 8], fill=RED)
    y += 8

    # ---- masthead ------------------------------------------------------
    f_mast = font(SERIF_B, 60)
    d.text((W // 2, y + 6), "THE MERIDIAN", font=f_mast, fill=INK,
           anchor="ma")
    y += 74
    f_sub = font(SANS_B, 14)
    d.text((W // 2, y), "T H E   W O R L D   I N   O N E   P A G E",
           font=f_sub, fill=MUTED, anchor="ma")
    y += 24

    # ---- date band ------------------------------------------------------
    d.rectangle([0, y, W, y + 28], fill=INK)
    f_date = font(SANS_B, 18)
    d.text((mx, y + 14), "SUNDAY, 29 NOVEMBER 2026",
           font=f_date, fill=WHITE, anchor="lm")
    f_count = font(SANS_B, 14)
    d.text((W - mx, y + 14), "17 STORIES · 8 REGIONS",
           font=f_count, fill=(255, 214, 130), anchor="rm")
    y += 28 + 10

    # ---- hero ------------------------------------------------------------
    hero = Image.open(os.path.join(BUILD, "hero.png")).convert("RGB")
    hero = fit_crop(hero, cw, 190, top_frac=0.28)
    img.paste(hero, (mx, y))
    d.rectangle([mx, y, mx + cw, y + 190], outline=INK, width=2)
    y += 190 + 8
    f_kick = font(SANS_B, 13)
    d.text((mx, y), "MADRID  ·  LEAD", font=f_kick, fill=RED)
    y += 20
    f_h1 = font(SERIF_B, 28)
    for line in wrap(d, "Spain votes: right leads, but no majority yet",
                     f_h1, cw):
        d.text((mx, y), line, font=f_h1, fill=INK)
        y += 33
    y += 2
    f_sum = font(SANS, 15)
    summary = (
        "38.7 million Spaniards vote in a snap election. Final polls "
        "put the PP at 31.5%, the PSOE at 29% and Vox at 18% — "
        "the right bloc is projected 190–200 of 350 seats."
    )
    for line in wrap(d, summary, f_sum, cw):
        d.text((mx, y), line, font=f_sum, fill=BODY)
        y += 20
    y += 10

    # ---- section label ---------------------------------------------------
    d.text((mx, y), "THE WORLD TODAY", font=f_kick, fill=RED)
    d.line([(mx + 168, y + 7), (W - mx, y + 7)], fill=RULE, width=2)
    y += 22

    # ---- six pictured stories --------------------------------------------
    stories = [
        ("thumb1.png", "TAIPEI",
         "Taiwan: KMT 11, DPP 10",
         "Chiang keeps Taipei, 53.7%; DPP takes Taichung. "
         "Nuclear wins, 7.43m yes to 4.56m no."),
        ("thumb2.png", "HORMUZ",
         "Two more tankers hit mines",
         "IRGC says two tankers burned near Khasab; the US "
         "calls it fabrication."),
        ("thumb3.png", "MYANMAR",
         "Airstrikes kill 60 in 3 days",
         "Wedding house in Moe Bye: 21 dead, five children. "
         "School in Magway: 30."),
        ("thumb4.png", "KUNAR",
         "School blast toll rises to 10",
         "Depot explodes in Asadabad; 110 hurt, most of "
         "them children."),
        ("thumb5.png", "CLOUD ONE",
         "Hackers breach USAF cloud",
         "Cloud One — Microsoft, Amazon, Oracle, Alphabet — "
         "is breached, Reuters says."),
        ("thumb6.png", "GAZA",
         "Funerals for two MSF staff",
         "MSF dead in Gaza now 17. Hamas says Israel tried "
         "to kill al-Hayya; he survives."),
    ]
    card_w = 224
    card_h = 182
    gap_x = 16
    gap_y = 10
    f_card_kick = font(SANS_B, 12)
    f_card_h = font(SERIF_B, 16)
    f_card_s = font(SANS, 12)
    grid_top = y
    for i, (thumb, kicker, head, summ) in enumerate(stories):
        col = i % 3
        row = i // 3
        x = mx + col * (card_w + gap_x)
        y0 = grid_top + row * (card_h + gap_y)
        im = Image.open(os.path.join(BUILD, thumb)).convert("RGB")
        im = fit_crop(im, card_w, 88, top_frac=0.3)
        img.paste(im, (x, y0))
        d.rectangle([x, y0, x + card_w, y0 + 88], outline=INK, width=1)
        ty = y0 + 94
        d.text((x, ty), kicker, font=f_card_kick, fill=RED)
        ty += 16
        for line in wrap(d, head, f_card_h, card_w):
            d.text((x, ty), line, font=f_card_h, fill=INK)
            ty += 19
        for line in wrap(d, summ, f_card_s, card_w):
            d.text((x, ty), line, font=f_card_s, fill=BODY)
            ty += 15
    y = grid_top + 2 * card_h + gap_y + 8

    # ---- also today --------------------------------------------------------
    d.line([(mx, y), (W - mx, y)], fill=INK, width=2)
    y += 6
    d.text((mx, y), "ALSO TODAY", font=f_kick, fill=RED)
    y += 22
    also = [
        ("KYIV", "Zelensky: Merkury sinking was solo."),
        ("NEW YORK", "Macy's 100th parade marches at last."),
        ("BOLOGNA", "Spain into Davis Cup final, 2–0."),
        ("LOS ANGELES", "M5.0 quake off Manhattan Beach."),
    ]
    f_also_h = font(SANS_B, 13)
    f_also_s = font(SANS, 12)
    col_w = cw // 2 + 8
    for i, (place, text) in enumerate(also):
        col = i % 2
        row = i // 2
        x = mx + col * col_w
        y0 = y + row * 28
        d.rectangle([x, y0 + 2, x + 8, y0 + 10], fill=RED)
        d.text((x + 14, y0), place + " — ", font=f_also_h, fill=INK)
        w_place = d.textlength(place + " — ", font=f_also_h)
        # Never let the text run into the next column.
        avail = col_w - 14 - w_place - 6
        original = text
        while text and d.textlength(text, font=f_also_s) > avail:
            text = text[:-1].rstrip()
        if text != original:
            text += "…"
        d.text((x + 14 + w_place, y0), text, font=f_also_s, fill=BODY)
    y += 2 * 28 + 8

    # ---- more today + footer ------------------------------------------------
    f_more = font(SANS, 12)
    more = (
        "More today: Kamchatka rocked by a 6.7 quake · Two Italian "
        "technicians killed by drone debris in Kuwait · 14 migrants "
        "dead off the Canary Islands · Manchester United lose 4–0, "
        "drop to 19th · Costa Rica bars a UN rapporteur · UK pensions "
        "hit by cyber attack."
    )
    for line in wrap(d, more, f_more, cw):
        d.text((mx, y), line, font=f_more, fill=MUTED)
        y += 16
    y += 4
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 6
    f_foot = font(SANS, 11)
    d.text((mx, y),
           "Compiled from wire reports — AP · Reuters · AFP · BBC",
           font=f_foot, fill=MUTED)
    d.text((W - mx, y), "THE MERIDIAN · 29 NOV 2026",
           font=f_foot, fill=MUTED, anchor="ra")
    y += 16

    print(f"final cursor y={y} (page height {H})")
    assert y <= H, f"layout overflow: {y} > {H}"
    out = os.path.join(BUILD, "entry.png")
    img.save(out, optimize=True)
    print(f"wrote {out}: {os.path.getsize(out)} bytes, {img.size}")


if __name__ == "__main__":
    main()
