"""Westward"""
import re
from playwright.sync_api import expect
from . import PROBE, contrast_over_art, visit

LANDMARK = "figure"


def tab(page):
    page.keyboard.press("Alt+Tab" if page.context.browser.browser_type.name == "webkit" else "Tab")


def ready(page):
    expect(page.locator("#shade")).to_have_attribute("d", re.compile("M"))


def actions(page):
    visit(page, "app", (390, 844))
    ready(page)
    stage, trail, button = page.locator(".stage"), page.get_by_role("slider", name="Place on the trail"), page.locator("button")

    # Turn the map with the arrow keys and with a finger or mouse.
    tab(page)
    expect(stage).to_be_focused()
    assert stage.evaluate("el=>parseFloat(getComputedStyle(el).outlineWidth)>=2")
    before = stage.get_attribute("aria-valuenow")
    page.keyboard.press("ArrowRight")
    expect(stage).not_to_have_attribute("aria-valuenow", before)
    page.keyboard.press("ArrowLeft")
    expect(stage).to_have_attribute("aria-valuenow", before)
    box = stage.bounding_box()
    page.mouse.move(box["x"] + 200, box["y"] + 150)
    page.mouse.down()
    page.mouse.move(box["x"] + 280, box["y"] + 150)
    page.mouse.up()
    expect(stage).not_to_have_attribute("aria-valuenow", before)

    # Walk the trail. Distance, height, time left and the spoken value agree at every known reading.
    tab(page)
    expect(trail).to_be_focused()
    assert page.locator("figure").evaluate("el=>parseFloat(getComputedStyle(el).outlineWidth)>=2")
    for key, km, height, left in [("Home", "0.0 km", "980 m", "2h 40m"), ("End", "8.4 km", "980 m", "0m")]:
        page.keyboard.press(key)
        for place, value in [("#km", km), ("#m", height), ("#left", left)]:
            expect(page.locator(place)).to_have_text(value)
    clock = 0
    for km, height in page.evaluate("LAND.HIKE"):
        trail.fill(f"{km:g}")
        expect(page.locator("#m")).to_have_text(f"{int(height + .5):,} m")
        expect(trail).to_have_attribute("aria-valuetext", re.compile(rf"^{km:.1f} km, {int(height + .5):,} m, .*left, \d\d:\d\d, in the (sun|shade)$"))
        hours, minutes = map(int, re.search(r"(\d\d):(\d\d),", trail.get_attribute("aria-valuetext")).groups())
        assert hours * 60 + minutes > clock, (km, hours, minutes)
        clock = hours * 60 + minutes
    box = page.locator("figure").bounding_box()
    page.mouse.move(box["x"] + 20, box["y"] + 40)
    page.mouse.down()
    page.mouse.move(box["x"] + box["width"] * 5.2 / 8.4, box["y"] + 40, steps=4)
    page.mouse.up()
    expect(page.locator("#km")).to_have_text("5.2 km")
    expect(page.locator("#m")).to_have_text("1,400 m")

    # Save and take it back.
    tab(page)
    expect(button).to_be_focused()
    assert button.evaluate("el=>parseFloat(getComputedStyle(el).outlineWidth)>=2")
    page.keyboard.press("Space")
    expect(button).to_have_attribute("aria-pressed", "true")
    expect(button).to_have_text("Saved ✓")
    assert not page.evaluate(PROBE)["findings"]
    button.click()
    expect(button).to_have_attribute("aria-pressed", "false")
    expect(button).to_have_text("Save hike")
    assert not page.evaluate(PROBE)["findings"]


def motion(page):
    """The opening walk yields to the hand, and everything comes to rest."""
    visit(page, "app", (390, 844))
    ready(page)
    page.get_by_role("slider", name="Place on the trail").fill("2")
    expect(page.locator("#km")).to_have_text("2.0 km")
    page.wait_for_function("Math.abs(parseFloat(document.querySelector('#here').style.left) - 200 / 8.4) < .01")


def scene(page):
    """The ground carries the trail at its true height, the loop has its true length, and the text stays readable in any light."""
    ground = page.evaluate("""() => { let miss = 0, length = 0, last = LAND.spot(0)
      for (let s = 0; s <= 8.4; s += .02) miss = Math.max(miss, Math.abs(LAND.at(...LAND.spot(s)) - LAND.height(s)))
      for (let i = 1; i <= 1680; i++) { const p = LAND.spot(i / 200); length += Math.hypot(p[0] - last[0], p[1] - last[1]); last = p }
      return { miss, length } }""")
    assert ground["miss"] < 1, ground
    assert abs(ground["length"] - 8.4) < .01, ground
    for width, height in [(390, 844), (1024, 700)]:
        page.set_viewport_size(dict(width=width, height=height))
        for place, turn, near in [(0, 0, 0), (4, 3.1, 1), (8.4, 2.2, 0)]:
            page.evaluate("([s, turn, near]) => pose(s, turn, near)", [place, turn, near])
            page.wait_for_timeout(100)
            contrast_over_art(page)
