#!/usr/bin/env python3
"""Render 'The World Today' — one-page newspaper image for 28 Nov 2026.

Draws a masthead, a gold dateline, eight numbered news stories
(headline + two-line deck each) and a sources footer onto a
1024x1024 canvas. Fully deterministic: no clock, no randomness,
no network access. Output is written to entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1024, 1024

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

# Palette
PAPER = (247, 243, 234)        # warm newsprint cream
INK = (28, 28, 32)             # near-black for headlines
DECK_INK = (74, 74, 78)        # soft grey for decks
NAVY = (27, 42, 74)            # masthead band
GOLD = (217, 164, 65)          # dateline gold
RULE_RED = (176, 58, 46)       # rule under the masthead
HAIRLINE = (205, 198, 184)     # separators between stories
FOOTER_INK = (110, 110, 112)   # footer grey

MASTHEAD = "THE WORLD TODAY"
DATELINE = "Saturday, 28 November 2026  \u00b7  Eight stories from around the world"
FOOTER = ("Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Dawn \u00b7 Telegraph "
          "\u00b7 Al Jazeera \u00b7 The Hindu \u2014 all first reported "
          "28 November 2026")

# One accent colour per story: circle fill and side bar.
ACCENTS = [
    (31, 78, 121),    # deep blue
    (169, 50, 38),    # brick red
    (26, 122, 109),   # teal
    (183, 121, 31),   # ochre
    (108, 52, 131),   # purple
    (46, 125, 50),    # green
    (46, 90, 136),    # slate blue
    (123, 45, 91),    # plum
]

STORIES = [
    ("Russia claims record 1,246 drones downed",
     "Moscow says it shot down 1,246 Ukrainian drones overnight; "
     "10 civilians die in Russian strikes on Ukraine."),
    ("Zelensky orders Crimea bridge destroyed",
     "Kyiv told to wipe out the Kerch link after November strikes "
     "crippled its road and rail spans."),
    ("School blast kills 7 pupils in Afghanistan",
     "A mining-explosives depot beside a Kunar middle school blows up; "
     "97 people are hurt."),
    ("Taiwan votes, backs nuclear power again",
     "KMT holds Taipei as voters end the nuclear-free policy; "
     "China flies 33 warplanes near the island."),
    ("Victoria sweeps Labor out after 12 years",
     "Australia's conservatives win a landslide; Jess Wilson becomes "
     "the state's first Liberal woman premier."),
    ("Kenya cult leader guilty over 123 deaths",
     "A Mombasa court convicts Paul Mackenzie of manslaughter for the "
     "Shakahola starvation deaths."),
    ("Zelensky rebukes Trump over \u2018friend\u2019 Putin",
     "Kyiv's leader urges Washington to press Moscow after Trump calls "
     "the Russian president a friend."),
    ("Spain votes Sunday as far right nears power",
     "Polls put the People's Party ahead of Sanchez's Socialists, "
     "with Vox set to decide the majority."),
]


def load(size, path=SANS):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, y, text, font, fill):
    """Draw text horizontally centred on the canvas at baseline y."""
    width = draw.textlength(text, font=font)
    draw.text(((WIDTH - width) / 2, y), text, font=font, fill=fill)


def draw_story(draw, index, headline, deck, top, row_height):
    """One story row: coloured side bar, numbered circle, headline, deck."""
    accent = ACCENTS[index]
    number = str(index + 1)

    # Coloured side bar on the left edge of the row.
    draw.rectangle([18, top + 8, 26, top + row_height - 8], fill=accent)

    # Numbered circle.
    cx, cy, radius = 62, top + row_height // 2, 26
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                 fill=accent)
    num_font = load(30, SANS_BOLD)
    num_w = draw.textlength(number, font=num_font)
    num_h = num_font.getbbox(number)[3]
    draw.text((cx - num_w / 2, cy - num_h / 2 - 2), number,
              font=num_font, fill=(255, 255, 255))

    # Headline (serif bold) and deck (sans, wrapped to at most two lines).
    text_x = 108
    head_font = load(30, SERIF_BOLD)
    deck_font = load(21, SANS)
    draw.text((text_x, top + 12), headline, font=head_font, fill=INK)
    deck_lines = wrap(draw, deck, deck_font, WIDTH - text_x - 28)
    for i, line in enumerate(deck_lines[:2]):
        draw.text((text_x, top + 50 + i * 27), line, font=deck_font,
                  fill=DECK_INK)


def render():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead band.
    draw.rectangle([0, 0, WIDTH, 148], fill=NAVY)
    draw_centered(draw, 30, MASTHEAD, load(62, SERIF_BOLD), (255, 255, 255))
    draw_centered(draw, 104, DATELINE, load(25, SANS), GOLD)
    draw.rectangle([0, 148, WIDTH, 154], fill=RULE_RED)

    # Story rows.
    stories_top = 168
    stories_bottom = 940
    row_height = (stories_bottom - stories_top) // len(STORIES)
    for i, (headline, deck) in enumerate(STORIES):
        top = stories_top + i * row_height
        if i:
            draw.line([18, top, WIDTH - 18, top], fill=HAIRLINE, width=1)
        draw_story(draw, i, headline, deck, top, row_height)

    # Sources footer (17pt so the full line fits inside the canvas).
    draw_centered(draw, 968, FOOTER, load(17, SANS), FOOTER_INK)

    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(here, "entry.png")
    render().save(out_path, format="PNG")
    print("wrote", out_path)


if __name__ == "__main__":
    main()
