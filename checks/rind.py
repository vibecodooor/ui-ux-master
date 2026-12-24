"""Rind"""
from playwright.sync_api import expect
from . import visit

LANDMARK = "#product"


def actions(page):
    visit(page, "rind", (1280, 720))
    controls(page)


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


def motion(page):
    visit(page,'rind')
    page.mouse.move(510,330)
    page.mouse.down()
    page.mouse.move(360,330,steps=6)
    page.mouse.up()
    expect(page.locator('h1')).to_have_text('Key lime')
    assert page.locator('#can').evaluate('el=>el.getAnimations().length===1')
    page.locator('#next').click()
    expect(page.locator('h1')).to_have_text('Ruby grapefruit')
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_function('document.getAnimations().length===0')
    page.locator('#prev').click()
    assert not page.evaluate('document.getAnimations().length')


def gallery(frame, page):
    frame.locator("#next").click()
    expect(frame.locator("h1")).to_have_text("Key lime")
