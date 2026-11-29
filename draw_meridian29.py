#!/usr/bin/env python3
"""Render THE MERIDIAN front page for Sunday, 29 November 2026.

Reads hero.png and thumb1..thumb6.png from this directory and writes
entry.png (768x1024, cream paper, navy masthead band). Run:

    python3 draw_meridian29.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT = 768, 1024
MARGIN = 24
CONTENT = WIDTH - 2 * MARGIN  # 720

PAPER = (248, 244, 235)
NAVY = (18, 32, 58)
RED = (178, 32, 22)
INK = (26, 26, 26)
BODY = (62, 62, 62)
GREY = (112, 110, 102)
RULE = (198, 188, 168)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_width):
    """Greedy word wrap: split text into lines fitting max_width."""
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if fnt.getlength(trial) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_block(draw, lines, x, y, fnt, fill, leading):
    """Draw wrapped lines top to bottom; return the y below the block."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def cover(image, width, height, focus_y=0.5):
    """Centre-crop an image to exactly width x height.

    focus_y biases the vertical crop: 0.0 keeps the top, 0.5 centres,
    1.0 keeps the bottom.
    """
    src_w, src_h = image.size
    scale = max(width / src_w, height / src_h)
    resized = image.resize(
        (round(src_w * scale), round(src_h * scale)), Image.LANCZOS
    )
    left = (resized.width - width) // 2
    top = round((resized.height - height) * focus_y)
    return resized.crop((left, top, left + width, top + height))


HERO = {
    "kicker": "MADRID · LEAD",
    "headline": "Spain votes: right bloc leads, but no majority yet",
    "summary": (
        "38.7 million Spaniards vote in a snap election. Final polls put "
        "the PP at 31.5%, the PSOE at 29% and Vox at 18% — the right bloc "
        "is projected 190–200 of 350 seats."
    ),
}

CARDS = [
    (
        "thumb1.png",
        "TAIPEI",
        "Taiwan: KMT 11, DPP 10",
        "Chiang keeps Taipei, 53.7%; DPP takes Taichung. Nuclear wins, "
        "7.43m yes to 4.56m no.",
    ),
    (
        "thumb2.png",
        "HORMUZ",
        "Two more tankers hit mines",
        "IRGC says two tankers burned near Khasab; the US calls it "
        "fabrication.",
    ),
    (
        "thumb3.png",
        "MYANMAR",
        "Airstrikes kill 60 in 3 days",
        "Wedding house in Moe Bye: 21 dead, five children. School in "
        "Magway: 30.",
    ),
    (
        "thumb4.png",
        "KUNAR",
        "School blast toll rises to 10",
        "Depot explodes in Asadabad; 110 hurt, most of them children.",
    ),
    (
        "thumb5.png",
        "CLOUD ONE",
        "Hackers breach USAF cloud",
        "Cloud One — Microsoft, Amazon, Oracle, Alphabet — is breached, "
        "Reuters says.",
    ),
    (
        "thumb6.png",
        "GAZA",
        "Funerals for two MSF staff",
        "MSF dead in Gaza now 17. Hamas says Israel tried to kill "
        "al-Hayya; he survives.",
    ),
]

ALSO_TODAY = [
    "KYIV — Zelensky: Merkury sinking was solo.",
    "NEW YORK — Macy's 100th parade marches at last.",
    "BOLOGNA — Spain into Davis Cup final, 2-0.",
    "LOS ANGELES — M5.0 quake off Manhattan Beach.",
]

MORE_TODAY = (
    "More today: Kamchatka rocked by a 6.7 quake · Two Italian "
    "technicians killed by drone debris in Kuwait · 14 migrants dead off "
    "the Canary Islands · Manchester United lose 4-0, drop to 19th · "
    "Costa Rica bars a UN rapporteur · UK pensions hit by cyber attack."
)


