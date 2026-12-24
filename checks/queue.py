"""Proof"""
from playwright.sync_api import expect
from . import contrast_over_art, visit

LANDMARK = ".job"


def actions(page):
    visit(page,"queue",(1024,700))
    page.get_by_role("button",name="In review",exact=True).click()
    page.get_by_role("button",name="Approve After Hours").click()
    expect(page.get_by_role("button",name="Approve The Lake Loop")).to_be_focused()
    page.get_by_role("button",name="Approved",exact=True).click()
    page.get_by_role("button",name="Undo approval for After Hours").click()
    page.locator("input").fill("no-such-job")
    page.locator("#reset").click()
    expect(page.locator(".job:visible")).to_have_count(4)
    expect(page.locator("input")).to_be_focused()
    first, second = page.get_by_role("button", name="After Hours Poster"), page.get_by_role("button", name="The Lake Loop Trail map")
    first.focus()
    expect(first).to_have_attribute("aria-current", "true")
    page.keyboard.press("ArrowDown")
    expect(second).to_be_focused()
    expect(second).to_have_attribute("aria-current", "true")
    page.get_by_role("button", name="Approve The Lake Loop").focus()
    page.keyboard.press("Enter")
    expect(page.locator("output")).to_have_text("The Lake Loop approved.")
    page.keyboard.press("Enter")
    expect(page.get_by_role("button", name="Approve The Lake Loop")).to_be_focused()
    page.keyboard.press("ArrowUp")
    expect(page.get_by_role("button", name="Approve After Hours")).to_be_focused()
    page.locator("input").fill("no-such-job")
    expect(page.locator("#loupe")).to_be_hidden()
    page.locator("#reset").click()


def scene(page):
    """The table follows the list, a stamp comes and goes with the approval, and the loupe moves by hand and by key."""
    picture, loupe = page.locator("canvas").first, page.locator("#loupe")
    plain = picture.screenshot()
    page.get_by_role("button", name="Approve After Hours").click()
    page.wait_for_timeout(300)
    assert picture.screenshot() != plain
    page.get_by_role("button", name="Undo approval for After Hours").click()
    page.wait_for_timeout(300)
    assert picture.screenshot() == plain
    page.get_by_role("button", name="Field notes Booklet").click()
    page.wait_for_timeout(300)
    assert picture.screenshot() != plain
    contrast_over_art(page)
    before = loupe.bounding_box()
    page.mouse.move(before["x"] + before["width"] / 2, before["y"] + before["height"] / 2)
    page.mouse.down()
    page.mouse.move(before["x"] - 20, before["y"] + 30, steps=4)
    page.mouse.up()
    dragged = loupe.bounding_box()
    assert dragged["x"] < before["x"] - 20
    loupe.focus()
    page.keyboard.press("Shift+ArrowRight")
    assert loupe.bounding_box()["x"] > dragged["x"]
    page.keyboard.press("Enter")
    page.wait_for_timeout(300)


def motion(page):
    """An approval settles in under 300 ms, and an undo in the middle of it wins."""
    visit(page, "queue", (1024, 700))
    page.wait_for_selector("[data-scene=ready]")
    page.wait_for_timeout(300)
    page.get_by_role("button", name="Approve After Hours").click()
    page.get_by_role("button", name="Undo approval for After Hours").click()
    page.wait_for_function("jobs[0].now.stamp === 0 && !frame")
    took = page.evaluate("""() => new Promise(done => { const from = performance.now(); jobs[1].pick.click()
      const look = () => frame ? setTimeout(look, 4) : done(performance.now() - from); look() })""")
    assert took < 300, took
