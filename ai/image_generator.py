"""
ai/image_generator.py
======================
Groq se topic research + Pillow se professional infographic.
Har baar ALAG layout style randomly pick hota hai:

Style 1 — Numbered Cards (vertical list)
Style 2 — Hero + Grid (2x2 grid with big header)
Style 3 — Timeline (left side accent line)
Style 4 — Hexagon/Badge Style (centered badges)
Style 5 — Dark Magazine Style (bold typography)
"""

import os
import json
import uuid
import random
import textwrap
from PIL import Image, ImageDraw, ImageFont
from groq import Groq
from config import GROQ_API_KEY, GROQ_TEXT_MODEL, IMAGES_DIR
from utils.logger import get_logger

logger = get_logger("ImageGenerator")
groq_client = Groq(api_key=GROQ_API_KEY)

W, H = 1080, 1080

# ─── Color Themes ─────────────────────────────────────────
THEMES = {
    "ai":        {"bg": (8, 12, 30),     "accent": (0, 200, 255),   "card": (18, 28, 58),  "accent2": (120, 60, 255)},
    "python":    {"bg": (10, 25, 10),    "accent": (52, 211, 87),   "card": (18, 40, 18),  "accent2": (255, 200, 0)},
    "marketing": {"bg": (30, 8, 35),     "accent": (220, 80, 255),  "card": (50, 15, 55),  "accent2": (255, 100, 100)},
    "finance":   {"bg": (5, 20, 5),      "accent": (0, 220, 130),   "card": (10, 38, 20),  "accent2": (0, 180, 255)},
    "health":    {"bg": (5, 25, 30),     "accent": (0, 210, 180),   "card": (10, 40, 50),  "accent2": (100, 255, 180)},
    "crypto":    {"bg": (20, 15, 5),     "accent": (255, 165, 0),   "card": (38, 28, 8),   "accent2": (255, 220, 0)},
    "tech":      {"bg": (8, 8, 25),      "accent": (80, 120, 255),  "card": (15, 15, 45),  "accent2": (0, 220, 255)},
    "default":   {"bg": (10, 10, 28),    "accent": (99, 102, 241),  "card": (20, 20, 50),  "accent2": (255, 100, 200)},
}


def _get_theme(topic: str) -> dict:
    t = topic.lower()
    for key in THEMES:
        if key in t:
            return THEMES[key]
    return THEMES["default"]


def _try_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    paths = [
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\calibrib.ttf" if bold else r"C:\Windows\Fonts\calibri.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\verdana.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _draw_rr(draw, xy, r, fill, outline=None, ow=2):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=ow)


def _centered_text(draw, text, y, font, color, width=W):
    bb = draw.textbbox((0, 0), text, font=font)
    x = (width - (bb[2] - bb[0])) // 2
    draw.text((x, y), text, font=font, fill=color)


def _get_research(topic: str) -> dict:
    """Groq se topic research."""
    prompt = f"""Research the topic "{topic}" and provide:
1. Short punchy title (max 5 words, UPPERCASE)
2. One line subtitle (max 10 words)
3. Exactly 5 key facts/features (each max 7 words, start with verb or number)
4. One powerful closing statement (max 10 words)

Return ONLY this JSON:
{{"title": "TITLE", "subtitle": "subtitle", "points": ["p1","p2","p3","p4","p5"], "footer": "closing statement"}}"""

    r = groq_client.chat.completions.create(
        model=GROQ_TEXT_MODEL,
        messages=[{"role": "system", "content": "Return only valid JSON."}, {"role": "user", "content": prompt}],
        temperature=0.7, max_tokens=350,
    )
    raw = r.choices[0].message.content.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"): raw = raw[4:]
        raw = raw.strip()
    try:
        return json.loads(raw)
    except Exception:
        return {"title": topic.upper()[:20], "subtitle": "Key insights", "points": ["Revolutionary impact","Cutting-edge features","Industry changing","Real world results","Future potential"], "footer": "The future starts now."}


