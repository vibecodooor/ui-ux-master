"""Shared tools for the checks. Each example has its own module with the same names in it.

LANDMARK          a selector that proves the example loaded in the gallery
actions(page)     every working control, with reduced motion
motion(page)      interruption and timing, with motion on (optional)
scene(page)       what only a real WebGL picture can show (optional)
gallery(frame, page)  what must still work inside the gallery (optional)
"""
import re
from io import BytesIO
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / "ui-ux-master"
PROBE = (ROOT / "scripts/inspect.js").read_text()


def visit(page, name, size=(1024, 750)):
    page.set_viewport_size(dict(width=size[0], height=size[1]))
    page.goto((ROOT / "assets" / f"{name}.html").as_uri())
    page.evaluate("document.fonts.ready")
    assert page.evaluate("Array.from(document.fonts).some(f => f.family==='DM' && f.status==='loaded')")


def luminance(rgb):
    channels = [c / 255 / 12.92 if c / 255 < .04045 else ((c / 255 + .055) / 1.055) ** 2.4 for c in rgb[:3]]
    return .2126 * channels[0] + .7152 * channels[1] + .0722 * channels[2]


def contrast_over_art(page):
    """Text marked data-over-art against the pixels that are really behind it. Returns the weakest ratio of each."""
    marked = page.locator("[data-over-art]:not([data-drawn])").evaluate_all("""all => all.filter(el => el.checkVisibility({visibilityProperty: true}))
      .map(el => { const range = document.createRange(); range.selectNodeContents(el); const style = getComputedStyle(el)
        return { text: el.textContent.trim().slice(0, 40), color: style.color.match(/[\\d.]+/g).map(Number),
          large: parseFloat(style.fontSize) >= 24 || (parseFloat(style.fontSize) >= 18.66 && style.fontWeight >= 700),
          rects: [...range.getClientRects()].map(r => [r.left, r.top, r.right, r.bottom]) } })""")
    page.evaluate("document.querySelectorAll('[data-over-art]:not([data-drawn])').forEach(el => el.style.visibility = 'hidden')")
    picture = Image.open(BytesIO(page.screenshot())).convert("RGB")
    page.evaluate("document.querySelectorAll('[data-over-art]:not([data-drawn])').forEach(el => el.style.visibility = '')")
    scale, results = picture.width / page.viewport_size["width"], {}
    for item in marked:
        ink, ratios = luminance(item["color"]), []
        for rect in item["rects"]:
            box = [max(0, round(n * scale)) for n in rect]
            box[2], box[3] = min(box[2], picture.width), min(box[3], picture.height)
            if box[2] <= box[0] or box[3] <= box[1]:
                continue
            for pixel in picture.crop(box).get_flattened_data():
                paper = luminance(pixel)
                ratios.append((max(ink, paper) + .05) / (min(ink, paper) + .05))
        if ratios:
            ratios.sort()
            weakest = ratios[len(ratios) // 100]
            results[item["text"]] = round(weakest, 2)
            assert weakest >= (3 if item["large"] else 4.5), (item["text"], round(weakest, 2), page.viewport_size)
    return results
