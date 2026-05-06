"""
Pixel art email header for BYTE SIZED newsletter
1100 x 220 px — neural archaeology aesthetic
Dark charcoal bg, cream text, amber accents, pixel art motifs
"""
from PIL import Image, ImageDraw, ImageFont
import math, random

# ── Canvas ──────────────────────────────────────────────────────────────────
W, H = 1100, 220
PIXEL = 4          # pixel art block size
CW, CH = W // PIXEL, H // PIXEL   # cell grid: 275 × 55

# Palette
BG       = (18, 18, 20)
BG2      = (24, 24, 28)
CREAM    = (240, 234, 214)
CREAM2   = (200, 192, 170)
AMBER    = (215, 155, 50)
AMBER2   = (180, 120, 30)
AMBER3   = (255, 190, 80)
DARK     = (10, 10, 12)
GRID_COL = (30, 30, 36)

rng = random.Random(42)

# ── Cell canvas (low-res) ────────────────────────────────────────────────────
cells = Image.new("RGB", (CW, CH), BG)
d = ImageDraw.Draw(cells)

# ── Background grid (right side) ────────────────────────────────────────────
for x in range(140, CW):
    for y in range(CH):
        if x % 8 == 0 or y % 8 == 0:
            cells.putpixel((x, y), GRID_COL)

# ── Neural nodes & connections (left side) ──────────────────────────────────
nodes = [
    (8, 5), (14, 12), (20, 6), (26, 18), (32, 10),
    (12, 22), (22, 28), (18, 38), (30, 35), (36, 25),
    (6, 30), (10, 42), (28, 48), (38, 44),
    (40, 15), (44, 28), (46, 40), (50, 20), (52, 48),
    (56, 10), (58, 32), (62, 22), (64, 44), (66, 8),
    (70, 28), (72, 48), (74, 16), (78, 38), (80, 52),
    (84, 8), (86, 26), (88, 44), (92, 18), (94, 36),
    (98, 12), (100, 42), (104, 24), (106, 50), (110, 8),
    (112, 32), (116, 20), (118, 46), (122, 10),
    (124, 38), (126, 52), (130, 22), (132, 40),
    (134, 6),
]

# Edges (amber lines connecting nearby nodes)
def dist(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])

def draw_line(d, x0, y0, x1, y1, col):
    """Bresenham pixel line"""
    dx = abs(x1 - x0); sx = 1 if x0 < x1 else -1
    dy = -abs(y1 - y0); sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        if 0 <= x0 < CW and 0 <= y0 < CH:
            d.point([(x0, y0)], fill=col)
        if x0 == x1 and y0 == y1: break
        e2 = 2 * err
        if e2 >= dy: err += dy; x0 += sx
        if e2 <= dx: err += dx; y0 += sy

for i, na in enumerate(nodes):
    for nb in nodes[i+1:]:
        if dist(na, nb) < 18:
            alpha_col = AMBER2 if rng.random() > 0.4 else GRID_COL
            draw_line(d, na[0], na[1], nb[0], nb[1], alpha_col)

# Glowing nodes
for nx, ny in nodes:
    # faint halo
    for ddx in range(-1, 2):
        for ddy in range(-1, 2):
            if 0 <= nx+ddx < CW and 0 <= ny+ddy < CH:
                d.point([(nx+ddx, ny+ddy)], fill=AMBER2)
    # bright center
    if 0 <= nx < CW and 0 <= ny < CH:
        d.point([(nx, ny)], fill=AMBER3)

# ── Scanline noise (texture) ─────────────────────────────────────────────────
for y in range(CH):
    if y % 3 == 0:
        for x in range(CW):
            px = cells.getpixel((x, y))
            cells.putpixel((x, y), tuple(max(0, c - 4) for c in px))

# ── Upscale to full resolution ───────────────────────────────────────────────
img = cells.resize((W, H), Image.NEAREST)
draw = ImageDraw.Draw(img)

# ── Vertical amber divider (between neural zone & title) ────────────────────
div_x = 500
for y in range(H):
    intensity = 0.6 + 0.4 * math.sin(y / H * math.pi)
    col = tuple(int(c * intensity) for c in AMBER)
    img.putpixel((div_x, y), col)
    if y % PIXEL == 0:
        img.putpixel((div_x + 1, y), AMBER2)

# ── Title text ───────────────────────────────────────────────────────────────
def load_font(size):
    """Try to load a nice font, fall back gracefully"""
    paths = [
        r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\Georgia.ttf",
        r"C:\Windows\Fonts\times.ttf",
        r"C:\Windows\Fonts\Times New Roman.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except:
            pass
    return ImageFont.load_default()

def load_mono(size):
    paths = [
        r"C:\Windows\Fonts\cour.ttf",
        r"C:\Windows\Fonts\Courier New.ttf",
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\lucon.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except:
            pass
    return ImageFont.load_default()

title_font    = load_font(64)
tagline_font  = load_mono(13)
label_font    = load_mono(10)

# Draw pixel-art style drop shadow
title = "BYTE SIZED"
tx = 540
ty = 60
# Shadow
draw.text((tx + 3, ty + 3), title, font=title_font, fill=(5, 5, 8))
# Main title in cream
draw.text((tx, ty), title, font=title_font, fill=CREAM)

# Tagline
tagline = "SYSTEM  ·  SOUL  ·  SIGNAL"
tw = draw.textlength(tagline, font=tagline_font)
draw.text((540, 148), tagline, font=tagline_font, fill=AMBER)

# Issue label
draw.text((540, 172), "— a newsletter about the mechanics of thought", font=label_font, fill=CREAM2)

# Pixel corner markers (decorative)
def pixel_corner(draw, x, y, size, col):
    draw.rectangle([x, y, x+size, y+size], fill=col)

pixel_corner(draw, 4, 4, 6, AMBER)
pixel_corner(draw, W-10, 4, 6, AMBER)
pixel_corner(draw, 4, H-10, 6, AMBER)
pixel_corner(draw, W-10, H-10, 6, AMBER)

# Right border: tiny pixel art "circuit" decoration
for y in range(0, H, 32):
    draw.rectangle([W-20, y, W-18, y+16], fill=AMBER2)
    draw.rectangle([W-20, y+8, W-6, y+10], fill=AMBER2)

# Top / bottom border lines (1 pixel)
for x in range(0, W, 1):
    img.putpixel((x, 0), AMBER2)
    img.putpixel((x, 1), DARK)
    img.putpixel((x, H-2), DARK)
    img.putpixel((x, H-1), AMBER2)

# ── Save ─────────────────────────────────────────────────────────────────────
out = r"C:\Users\manan\OneDrive\Desktop\byte_sized_header_1100x220.png"
img.save(out, "PNG")
print(f"Saved: {out}")
print(f"Size: {img.size}")
