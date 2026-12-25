#!/usr/bin/env python3
"""Generates the Aurora icon pack set. Pure vector drawing, no external images.
Run: python3 tools/make_icons.py
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "app", "src", "main", "res")
SIZE = 192

# name, package, gradient (top, bottom), draw function key
ICONS = [
    ("phone", "dialer", ("#34D399", "#0E7490"), "phone"),
    ("phone", "contacts", ("#22D3EE", "#2563EB"), "contacts"),
    ("phone", "messaging", ("#4ADE80", "#16A34A"), "chat"),
    ("phone", "conversations", ("#A78BFA", "#6D28D9"), "chat"),
    ("phone", "whatsapp", ("#4ADE80", "#15803D"), "chat"),
    ("phone", "telegram", ("#38BDF8", "#0369A1"), "paper"),
    ("phone", "signal", ("#60A5FA", "#1D4ED8"), "chat"),
    ("phone", "chrome", ("#FB923C", "#DC2626"), "globe"),
    ("phone", "browser", ("#38BDF8", "#7C3AED"), "globe"),
    ("phone", "firefox", ("#FB923C", "#9333EA"), "globe"),
    ("phone", "instagram", ("#F472B6", "#7C3AED"), "camera"),
    ("phone", "facebook", ("#60A5FA", "#1D4ED8"), "f"),
    ("phone", "twitter", ("#93C5FD", "#0F172A"), "bird"),
    ("phone", "x", ("#E2E8F0", "#0F172A"), "x"),
    ("phone", "tiktok", ("#22D3EE", "#0F172A"), "note"),
    ("phone", "youtube", ("#F87171", "#B91C1C"), "play"),
    ("phone", "spotify", ("#34D399", "#047857"), "note"),
    ("phone", "music", ("#F472B6", "#BE185D"), "note"),
    ("phone", "podcasts", ("#C084FC", "#7E22CE"), "mic"),
    ("phone", "netflix", ("#F87171", "#7F1D1D"), "play"),
    ("phone", "disney", ("#60A5FA", "#1E3A8A"), "play"),
    ("phone", "twitch", ("#A78BFA", "#4C1D95"), "chat"),
    ("phone", "reddit", ("#FB923C", "#C2410C"), "chat"),
    ("phone", "pinterest", ("#F87171", "#B91C1C"), "pin"),
    ("phone", "snapchat", ("#FDE047", "#CA8A04"), "ghost"),
    ("phone", "linkedin", ("#38BDF8", "#075985"), "work"),
    ("phone", "maps", ("#4ADE80", "#1D4ED8"), "pin"),
    ("phone", "navigation", ("#34D399", "#0F766E"), "arrow"),
    ("phone", "drive", ("#FDE047", "#16A34A"), "triangle"),
    ("phone", "gmail", ("#F87171", "#B91C1C"), "mail"),
    ("phone", "mail", ("#60A5FA", "#1D4ED8"), "mail"),
    ("phone", "outlook", ("#38BDF8", "#1E40AF"), "mail"),
    ("phone", "calendar", ("#F87171", "#991B1B"), "calendar"),
    ("phone", "clock", ("#94A3B8", "#334155"), "clock"),
    ("phone", "alarm", ("#FB923C", "#C2410C"), "alarm"),
    ("phone", "stopwatch", ("#94A3B8", "#1E293B"), "clock"),
    ("phone", "timer", ("#22D3EE", "#0E7490"), "alarm"),
    ("phone", "calculator", ("#A78BFA", "#4338CA"), "calc"),
    ("phone", "notes", ("#FDE047", "#D97706"), "notes"),
    ("phone", "keep", ("#FDE047", "#CA8A04"), "bulb"),
    ("phone", "todo", ("#4ADE80", "#15803D"), "check"),
    ("phone", "files", ("#60A5FA", "#1E40AF"), "folder"),
    ("phone", "gallery", ("#F472B6", "#7E22CE"), "image"),
    ("phone", "photos", ("#F87171", "#FACC15"), "image"),
    ("phone", "camera", ("#94A3B8", "#1E293B"), "camera"),
    ("phone", "video", ("#F472B6", "#BE185D"), "camera"),
    ("phone", "playstore", ("#4ADE80", "#0EA5E9"), "triangle"),
    ("phone", "appstore", ("#38BDF8", "#2563EB"), "bag"),
    ("phone", "f-droid", ("#4ADE80", "#0F766E"), "bag"),
    ("phone", "settings", ("#CBD5E1", "#475569"), "gear"),
    ("phone", "security", ("#34D399", "#0F766E"), "shield"),
    ("phone", "wifi", ("#38BDF8", "#1D4ED8"), "wifi"),
    ("phone", "bluetooth", ("#60A5FA", "#3730A3"), "bluetooth"),
    ("phone", "battery", ("#4ADE80", "#15803D"), "battery"),
    ("phone", "weather", ("#FDE047", "#0EA5E9"), "sun"),
    ("phone", "cloud", ("#BAE6FD", "#0284C7"), "cloud"),
    ("phone", "wallet", ("#34D399", "#065F46"), "wallet"),
    ("phone", "banking", ("#38BDF8", "#1E3A8A"), "bank"),
    ("phone", "paypal", ("#60A5FA", "#1D4ED8"), "wallet"),
    ("phone", "shopping", ("#FB923C", "#B45309"), "bag"),
    ("phone", "amazon", ("#FDBA74", "#B45309"), "bag"),
    ("phone", "ebay", ("#FDE047", "#2563EB"), "bag"),
    ("phone", "food", ("#FB923C", "#C2410C"), "food"),
    ("phone", "ride", ("#0F172A", "#334155"), "car"),
    ("phone", "uber", ("#E2E8F0", "#1E293B"), "car"),
    ("phone", "travel", ("#38BDF8", "#0E7490"), "plane"),
    ("phone", "booking", ("#60A5FA", "#1E40AF"), "bed"),
    ("phone", "translate", ("#34D399", "#1D4ED8"), "translate"),
    ("phone", "book", ("#F59E0B", "#92400E"), "book"),
    ("phone", "news", ("#FCA5A5", "#991B1B"), "news"),
    ("phone", "fitness", ("#F472B6", "#BE185D"), "heart"),
    ("phone", "health", ("#F87171", "#DC2626"), "heart"),
    ("phone", "sleep", ("#A78BFA", "#312E81"), "moon"),
    ("phone", "meditation", ("#6EE7B7", "#0F766E"), "spark"),
    ("phone", "games", ("#A78BFA", "#4C1D95"), "target"),
    ("phone", "discord", ("#818CF8", "#3730A3"), "chat"),
    ("phone", "steam", ("#38BDF8", "#0F172A"), "gamepad"),
    ("phone", "github", ("#E2E8F0", "#1E293B"), "code"),
    ("phone", "chatgpt", ("#34D399", "#0F766E"), "spark"),
    ("phone", "gemini", ("#60A5FA", "#A855F7"), "spark"),
    ("phone", "assistant", ("#38BDF8", "#6366F1"), "spark"),
    ("phone", "duolingo", ("#4ADE80", "#15803D"), "bird"),
    ("phone", "notion", ("#E2E8F0", "#334155"), "notes"),
    ("phone", "trello", ("#38BDF8", "#1E40AF"), "news"),
    ("phone", "slack", ("#F472B6", "#7E22CE"), "hash"),
    ("phone", "teams", ("#818CF8", "#3730A3"), "work"),
    ("phone", "zoom", ("#38BDF8", "#1D4ED8"), "video"),
    ("phone", "meet", ("#4ADE80", "#1D4ED8"), "video"),
    ("phone", "skype", ("#38BDF8", "#075985"), "call"),
    ("phone", "viber", ("#C084FC", "#6B21A8"), "call"),
    ("phone", "radio", ("#F472B6", "#9D174D"), "wifi"),
    ("phone", "scanner", ("#34D399", "#065F46"), "scan"),
    ("phone", "compass", ("#94A3B8", "#1E293B"), "compass"),
    ("phone", "recorder", ("#F87171", "#7F1D1D"), "mic"),
    ("phone", "translate-google", ("#60A5FA", "#0F766E"), "translate"),
    ("drawer", "drawer", ("#1E293B", "#020617"), "grid"),
    ("drawer", "drawer-light", ("#E2E8F0", "#94A3B8"), "grid"),
]
# generic default icon
ICONS.append(("phone", "__default__", ("#334155", "#0F172A"), "dot"))

COUNT = {}


def hex2rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def rounded_mask(size, radius):
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size * 4 - 1, size * 4 - 1], radius=radius * 4, fill=255)
    return m.resize((size, size), Image.LANCZOS)


def base_plate(size, top, bottom):
    """Dark glass tile with a coloured glow rising from the bottom."""
    top_rgb, bot_rgb = hex2rgb(top), hex2rgb(bottom)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = img.load()
    for y in range(size):
        t = (y / (size - 1)) ** 1.6
        # top: deep navy glass, bottom: colour glow
        r = int(8 + (bot_rgb[0] - 8) * t)
        g = int(12 + (bot_rgb[1] - 12) * t)
        b = int(24 + (bot_rgb[2] - 24) * t)
        for x in range(size):
            # soft radial light at the bottom center
            d = math.hypot((x - size / 2) / (size / 2), (y - size * 0.98) / (size * 0.42))
            glow = max(0.0, 1.0 - d) ** 2 * 0.55
            rr = min(255, int(r + (top_rgb[0] - r) * glow))
            gg = min(255, int(g + (top_rgb[1] - g) * glow))
            bb = min(255, int(b + (top_rgb[2] - b) * glow))
            px[x, y] = (rr, gg, bb, 255)
    return img


def gloss(img):
    """Thin glass highlight arc at the top edge."""
    size = img.size[0]
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([size * 0.08, -size * 0.55, size * 0.92, size * 0.55], fill=(255, 255, 255, 26))
    layer = layer.filter(ImageFilter.GaussianBlur(size * 0.03))
    img.alpha_composite(layer)
    return img


S = 4  # supersampling for glyphs


def glyph(name, color=(255, 255, 255)):
    """Draws a simple line glyph on transparent 192px canvas."""
    n = SIZE * S
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (n // 2, n // 2)
    w = int(n * 0.055)
    k = n / 192.0  # unit scale

    def L(pts, width=w, col=color, closed=False, joint="curve"):
        pts = [(x * k, y * k) for x, y in pts]
        if closed:
            pts = pts + [pts[0]]
        d.line(pts, fill=col, width=width, joint=joint)
        for p in pts:  # round caps
            r = width // 2
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)

    def R(box, radius, width=w, col=color, fill=None):
        b = [box[0] * k, box[1] * k, box[2] * k, box[3] * k]
        if fill:
            d.rounded_rectangle(b, radius=radius * k, fill=fill)
        else:
            d.rounded_rectangle(b, radius=radius * k, outline=col, width=width)

    def C(cx, cy, r, width=w, col=color, fill=None):
        b = [(cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k]
        if fill:
            d.ellipse(b, fill=fill)
        else:
            d.ellipse(b, outline=col, width=width)

    def P(poly, col=color):
        d.polygon([(x * k, y * k) for x, y in poly], fill=col)

    if name == "phone":
        L([(62, 56), (78, 56), (86, 78), (74, 88), (94, 112), (106, 120), (126, 106), (136, 114), (136, 130), (120, 138), (96, 132), (70, 114), (56, 84), (62, 62)], closed=True)
    elif name == "contacts":
        C(96, 76, 18)
        L([(60, 140), (66, 112), (96, 104), (126, 112), (132, 140)])
    elif name == "chat":
        R((52, 58, 140, 122), 22)
        P([(72, 120), (64, 142), (92, 122)])
    elif name == "paper":
        P([(56, 62), (136, 96), (56, 130), (72, 96)])
    elif name == "globe":
        C(96, 96, 40)
        L([(56, 96), (136, 96)])
        L([(96, 56), (96, 136)])
        d.arc([70 * k, 48 * k, 122 * k, 144 * k], 0, 360, fill=color, width=w)
    elif name in ("camera", "image"):
        if name == "camera":
            R((50, 70, 142, 132), 16)
            C(96, 101, 17)
            R((78, 58, 104, 72), 4, fill=color)
        else:
            R((54, 62, 138, 130), 14)
            L([(54, 110), (80, 86), (104, 110), (120, 96), (138, 112)])
            C(120, 80, 6, fill=color)
    elif name == "f":
        L([(118, 62), (98, 62), (88, 70), (88, 136)])
        L([(70, 92), (114, 92)])
    elif name == "bird":
        L([(56, 116), (72, 92), (86, 104), (112, 70), (128, 84), (142, 76), (130, 100), (110, 126), (80, 134), (60, 128)], closed=True)
    elif name == "x":
        L([(66, 66), (126, 126)])
        L([(126, 66), (66, 126)])
    elif name == "note":
        C(78, 120, 14)
        L([(92, 120), (92, 62), (132, 52), (132, 108)])
        C(118, 108, 14)
    elif name == "play":
        R((52, 62, 140, 130), 20)
        P([(86, 78), (116, 96), (86, 114)])
    elif name == "mic":
        R((80, 56, 112, 110), 16)
        L([(64, 92), (68, 110), (82, 126), (96, 130), (110, 126), (124, 110), (128, 92)])
        L([(96, 130), (96, 142)])
    elif name == "pin":
        L([(96, 138), (66, 96), (74, 70), (96, 58), (118, 70), (126, 96)], closed=True)
        C(96, 90, 12)
    elif name == "arrow":
        L([(60, 44), (60, 128), (96, 110), (122, 66)])
        P([(60, 128), (94, 112), (122, 66), (90, 84)])
        L([(60, 44), (60, 128)], closed=False)
    elif name == "triangle":
        P([(96, 56), (140, 132), (52, 132)])
    elif name == "mail":
        R((50, 64, 142, 128), 12)
        L([(54, 70), (96, 104), (138, 70)])
    elif name == "calendar":
        R((54, 64, 138, 134), 12)
        L([(54, 88), (138, 88)])
        L([(76, 52), (76, 72)])
        L([(116, 52), (116, 72)])
    elif name == "clock" or name == "stopwatch":
        C(96, 102, 38)
        L([(96, 102), (96, 80)])
        L([(96, 102), (114, 110)])
        if name == "stopwatch":
            L([(84, 52), (108, 52)])
    elif name == "alarm":
        C(96, 102, 34)
        L([(96, 102), (96, 82)])
        L([(96, 102), (112, 108)])
        L([(56, 54), (70, 64)])
        L([(136, 54), (122, 64)])
    elif name == "calc":
        R((62, 52, 130, 140), 12)
        L([(74, 72), (118, 72)])
        for yy in (96, 116):
            for xx in (78, 96, 114):
                C(xx, yy, 3.5, fill=color)
    elif name == "notes" or name == "news":
        R((56, 58, 136, 134), 10)
        for yy in (80, 100, 118):
            L([(70, yy), (122 - (yy - 80) // 2, yy)], width=int(w * 0.8))
    elif name == "bulb":
        C(96, 86, 28)
        L([(84, 130), (108, 130)])
        L([(88, 142), (104, 142)])
    elif name == "check":
        C(96, 96, 42)
        L([(74, 98), (90, 114), (120, 80)])
    elif name == "folder":
        R((54, 66, 138, 130), 10)
        L([(54, 66), (78, 66), (88, 78), (54, 78)])
    elif name == "bag":
        R((62, 80, 130, 138), 10)
        L([(78, 86), (78, 72), (84, 62), (96, 58), (108, 62), (114, 72), (114, 86)])
    elif name == "gear":
        C(96, 96, 22)
        for i in range(8):
            a = i * math.pi / 4
            L([(96 + 30 * math.cos(a), 96 + 30 * math.sin(a)), (96 + 40 * math.cos(a), 96 + 40 * math.sin(a))], width=int(w * 1.3))
    elif name == "shield":
        L([(96, 54), (132, 66), (130, 104), (96, 138), (62, 104), (60, 66)], closed=True)
        L([(80, 96), (92, 108), (114, 84)])
    elif name == "wifi":
        for r in (22, 40):
            d.arc([96 - r * k, 112 * k - r * k, 96 * k + r * k, 112 * k + r * k], 225, 315, fill=color, width=w)
        C(96, 116, 6, fill=color)
    elif name == "bluetooth":
        L([(120, 78), (74, 118), (96, 136), (96, 56), (74, 74), (120, 114)])
    elif name == "battery":
        R((52, 72, 128, 120), 10)
        R((130, 86, 140, 106), 5, fill=color)
        R((62, 82, 100, 110), 4, fill=color)
    elif name == "sun" or name == "spark":
        C(96, 96, 20)
        for i in range(8):
            a = i * math.pi / 4
            L([(96 + 30 * math.cos(a), 96 + 30 * math.sin(a)), (96 + 42 * math.cos(a), 96 + 42 * math.sin(a))])
    elif name == "cloud":
        C(74, 104, 20); C(96, 86, 26); C(120, 104, 18)
        L([(74, 124), (120, 124)])
    elif name == "wallet":
        R((56, 68, 136, 128), 12)
        R((112, 90, 140, 108), 6, fill=color)
    elif name == "bank":
        P([(96, 56), (140, 86), (52, 86)])
        for xx in (68, 96, 124):
            L([(xx, 90), (xx, 128)])
        L([(54, 134), (138, 134)])
    elif name == "food":
        for yy in (70, 96, 122):
            L([(86, yy), (140, yy)])
        P([(56, 66), (78, 66), (78, 118), (74, 132), (60, 132), (56, 118)])
    elif name == "car":
        R((54, 92, 138, 124), 10)
        L([(66, 92), (76, 68), (116, 68), (126, 92)])
        C(74, 126, 10, fill=color); C(118, 126, 10, fill=color)
    elif name == "plane":
        P([(138, 62), (104, 84), (68, 72), (60, 78), (88, 98), (80, 118), (70, 122), (76, 130), (90, 124), (104, 110), (120, 78)])
    elif name == "bed":
        R((54, 92, 138, 128), 8)
        R((54, 70, 74, 128), 8)
        C(92, 88, 10)
    elif name == "translate":
        C(86, 92, 34)
        L([(72, 92), (86, 66), (100, 92)])
        L([(70, 108), (128, 108)])
        L([(108, 100), (134, 100)])
    elif name == "book":
        L([(96, 74), (74, 60), (48, 64), (48, 124), (74, 120), (96, 134), (118, 120), (144, 124), (144, 64), (118, 60)], closed=True)
        L([(96, 74), (96, 134)])
    elif name == "heart":
        C(78, 82, 20, fill=color); C(114, 82, 20, fill=color)
        P([(60, 92), (96, 132), (132, 92)])
    elif name == "moon":
        d.arc([56 * k, 52 * k, 140 * k, 138 * k], 60, 300, fill=color, width=w)
        C(118, 78, 6, fill=color)
    elif name == "target":
        for r in (14, 28, 40):
            C(96, 96, r)
    elif name == "gamepad":
        R((50, 74, 142, 122), 20)
        L([(72, 98), (88, 98)]); L([(80, 90), (80, 106)])
        C(116, 94, 5, fill=color); C(128, 104, 5, fill=color)
    elif name == "code":
        L([(74, 74), (52, 96), (74, 118)])
        L([(118, 74), (140, 96), (118, 118)])
        L([(104, 66), (88, 126)])
    elif name == "hash":
        L([(80, 64), (70, 130)]); L([(116, 64), (106, 130)])
        L([(60, 84), (136, 84)]); L([(56, 110), (132, 110)])
    elif name == "work":
        R((54, 76, 138, 130), 10)
        L([(80, 76), (80, 64), (112, 64), (112, 76)])
        L([(54, 100), (138, 100)])
    elif name == "video" or name == "call":
        if name == "video":
            R((54, 72, 112, 122), 12)
            P([(114, 96), (140, 78), (140, 114)])
        else:
            L([(62, 60), (82, 64), (84, 84), (72, 92), (90, 112), (100, 122), (116, 116), (124, 122), (124, 136), (110, 140), (82, 126), (62, 96), (56, 72)], closed=True)
    elif name == "scan":
        for (a, b, cx, cy) in ((56, 76, 56, 76), (116, 76, 136, 76), (56, 136, 56, 116), (136, 136, 136, 116)):
            pass
        L([(56, 76), (56, 60), (72, 60)]); L([(120, 60), (136, 60), (136, 76)])
        L([(136, 120), (136, 136), (120, 136)]); L([(56, 132), (56, 134)]); L([(72, 136), (56, 136)])
        L([(60, 98), (132, 98)])
    elif name == "compass":
        C(96, 96, 42)
        P([(96, 68), (108, 96), (96, 124), (84, 96)])
    elif name == "ghost":
        C(96, 88, 34)
        P([(62, 90), (130, 90), (130, 138), (114, 126), (100, 138), (86, 126), (62, 138)])
        C(84, 86, 5, fill=(20, 20, 30)); C(108, 86, 5, fill=(20, 20, 30))
    elif name == "grid":
        for yy in (66, 96, 126):
            for xx in (66, 96, 126):
                R((xx - 8, yy - 8, xx + 8, yy + 8), 4, fill=color)
    else:  # dot (default)
        C(96, 96, 20, fill=color)
    return im.resize((SIZE, SIZE), Image.LANCZOS)


def build():
    icon_dir = os.path.join(OUT, "drawable-nodpi")
    os.makedirs(icon_dir, exist_ok=True)
    mapping = {}
    for folder, key, grad, gname in ICONS:
        img = base_plate(SIZE, grad[0], grad[1])
        img = gloss(img)
        img.alpha_composite(glyph(gname))
        m = rounded_mask(SIZE, 44)
        img.putalpha(Image.composite(img.getchannel("A"), Image.new("L", (SIZE, SIZE), 0), m))
        fn = f"ic_{key}_{gname}.png".replace("-", "_")
        img.save(os.path.join(icon_dir, fn))
        mapping.setdefault(folder, {})[key] = "drawable/" + fn[:-4]
    return mapping


def make_app_icon():
    # launcher piece: 512 with transparent bg, plus 192 foreground
    img = base_plate(SIZE, "#38BDF8", "#4338CA")
    img = gloss(img)
    img.alpha_composite(glyph("spark" if False else "sun"))
    m = rounded_mask(SIZE, 44)
    img.putalpha(Image.composite(img.getchannel("A"), Image.new("L", (SIZE, SIZE), 0), m))
    img.save(os.path.join(ROOT, "app", "icon.png"))
    # adaptive foreground (safe zone 66%)
    fg = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
    g = glyph("moon", (255, 255, 255))
    fg.alpha_composite(g.resize((200, 200), Image.LANCZOS), (116, 116))
    fg.save(os.path.join(ROOT, "app", "icon_foreground.png"))
    bg = Image.new("RGBA", (432, 432), hex2rgb("#1E1B4B") + (255,))
    bg.save(os.path.join(ROOT, "app", "icon_background.png"))


if __name__ == "__main__":
    mapping = build()
    make_app_icon()
    with open(os.path.join(ROOT, "app", "icon_map.json"), "w") as f:
        json.dump(mapping, f, indent=1)
    print("icons:", len(mapping["phone"]), "phone +", len(mapping["drawer"]), "drawer")
