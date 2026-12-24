"""Take the pictures in media/ from the pages themselves. Usage: pictures.py FOLDER [NAME ...]"""
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from io import BytesIO
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from capture import open_browser

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "ui-ux-master/assets"
SPACING = (ROOT / "ui-ux-master/scripts/spacing.js").read_text()
STEPS = re.search(r"--spacing-scale: ([\d ]+);", (ASSETS / "system.css").read_text())[1]
MEASURE = f"""() => {{ document.documentElement.style.setProperty('--spacing-scale', '{STEPS}')
  {SPACING}; spacingView(document, true) }}"""
SHOTS = {  # file: page, width, height, what to do before the picture
    "vesper.jpg": ("lamp", 1440, 900, None),
    "pocket-35.jpg": ("camera", 1440, 900, None),
    "rind.jpg": ("rind", 1440, 900, None),
    "pinefall.jpg": ("pinefall", 1440, 900, None),
    "airletter.jpg": ("sky", 1440, 900, None),
    "overprint.jpg": ("print", 1440, 900, "() => window.pose(.88)"),
    "westward.jpg": ("app", 1440, 900, None),
    "field-notes.jpg": ("duo", 1440, 900, "() => document.querySelectorAll('nav button')[1].click()"),
    "proof.jpg": ("queue", 1440, 900, None),
    "after-hours.jpg": ("post", 1440, 900, None),
    "lake-loop.jpg": ("chart", 1440, 900, None),
    "spacing.png": ("queue", 1280, 720, MEASURE),
    "gaps-without.png": ("without", 1280, 720, MEASURE),
    "gaps-with.png": ("with", 1280, 720, MEASURE),
    "cover.jpg": ("title", 1280, 640, "() => frame(2.8, 64)"),
}


def shoot(name):
    study, width, height, prepare = SHOTS[name]
    with sync_playwright() as pw:
        browser = open_browser(pw)
        page = browser.new_page(viewport=dict(width=width, height=height), offline=True, reduced_motion="reduce")
        folder = {"with": "benchmark/bakery", "without": "benchmark/bakery", "title": "film"}.get(study, "ui-ux-master/assets")
        page.goto((ROOT / folder / f"{study}.html").as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(1500)
        if prepare:
            page.evaluate(prepare)
        page.wait_for_timeout(700)
        picture = page.screenshot()
        browser.close()
    return picture


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    names = sys.argv[2:] or list(SHOTS)
    with ProcessPoolExecutor(4) as pool:
        for name, picture in zip(names, pool.map(shoot, names)):
            image = Image.open(BytesIO(picture)).convert("RGB")
            if name.endswith(".jpg"):
                image.save(out / name, quality=86, optimize=True, progressive=True)
            else:
                image.quantize(256, dither=Image.Dither.FLOYDSTEINBERG).save(out / name, optimize=True)
