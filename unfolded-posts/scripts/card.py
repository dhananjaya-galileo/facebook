# The Unfolded image card, 1080x1350 (4:5): hero image on top, black gradient, "— THE UNFOLDED —", headline with [gold] words.
# Usage: python3 scripts/card.py <hero.png> "<headline with [gold words]>" <out.png>
import sys
from PIL import Image, ImageDraw, ImageFont
from common import FONT, GOLD, WHITE, GREY, gold_words

W, H, MARGIN = 1080, 1350, 70

def cover(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - w) // 2, max(0, round((img.height - h) * 0.35))
    return img.crop((x, y, x + w, y + h))

def wrap(words, font, width, draw):
    lines, cur = [], []
    for w in words:
        if cur and draw.textlength(" ".join(t for t, _ in cur + [w]), font=font) > width: lines.append(cur); cur = []
        cur.append(w)
    return lines + [cur] if cur else lines

def draw_words(draw, line, font, cx, y, stroke=0):
    space = draw.textlength(" ", font=font)
    x = cx - draw.textlength(" ".join(t for t, _ in line), font=font) / 2
    for t, g in line:
        draw.text((x, y), t, font=font, fill=GOLD if g else WHITE, stroke_width=stroke, stroke_fill=(0, 0, 0))
        x += draw.textlength(t, font=font) + space

def render(hero, headline, out):
    img = cover(Image.open(hero).convert("RGB"), W, H)
    grad = Image.new("L", (1, H))
    for y in range(H):  # transparent to 48%, solid black from 80%
        grad.putpixel((0, y), max(0, min(255, round((y / H - 0.48) / 0.32 * 255))))
    img.paste(Image.new("RGB", (W, H)), (0, 0), grad.resize((W, H)))
    d, words = ImageDraw.Draw(img), gold_words(headline)
    for size in range(104, 58, -4):  # biggest size that fits in 3 lines (4 at the smallest)
        font = ImageFont.truetype(FONT, size)
        lines = wrap(words, font, W - 2 * MARGIN, d)
        if len(lines) <= 3: break
    lh = round(size * 1.02)
    y = H - MARGIN - lh * len(lines)
    mark = ImageFont.truetype(FONT, 30)
    label = "T H E   U N F O L D E D"
    lw = d.textlength(label, font=mark)
    my = y - 62
    d.text(((W - lw) / 2, my), label, font=mark, fill=GREY)
    mw = max(d.textlength(" ".join(t for t, _ in line), font=font) for line in lines)  # rules span the longest headline line
    for x0, x1 in ((W / 2 - mw / 2, W / 2 - lw / 2 - 20), (W / 2 + lw / 2 + 20, W / 2 + mw / 2)):
        d.line((x0, my + 14, x1, my + 14), fill=(220, 220, 220), width=2)
    for i, line in enumerate(lines):
        draw_words(d, line, font, W / 2, y + i * lh)
    img.save(out)

if __name__ == "__main__":
    render(*sys.argv[1:4])
