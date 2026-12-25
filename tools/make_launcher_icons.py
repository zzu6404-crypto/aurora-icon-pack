#!/usr/bin/env python3
"""Builds the launcher icon PNGs (app icon plus four colour variants) in all mipmap densities."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "app", "src", "main", "res")
DENS = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
VARIANTS = {
    "default": ("#1E3A8A", "#4338CA", "#0EA5E9"),
    "dark": ("#0F172A", "#1E1B4B", "#020617"),
    "light": ("#F1F5F9", "#E2E8F0", "#CBD5E1"),
    "violet": ("#2E1065", "#6D28D9", "#C026D3"),
    "sunset": ("#7C2D12", "#DB2777", "#F59E0B"),
    "aurora": ("#1E3A8A", "#4338CA", "#0EA5E9"),
}


def hex2rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def render(top, mid, bot, size):
    s = size * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    px = img.load()
    a, b, c = hex2rgb(top), hex2rgb(mid), hex2rgb(bot)
    for y in range(s):
        t = y / (s - 1)
        if t < 0.5:
            u = t / 0.5
            col = [a[i] + (b[i] - a[i]) * u for i in range(3)]
        else:
            u = (t - 0.5) / 0.5
            col = [b[i] + (c[i] - b[i]) * u for i in range(3)]
        for x in range(s):
            px[x, y] = (int(col[0]), int(col[1]), int(col[2]), 255)
    m = Image.new("L", (s, s), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.22), fill=255)
    img.putalpha(m)
    return img


def crescent(img, color, size):
    s = img.size[0]
    layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    c = s // 2
    r = int(s * 0.28)
    d.ellipse([c - r, c - r, c + r, c + r], fill=color)
    # cut a shifted circle to make a crescent
    ox, oy = int(r * 0.55), -int(r * 0.35)
    d.ellipse([c - r + ox, c - r + oy, c + r + ox, c + r + oy], fill=(0, 0, 0, 0))
    # mask layers properly
    out = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    out.paste(layer, (0, 0), layer)
    return out


def mark(size, fg=(255, 255, 255)):
    s = size * 4
    layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    c = s // 2
    r = int(s * 0.26)
    d.ellipse([c - r, c - r, c + r, c + r], fill=fg + (255,))
    d.ellipse([c - r + int(r * 0.5), c - r - int(r * 0.28), c + r + int(r * 0.5), c + r - int(r * 0.28)], fill=(0, 0, 0, 0))
    # star sparkle top left
    cx, cy = int(c - r * 0.95), int(c - r * 0.95)
    R = int(s * 0.055)
    d.polygon([(cx, cy - R), (cx + R * 0.3, cy - R * 0.3), (cx + R, cy), (cx + R * 0.3, cy + R * 0.3),
               (cx, cy + R), (cx - R * 0.3, cy + R * 0.3), (cx - R, cy), (cx - R * 0.3, cy - R * 0.3)], fill=fg + (255,))
    return layer.resize((size, size), Image.LANCZOS)


def build():
    for name, (t, m, b) in VARIANTS.items():
        for dens, size in DENS.items():
            base = render(t, m, b, size)
            base.alpha_composite(mark(size))
            folder = os.path.join(RES, "mipmap-" + dens)
            os.makedirs(folder, exist_ok=True)
            base.save(os.path.join(folder, "ic_launcher_%s.png" % name))
            if name == "aurora":
                # round version
                rm = Image.new("L", (size, size), 0)
                ImageDraw.Draw(rm).ellipse([0, 0, size - 1, size - 1], fill=255)
                rnd = base.copy()
                rnd = rnd.resize(rm.size)
                rnd.putalpha(rm)
                rnd.save(os.path.join(folder, "ic_launcher_round.png"))
    print("launcher icons written")


if __name__ == "__main__":
    build()
