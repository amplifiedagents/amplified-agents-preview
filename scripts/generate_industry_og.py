#!/usr/bin/env python3
"""Generate 1200x630 Open Graph cards for /industries and each vertical.

Each vertical card uses that page's custom artwork from assets/industries/,
with a short industry label and a small Amplified Agents badge.

Regenerate with:  python3 scripts/generate_industry_og.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets" / "industries"
OUT = ROOT / "assets" / "og"
FONT_BOLD = Path(__file__).resolve().parent / "fonts" / "Inter-Bold.ttf"
FONT_SEMI = Path(__file__).resolve().parent / "fonts" / "Inter-SemiBold.ttf"
LOGO = ROOT / "logo-footer-dark.png"

W, H = 1200, 630
NAVY = (14, 26, 43, 255)
WHITE = (255, 255, 255, 255)
TEAL = (18, 163, 154, 255)
MINT = (95, 211, 203, 255)

# slug, label, headline lines, artwork file, focal point (x, y) in 0-1
INDUSTRIES = [
    (
        "home-services",
        "HOME SERVICES",
        ["Home services", "marketing"],
        "home-services.webp",
        (0.42, 0.52),
    ),
    (
        "medical-dental",
        "MEDICAL AND DENTAL",
        ["Medical and", "dental marketing"],
        "medical-dental.webp",
        (0.46, 0.55),
    ),
    (
        "legal",
        "LEGAL",
        ["Law firm", "marketing"],
        "legal.webp",
        (0.52, 0.58),
    ),
    (
        "restaurants",
        "RESTAURANTS",
        ["Restaurant", "marketing"],
        "restaurants.webp",
        (0.46, 0.52),
    ),
    (
        "auto-repair",
        "AUTO REPAIR",
        ["Auto repair", "marketing"],
        "auto-repair.webp",
        (0.50, 0.40),
    ),
    (
        "veterinarians",
        "VETERINARIANS",
        ["Veterinary", "marketing"],
        "veterinarians.webp",
        (0.58, 0.48),
    ),
    (
        "spas",
        "SPAS",
        ["Spa and med spa", "marketing"],
        "spas.webp",
        (0.50, 0.58),
    ),
    (
        "salons",
        "SALONS",
        ["Salon and", "barbershop marketing"],
        "salons.webp",
        (0.48, 0.58),
    ),
    (
        "fitness",
        "FITNESS",
        ["Gym and fitness", "marketing"],
        "fitness.webp",
        (0.50, 0.62),
    ),
    (
        "real-estate",
        "REAL ESTATE",
        ["Real estate", "marketing"],
        "real-estate.webp",
        (0.46, 0.52),
    ),
    (
        "accounting",
        "ACCOUNTING",
        ["CPA and", "accounting marketing"],
        "accounting.webp",
        (0.52, 0.48),
    ),
]


def load_logo(target_h: int) -> Image.Image:
    logo = Image.open(LOGO).convert("RGBA")
    bbox = logo.getbbox()
    if bbox:
        logo = logo.crop(bbox)
    scale = target_h / logo.height
    return logo.resize((max(1, round(logo.width * scale)), target_h), Image.Resampling.LANCZOS)


def cover_crop(src: Image.Image, width: int, height: int, focal: tuple[float, float]) -> Image.Image:
    src = src.convert("RGB")
    scale = max(width / src.width, height / src.height)
    resized = src.resize(
        (max(width, round(src.width * scale)), max(height, round(src.height * scale))),
        Image.Resampling.LANCZOS,
    )
    fx, fy = focal
    left = int(round(fx * resized.width - width / 2))
    top = int(round(fy * resized.height - height / 2))
    left = max(0, min(left, resized.width - width))
    top = max(0, min(top, resized.height - height))
    return resized.crop((left, top, left + width, top + height))


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius=radius, fill=255)
    return mask


def fit_font(lines: list[str], max_w: int, start: int = 54, minimum: int = 36) -> ImageFont.FreeTypeFont:
    size = start
    while size >= minimum:
        font = ImageFont.truetype(str(FONT_BOLD), size)
        if all(font.getlength(line) <= max_w for line in lines):
            return font
        size -= 2
    return ImageFont.truetype(str(FONT_BOLD), minimum)


def paste_logo(card: Image.Image, x: int, y: int, height: int = 44) -> None:
    logo = load_logo(height)
    card.alpha_composite(logo, (x, y))


def render_vertical(label: str, lines: list[str], art_name: str, focal: tuple[float, float]) -> Image.Image:
    card = Image.new("RGBA", (W, H), NAVY)
    draw = ImageDraw.Draw(card)

    # Soft teal glow behind the framed artwork.
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((620, 40, 1220, 600), fill=(18, 163, 154, 55))
    card.alpha_composite(glow.filter(ImageFilter.GaussianBlur(42)))

    art_w, art_h = 640, 480
    art = cover_crop(Image.open(ART / art_name), art_w, art_h, focal)
    frame = Image.new("RGBA", (art_w + 16, art_h + 16), (0, 0, 0, 0))
    ImageDraw.Draw(frame).rounded_rectangle(
        (0, 0, art_w + 15, art_h + 15), radius=28, fill=(18, 163, 154, 255)
    )
    framed = Image.new("RGBA", (art_w, art_h), (0, 0, 0, 0))
    framed.paste(art, (0, 0))
    framed.putalpha(rounded_mask((art_w, art_h), 22))
    frame.alpha_composite(framed, (8, 8))
    card.alpha_composite(frame, (508, (H - frame.height) // 2))

    eyebrow_font = ImageFont.truetype(str(FONT_SEMI), 22)
    headline_font = fit_font(lines, 430)
    draw.text((56, 118), label, font=eyebrow_font, fill=MINT)

    y = 168
    line_h = headline_font.size * 1.12
    for line in lines:
        draw.text((56, y), line, font=headline_font, fill=WHITE)
        y += line_h

    y += 18
    draw.rectangle([(56, y), (204, y + 8)], fill=TEAL)

    paste_logo(card, 56, H - 92, 46)
    return card.convert("RGB")


def render_hub() -> Image.Image:
    card = Image.new("RGBA", (W, H), NAVY)
    draw = ImageDraw.Draw(card)

    tiles = [
        ("home-services.webp", (0.48, 0.52)),
        ("medical-dental.webp", (0.46, 0.55)),
        ("legal.webp", (0.52, 0.58)),
        ("restaurants.webp", (0.46, 0.52)),
    ]
    positions = [(628, 36), (910, 36), (628, 328), (910, 328)]
    tile_w, tile_h = 262, 266
    for (name, focal), (x, y) in zip(tiles, positions):
        art = cover_crop(Image.open(ART / name), tile_w, tile_h, focal)
        tile = Image.new("RGBA", (tile_w, tile_h), (0, 0, 0, 0))
        tile.paste(art, (0, 0))
        tile.putalpha(rounded_mask((tile_w, tile_h), 20))
        border = Image.new("RGBA", (tile_w + 8, tile_h + 8), (0, 0, 0, 0))
        ImageDraw.Draw(border).rounded_rectangle(
            (0, 0, tile_w + 7, tile_h + 7), radius=24, fill=(18, 163, 154, 255)
        )
        border.alpha_composite(tile, (4, 4))
        card.alpha_composite(border, (x, y))

    eyebrow_font = ImageFont.truetype(str(FONT_SEMI), 22)
    headline_font = fit_font(["Industries", "we serve"], 520, start=62)
    draw.text((56, 128), "INDUSTRIES", font=eyebrow_font, fill=MINT)
    draw.text((56, 176), "Industries", font=headline_font, fill=WHITE)
    draw.text((56, 176 + headline_font.size * 1.12), "we serve", font=headline_font, fill=WHITE)
    bar_y = 176 + headline_font.size * 1.12 * 2 + 18
    draw.rectangle([(56, bar_y), (204, bar_y + 8)], fill=TEAL)
    paste_logo(card, 56, H - 92, 46)
    return card.convert("RGB")


def save_png(img: Image.Image, path: Path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG", optimize=True)
    return path.stat().st_size


def main() -> int:
    if not FONT_BOLD.exists() or not LOGO.exists():
        print("Missing font or logo", file=sys.stderr)
        return 1
    paths = []
    hub = render_hub()
    hub_path = OUT / "industries.png"
    size = save_png(hub, hub_path)
    if hub.size != (W, H):
        print("BAD SIZE industries", file=sys.stderr)
        return 1
    print(f"industries.png  {size // 1024}KB")
    paths.append(hub_path)

    for slug, label, lines, art_name, focal in INDUSTRIES:
        art_path = ART / art_name
        if not art_path.exists():
            print(f"Missing artwork {art_path}", file=sys.stderr)
            return 1
        img = render_vertical(label, lines, art_name, focal)
        path = OUT / f"industries-{slug}.png"
        size = save_png(img, path)
        if img.size != (W, H):
            print(f"BAD SIZE {slug}", file=sys.stderr)
            return 1
        print(f"{path.name}  {size // 1024}KB  {' | '.join(lines)}")
        paths.append(path)

    sheet = Path("/tmp/industry-og-contact-sheet.png")
    cols = 4
    thumb_w, thumb_h = 300, 158
    pad = 16
    label_h = 28
    rows = (len(paths) + cols - 1) // cols
    sheet_img = Image.new("RGB", (cols * thumb_w + (cols + 1) * pad, rows * (thumb_h + label_h) + (rows + 1) * pad), (246, 248, 250))
    draw = ImageDraw.Draw(sheet_img)
    font = ImageFont.truetype(str(FONT_SEMI), 14)
    for i, path in enumerate(paths):
        r, c = divmod(i, cols)
        x = pad + c * (thumb_w + pad)
        y = pad + r * (thumb_h + label_h + pad)
        thumb = Image.open(path).convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet_img.paste(thumb, (x, y))
        draw.text((x, y + thumb_h + 4), path.stem, font=font, fill=(14, 26, 43))
    sheet_img.save(sheet, "PNG", optimize=True)
    print(f"contact sheet {sheet} ({sheet.stat().st_size // 1024}KB)  {len(paths)} images")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
