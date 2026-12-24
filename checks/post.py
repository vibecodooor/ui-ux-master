"""After Hours"""
from io import BytesIO
from PIL import Image, ImageStat
from playwright.sync_api import expect
from . import contrast_over_art, visit

LANDMARK = "#disc"


def actions(page):
    visit(page, "post", (1080, 1350))
    expect(page.locator(LANDMARK)).to_be_attached()
    assert page.locator("body > svg").bounding_box() == dict(x=0, y=0, width=1080, height=1350)
    expect(page.locator("body")).to_have_attribute("data-scene", "ready")
    painted = page.locator(LANDMARK).evaluate("el => new Set(el.getContext('2d').getImageData(0, 0, el.width, el.height).data).size")
    assert painted > 100, "without WebGL the poster is painted"
    contrast_over_art(page)


def glow(page, x, y):
    """Brightness of a small patch of the record, in poster units."""
    at = page.locator("body > svg").bounding_box()
    scale = at["width"] / 1080
    patch = page.screenshot(clip=dict(x=at["x"] + (x - 20) * scale, y=at["y"] + (y - 20) * scale, width=40 * scale, height=40 * scale))
    return ImageStat.Stat(Image.open(BytesIO(patch)).convert("RGB")).mean[0]


def scene(page):
    """The lamp follows the pointer, the grooves answer it, and it finds its way home."""
    page.set_viewport_size(dict(width=540, height=700))
    page.mouse.move(0, 690)
    page.wait_for_timeout(300)
    lower_left, below = (330, 840), (600, 850)
    assert glow(page, *lower_left) > 3 * glow(page, *below)
    page.mouse.move(500, 200)
    page.wait_for_timeout(300)
    assert glow(page, *below) > 3 * glow(page, *lower_left)
    contrast_over_art(page)
    page.mouse.move(0, 690)
    page.wait_for_timeout(300)
    assert glow(page, *lower_left) > 3 * glow(page, *below)
    page.locator("canvas").evaluate("el => (window.lens = el.getContext('webgl2').getExtension('WEBGL_lose_context')).loseContext()")
    page.wait_for_function("!document.querySelector('#disc').getContext('webgl2')")
    page.evaluate("lens.restoreContext()")
    page.wait_for_function("document.querySelector('#disc').getContext('webgl2')?.isContextLost() === false")
    assert glow(page, *lower_left) > 3 * glow(page, *below), "the poster survives a lost context"
