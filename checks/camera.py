"""Pocket 35"""
import re
from playwright.sync_api import expect
from . import PROBE, visit

LANDMARK = "#camera"


def actions(page):
    visit(page, "camera", (1280, 720))
    controls(page)


def controls(page):
    for finish in ["Moss", "Chalk", "Ember"]:
        page.get_by_role("button", name=finish).click()
        expect(page.locator("#finish")).to_have_text(finish)
        expect(page.locator("body")).to_have_attribute("data-finish", finish)
        expect(page.locator(".swatch[aria-pressed=true]")).to_have_count(1)
    page.locator(".action").click()
    expect(page).to_have_url(re.compile("#lens$"))
    controls = page.locator(".settings")
    top = controls.evaluate("el => el.offsetTop")
    for stop in ["5.6", "11", "2.8"]:
        page.locator(f'[data-stop="{stop}"]').click()
        assert controls.evaluate("el => el.offsetTop") == top
        radius = float(page.locator("#iris").get_attribute("r"))
        assert not page.evaluate(PROBE)["findings"]
        assert abs(radius - 63 * 2.8 / float(stop)) < 0.001
    page.locator('a[href="#top"]').click()
    expect(page).to_have_url(re.compile("#top$"))


def motion(page):
    visit(page, 'camera')
    page.locator('[data-stop="11"]').evaluate('button=>button.click()')
    radius = "Number(document.querySelector('#iris').getAttribute('r'))"
    page.wait_for_function(f'{radius}<62 && {radius}>17')
    start, redirected = page.evaluate('''() => {
        const iris = document.querySelector('#iris')
        const start = iris.r.baseVal.value
        document.querySelector('[data-stop="5.6"]').click()
        return [start, iris.r.baseVal.value]
    }''')
    assert abs(start-redirected)<.01
    page.wait_for_function(f'Math.abs({radius}-31.5)<.001')
    expect(page.locator('#blades')).to_have_attribute('transform','rotate(17)')


def gallery(frame, page):
    frame.locator("#moss").click()
    expect(frame.locator("#finish")).to_have_text("Moss")
