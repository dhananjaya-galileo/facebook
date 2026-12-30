# The standard reel ending (3 s, no sound): the last picture opens in the V shape of the logo, through its orange, teal and navy layers, into
# full white; then the IV logo builds itself from the inside out, and the page name and line appear under it (logo: brand.py; words: common.py).
from PIL import Image, ImageDraw
import brand
from brand import Z, NAVY, TEAL, CORAL, WHITE

W, H, FPS, DUR = 1080, 1920, 30, 3.0
MID = 800  # the logo's height on the screen

def ease(x): return 1 - (1 - min(max(x, 0), 1)) ** 3  # ease-out cubic
def spring(x): x = min(max(x, 0), 1) - 1; return 1 + 2.2 * x ** 3 + 1.2 * x ** 2  # a little too far, then back

def layer(size, draw):
    """Something drawn large on a clear background, then reduced: (picture, what draw returned)."""
    im = Image.new("RGBA", (size[0] * Z, size[1] * Z), (255, 255, 255, 0)); back = draw(ImageDraw.Draw(im))
    return im.resize(size, Image.LANCZOS), back

def words(draw, y):
    """Text made by draw(d, x, baseline), centred on the screen at height y."""
    end = draw(ImageDraw.Draw(Image.new("RGB", (8, 8))), 0, 0)
    return layer((W, H), lambda d: draw(d, (W - end) / 2, y))[0]

def fade(im, a): im = im.copy(); im.putalpha(im.getchannel("A").point(lambda p: round(p * a))); return im

def frames(last):
    """Yield DUR*FPS ending frames, starting from the reel's last picture."""
    base = last.convert("RGB")
    parts = [(layer((W, W), lambda d: brand.logo(d, W, 400, only)), at) for only, at in ((CORAL, 0.72), (TEAL, 0.84), (NAVY, 0.96))]
    bar = layer((W, W), lambda d: brand.logo(d, W, 400, "I"))[0]
    name, line = words(lambda d, x, y: brand.wordmark(d, x, y, 104), MID + 390), words(lambda d, x, y: brand.tagline(d, x, y, 28), MID + 470)
    for f in range(round(DUR * FPS)):
        t = f / FPS
        if t < 0.95:  # the V-shaped opening: each layer follows the one before
            img = base.resize((W * 2, H * 2)); d = ImageDraw.Draw(img)
            for i, c in enumerate((CORAL, TEAL, NAVY, WHITE)):
                a = 4600 * min(max((t - 0.09 * i) / 0.62, 0), 1) ** 2.2  # how far down its tip has come
                if a: d.polygon([(W - 0.8 * a, MID * 2 - 0.58 * a), (W + 0.8 * a, MID * 2 - 0.58 * a), (W, MID * 2 + a)], fill=c)
            img = img.resize((W, H), Image.LANCZOS)
        else: img = Image.new("RGB", (W, H), WHITE)
        slide = ease((t - 1.12) / 0.4)
        if slide: b = fade(bar, min(1, slide * 1.6)); img.paste(b, (round(150 * (1 - slide)), MID - W // 2), b)  # the I comes out from behind the V
        for (im, (hx, hy)), at in reversed(parts):  # orange, then teal, then navy, each growing out of the heart of the V
            s = spring((t - at) / 0.42)
            if t <= at or s <= 0.02: continue
            p = im.resize((round(W * s), round(W * s)), Image.LANCZOS)
            img.paste(p, (round(hx - hx * s), round(MID - W / 2 + hy - hy * s)), p)
        for im, at in ((name, 1.45), (line, 1.65)):
            k = ease((t - at) / 0.4)
            if k: p = fade(im, k); img.paste(p, (0, round(40 * (1 - k))), p)
        yield img

assert abs(spring(0)) < 1e-9 and spring(1) == 1
