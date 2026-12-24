"""Measure the background beneath Pinefall's description while the clock really runs. Name a width to check only that one."""
from io import BytesIO
from pathlib import Path
import re
import sys
from PIL import Image
from playwright.sync_api import sync_playwright


def luminance(rgb):
    total = 0
    for channel, weight in zip(rgb, [.2126, .7152, .0722]):
        value = channel / 255
        total += weight * (value / 12.92 if value < .04045 else ((value + .055) / 1.055) ** 2.4)
    return total


def check(page):
    page.goto((Path(__file__).resolve().parents[1] / 'ui-ux-master/assets/pinefall.html').as_uri())
    page.evaluate('document.fonts.ready')
    page.wait_for_function("document.querySelector('[data-scene=ready]') || !document.createElement('canvas').getContext('webgl2')")
    page.add_style_tag(content='header,main{visibility:hidden}')
    boxes = page.locator('main p').evaluate("""el=>{
        const r=document.createRange()
        r.selectNodeContents(el)
        return [...r.getClientRects()].map(b=>[b.left,b.top,b.right,b.bottom])
    }""")
    for mode in ['night','dawn','dusk']:
        page.locator('#'+mode).click()
        color = page.locator('main p').evaluate('el=>getComputedStyle(el).color')
        ink = luminance(map(int,re.findall('[0-9]+',color)))
        results = []
        for delay in [50,120,130,220,350,450,600,900]:
            page.wait_for_timeout(delay)
            image = Image.open(BytesIO(page.screenshot(full_page=True)))
            def ratio(rgb):
                sky = luminance(rgb)
                return (max(sky,ink)+.05)/(min(sky,ink)+.05)
            results.append(min(ratio(rgb) for box in boxes for rgb in image.crop(box).get_flattened_data()))
        print(page.viewport_size['width'], mode, round(min(results),2))
        assert min(results) >= 4.5, results


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for w,h in [(1280,720),(390,844),(320,640)]:
        if sys.argv[1:] and str(w) not in sys.argv[1:]:
            continue
        page = browser.new_page(viewport=dict(width=w,height=h),offline=True)
        check(page)
        page.close()
    browser.close()
