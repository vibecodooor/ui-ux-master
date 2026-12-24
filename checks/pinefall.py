"""Pinefall"""
from io import BytesIO
from PIL import Image
from playwright.sync_api import expect
from . import contrast_over_art, visit

LANDMARK = "#times"
HOUR = "Number(document.querySelector('#land').dataset.hour)"


def actions(page):
    visit(page, "pinefall", (1280, 720))
    controls(page)


def controls(page):
    """Three named hours, a slider, a drag across the lake and the room inside."""
    slider, clock = page.locator("#hour"), page.locator("output")
    for name, time in [("Night", "01:30"), ("Dawn", "05:55"), ("Dusk", "20:00")]:
        button = page.get_by_role("button", name=name)
        button.click()
        expect(button).to_have_attribute("aria-pressed", "true")
        expect(page.locator("#times [aria-pressed=true]")).to_have_count(1)
        expect(clock).to_have_text(time)
    slider.press("ArrowRight")
    expect(clock).to_have_text("20:05")
    expect(slider).to_have_attribute("aria-valuetext", "20:05, dusk")
    slider.press("Home")
    expect(clock).to_have_text("04:00")
    expect(page.locator("#times [aria-pressed=true]")).to_have_count(0)
    width, height = page.viewport_size["width"], page.viewport_size["height"]
    page.mouse.move(width * .3, height * .55)
    page.mouse.down()
    page.mouse.move(width * .55, height * .55, steps=4)
    page.mouse.up()
    expect(clock).to_have_text("07:00")
    page.locator("#inside").press("Enter")
    expect(page.locator("dialog")).to_be_visible()
    assert page.locator("#room").evaluate("room => room.width * room.height") > 50000
    page.keyboard.press("Escape")
    expect(page.locator("dialog")).not_to_be_visible()
    expect(page.locator("#inside")).to_be_focused()


def motion(page):
    """A second choice turns the clock around where it stands."""
    visit(page, "pinefall")
    page.locator("#night").click()
    page.wait_for_function(f"{HOUR} > 21 && {HOUR} < 25")
    before, after = page.evaluate(f"""() => {{
        const before = {HOUR}; document.querySelector('#dawn').click(); return [before, {HOUR}] }}""")
    assert before == after, "the clock jumps"
    page.wait_for_function(f"{HOUR} < 19 && {HOUR} > 7")
    expect(page.locator("#hour")).to_have_attribute("aria-valuetext", "05:55, dawn")


def average(picture, x, y):
    """The mean color of a small patch, placed in fractions of the picture."""
    w, h = picture.size
    return picture.crop((int(w * x), int(h * y), int(w * (x + .05)), int(h * (y + .04)))).resize((1, 1), Image.BOX).getpixel((0, 0))


def scene(page):
    """Text stays readable at every hour. The windows light the water at night. The sun leaves a path at dusk."""
    slider, pictures = page.locator("#hour"), {}
    for hour in [4, 5.25, 6, 9, 13, 18, 20, 21, 23, 25.5]:
        slider.fill(str(round(hour * 12) / 12))
        page.wait_for_timeout(120)
        contrast_over_art(page)
        pictures[hour] = Image.open(BytesIO(page.locator("canvas").first.screenshot())).convert("RGB")
    lamp, lake = average(pictures[25.5], .77, .76), average(pictures[25.5], .2, .76)
    assert lamp[0] - lamp[2] > lake[0] - lake[2] + 12, ("no light on the water", lamp, lake)
    path, side = average(pictures[20], .52, .70), average(pictures[20], .2, .70)
    assert sum(path) > sum(side) + 90, ("no path under the sun", path, side)
    page.locator("#inside").click()
    page.wait_for_function("document.querySelector('#room').dataset.scene === 'ready'")
    room = Image.open(BytesIO(page.locator("#room").screenshot())).convert("RGB").resize((64, 64))
    assert len(room.getcolors(4096)) > 400, "the room is blank"
    page.keyboard.press("Escape")


def gallery(frame, page):
    frame.locator("#night").click()
    expect(frame.locator("#night")).to_have_attribute("aria-pressed", "true")
