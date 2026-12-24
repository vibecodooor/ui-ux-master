"""Pinefall"""
from playwright.sync_api import expect
from . import visit

LANDMARK = "#times"


def actions(page):
    visit(page, "pinefall", (1280, 720))
    controls(page)


def controls(page):
    for index, name in [(2, "Night"), (0, "Dawn"), (1, "Dusk")]:
        button = page.get_by_role("button", name=name)
        button.click()
        expect(button).to_have_attribute("aria-pressed", "true")
        expect(page.locator("canvas").nth(index)).to_have_class("active")
        page.wait_for_function("document.querySelector('canvas.active').width > 0")
    page.locator("#inside").click()
    expect(page.locator("dialog")).to_be_visible()
    page.keyboard.press("Escape")
    expect(page.locator("dialog")).not_to_be_visible()


def motion(page):
    visit(page,'pinefall')
    page.locator('#night').click()
    alpha = "Number(getComputedStyle(document.querySelectorAll('canvas')[2]).opacity)"
    page.wait_for_function(f'{alpha}>.05 && {alpha}<.9')
    page.locator('#dawn').click()
    page.wait_for_function(f'{alpha}===0')


def gallery(frame, page):
    frame.locator("#night").click()
    expect(frame.locator("#night")).to_have_attribute("aria-pressed", "true")
