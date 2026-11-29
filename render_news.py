#!/usr/bin/env python3
"""Render entry.png: one 1024x1024 image summing up 28 November 2026's world news.

Eight stories, each verified against same-day reporting (Reuters, AP, AFP,
Dawn, The Telegraph, Al Jazeera, Xinhua, The Hindu, NDTV). Deterministic:
no clock, no randomness, no network. Run: python3 render_news.py
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 245, 238)          # warm paper
NAVY = (20, 38, 62)           # masthead
INK = (24, 32, 44)            # headline ink
GREY = (88, 94, 104)          # detail text
GOLD = (212, 175, 105)        # masthead date line
RED = (168, 44, 44)           # rule under masthead
PAPER_LINE = (214, 208, 194)  # row divider

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"

STORIES = [
    ("Russia claims record 1,246 drones downed",
     "Moscow says it shot down 1,246 Ukrainian drones overnight; "
     "10 civilians die in Russian strikes on Ukraine.",
     (31, 78, 121)),
    ("Zelensky orders Crimea bridge destroyed",
     "Kyiv told to wipe out the Kerch link after November strikes "
     "crippled its road and rail spans.",
     (168, 50, 50)),
    ("School blast kills 7 pupils in Afghanistan",
     "A mining-explosives depot beside a Kunar middle school blows up; "
     "97 people are hurt.",
     (31, 122, 109)),
    ("Taiwan votes, backs nuclear power again",
     "KMT holds Taipei as voters end the nuclear-free policy; China "
     "flies 33 warplanes near the island.",
     (183, 121, 31)),
    ("Victoria sweeps Labor out after 12 years",
     "Australia's conservatives win a landslide; Jess Wilson becomes "
     "the state's first Liberal woman premier.",
     (91, 74, 138)),
    ("Kenya cult leader guilty over 123 deaths",
     "A Mombasa court convicts Paul Mackenzie of manslaughter for the "
     "Shakahola starvation deaths.",
     (58, 125, 68)),
    ("Zelensky rebukes Trump over \u2018friend\u2019 Putin",
     "Kyiv's leader urges Washington to press Moscow after Trump calls "
     "the Russian president a friend.",
     (74, 107, 138)),
    ("Spain votes Sunday as far right nears power",
     "Polls put the People's Party ahead of Sanchez's Socialists, "
     "with Vox set to decide the majority.",
     (138, 59, 92)),
]


def wrap(draw, text, font, max_width):
    """Greedy word wrap by measured pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    title_f = ImageFont.truetype(SERIF_B, 58)
    date_f = ImageFont.truetype(SANS, 25)
    head_f = ImageFont.truetype(SANS_B, 27)
    det_f = ImageFont.truetype(SANS, 20)
    num_f = ImageFont.truetype(SANS_B, 22)
    foot_f = ImageFont.truetype(SANS, 16)

    # Masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 26), title, font=title_f, fill=(255, 255, 255))
    date = "Saturday, 28 November 2026  \u00b7  Eight stories from around the world"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 100), date, font=date_f, fill=GOLD)
    d.rectangle([0, 148, W, 154], fill=RED)

    # Story rows
    top, row_h = 166, 100
    text_x = 96
    max_w = W - text_x - 26
    for i, (headline, detail, color) in enumerate(STORIES):
        y0 = top + i * row_h
        # accent bar + number disc
        d.rectangle([20, y0 + 8, 28, y0 + row_h - 12], fill=color)
        cx, cy, r = 58, y0 + 44, 23
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
        num = str(i + 1)
        nw = d.textlength(num, font=num_f)
        d.text((cx - nw / 2, cy - 15), num, font=num_f, fill=(255, 255, 255))
        # headline (one line) + detail (up to two lines)
        d.text((text_x, y0 + 8), headline, font=head_f, fill=INK)
        lines = wrap(d, detail, det_f, max_w)[:2]
        for j, line in enumerate(lines):
            d.text((text_x, y0 + 44 + j * 25), line, font=det_f, fill=GREY)
        if i < len(STORIES) - 1:
            d.line([20, y0 + row_h - 1, W - 20, y0 + row_h - 1], fill=PAPER_LINE, width=1)

    # Footer
    foot = "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Dawn \u00b7 Telegraph \u00b7 Al Jazeera \u00b7 The Hindu \u2014 all first reported 28 November 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 986), foot, font=foot_f, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
