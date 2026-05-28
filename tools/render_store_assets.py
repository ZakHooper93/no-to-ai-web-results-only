from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_IMAGE = PROJECT_ROOT / "icons" / "icon-source.png"
OUTPUT_DIR = PROJECT_ROOT / "store-assets"


def render_promo(size: tuple[int, int], filename: str, web_size: int) -> None:
    width, height = size
    canvas = Image.new("RGB", size, (0, 0, 0))
    glow = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(glow)
    draw.ellipse(
        (int(width * 0.2), int(-height * 0.9), int(width * 0.8), int(height * 1.9)),
        fill=(8, 50, 130, 30),
    )
    glow = glow.filter(ImageFilter.GaussianBlur(max(20, int(height * 0.18))))
    canvas = Image.alpha_composite(canvas.convert("RGBA"), glow)

    source = Image.open(SOURCE_IMAGE).convert("RGB")
    web_rgb = source.resize((web_size, web_size), Image.Resampling.LANCZOS)
    alpha = web_rgb.convert("L").point(lambda pixel: min(255, pixel * 4))
    web = Image.merge("RGBA", (*web_rgb.split(), alpha))
    canvas.alpha_composite(web, ((width - web_size) // 2, (height - web_size) // 2))
    canvas.convert("RGB").save(OUTPUT_DIR / filename)


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    render_promo((440, 280), "promo-small-440x280.png", 270)
    render_promo((1400, 560), "promo-marquee-1400x560.png", 540)


if __name__ == "__main__":
    main()
