"""Field notes"""
from playwright.sync_api import expect
from . import visit

LANDMARK = "#note"


def actions(page):
    visit(page,"duo",(900,640))
    page.get_by_text("Oxeye daisy").click()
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
    page.get_by_text("Lavender").click()
    expect(note).to_have_value("")
    page.locator("#back").click()
    page.get_by_text("Oxeye daisy").click()
    expect(note).to_have_value("A new field note")
    page.get_by_text("Save note").click()
    expect(page.get_by_role("status")).to_have_text("Saved")


def gallery(frame, page):
    note = frame.locator("#note")
    note.fill("Draft")
    page.get_by_label("Preview width").select_option("390")
    expect(frame.locator("#back")).to_be_visible()
    page.get_by_label("Preview width").select_option("900")
    expect(frame.locator("nav")).to_be_visible()
    expect(note).to_have_value("Draft")
