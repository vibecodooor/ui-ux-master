"""Overprint"""
from playwright.sync_api import expect
from . import visit

LANDMARK = "#play"


def actions(page):
    visit(page,"print",(375,750))
    for label in ["blue on lilac","burgundy on pink","pine on butter yellow"]:
        page.locator("main button").click()
        expect(page.locator("#color")).to_contain_text(label)


def motion(page):
    visit(page,'print')
    page.locator('#play').click()
    expect(page.locator('output')).to_have_text('100%')
    page.emulate_media(reduced_motion='no-preference')
    page.locator('#play').click()
    page.wait_for_function("parseFloat(document.querySelector('#pull').value)<98")
    page.wait_for_function("parseFloat(document.querySelector('#pull').value)>3")
    page.locator('#play').click()
    paused=page.locator('#pull').input_value()
    page.wait_for_timeout(100)
    assert page.locator('#pull').input_value()==paused
    page.locator('#pull').press('Home')
    expect(page.locator('output')).to_have_text('0%')
    page.locator('#pull').press('End')
    expect(page.locator('output')).to_have_text('100%')
