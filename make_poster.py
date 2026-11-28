#!/usr/bin/env python3
"""Doppio poster for make.fun bounty u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.

Original design, drawn with PIL. The Doppio logo is rendered from the kit's
official SVG geometry (viewBox 0 0 330 100), on a dark background so the
#3B2C56 fills become #F3EEE9 per the kit rules. Logo text uses Outfit 700
(downloaded from Google Fonts). All copy uses only the kit's facts.
"""
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = "/home/hatch/workspace/makefun/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/poster.png"
OUTFIT = "/home/hatch/.fonts/Outfit.ttf"

CREAM = (243, 238, 233)   # #F3EEE9 (logo dark-bg swap)
CORAL = (240, 102, 74)    # #F0664A
PEACH = (244, 164, 126)   # #F4A47E
BG_TOP = (26, 17, 46)     # deep plum
BG_BOT = (16, 11, 32)
MUTED = (196, 188, 210)


def outfit(size, weight=700):
    f = ImageFont.truetype(OUTFIT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def render_logo(scale=4):
    """Reproduce the kit SVG exactly, at `scale` supersampling. Returns RGBA image."""
    W, H = 330 * scale, 100 * scale
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # circle 1: cx42 cy46 r26, cream on dark
    d.ellipse([(42 - 26) * scale, (46 - 26) * scale, (42 + 26) * scale, (46 + 26) * scale],
              fill=CREAM + (255,))
    # circle 2: cx62 cy58 r22 coral
    d.ellipse([(62 - 22) * scale, (58 - 22) * scale, (62 + 22) * scale, (58 + 22) * scale],
              fill=CORAL + (255,))
    # circle 3: same centre/r, peach, clipped to circle 1
    peach = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dp = ImageDraw.Draw(peach)
    dp.ellipse([(62 - 22) * scale, (58 - 22) * scale, (62 + 22) * scale, (58 + 22) * scale],
               fill=PEACH + (255,))
    mask = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(mask)
    dm.ellipse([(42 - 26) * scale, (46 - 26) * scale, (42 + 26) * scale, (46 + 26) * scale],
               fill=255)
    img.paste(peach, (0, 0), mask)
    # text "Doppio" at x=100 y=68 (baseline), size 50: Dop cream / p coral / io cream
    dt = ImageDraw.Draw(img)
    f = outfit(50 * scale, 700)
    x = 100 * scale
    y = 68 * scale
    for part, col in (("Dop", CREAM), ("p", CORAL), ("io", CREAM)):
        dt.text((x, y), part, font=f, fill=col + (255,), anchor="ls")
        x += dt.textlength(part, font=f)
    return img


def main():
    W, H = 1200, 675
    # vertical gradient background
    top = Image.new("RGB", (W, H), BG_TOP)
    bot = Image.new("RGB", (W, H), BG_BOT)
    grad = Image.new("L", (1, H))
    grad.putdata([int(255 * (1 - i / H)) for i in range(H)])
    bg = Image.composite(top, bot, grad.resize((W, H)))
    # soft coral glow, bottom-right
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([820, 330, 1380, 820], fill=(64, 22, 30))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    bg = Image.blend(bg, glow, 0.55)

    poster = bg.convert("RGBA")

    # logo top-left
    logo = render_logo(scale=4).resize((560, 170), Image.LANCZOS)
    poster.paste(logo, (64, 48), logo)
    d = ImageDraw.Draw(poster)

    # headline
    hl = outfit(76, 700)
    d.text((66, 246), "Meetings, noted.", font=hl, fill=CREAM)
    d.text((66, 326), "In 60+ languages.", font=hl, fill=CORAL)

    # soundwave bars, right side
    random.seed(7)
    x0, y0 = 1010, 300
    for i in range(9):
        bh = random.choice([28, 52, 74, 44, 92, 60, 36, 84, 48])
        d.rounded_rectangle([x0 + i * 18, y0 - bh // 2, x0 + i * 18 + 9, y0 + bh // 2],
                            radius=4, fill=CORAL if i % 3 == 0 else PEACH)

    # divider + three fact columns (kit facts only)
    d.line([(66, 448), (1134, 448)], fill=(255, 255, 255, 60), width=2)
    cols = [
        ("No bot joins.", "Transcribes &\nsummarises live."),
        ("60+ languages.", "Even Bangla + English\nmid-sentence."),
        ("Audio never stored.", "Summary + action items\nright after the call."),
    ]
    cx = 66
    for title, sub in cols:
        d.text((cx, 468), title, font=outfit(30, 700), fill=CREAM)
        d.text((cx, 508), sub, font=outfit(24, 400), fill=MUTED)
        cx += 400

    # CTA bar
    d.rounded_rectangle([66, 596, 1134, 646], radius=14, fill=CORAL)
    d.text((92, 608), "Try free \u2014 2 hours a month, no card", font=outfit(28, 700),
           fill=(255, 255, 255))
    cta = "heydoppio.com"
    f_cta = outfit(28, 700)
    d.text((1134 - 26 - d.textlength(cta, font=f_cta), 608), cta, font=f_cta,
           fill=(255, 255, 255))

    poster.convert("RGB").save(OUT, "PNG")
    print("saved", OUT)


if __name__ == "__main__":
    main()
