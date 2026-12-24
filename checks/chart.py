"""The Lake Loop"""
import re
from io import BytesIO
from PIL import Image
from playwright.sync_api import expect
from . import ROOT, contrast_over_art, visit

LANDMARK = "#profile"
READINGS = [(0, 980), (.6, 1010), (1.3, 1107.5), (2, 1122.5), (2.5, 1197.5), (3.3, 1220), (4, 1295), (4.5, 1317.5),
            (5.2, 1400), (5.6, 1332.5), (6, 1325), (6.6, 1205), (7, 1175), (7.6, 1047.5), (8.4, 980)]


def actions(page):
    # The app and the chart must show the same land.
    blocks = [re.search(r"const LAND = .*?\n    \}\)\(\)\n", (ROOT / f"assets/{name}.html").read_text(), re.S)[0] for name in ["app", "chart"]]
    assert blocks[0] == blocks[1]
    visit(page, "chart", (1600, 900))
    expect(page.locator(LANDMARK)).to_be_attached()
    assert page.locator("body > svg").count() == 1
    box = page.locator("body > svg").bounding_box()
    assert (box["x"], box["y"], box["width"], box["height"]) == (0, 0, 1600, 900), box
    assert [tuple(r) for r in page.evaluate("LAND.HIKE")] == READINGS
    heights = page.evaluate("Array.from({ length: 841 }, (_, i) => LAND.height(i / 100))")
    assert max(heights) == heights[520] == 1400
    assert heights[:521] == sorted(heights[:521]) and heights[520:] == sorted(heights[520:], reverse=True)

    # Read any point of the walk with the keyboard or the pointer.
    chart = page.get_by_role("slider")
    expect(chart).to_have_attribute("aria-valuetext", "High pass, 5.2 km, 1,400 m")
    chart.focus()
    page.keyboard.press("Home")
    expect(page.locator("#value")).to_have_text("980 m")
    page.keyboard.press("PageUp")
    page.keyboard.press("PageUp")
    expect(page.locator("#place")).to_have_text("2.0 km")
    page.mouse.move(*point(page, 7, 1175))
    expect(page.locator("#place")).to_have_text("7.0 km")
    expect(page.locator("#value")).to_have_text("1,175 m")
    page.mouse.move(*point(page, 5.2, 1400))
    expect(page.locator("#place")).to_have_text("High pass")

    # The stated exaggeration is the one that is drawn, on a wide sheet and on a phone.
    for width, height in [(1600, 900), (390, 844)]:
        page.set_viewport_size(dict(width=width, height=height))
        stated = {1600: 4, 390: 8}[width]
        expect(page.locator("#note")).to_contain_text(f"Heights drawn {stated} times")
        across, up = page.evaluate("[(X(8.4) - X(0)) / 8400, (Y(980) - Y(1400)) / 420]")
        assert abs(up / across - stated) < .001


def point(page, km, metres):
    return page.evaluate("""([s, m]) => { const p = new DOMPoint(X(s), Y(m)).matrixTransform(document.querySelector('svg').getScreenCTM()); return [p.x, p.y] }""", [km, metres])


def scene(page):
    """Find the cut edge in the rendered picture and compare it with the readings."""
    for width, height in [(1600, 900), (390, 844)]:
        page.set_viewport_size(dict(width=width, height=height))
        page.wait_for_timeout(200)
        contrast_over_art(page)
        page.evaluate("() => { document.querySelector('svg').style.visibility = 'hidden'; pose(5.2, 1) }")
        picture = Image.open(BytesIO(page.screenshot())).convert("L")
        scale = picture.width / width
        for km, metres in READINGS:
            x, y = point(page, min(max(km, .03), 8.37), page.evaluate("s => LAND.height(s)", min(max(km, .03), 8.37)))
            column = [picture.getpixel((round(x * scale - .5), row)) for row in range(picture.height)]
            edge = next(row for row, value in enumerate(column) if value > 128) / scale
            assert abs(edge - y) <= 1.5, (width, km, metres, edge, y)
        page.evaluate("() => { document.querySelector('svg').style.visibility = ''; pose(5.2) }")
