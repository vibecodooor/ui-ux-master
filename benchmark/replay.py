"""Open the six published pages, do the task on each and measure the layout."""
import json
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

HERE = Path(__file__).resolve().parent
PROBE = (HERE.parent / "ui-ux-master/scripts/inspect.js").read_text()
RENDERED = """() => {
  const type = new Set(), gaps = new Set(), sides = ['Top', 'Right', 'Bottom', 'Left']
  for (const el of document.querySelectorAll('body *')) {
    const box = el.getBoundingClientRect(), art = el.ownerSVGElement, style = getComputedStyle(el)
    if (box.width <= 1 || !box.height || style.visibility === 'hidden' || (art && el.tagName !== 'text')) continue
    const grid = art ? el.getScreenCTM().a : 1, round = px => Math.round(Math.abs(parseFloat(px)) * 10) / 10
    if ([...el.childNodes].some(node => node.nodeType === 3 && node.textContent.trim())) type.add(round(parseFloat(style.fontSize) * grid))
    for (const key of [...sides.map(s => 'padding' + s), ...sides.map(s => 'margin' + s), 'rowGap', 'columnGap'])
      if (round(style[key]) > 0) gaps.add(round(style[key]))
  }
  return { gaps: gaps.size, 'text sizes': type.size }
}"""
SIZES = {390: 844, 1280: 720}
CLOCK = "2027-04-17T08:30:00"  # Both tide apps then show 2 h 15 min left on the island.


def press(page, name):
    control = page.get_by_role("radio", name=name).or_(page.get_by_role("button", name=name)).first
    control.scroll_into_view_if_needed()
    box = control.bounding_box()
    page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)


def fan(page):
    """Each speed must change what the page says about the fan."""
    seen = set()
    for speed in "123":
        press(page, re.compile(rf"(^|\D){speed}(\D|$)"))
        page.wait_for_timeout(900)
        seen.add(page.locator("body").inner_text())
    assert len(seen) == 3, "the three speeds read alike"


def bakery(page):
    """Mark an order ready, take it back, then start the next bake."""
    ready = page.locator("body")
    expect(ready).to_contain_text("1 of 12 ready")
    page.get_by_role("button", name=re.compile("Mark ready.*Marek|Mark ready.*Ines")).click()
    expect(ready).to_contain_text("2 of 12 ready")
    page.wait_for_timeout(600)
    page.get_by_role("button", name=re.compile("Undo ready.*Marek|Move back.*Ines")).click()
    expect(ready).to_contain_text("1 of 12 ready")
    page.wait_for_timeout(600)
    page.get_by_role("button", name=re.compile("Put in the oven: 28|^Start baking$")).click()
    expect(page.get_by_role("button", name=re.compile("Take out.*croissants")).first).to_be_visible()


def tide(page):
    """A slower walk must give you less time on the island."""
    def leave():
        return re.search(r"Leave the island by\s*(\d\d:\d\d)", page.locator("body").inner_text())[1]
    before = leave()
    for _ in range(3):
        page.get_by_role("button", name=re.compile("5 minutes longer|More walking time")).click()
    page.wait_for_timeout(500)
    assert leave() < before, f"still {before} after a slower walk"


def visit(task, side, out):
    row = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height in SIZES.items():
            page = browser.new_page(viewport=dict(width=width, height=height), offline=True, reduced_motion="reduce")
            page.set_default_timeout(3000)
            page.clock.install(time=CLOCK)
            page.goto((HERE / task.__name__ / f"{side}.html").as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(600)
            page.screenshot(path=out / f"{task.__name__}-{side}-{width}.png")
            report = page.evaluate(PROBE)
            measured = page.evaluate(RENDERED)
            try:
                task(page)
                done = "done"
            except Exception as error:
                done = str(error).splitlines()[0]
            row[str(width)] = dict(task=done, **measured, flags=Counter(f["issue"] for f in report["findings"]))
        browser.close()
    return row


def replay(out):
    out.mkdir(parents=True)
    pages = [(task, side) for task in (fan, bakery, tide) for side in ("without", "with")]
    with ProcessPoolExecutor(3) as pool:
        rows = pool.map(visit, *zip(*pages), [out] * len(pages))
        results = {f"{task.__name__} {side}": row for (task, side), row in zip(pages, rows)}
    (out / "results.json").write_text(json.dumps(results, indent=1) + "\n")
    for name, row in results.items():
        print(name, json.dumps(row))
    return all(row[str(width)]["task"] == "done" for row in results.values() for width in SIZES)


if __name__ == "__main__":
    sys.exit(not replay(Path(sys.argv[1])))
