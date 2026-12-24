"""Take the pictures in media/ from the pages themselves. Usage: pictures.py FOLDER"""
import io
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "ui-ux-master/assets"
BAKERY = ROOT / "benchmark/bakery"
SPACING = (ROOT / "ui-ux-master/scripts/spacing.js").read_text()
STEPS = re.search(r"--spacing-scale: ([\d ]+);", (STUDIES / "system.css").read_text())[1]
SHOTS = {
    "pocket-35": ("camera", 1280, 720), "rind": ("rind", 1280, 720), "pinefall": ("pinefall", 1280, 720),
    "overprint": ("print", 1280, 720), "airletter": ("sky", 1280, 720), "duo": ("duo", 1280, 720), "queue": ("queue", 1280, 720),
    "spacing": ("print", 1280, 720), "gaps-without": ("without", 1280, 720), "gaps-with": ("with", 1280, 720), "app": ("app", 390, 844), "post": ("post", 675, 844), "chart": ("chart", 1500, 844),
}


def shoot(name):
    study, width, height = SHOTS[name]
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport=dict(width=width, height=height), offline=True, reduced_motion="reduce")
        folder = BAKERY if name.startswith("gaps") else STUDIES
        page.goto((folder / f"{study}.html").as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(500)
        if name == "spacing":
            page.evaluate("scrollTo(0, document.querySelector('.press').getBoundingClientRect().top - 40)")
        if name.startswith("gaps"):
            page.evaluate("steps => document.documentElement.style.setProperty('--spacing-scale', steps)", STEPS)
        if name == "spacing" or name.startswith("gaps"):
            page.evaluate(f"() => {{ {SPACING}; spacingView(document, true) }}")
        picture = page.screenshot()
        browser.close()
    return picture


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(4) as pool:
        taken = dict(zip(SHOTS, pool.map(shoot, SHOTS)))
    row = [Image.open(io.BytesIO(taken.pop(name))).convert("RGB") for name in ("app", "post", "chart")]
    strip = Image.new("RGB", (sum(image.width for image in row) + 40 * 4, 844 + 80), "#172040")
    x = 40
    for image in row:
        strip.paste(image, (x, 40))
        x += image.width + 40
    strip.resize((1600, round(1600 * strip.height / strip.width)), Image.LANCZOS).save(out / "examples.jpg", quality=90)
    for name, picture in taken.items():
        Image.open(io.BytesIO(picture)).convert("RGB").quantize(256, dither=Image.Dither.FLOYDSTEINBERG).save(out / f"{name}.png", optimize=True)
