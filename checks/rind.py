"""Rind"""
from io import BytesIO
from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import expect
from . import readable, visit

LANDMARK = "#product"


def actions(page):
    visit(page, "rind", (1280, 720))
    controls(page)
    for name in ["Key lime", "Blood orange", "Ruby grapefruit"]:
        choice = page.locator(".shelf button", has_text=name)
        choice.click()
        expect(page.locator("h1")).to_have_text(name)
        expect(choice).to_have_attribute("aria-pressed", "true")
        expect(page.locator(".shelf [aria-pressed=true]")).to_have_count(1)
    can = page.locator("#product")
    before = int(can.get_attribute("aria-valuenow"))
    can.press("ArrowRight")
    expect(can).to_have_attribute("aria-valuenow", str((before + 15) % 360))
    can.press("Home")
    expect(can).to_have_attribute("aria-valuenow", "0")
    framed(page)


def framed(page):
    """The gallery shows the first screen in a frame. No control may touch its lower edge."""
    for size in [(358, 752), (720, 800)]:
        page.set_viewport_size(dict(width=size[0], height=size[1]))
        page.evaluate("scrollTo(0, 0)")
        for control in ["#facts", "#prev", "#next", "#product"]:
            box = page.locator(control).bounding_box()
            assert box["y"] + box["height"] <= size[1] - 8, (control, box, size)


def controls(page):
    for arrow, name in [("#next","Key lime"), ("#next","Ruby grapefruit"),
                        ("#next","Blood orange"), ("#prev","Ruby grapefruit")]:
        page.locator(arrow).click()
        expect(page.locator("h1")).to_have_text(name)
        expect(page.locator("#name")).to_have_text(name.upper())
        page.locator("#facts").click()
        expect(page.locator("dialog h2")).to_have_text(name)
        expect(page.locator("#ingredients")).to_contain_text(name.split()[-1])
        page.locator(".close").click()
        expect(page.locator("dialog")).not_to_be_visible()


def drag(page, by, steps=6, pause=0):
    box = page.locator("#product").bounding_box()
    x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    page.mouse.move(x, y)
    page.mouse.down()
    for i in range(steps):
        page.mouse.move(x + by * (i + 1) / steps, y)
        page.wait_for_timeout(pause)
    page.mouse.up()


def motion(page):
    visit(page, "rind")
    turned = page.locator("#product")
    drag(page, -150)
    expect(page.locator("h1")).to_have_text("Key lime")
    page.locator("#next").click()
    expect(page.locator("h1")).to_have_text("Ruby grapefruit")
    # A slow drag only turns the can, and reduced motion stops it where it is.
    drag(page, 90, 6, 90)
    expect(page.locator("h1")).to_have_text("Ruby grapefruit")
    page.emulate_media(reduced_motion="reduce")
    page.wait_for_timeout(60)
    angle = turned.get_attribute("aria-valuenow")
    page.wait_for_timeout(120)
    assert turned.get_attribute("aria-valuenow") == angle
    page.locator("#prev").click()
    expect(page.locator("h1")).to_have_text("Key lime")
    assert not page.evaluate("document.getAnimations().length")


def picture(page):
    return Image.open(BytesIO(page.locator("#product").screenshot())).convert("RGB")


def scene(page):
    """Each flavor has its own set, the can turns with its print, and the text stays readable."""
    sets = []
    for name in ["Key lime", "Ruby grapefruit", "Blood orange"]:
        page.locator("#next").click()
        expect(page.locator("h1")).to_have_text(name)
        page.wait_for_timeout(200)
        readable(page, whole=False)
        sets.append(picture(page).getpixel((12, 40)))
    assert all(max(abs(a - b) for a, b in zip(sets[i], sets[i - 1])) > 60 for i in range(3)), sets
    front = picture(page)
    for _ in range(4):
        page.locator("#product").press("ArrowRight")
    turned = picture(page)
    middle = (front.width // 2 - 40, front.height // 3, front.width // 2 + 40, front.height * 2 // 3)
    change = ImageStat.Stat(ImageChops.difference(front.crop(middle), turned.crop(middle))).mean
    assert max(change) > 8, change
    edge = (40, 40, 100, front.height // 3)
    assert max(ImageStat.Stat(ImageChops.difference(front.crop(edge), turned.crop(edge))).mean) < 2


def gallery(frame, page):
    frame.locator("#next").click()
    expect(frame.locator("h1")).to_have_text("Key lime")
