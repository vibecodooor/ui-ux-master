"""Vesper"""
from io import BytesIO
from PIL import Image, ImageChops, ImageFilter
from playwright.sync_api import expect
from . import PROBE, luminance, readable, visit

LANDMARK = "#warmth"
AT = "Number(document.querySelector('canvas').ariaValueNow)"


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
    # Without motion the arrow keys still move the lamp, at once, and it stops at both ends.
    expect(lamp).to_have_attribute("aria-valuenow", "57")
    lamp.press("ArrowRight")
    expect(lamp).to_have_attribute("aria-valuenow", "65")
    for key, words in [("ArrowUp", "high"), ("ArrowDown", "low")]:
        for _ in range(9):
            lamp.press(key)
        assert lamp.get_attribute("aria-valuetext") == f"65% across, {words}"
    lamp.press("Home")
    left = page.evaluate(AT)
    lamp.press("ArrowLeft")
    assert page.evaluate(AT) == left < 20
    assert not page.evaluate(PROBE)["findings"]


def motion(page):
    """The lamp follows the hand, swings on after it, and stays where it was left."""
    visit(page, "lamp", (1280, 720))
    page.evaluate("pose(.57, .5)")
    page.mouse.move(700, 130)
    page.mouse.down()
    page.mouse.move(380, 190, steps=8)
    page.wait_for_function(f"{AT} < 40")
    page.mouse.up()
    trail = page.evaluate(f"""() => new Promise(done => {{
      const seen = [], start = performance.now()
      const look = () => {{ seen.push({AT}); performance.now() - start < 1600 ? requestAnimationFrame(look) : done(seen) }}
      look() }})""")
    assert max(trail) - min(trail) >= 4, ("it swings", min(trail), max(trail))
    page.wait_for_timeout(5000)
    assert 25 <= page.evaluate(AT) <= 38, "it stays"
    page.get_by_role("slider", name="Lamp position").press("ArrowRight")
    page.wait_for_function(f"{AT} > 38")


def shot(page):
    return Image.open(BytesIO(page.screenshot())).convert("RGB")


def scene(page):
    """The ink must be as readable as text, near the lamp and far from it. So must every word around it."""
    for size in [(900, 600), (390, 700)]:
        visit(page, "lamp", size)
        page.wait_for_function("document.querySelector('[data-scene=ready]')")
        for across, height, kelvin in [(.57, .5, 2200), (0, 0, 1800), (1, 1, 4000), (1, 0, 1800), (0, 1, 4000)]:
            page.evaluate("pose => window.pose(...pose)", [across, height, kelvin])
            readable(page, whole=False)
            printed = shot(page)
            # The same pose with no ink shows the bare paper, so the difference is the ink.
            page.evaluate("pose => window.pose(...pose, false)", [across, height, kelvin])
            bare = shot(page)
            ink = ImageChops.subtract(bare, printed).convert("L").point(lambda v: 255 * (v > 40))
            near = ImageChops.subtract(ink.filter(ImageFilter.MaxFilter(13)), ink.filter(ImageFilter.MaxFilter(5)))
            face = ink.filter(ImageFilter.MinFilter(3))
            left, top, right, bottom = face.getbbox()
            assert right - left > size[0] * .4, ("the headline shows", size)
            for part in range(4):
                box = (left + (right - left) * part // 4, top, left + (right - left) * (part + 1) // 4, bottom)
                tone = []
                for mask in (near, face):
                    values = sorted(luminance(rgb) for rgb, on in zip(printed.crop(box).get_flattened_data(), mask.crop(box).get_flattened_data()) if on)
                    tone.append(values[len(values) // 2])
                ratio = (tone[0] + .05) / (tone[1] + .05)
                assert ratio >= 3, (size, across, height, kelvin, part, round(ratio, 2))
