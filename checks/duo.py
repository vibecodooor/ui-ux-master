"""Field notes"""
from playwright.sync_api import expect
from . import readable, visit

LANDMARK = "#note"


def actions(page):
    visit(page,"duo",(900,640))
    page.get_by_text("Agate").click()
    note = page.locator("textarea")
    note.fill("A new field note")
    note.evaluate("el=>el.setSelectionRange(5,5)")
    for width in [460,640,900,679,680,320]:
        page.set_viewport_size({"width":width,"height":640})
        expect(note).to_be_visible()
        expect(note).to_be_focused()
        assert note.evaluate("el=>el.selectionStart") == 5
        expect(note).to_have_value("A new field note")
    page.locator("#back").click()
    page.get_by_text("Amethyst").click()
    expect(note).to_have_value("")
    page.locator("#back").click()
    page.get_by_text("Agate").click()
    expect(note).to_have_value("A new field note")
    page.get_by_text("Save note").click()
    expect(page.get_by_role("status")).to_have_text("Saved")
    turn = page.get_by_role("slider", name="Turn")
    before = int(turn.input_value())
    turn.focus()
    page.keyboard.press("ArrowRight")
    assert int(turn.input_value()) == before + 1
    expect(page.locator("#angle")).to_have_text(f"{before + 1}°")


def scene(page):
    """Dragging turns the stone, the list keeps that view, and folding keeps the stone and the draft."""
    stage, turn = page.locator("#stage"), page.get_by_role("slider", name="Turn")
    page.locator("#note").fill("Turned by hand")
    picture, thumb = page.locator("canvas").first, page.locator("nav button canvas").first
    before, small, angle = picture.screenshot(), thumb.screenshot(), turn.input_value()
    box = stage.bounding_box()
    page.mouse.move(box["x"] + box["width"] * .5, box["y"] + 40)
    page.mouse.down()
    page.mouse.move(box["x"] + box["width"] * .5 + 90, box["y"] + 40, steps=4)
    page.mouse.up()
    assert turn.input_value() != angle
    page.wait_for_timeout(1500)
    assert picture.screenshot() != before
    assert thumb.screenshot() != small
    turned = turn.input_value()
    page.set_viewport_size(dict(width=390, height=600))
    expect(page.locator("#back")).to_be_visible()
    assert turn.input_value() == turned
    expect(page.locator("#note")).to_have_value("Turned by hand")
    page.wait_for_timeout(300)
    readable(page, whole=False)
    page.set_viewport_size(dict(width=900, height=600))
    for name in ["Agate", "Amethyst"]:
        page.locator("nav button", has_text=name).click()
        page.wait_for_timeout(300)
        readable(page, whole=False)


def gallery(frame, page):
    note = frame.locator("#note")
    note.fill("Draft")
    page.get_by_label("Preview width").select_option("390")
    expect(frame.locator("#back")).to_be_visible()
    page.get_by_label("Preview width").select_option("900")
    expect(frame.locator("nav")).to_be_visible()
    expect(note).to_have_value("Draft")