def render():
    page = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(page)

    # Masthead.
    masthead = load(SERIF_BOLD, 50)
    title = "THE MERIDIAN"
    tw = draw.textlength(title, font=masthead)
    draw.text(((WIDTH - tw) / 2, 14), title, font=masthead, fill=NAVY)

    # Tagline, letter-spaced.
    tagline = load(SANS, 12)
    spaced = " ".join("THE WORLD IN ONE PAGE")
    tw = draw.textlength(spaced, font=tagline)
    draw.text(((WIDTH - tw) / 2, 76), spaced, font=tagline, fill=GREY)

    # Double rule under the tagline.
    draw.line([(MARGIN, 96), (WIDTH - MARGIN, 96)], fill=RULE, width=1)
    draw.line([(MARGIN, 99), (WIDTH - MARGIN, 99)], fill=RULE, width=1)

    # Navy date band.
    draw.rectangle(
        [(MARGIN, 106), (WIDTH - MARGIN, 134)], fill=NAVY
    )
    band_font = load(SANS_BOLD, 13)
    draw.text(
        (MARGIN + 10, 115), "SUNDAY, 29 NOVEMBER 2026",
        font=band_font, fill=PAPER,
    )
    right = "17 STORIES · 8 REGIONS"
    tw = draw.textlength(right, font=band_font)
    draw.text(
        (WIDTH - MARGIN - 10 - tw, 115), right,
        font=band_font, fill=PAPER,
    )

    # Hero image, biased toward the top so the voter queue reads.
    hero = Image.open(HERE / "hero.png").convert("RGB")
    page.paste(cover(hero, CONTENT, 170, focus_y=0.2), (MARGIN, 144))

    # Hero kicker, headline, summary.
    kicker_font = load(SANS_BOLD, 13)
    draw.text((MARGIN, 322), HERO["kicker"], font=kicker_font, fill=RED)
    head_font = load(SANS_BOLD, 27)
    y = draw_block(
        draw,
        wrap(HERO["headline"], head_font, CONTENT),
        MARGIN, 340, head_font, NAVY, 30,
    )
    body_font = load(SANS, 14)
    draw_block(
        draw,
        wrap(HERO["summary"], body_font, CONTENT),
        MARGIN, y + 4, body_font, BODY, 18,
    )

    # Six pictured cards: 2 rows x 3 columns.
    col_w, gutter, img_h = 230, 15, 104
    card_kicker = load(SANS_BOLD, 11)
    card_head = load(SANS_BOLD, 15)
    card_body = load(SANS, 12)
    y = 452
    for row in range(2):
        for col in range(3):
            fname, kicker, headline, summary = CARDS[row * 3 + col]
            x = MARGIN + col * (col_w + gutter)
            thumb = Image.open(HERE / fname).convert("RGB")
            page.paste(cover(thumb, col_w, img_h), (x, y))
            draw.text(
                (x, y + img_h + 6), kicker, font=card_kicker, fill=RED
            )
            draw_block(
                draw,
                wrap(headline, card_head, col_w),
                x, y + img_h + 24, card_head, NAVY, 17,
            )
            draw_block(
                draw,
                wrap(summary, card_body, col_w),
                x, y + img_h + 61, card_body, BODY, 14,
            )
        y += 215

    # Also Today: 2x2 grid with red square bullets.
    also_head = load(SANS_BOLD, 15)
    draw.text((MARGIN, 884), "ALSO TODAY", font=also_head, fill=NAVY)
    draw.line(
        [(MARGIN + 118, 893), (WIDTH - MARGIN, 893)], fill=RED, width=2
    )
    item_font = load(SANS, 13)
    col2_w = (CONTENT - 20) // 2
    for i, item in enumerate(ALSO_TODAY):
        x = MARGIN + (i % 2) * (col2_w + 20)
        iy = 906 + (i // 2) * 18
        draw.rectangle([(x, iy + 5), (x + 7, iy + 12)], fill=RED)
        draw.text((x + 13, iy), item, font=item_font, fill=INK)

    # More-today line.
    more_font = load(SANS, 12)
    draw_block(
        draw,
        wrap(MORE_TODAY, more_font, CONTENT),
        MARGIN, 950, more_font, BODY, 14,
    )

    # Footer.
    draw.line([(MARGIN, 988), (WIDTH - MARGIN, 988)], fill=RULE, width=1)
    foot_font = load(SANS, 11)
    draw.text(
        (MARGIN, 994),
        "Compiled from wire reports — AP · Reuters · AFP · BBC",
        font=foot_font, fill=GREY,
    )
    right = "THE MERIDIAN · 29 NOV 2026"
    tw = draw.textlength(right, font=foot_font)
    draw.text(
        (WIDTH - MARGIN - tw, 994), right, font=foot_font, fill=GREY
    )

    page.save(HERE / "entry.png", optimize=True)
    print(f"Wrote {HERE / 'entry.png'} ({WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    render()
