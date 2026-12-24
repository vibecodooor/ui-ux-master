"""Vesper"""
from io import BytesIO
from PIL import Image, ImageChops, ImageFilter
from playwright.sync_api import expect
from . import PROBE, luminance, visit

LANDMARK = "#warmth"


def actions(page):
    visit(page, "lamp", (1280, 720))
    lamp, dial = page.get_by_role("slider", name="Lamp position"), page.locator("#dial")
    for key, words in [("Home", "1800 K · Candle"), ("End", "4000 K · Morning")]:
        dial.press(key)
        expect(page.locator("#warmth")).to_have_text(words)
        expect(dial).to_have_attribute("aria-valuetext", words)
    for shade in ["Bone", "Ink", "Oxblood"]:
        page.get_by_role("button", name=shade).click()
        expect(page.locator(".shades [aria-pressed=true]")).to_have_count(1)
        expect(page.get_by_role("button", name=shade)).to_have_attribute("aria-pressed", "true")
    page.locator(".action").click()
    expect(page.locator("p[role=status]")).to_contain_text("oxblood")
    expect(lamp).to_have_attribute("aria-valuenow", "55")
    assert not page.evaluate(PROBE)["findings"]


def motion(page):
    """The lamp follows the hand, swings on after it, and an arrow key gives it a push."""
    visit(page, "lamp", (1280, 720))
    lamp = page.get_by_role("slider", name="Lamp position")
    now = lambda: int(lamp.get_attribute("aria-valuenow"))
    page.evaluate("pose(0)")
    page.mouse.move(704, 160)
    page.mouse.down()
    page.mouse.move(320, 260, steps=8)
    page.wait_for_function("document.querySelector('canvas').ariaValueNow < 35")
    page.mouse.up()
    page.wait_for_function("document.querySelector('canvas').ariaValueNow > 60")
    page.evaluate("pose(0)")
    before = now()
    lamp.press("ArrowRight")
    page.wait_for_function(f"document.querySelector('canvas').ariaValueNow > {before + 3}")


def scene(page):
    """The relief must be as readable as text, near the lamp and far from it."""
    visit(page, "lamp", (900, 600))
    page.wait_for_function("document.querySelector('[data-scene=ready]')")
    for angle, kelvin in [(0, 2200), (-.4, 1800), (.4, 4000)]:
        page.evaluate(f"pose({angle}, .5, {kelvin})")
        picture = Image.open(BytesIO(page.screenshot())).convert("RGB")
        page.add_style_tag(content=".lit h1.flat{color:#f0f}.flat~*{visibility:hidden}")
        page.evaluate("document.querySelector('h1').classList.add('flat')")
        flat = Image.open(BytesIO(page.screenshot())).convert("RGB")
        page.evaluate("document.querySelector('h1').classList.remove('flat')")
        red, green, blue = flat.split()
        letters = ImageChops.subtract(ImageChops.darker(red, blue), green).point(lambda v: 255 * (v > 200))
        near = ImageChops.subtract(letters.filter(ImageFilter.MaxFilter(25)), letters.filter(ImageFilter.MaxFilter(5)))
        face = letters.filter(ImageFilter.MinFilter(5))
        left, top, right, bottom = letters.getbbox()
        for part in range(4):
            box = (left + (right - left) * part // 4, top, left + (right - left) * (part + 1) // 4, bottom)
            tone = []
            for mask in (face, near):
                values = sorted(luminance(rgb) for rgb, on in zip(picture.crop(box).get_flattened_data(), mask.crop(box).get_flattened_data()) if on)
                tone.append(values[len(values) // 2])
            ratio = (tone[0] + .05) / (tone[1] + .05)
            assert ratio >= 3, (angle, kelvin, part, round(ratio, 2))
