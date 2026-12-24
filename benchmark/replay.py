"""Open the six published pages, do the task on each, try every choice and measure the layout."""
import json
import re
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from playwright.sync_api import expect, sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ui-ux-master/scripts"))
from audit import PROBE, try_states
RENDERED = """() => {
  const type = new Set(), gaps = new Set(), sides = ['top', 'right', 'bottom', 'left']
  for (const el of document.querySelectorAll('body *')) {
    const box = el.getBoundingClientRect(), art = el.ownerSVGElement, style = getComputedStyle(el), written = el.computedStyleMap()
    if (box.width <= 1 || !box.height || style.visibility === 'hidden' || (art && el.tagName !== 'text')) continue
    const grid = art ? el.getScreenCTM().a : 1, round = px => Math.round(Math.abs(parseFloat(px)) * 10) / 10
    if ([...el.childNodes].some(node => node.nodeType === 3 && node.textContent.trim())) type.add(round(parseFloat(style.fontSize) * grid))
    // An automatic margin is leftover room, not a chosen gap.
    for (const key of [...sides.map(s => 'padding-' + s), ...sides.map(s => 'margin-' + s), 'row-gap', 'column-gap'])
      if (String(written.get(key)) !== 'auto' && round(style.getPropertyValue(key)) > 0) gaps.add(round(style.getPropertyValue(key)))
  }
  return { gaps: gaps.size, 'text sizes': type.size }
}"""
SIZES = {390: 844, 1280: 720}
PATIENCE = 30  # Seconds. A machine without a graphics chip needs several to draw one picture.
CLOCK = "2027-04-17T08:30:00"  # One tide app reads the clock. At this time both say it is safe to walk.


def press(page, name):
    control = page.get_by_role("radio", name=name).or_(page.get_by_role("button", name=name)).first
    control.scroll_into_view_if_needed()
    box = control.bounding_box()
    page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)


def wait_for(page, true, problem):
    end = time.monotonic() + PATIENCE
    while not true():
        assert time.monotonic() < end, problem
        page.wait_for_timeout(100)


def fan(page):
    """Each speed must change what the page says about the fan."""
    text, seen = page.locator("body").inner_text, set()
    for speed in "123":
        press(page, re.compile(rf"(^|\D){speed}(\D|$)"))
        page.wait_for_timeout(900)
        wait_for(page, lambda: text() not in seen, "the three speeds read alike")
        seen.add(text())


def bakery(page):
    """Mark an order ready, take it back, then start the next bake."""
    ready = page.get_by_role("button", name=re.compile("^Undo ?, |^Move back"))
    before = ready.count()
    page.get_by_role("button", name=re.compile("^Mark ready ?, Bram$|Mark ready.*Ines")).click()
    expect(ready).to_have_count(before + 1)
    page.wait_for_timeout(600)
    page.get_by_role("button", name=re.compile("^Undo ?, Bram$|Move back.*Ines")).click()
    expect(ready).to_have_count(before)
    page.wait_for_timeout(600)
    baking = page.get_by_role("button", name=re.compile("^Take out"))
    before = baking.count()
    page.get_by_role("button", name=re.compile("^Put in the oven$|^Start baking$")).click()
    expect(baking).to_have_count(before + 1)


def tide(page):
    """A slower walk must give you less time on the island."""
    def leave():
        hour, minute, half = re.search(r"Leave the island by\s*(\d+):(\d\d)( pm)?", page.locator("body").inner_text()).groups()
        return (int(hour) % 12 + 12 if half else int(hour)) * 60 + int(minute)
    before = leave()
    slower = page.get_by_role("radio", name=re.compile("With children")).or_(page.get_by_role("button", name=re.compile("More walking time")))
    for _ in range(3):
        slower.click()
    wait_for(page, lambda: leave() < before, f"still {before} after a slower walk")


def visit(task, side, out):
    row = {}
    expect.set_options(timeout=PATIENCE * 1000)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height in SIZES.items():
            page = browser.new_page(viewport=dict(width=width, height=height), offline=True, reduced_motion="reduce")
            page.set_default_timeout(PATIENCE * 1000)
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
            page.reload()
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(600)
            row[str(width)] = dict(task=done, **measured, flags=Counter(f["issue"] for f in report["findings"]),
                                   choices=Counter(f["issue"] for f in try_states(page)["findings"]))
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
