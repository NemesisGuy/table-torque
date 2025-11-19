import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1] / "src" / "assets" / "images"
root.mkdir(parents=True, exist_ok=True)


def linear_gradient(size, start, end):
    base = Image.new('RGB', size, start)
    top = Image.new('RGB', size, end)
    mask = Image.linear_gradient('L').resize(size)
    return Image.composite(top, base, mask)


def overlay_noise(img, opacity=20):
    noise = Image.effect_noise(img.size, 8).convert('L')
    noise_img = Image.new('RGBA', img.size, (255, 255, 255, 0))
    noise_img.putalpha(noise.point(lambda p: opacity))
    base = img.convert('RGBA')
    base.alpha_composite(noise_img)
    return base.convert('RGB')


def get_font(size):
    candidates = [
        r"C:/Windows/Fonts/SegoeUI-Semibold.ttf",
        r"C:/Windows/Fonts/SegoeUI-Bold.ttf",
        r"C:/Windows/Fonts/Arial Bold.ttf",
        r"C:/Windows/Fonts/arialbd.ttf",
        r"C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except Exception:
                continue
    return ImageFont.load_default()


def draw_wrench(draw_obj, center, scale, color):
    cx, cy = center
    shaft_width = int(12 * scale)
    length = int(80 * scale)
    draw_obj.rounded_rectangle(
        (cx - shaft_width // 2, cy - length // 2, cx + shaft_width // 2, cy + length // 2),
        radius=int(6 * scale),
        fill=color,
    )
    head_radius = int(28 * scale)
    draw_obj.pieslice(
        (cx - head_radius, cy - length // 2 - head_radius, cx + head_radius, cy - length // 2 + head_radius),
        start=30,
        end=210,
        fill=color,
    )
    draw_obj.ellipse(
        (
            cx - int(10 * scale),
            cy + length // 2 - int(10 * scale),
            cx + int(10 * scale),
            cy + length // 2 + int(10 * scale),
        ),
        fill=color,
    )


# Hero background image
hero = linear_gradient((1920, 1080), (4, 12, 28), (22, 52, 76))
hero = overlay_noise(hero, opacity=18)
hero_draw = ImageDraw.Draw(hero, 'RGBA')
for offset in range(0, hero.width, 320):
    hero_draw.line(
        [(offset - 200, 0), (offset + 400, hero.height)],
        fill=(255, 255, 255, 18),
        width=4,
    )
car_width = 720
x0 = hero.width // 2 - car_width // 2
y0 = hero.height // 2 + 120
body = [
    (x0 + 40, y0),
    (x0 + 140, y0 - 80),
    (x0 + 520, y0 - 80),
    (x0 + 640, y0),
    (x0 + 680, y0 + 40),
    (x0 + 40, y0 + 40),
]
for cx in (x0 + 160, x0 + 540):
    hero_draw.ellipse(
        (cx - 70, y0 - 60, cx + 70, y0 + 80),
        fill=(12, 18, 32, 220),
    )
hero_draw.polygon(body, fill=(16, 30, 52, 210))
hero_draw.line(body + [body[0]], fill=(66, 153, 255, 120), width=3)
(hero.convert('RGB')).save(root / 'hero-abstract.jpg', quality=92)

# OG preview image
og = linear_gradient((1200, 630), (9, 16, 35), (30, 58, 87)).convert('RGBA')
panel = Image.new('RGBA', og.size, (255, 255, 255, 0))
panel_draw = ImageDraw.Draw(panel)
panel_draw.rounded_rectangle(
    (60, 110, 1140, 520),
    radius=48,
    fill=(12, 18, 32, 160),
    outline=(102, 178, 255, 70),
    width=3,
)
og = Image.alpha_composite(og, panel)
og_draw = ImageDraw.Draw(og)
title_font = get_font(96)
sub_font = get_font(40)
og_draw.text((120, 210), 'TableTorque', font=title_font, fill=(102, 178, 255, 255))
og_draw.text(
    (120, 320),
    'Power. Precision. Table View Mechanics.',
    font=sub_font,
    fill=(210, 220, 235, 255),
)
og_draw.text(
    (120, 390),
    'Diagnostics • Engine Rebuilds • Call-outs',
    font=sub_font,
    fill=(153, 170, 190, 255),
)
og.convert('RGB').save(root / 'og-preview.jpg', quality=94)

# Apple touch icon
apple = linear_gradient((180, 180), (9, 16, 35), (34, 76, 118)).convert('RGBA')
apple_draw = ImageDraw.Draw(apple)
draw_wrench(apple_draw, (90, 90), 1.1, (255, 255, 255, 220))
apple.save(root / 'apple-touch-icon.png')

# Favicon 32x32
favicon64 = linear_gradient((64, 64), (9, 16, 35), (34, 76, 118)).convert('RGBA')
favicon_draw = ImageDraw.Draw(favicon64)
draw_wrench(favicon_draw, (32, 32), 0.5, (255, 255, 255, 230))
favicon64.resize((32, 32), Image.LANCZOS).save(root / 'favicon-32.png')

# SVG scalable icon
svg_icon = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>
  <defs>
    <linearGradient id='grad' x1='0%' y1='0%' x2='100%' y2='100%'>
      <stop offset='0%' stop-color='#091023'/>
      <stop offset='100%' stop-color='#224c76'/>
    </linearGradient>
  </defs>
  <rect width='100' height='100' fill='url(#grad)' rx='18'/>
  <path d='M68 24c-4 0-7 3-7 7v4l-19 20c-3-1-6 0-8 2l-8 8c-3 3-3 7 0 10l3 3c3 3 7 3 10 0l8-8c2-2 3-5 2-8l5-5 6 6v4c0 4 3 7 7 7h6c4 0 7-3 7-7v-4c0-2-1-4-2-5l-8-8c-2-2-5-3-8-2l-6-6 5-5h4c4 0 7-3 7-7v-4c0-4-3-7-7-7z' fill='#66b2ff'/>
</svg>"""
(root / 'favicon.svg').write_text(svg_icon.strip(), encoding='utf-8')

# Placeholder gallery images
placeholders = [
    ('garage-placeholder.jpg', 'Service Bay'),
    ('car-1.jpg', 'Before Repair'),
    ('car-2.jpg', 'After Repair'),
]
for filename, label in placeholders:
    img = linear_gradient((1280, 720), (20, 26, 38), (44, 64, 88)).convert('RGBA')
    img = overlay_noise(img.convert('RGB'), opacity=14).convert('RGBA')
    box_draw = ImageDraw.Draw(img)
    box_draw.rectangle((60, 60, 1220, 660), outline=(102, 178, 255, 90), width=3)
    label_font = get_font(64)
    sub_font = get_font(32)
    box_draw.text((100, 280), label, font=label_font, fill=(255, 255, 255, 220))
    box_draw.text((100, 360), 'Replace with real photo', font=sub_font, fill=(180, 200, 220, 220))
    img.convert('RGB').save(root / filename, quality=92)

print(f"Assets generated in {root}")
