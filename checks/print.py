"""Overprint"""
from io import BytesIO
from PIL import Image
from playwright.sync_api import expect
from . import contrast_over_art, visit

LANDMARK = "#play"
INKS = ["blue on lilac","burgundy on pink","pine on butter yellow"]


def actions(page):
    visit(page,"print",(375,750))
    for label in INKS:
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
    # The squeegee follows the hand and stops where it is let go.
    page.locator('#pull').press('Home')
    page.wait_for_timeout(900)
    box = page.locator('figure').bounding_box()
    y = box['y'] + box['height'] / 2
    page.mouse.move(box['x'] + box['width'] * .15, y)
    page.mouse.down()
    page.mouse.move(box['x'] + box['width'] * .6, y, steps=8)
    page.wait_for_function("parseFloat(document.querySelector('#pull').value)>45")
    page.mouse.up()
    held = page.locator('#pull').input_value()
    assert 45 < float(held) < 75, held
    page.wait_for_timeout(100)
    assert page.locator('#pull').input_value() == held


def swatches(page):
    """The color bar on the sheet: first ink, both inks, second ink."""
    picture = Image.open(BytesIO(page.screenshot())).convert("RGB")
    spots = page.evaluate("[[-.39,-.55], [-.305,-.55], [-.225,-.55]].map(spot => onScreen(...spot))")
    return [picture.crop([round(x) - 2, round(y) - 2, round(x) + 3, round(y) + 3]).resize((1, 1), Image.BOX).getpixel((0, 0)) for x, y in spots]


def scene(page):
    """Two inks make a third color, for every pair, and the text stays readable in every state."""
    for label in INKS:
        page.locator("main button").click()
        expect(page.locator("#color")).to_contain_text(label)
        for key in ["Home", "End"]:
            page.locator("#pull").press(key)
            page.wait_for_timeout(200)
            contrast_over_art(page)
            colors = swatches(page)
            apart = [max(abs(a - b) for a, b in zip(colors[i], colors[j])) for i, j in [(0, 1), (1, 2), (0, 2)]]
            if key == "End":
                assert min(apart) > 45, (label, colors)
            else: # Before the pull there is one ink, partly in the shadow of the squeegee, and bare paper beside it.
                first, both = [[channel / max(color) for channel in color] for color in colors[:2]]
                assert max(abs(a - b) for a, b in zip(first, both)) < .06 and min(colors[2]) > 185, (label, colors)
