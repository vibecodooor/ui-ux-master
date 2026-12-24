"""Pocket 35"""
import re
from io import BytesIO
from PIL import Image, ImageChops, ImageFilter, ImageStat
from playwright.sync_api import expect
from . import PROBE, readable, visit

LANDMARK = "#camera"
OPENING = "Number(document.querySelector('#iris').dataset.opening)"


def actions(page):
    visit(page, "camera", (1280, 720))
    controls(page)


def controls(page):
    for finish in ["Moss", "Chalk", "Ember"]:
        page.get_by_role("button", name=finish).click()
        expect(page.locator("#finish")).to_have_text(finish)
        expect(page.locator("body")).to_have_attribute("data-finish", finish)
        expect(page.locator(".swatch[aria-pressed=true]")).to_have_count(1)
        expect(page.locator("#camera")).to_have_attribute("aria-label", f"Turn the Pocket 35 in {finish}")
    camera = page.get_by_role("slider")
    for key, angle in [("ArrowRight", "10"), ("ArrowLeft", "0"), ("End", "70"), ("ArrowRight", "70"), ("Home", "-70")]:
        camera.press(key)
        expect(camera).to_have_attribute("aria-valuenow", angle)
    page.locator(".action").click()
    expect(page).to_have_url(re.compile("#lens$"))
    controls = page.locator(".settings")
    top = controls.evaluate("el => el.offsetTop")
    for stop in ["5.6", "11", "2.8"]:
        page.locator(f'[data-stop="{stop}"]').click()
        assert controls.evaluate("el => el.offsetTop") == top
        expect(page.locator(".settings [aria-pressed=true]")).to_have_attribute("data-stop", stop)
        assert not page.evaluate(PROBE)["findings"]
        assert abs(page.evaluate(OPENING) - 35 / float(stop)) < .001
        expect(page.locator("#iris")).to_have_text(f"{35 / float(stop) + 1e-6:.1f} mm")
    page.locator('a[href="#top"]').click()
    expect(page).to_have_url(re.compile("#top$"))


def motion(page):
    visit(page, "camera")
    page.locator('[data-stop="11"]').evaluate("button => button.click()")
    page.wait_for_function(f"{OPENING} < 12.4 && {OPENING} > 3.4")
    start, redirected = page.evaluate(f"""() => {{
        const start = {OPENING}
        document.querySelector('[data-stop="5.6"]').click()
        return [start, {OPENING}]
    }}""")
    assert abs(start - redirected) < .01, "a new stop starts from the current opening"
    page.wait_for_function(f"Math.abs({OPENING} - 6.25) < .001")
    # A drag turns the camera, stops at the end and stays where it was left.
    camera = page.locator("#camera")
    page.evaluate("scrollTo({top: 0, behavior: 'instant'})")
    page.mouse.move(400, 300)
    page.mouse.down()
    page.mouse.move(520, 300, steps=4)
    page.mouse.up()
    assert 10 < int(camera.get_attribute("aria-valuenow")) < 70
    page.mouse.move(300, 300)
    page.mouse.down()
    page.mouse.move(1000, 300, steps=4)
    page.mouse.up()
    expect(camera).to_have_attribute("aria-valuenow", "70")


def look(page, selector, box):
    """Part of a canvas, given in fractions of its size."""
    at = page.locator(selector).bounding_box()
    x, y, w, h = box
    clip = dict(x=at["x"] + x * at["width"], y=at["y"] + y * at["height"], width=w * at["width"], height=h * at["height"])
    return Image.open(BytesIO(page.screenshot(clip=clip))).convert("L")


def difference(a, b):
    return ImageStat.Stat(ImageChops.difference(a, b)).mean[0]


def scene(page):
    """What only the real picture shows. The camera turns, the blades close and the photograph gets sharper."""
    page.evaluate("scrollTo(0, 0)")
    camera, body = page.get_by_role("slider"), (.3, .05, .6, .5)
    before = look(page, "#camera", body)
    camera.press("End")
    assert difference(before, look(page, "#camera", body)) > 5
    readable(page, whole=False)
    camera.press("Home")
    for step in range(7):
        if step % 2 == 0:
            readable(page, whole=False)  # The turned body hangs lower and must still clear the words.
        camera.press("ArrowRight")
    expect(camera).to_have_attribute("aria-valuenow", "0")
    assert difference(before, look(page, "#camera", body)) < 1.5, "the camera turns back to where it was"

    page.evaluate("document.querySelector('#lens').scrollIntoView()")
    page.wait_for_function("document.querySelector('figure').dataset.scene === 'ready'")
    edges, glass = [], []
    for stop in ["2.8", "5.6", "11"]:
        page.locator(f'[data-stop="{stop}"]').click()
        page.wait_for_timeout(300)
        readable(page, whole=False)
        number_one = look(page, "#photo", (.02, .4, .24, .55))
        number_one = number_one.reduce(3)  # Averages away the grain of a machine without a graphics chip.
        edges.append(ImageStat.Stat(number_one.filter(ImageFilter.FIND_EDGES).crop((2, 2, number_one.width - 2, number_one.height - 2))).mean[0])
        glass.append(look(page, "#camera", (.05, .15, .45, .7)))
    assert edges[0] * 1.3 < edges[1] and edges[0] * 1.6 < edges[2], ("closing the blades brings number 1 into focus", edges)
    assert min(difference(glass[0], glass[1]), difference(glass[1], glass[2])) > 2, "the blades move"
    page.evaluate("document.querySelector('#specs').scrollIntoView()")
    page.wait_for_timeout(300)
    readable(page, whole=False)
    seen = lambda: page.evaluate("[...document.querySelectorAll('section')].map((s) => +getComputedStyle(s).opacity)")
    assert seen() == [0, 0, 1], "words leave with their picture"
    page.evaluate("scrollTo({ top: innerHeight / 2, behavior: 'instant' })")
    page.wait_for_timeout(300)
    assert seen()[0] == 0, "the title is gone before the lens turns dark"
    page.evaluate("scrollTo(0, 0)")


def gallery(frame, page):
    frame.locator("#moss").click()
    expect(frame.locator("#finish")).to_have_text("Moss")
