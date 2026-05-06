import sys
sys.path.insert(0, '/sessions/jolly-lucid-knuth/mnt/.claude/skills/slack-gif-creator')

from core.gif_builder import GIFBuilder
from core.easing import interpolate
from PIL import Image, ImageDraw, ImageFont
import math, random

W, H = 640, 360
FPS = 18
rng = random.Random(99)

BG     = (14, 14, 18)
AMBER  = (215, 155, 50)
AMBER2 = (255, 195, 80)
AMBER3 = (140, 90, 20)
CREAM  = (240, 234, 214)
CREAM2 = (160, 152, 130)
DIM    = (40, 35, 25)

# Nodes spread across 16:9 canvas
nodes = [
    (50, 55), (130, 35), (220, 55), (310, 40), (400, 60), (490, 40), (590, 60),
    (35, 130), (110, 115), (190, 130), (275, 110), (360, 130), (445, 115), (530, 130), (620, 110),
    (60, 200), (150, 185), (240, 200), (320, 185), (320, 185), (405, 200), (490, 185), (580, 200),
    (40, 270), (130, 255), (220, 270), (310, 255), (400, 270), (490, 255), (600, 270),
    (90, 335), (200, 325), (310, 340), (420, 325), (540, 335),
    (320, 180),  # center decision node
]
CENTER_IDX = len(nodes) - 1

edges = []
for i, a in enumerate(nodes):
    for j, b in enumerate(nodes[i+1:], i+1):
        d = math.hypot(a[0]-b[0], a[1]-b[1])
        if d < 120:
            edges.append((i, j))

def lerp_color(c1, c2, t):
    t = max(0, min(1, t))
    return tuple(int(c1[k] + (c2[k]-c1[k])*t) for k in range(3))

TOTAL = 96
builder = GIFBuilder(width=W, height=H, fps=FPS)

def make_frame(f):
    base = Image.new('RGBA', (W, H), BG + (255,))
    glow = Image.new('RGBA', (W, H), (0,0,0,0))
    draw = ImageDraw.Draw(base)
    gdraw = ImageDraw.Draw(glow)

    # ── Edges ──────────────────────────────────────────────────────────
    act_progress = max(0, min(1, (f - 18) / 32))
    for (i, j) in edges:
        a, b = nodes[i], nodes[j]
        ax, bx = a[0]/W, b[0]/W
        avg_x = (ax + bx) / 2
        is_center_edge = (i == CENTER_IDX or j == CENTER_IDX)

        if f < 18:
            col = DIM
        elif avg_x < act_progress:
            wave_t = min(1, (act_progress - avg_x) * 5)
            col = lerp_color(DIM, AMBER3, wave_t)
        else:
            col = DIM

        if f >= 50 and is_center_edge:
            pulse = 0.5 + 0.5 * math.sin((f - 50) / 4 * math.pi)
            col = lerp_color(AMBER3, AMBER2, pulse)

        draw.line([a, b], fill=col, width=1)

    # ── Nodes ──────────────────────────────────────────────────────────
    for idx, (nx, ny) in enumerate(nodes):
        is_center = (idx == CENTER_IDX)
        x_norm = nx / W
        pulse_off = rng.uniform(0, math.pi*2)
        idle = 0.5 + 0.5 * math.sin(f / 7 + pulse_off)

        if is_center:
            if f < 50:
                r = 5
                col = lerp_color(AMBER3, AMBER, idle * 0.4)
            elif f < 65:
                boom_t = (f - 50) / 15
                r = int(5 + 18 * math.sin(boom_t * math.pi))
                col = AMBER2
                for gr in range(r*3, 0, -3):
                    a2 = int(100 * (gr / (r*3)) * math.sin(boom_t * math.pi))
                    gdraw.ellipse([nx-gr, ny-gr, nx+gr, ny+gr], fill=AMBER + (max(0,a2),))
            else:
                calm_t = min(1, (f-65)/20)
                r = int(interpolate(10, 4, calm_t))
                col = lerp_color(AMBER2, AMBER, calm_t)
        else:
            if f < 18:
                activated = 0.0
            elif x_norm < act_progress:
                activated = min(1.0, (act_progress - x_norm) * 6)
            else:
                activated = 0.0
            r = int(3 + 2 * activated * idle)
            col = lerp_color(DIM, AMBER, activated)

        draw.ellipse([nx-r, ny-r, nx+r, ny+r], fill=col)

    base = Image.alpha_composite(base, glow)
    draw = ImageDraw.Draw(base)

    # ── Fonts ──────────────────────────────────────────────────────────
    try:
        f_big   = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", 46)
        f_med   = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf", 16)
        f_small = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf", 12)
    except:
        f_big = f_med = f_small = ImageFont.load_default()

    cx, cy = W//2, H//2

    # Idle hint
    if f < 18:
        a2 = int(70 * (0.5 + 0.5*math.sin(f/4)))
        draw.text((cx-14, cy+8), "· · ·", font=f_small, fill=CREAM2+(a2,))

    # "DECIDED" flash
    if 50 <= f < 82:
        boom_t = min(1, (f-50)/8)
        fade_t = 1.0 if f < 72 else max(0, 1-(f-72)/10)
        alpha = int(255 * boom_t * fade_t)
        text = "DECIDED"
        bb = draw.textbbox((0,0), text, font=f_big)
        tw = bb[2]-bb[0]
        tx, ty2 = (W-tw)//2, cy+28
        for off in range(8, 0, -2):
            a2 = int(50*(off/8)*fade_t)
            draw.text((tx-off//2, ty2-off//2), text, font=f_big, fill=AMBER+(a2,))
        draw.text((tx, ty2), text, font=f_big, fill=AMBER2+(alpha,))

    # "350ms before you knew it."
    if 63 <= f < 96:
        fi_t = min(1, (f-63)/10)
        fo_t = 1.0 if f < 84 else max(0, 1-(f-84)/12)
        alpha = int(215 * fi_t * fo_t)
        for ln, txt in enumerate(["350ms before", "you knew it."]):
            bb = draw.textbbox((0,0), txt, font=f_med)
            tw = bb[2]-bb[0]
            draw.text(((W-tw)//2, cy+83+ln*22), txt, font=f_med, fill=CREAM+(alpha,))

    return base.convert('RGB')

for f in range(TOTAL):
    builder.add_frame(make_frame(f))

out = "/sessions/jolly-lucid-knuth/mnt/outputs/brain_decided_169.gif"
builder.save(out, num_colors=128)
print("Done:", out)
