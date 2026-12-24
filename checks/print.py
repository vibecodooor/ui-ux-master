"""Overprint"""
from io import BytesIO
from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import expect
from . import readable, visit

LANDMARK = "#play"
INKS = ["blue on lilac","burgundy on pink","pine on butter yellow"]


def actions(page):
    visit(page,"print",(375,750))
    for label in INKS:
        page.locator("main button").click()
        expect(page.locator("#color")).to_contain_text(label)
    # The front page shows the first screen in frames of these sizes. Every control must fit.
    for size in [(358,752), (720,800)]:
        page.set_viewport_size(dict(width=size[0], height=size[1]))
        for control in ["#play", "#pull", "main button"]:
            box = page.locator(control).bounding_box()
            assert box["y"] + box["height"] <= size[1] - 8, (control, size, box)


def motion(page):
    visit(page,'print')
    page.locator('#play').click()
    expect(page.locator('output')).to_have_text('100%')
    page.emulate_media(reduced_motion='no-preference')
    page.locator('#play').click()
    page.wait_for_function("parseFloat(document.querySelector('#pull').value)<98")
    page.wait_for_function("parseFloat(document.querySelector('#pull').value)>3")
    page.locator('#play').click(delay=90)  # As long as a finger rests on it.
    expect(page.locator('#play')).to_have_text('Finish')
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
    box = page.locator('.stage').bounding_box()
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


def look(page, x, y, reach=2):
    """The pixels around one point of the sheet."""
    picture = Image.open(BytesIO(page.screenshot())).convert("RGB")
    x, y = page.evaluate(f"onScreen({x}, {y})")
    return picture.crop([round(x) - reach, round(y) - reach, round(x) + reach + 1, round(y) + reach + 1])


def swatches(page):
    """Three spots of the print: first ink, both inks, second ink."""
    return [look(page, *spot).resize((1, 1), Image.BOX).getpixel((0, 0)) for spot in [(.12, -.53), (-.12, -.40), (-.12, -.53)]]


def squeegee(page):
    """The near end of the squeegee, as a point of the table."""
    return page.evaluate("(({ tip, hold }) => [tip[0] - .68 * hold[1], tip[1] - .68 * hold[4]])(tool())")


def scene(page):
    """Two inks make a third color, for every pair, and the text stays readable in every state."""
    for label in INKS:
        page.locator("main button").click()
        expect(page.locator("#color")).to_contain_text(label)
        for key in ["Home", "End"]:
            page.locator("#pull").press(key)
            page.wait_for_timeout(200)
            readable(page, whole=False)
            colors = swatches(page)
            apart = [max(abs(a - b) for a, b in zip(colors[i], colors[j])) for i, j in [(0, 1), (1, 2), (0, 2)]]
            if key == "End":
                assert min(apart) > 45, (label, colors)
            else: # Before the pull there is one ink, and bare paper beside it.
                first, both = [[channel / max(color) for channel in color] for color in colors[:2]]
                assert max(abs(a - b) for a, b in zip(first, both)) < .06 and min(colors[2]) > 185, (label, colors)
    for size in [(390, 700), (900, 600)]:
        page.set_viewport_size(dict(width=size[0], height=size[1]))
        page.locator("#pull").press("End")
        page.wait_for_timeout(200)
        # After the last stroke the squeegee lies at the back of the table, inside the picture.
        rest = squeegee(page)
        x, y = page.evaluate("spot => onScreen(...spot)", rest)
        assert 0 < x < size[0] and 0 < y < size[1], (size, x, y)
        lying = look(page, *rest)
        for part in [.25, .8, .5]:
            page.evaluate("part => pose(part)", part)
            page.wait_for_timeout(200)
            readable(page, whole=False)
        assert ImageStat.Stat(ImageChops.difference(lying, look(page, *rest))).mean != [0, 0, 0], size
        # Wet ink mirrors the window. Dry ink does not.
        bright = []
        for wet in [1, 0]:
            page.evaluate("wet => { pose(1, 0, 1); coat.wet.fill(wet); draw() }", wet)
            page.wait_for_timeout(200)
            bright.append(look(page, .05, .02, size[0] // 12).convert("L").getextrema()[1])
        assert bright[0] > bright[1] + 30, (size, bright)
