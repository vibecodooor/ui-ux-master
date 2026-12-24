"""Westward"""
from playwright.sync_api import expect
from . import PROBE, visit

LANDMARK = "figure"


def actions(page):
    visit(page,"app",(390,844))
    button = page.locator("button")
    page.keyboard.press("Alt+Tab" if page.context.browser.browser_type.name == "webkit" else "Tab")
    expect(button).to_be_focused()
    assert button.evaluate("el=>parseFloat(getComputedStyle(el).outlineWidth)>=2")
    page.keyboard.press("Space")
    expect(button).to_have_attribute("aria-pressed","true")
    button.click()
    expect(button).to_have_text("Save hike")
    assert not page.evaluate(PROBE)["findings"]
