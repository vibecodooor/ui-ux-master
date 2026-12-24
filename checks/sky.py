"""Airletter"""
from playwright.sync_api import expect
from . import visit

LANDMARK = "#open"


def actions(page):
    visit(page,"sky",(375,750))
    assert page.evaluate("document.getAnimations().length") == 0
    page.locator("#open").press("Enter")
    message = page.locator("#letter")
    expect(message).to_be_focused()
    message.fill("The light is blue")
    page.keyboard.press("Escape")
    expect(page.locator("#open")).to_be_focused()
    page.locator("#open").press("Enter")
    expect(message).to_have_value("The light is blue")
    page.evaluate("Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject()}})")
    page.locator("#copy").click()
    expect(page.locator("output")).to_contain_text("selected text")
    page.locator("#close").click()


def motion(page):
    visit(page, "sky")
    page.wait_for_function("document.getAnimations().every(a => a.playState === 'finished')", timeout=6500)
    expect(page.locator(".plane")).to_have_css("opacity", "1")