# ══════════════════════════════════════════════════════════
# STYLE 1 — Numbered Cards (vertical)
# ══════════════════════════════════════════════════════════
def _style_numbered_cards(img, draw, data, theme):
    bg, accent, card, accent2 = theme["bg"], theme["accent"], theme["card"], theme["accent2"]

    # Top bar
    draw.rectangle([0, 0, W, 10], fill=accent)

    # Title area
    _draw_rr(draw, [40, 28, W-40, 170], 20, fill=card)
    title_font = _try_font(56, bold=True)
    sub_font   = _try_font(26)
    _centered_text(draw, data["title"], 45, title_font, "white")
    _centered_text(draw, data["subtitle"], 120, sub_font, tuple(min(255,c+80) for c in accent))

    # 5 cards
    card_h, gap, sx = 128, 14, 40
    start_y = 188
    for i, pt in enumerate(data["points"][:5]):
        cy1 = start_y + i * (card_h + gap)
        cy2 = cy1 + card_h
        # Card bg
        _draw_rr(draw, [sx, cy1, W-sx, cy2], 16, fill=card, outline=tuple(c//3 for c in accent), ow=1)
        # Number circle
        cx, ccy = sx + 58, (cy1 + cy2) // 2
        draw.ellipse([cx-32, ccy-32, cx+32, ccy+32], fill=accent)
        nf = _try_font(30, bold=True)
        num = str(i+1)
        nb = draw.textbbox((0,0), num, font=nf)
        draw.text((cx-(nb[2]-nb[0])//2, ccy-(nb[3]-nb[1])//2-2), num, font=nf, fill=bg)
        # Point text
        pf = _try_font(27, bold=True)
        wrapped = textwrap.wrap(pt, width=36)
        ty = cy1 + (card_h - len(wrapped)*32)//2
        for ln in wrapped[:2]:
            draw.text((sx+112, ty), ln, font=pf, fill="white")
            ty += 32

    # Footer
    fy = start_y + 5*(card_h+gap) + 12
    draw.rectangle([0, fy, W, fy+4], fill=accent2)
    ff = _try_font(22)
    _centered_text(draw, f'"{data["footer"]}"', fy+14, ff, (180, 180, 210))
    draw.rectangle([0, H-8, W, H], fill=accent)


# ══════════════════════════════════════════════════════════
# STYLE 2 — Hero + 2x2 Grid
# ══════════════════════════════════════════════════════════
def _style_hero_grid(img, draw, data, theme):
    bg, accent, card, accent2 = theme["bg"], theme["accent"], theme["card"], theme["accent2"]

    # Hero section
    draw.rectangle([0, 0, W, 8], fill=accent)
    _draw_rr(draw, [30, 22, W-30, 230], 24, fill=card)

    tf = _try_font(64, bold=True)
    sf = _try_font(28)
    _centered_text(draw, data["title"], 38, tf, "white")
    _centered_text(draw, data["subtitle"], 128, sf, tuple(min(255,c+60) for c in accent))

    # Divider with accent dots
    dy = 196
    draw.rectangle([80, dy, W-80, dy+3], fill=accent)
    for dx in [W//4, W//2, 3*W//4]:
        draw.ellipse([dx-6, dy-4, dx+6, dy+8], fill=accent2)

    # 2x2 grid (4 points) + 1 wide bottom
    gw = (W - 70) // 2
    gh = 180
    positions = [(30, 248), (30+gw+10, 248), (30, 248+gh+10), (30+gw+10, 248+gh+10)]
    pf = _try_font(24, bold=True)
    lf = _try_font(20)
    icons = ["◆", "◈", "◉", "◍"]

    for i, (px, py) in enumerate(positions):
        _draw_rr(draw, [px, py, px+gw, py+gh], 18, fill=card,
                 outline=tuple(c//4 for c in accent2), ow=1)
        # Icon
        ic = _try_font(28, bold=True)
        draw.text((px+16, py+14), icons[i], font=ic, fill=accent)
        # Text
        pt_lines = textwrap.wrap(data["points"][i] if i < len(data["points"]) else "", width=22)
        ty = py + 56
        for ln in pt_lines[:3]:
            bb = draw.textbbox((0,0), ln, font=pf)
            draw.text((px + (gw-(bb[2]-bb[0]))//2, ty), ln, font=pf, fill="white")
            ty += 30

    # 5th point — wide bottom card
    by = 248 + 2*(gh+10)
    _draw_rr(draw, [30, by, W-30, by+100], 18, fill=card, outline=accent, ow=2)
    p5f = _try_font(28, bold=True)
    star_f = _try_font(30, bold=True)
    draw.text((56, by+24), "★", font=star_f, fill=accent2)
    p5 = data["points"][4] if len(data["points"]) > 4 else ""
    draw.text((100, by+26), p5[:55], font=p5f, fill="white")

    # Footer
    fy = by + 118
    ff = _try_font(22)
    _centered_text(draw, f'"{data["footer"]}"', fy, ff, (160, 160, 200))
    draw.rectangle([0, H-8, W, H], fill=accent2)


# ══════════════════════════════════════════════════════════
# STYLE 3 — Timeline Style
# ══════════════════════════════════════════════════════════
def _style_timeline(img, draw, data, theme):
    bg, accent, card, accent2 = theme["bg"], theme["accent"], theme["card"], theme["accent2"]

    # Top gradient bar
    for i in range(12):
        alpha = 255 - i * 18
        c = tuple(min(255, int(accent[j] * alpha/255)) for j in range(3))
        draw.rectangle([0, i, W, i+1], fill=c)

    # Title
    tf = _try_font(58, bold=True)
    sf = _try_font(26)
    _centered_text(draw, data["title"], 22, tf, "white")
    _centered_text(draw, data["subtitle"], 92, sf, tuple(min(255,c+80) for c in accent))

    # Timeline line
    lx = 90
    tl_top = 148
    tl_bot = 920
    draw.rectangle([lx-3, tl_top, lx+3, tl_bot], fill=tuple(c//2 for c in accent))

    # 5 timeline items
    item_h = 130
    pf = _try_font(26, bold=True)
    df = _try_font(20)
    colors = [accent, accent2, tuple(min(255,c+40) for c in accent),
              accent2, tuple(min(255,a+80) for a in accent)]

    for i, pt in enumerate(data["points"][:5]):
        iy = tl_top + i * (item_h + 20)
        node_color = colors[i % len(colors)]

        # Node circle on timeline
        draw.ellipse([lx-18, iy+35, lx+18, iy+75], fill=node_color)
        nf = _try_font(22, bold=True)
        nm = str(i+1)
        nb = draw.textbbox((0,0), nm, font=nf)
        draw.text((lx-(nb[2]-nb[0])//2, iy+35+(40-(nb[3]-nb[1]))//2), nm, font=nf, fill=bg)

        # Connector line to card
        draw.rectangle([lx+18, iy+52, lx+50, iy+54], fill=node_color)

        # Card
        _draw_rr(draw, [lx+50, iy+12, W-30, iy+118], 14, fill=card,
                 outline=tuple(c//3 for c in node_color), ow=1)

        # Text
        lines = textwrap.wrap(pt, width=38)
        ty = iy + 12 + (106 - len(lines)*30)//2
        for ln in lines[:2]:
            draw.text((lx+70, ty), ln, font=pf, fill="white")
            ty += 32

    # Footer
    draw.rectangle([30, tl_bot+12, W-30, tl_bot+15], fill=accent2)
    ff = _try_font(21)
    _centered_text(draw, f'"{data["footer"]}"', tl_bot+22, ff, (170, 170, 210))
    draw.rectangle([0, H-8, W, H], fill=accent)


# ══════════════════════════════════════════════════════════
# STYLE 4 — Bold Magazine
# ══════════════════════════════════════════════════════════
def _style_magazine(img, draw, data, theme):
    bg, accent, card, accent2 = theme["bg"], theme["accent"], theme["card"], theme["accent2"]

    # Big bold left stripe
    draw.rectangle([0, 0, 22, H], fill=accent)
    draw.rectangle([0, 0, W, 8], fill=accent)

    # Big title — very large
    tf = _try_font(72, bold=True)
    sf = _try_font(28)
    lines = textwrap.wrap(data["title"], width=16)
    ty = 30
    for ln in lines:
        draw.text((48, ty), ln, font=tf, fill="white")
        ty += 80

    # Subtitle with accent background pill
    sub = data["subtitle"]
    sb = draw.textbbox((0,0), sub, font=sf)
    sw = sb[2]-sb[0]+40
    _draw_rr(draw, [42, ty+8, 42+sw, ty+52], 26, fill=accent)
    draw.text((62, ty+12), sub, font=sf, fill=bg)
    ty += 80

    # Separator
    draw.rectangle([42, ty, W-42, ty+4], fill=accent2)
    ty += 20

    # 5 points in magazine list style
    pf = _try_font(27, bold=True)
    nf = _try_font(32, bold=True)
    for i, pt in enumerate(data["points"][:5]):
        row_h = 110
        ry = ty + i * row_h
        # Alternating card shade
        shade = card if i % 2 == 0 else tuple(min(255, c+12) for c in card)
        _draw_rr(draw, [42, ry, W-42, ry+row_h-8], 12, fill=shade)

        # Bold number
        num = f"0{i+1}"
        draw.text((58, ry+28), num, font=nf, fill=accent)

        # Vertical divider
        draw.rectangle([110, ry+16, 114, ry+row_h-24], fill=accent2)

        # Point
        lines = textwrap.wrap(pt, width=36)
        lty = ry + (row_h - len(lines)*28)//2
        for ln in lines[:2]:
            draw.text((124, lty), ln, font=pf, fill="white")
            lty += 30

    # Footer
    fy = ty + 5*110 + 8
    ff = _try_font(22)
    draw.text((48, fy), f'"{data["footer"]}"', font=ff, fill=(160,160,200))
    draw.rectangle([0, H-8, W, H], fill=accent2)


# ══════════════════════════════════════════════════════════
# STYLE 5 — Neon Glow Cards
# ══════════════════════════════════════════════════════════
def _style_neon_glow(img, draw, data, theme):
    bg, accent, card, accent2 = theme["bg"], theme["accent"], theme["card"], theme["accent2"]

    # Subtle radial glow simulation (concentric rectangles)
    cx, cy_center = W//2, H//2
    for r in range(300, 0, -30):
        alpha = max(0, 15 - (300-r)//20)
        c = (accent[0], accent[1], accent[2])
        draw.rectangle([cx-r, cy_center-r, cx+r, cy_center+r], outline=c)

    # Top neon bar
    for i in range(6):
        bar_color = tuple(min(255, accent[j] + i*15) for j in range(3))
        draw.rectangle([0, i, W, i+1], fill=bar_color)

    # Title with glow effect (draw twice slightly offset)
    tf = _try_font(60, bold=True)
    sf = _try_font(26)
    # Shadow
    for off in [(2,2), (-2,-2)]:
        bb = draw.textbbox((0,0), data["title"], font=tf)
        x = (W-(bb[2]-bb[0]))//2
        draw.text((x+off[0], 28+off[1]), data["title"], font=tf,
                  fill=tuple(c//4 for c in accent))
    _centered_text(draw, data["title"], 28, tf, "white")
    _centered_text(draw, data["subtitle"], 106, sf, accent)

    # Glowing line
    for thickness in range(4, 0, -1):
        alpha_c = tuple(max(0, c - thickness*30) for c in accent)
        draw.rectangle([60, 148-thickness, W-60, 148+thickness], fill=alpha_c)
    draw.rectangle([60, 147, W-60, 151], fill=accent)

    # 5 neon bordered cards
    card_h, gap = 126, 12
    start_y = 166
    pf = _try_font(26, bold=True)
    glow_colors = [accent, accent2, tuple(min(255,c+60) for c in accent),
                   accent2, accent]

    for i, pt in enumerate(data["points"][:5]):
        cy1 = start_y + i*(card_h+gap)
        cy2 = cy1 + card_h
        gc = glow_colors[i % len(glow_colors)]

        # Glow border (multiple outlines)
        for g in range(3, 0, -1):
            glow_c = tuple(max(0, gc[j]-g*40) for j in range(3))
            _draw_rr(draw, [40-g, cy1-g, W-40+g, cy2+g], 18+g, fill=None,
                     outline=glow_c, ow=1)

        # Card
        _draw_rr(draw, [40, cy1, W-40, cy2], 16, fill=card, outline=gc, ow=2)

        # Accent left bar
        draw.rounded_rectangle([40, cy1, 56, cy2], radius=8, fill=gc)

        # Number
        nf2 = _try_font(34, bold=True)
        draw.text((68, cy1 + (card_h-36)//2), str(i+1), font=nf2, fill=gc)

        # Point text
        lines = textwrap.wrap(pt, width=36)
        ty2 = cy1 + (card_h - len(lines)*30)//2
        for ln in lines[:2]:
            draw.text((116, ty2), ln, font=pf, fill="white")
            ty2 += 32

    # Footer
    fy = start_y + 5*(card_h+gap) + 8
    draw.rectangle([60, fy, W-60, fy+3], fill=accent2)
    ff = _try_font(21)
    _centered_text(draw, f'"{data["footer"]}"', fy+10, ff, (165,165,205))

    for i in range(8):
        bar_color = tuple(min(255, accent2[j] + i*10) for j in range(3))
        draw.rectangle([0, H-8+i, W, H-7+i], fill=bar_color)


# ══════════════════════════════════════════════════════════
# MAIN FUNCTION
# ══════════════════════════════════════════════════════════
STYLES = [
    ("Numbered Cards",  _style_numbered_cards),
    ("Hero Grid",       _style_hero_grid),
    ("Timeline",        _style_timeline),
    ("Bold Magazine",   _style_magazine),
    ("Neon Glow",       _style_neon_glow),
]


def generate_and_save_image(topic: str) -> str:
    try:
        # Research
        data = _get_research(topic)
        theme = _get_theme(topic)

        # Random style pick
        style_name, style_fn = random.choice(STYLES)
        logger.info(f"Using layout style: '{style_name}'")

        # Canvas
        img = Image.new("RGB", (W, H), theme["bg"])
        draw = ImageDraw.Draw(img, "RGBA")

        # Apply style
        style_fn(img, draw, data, theme)

        # Save
        filename = f"post_{uuid.uuid4().hex[:8]}.png"
        filepath = os.path.join(IMAGES_DIR, filename)
        img.save(filepath, "PNG")

        size_kb = os.path.getsize(filepath) // 1024
        logger.info(f"Image saved [{style_name}]: {filepath} ({size_kb} KB)")
        return filepath

    except Exception as e:
        logger.error(f"Image generation failed: {e}")
        import traceback; traceback.print_exc()
        return None
