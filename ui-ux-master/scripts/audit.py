"""Audit one trusted local page or URL. Install playwright, Pillow and Playwright Chromium."""
import argparse
import json
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

PROBE = Path(__file__).with_name("inspect.js").read_text()
SPACING = Path(__file__).with_name("spacing.js").read_text()
GLYPHS = """() => {
  const brush = document.createElement('canvas').getContext('2d', { willReadFrequently: true })
  const found = []
  for (const root of document.querySelectorAll('[data-over-art]:not([data-over-art] *)')) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
    while (walker.nextNode()) {
      const node = walker.currentNode, el = node.parentElement, style = getComputedStyle(el)
      if (!node.data.trim() || !el.checkVisibility({ visibilityProperty: true })) continue
      brush.clearRect(0, 0, 1, 1)
      brush.fillStyle = el instanceof SVGElement ? style.fill : style.webkitTextFillColor
      brush.fillRect(0, 0, 1, 1)
      const ink = [...brush.getImageData(0, 0, 1, 1).data]
      for (let up = el; up; up = up.parentElement) ink[3] *= getComputedStyle(up).opacity
      if (!ink[3]) continue
      const range = document.createRange(), size = parseFloat(style.fontSize)
      range.selectNodeContents(node)
      found.push({ text: node.data.trim().slice(0, 40), ink,
        min: size >= 24 || (size >= 18.67 && style.fontWeight >= 700) ? 3 : 4.5,
        boxes: [...range.getClientRects()].map(r => [r.left + scrollX, r.top + scrollY, r.right + scrollX, r.bottom + scrollY]) })
    }
  }
  return found
}"""
BARE = """[data-over-art], [data-over-art] * { -webkit-text-fill-color: transparent !important;
  text-decoration-color: transparent !important; transition: none !important }
  [data-over-art] text, [data-over-art] tspan, text[data-over-art] { fill: transparent !important }"""


def luminance(rgb):
    channels = [c / 255 / 12.92 if c / 255 < .04045 else ((c / 255 + .055) / 1.055) ** 2.4 for c in rgb]
    return .2126 * channels[0] + .7152 * channels[1] + .0722 * channels[2]


def contrast_over_art(page):
    """Weakest contrast of each text marked data-over-art against the pixels really behind it.

    Text the page keeps transparent because the artwork draws it is left out. Look at that by eye.
    """
    texts = page.evaluate(GLYPHS)
    if not texts:
        return []
    page.evaluate("css => { const s = document.createElement('style'); s.id = 'bare'; s.textContent = css; document.head.append(s) }", BARE)
    picture = Image.open(BytesIO(page.screenshot(full_page=True))).convert("RGB")
    page.evaluate("document.getElementById('bare').remove()")
    scale, readings = page.evaluate("devicePixelRatio"), []
    for text in texts:
        *ink, alpha = text["ink"]
        ratios = []
        for left, top, right, bottom in text["boxes"]:
            box = [max(0, round(left * scale)), max(0, round(top * scale)),
                   min(picture.width, round(right * scale)), min(picture.height, round(bottom * scale))]
            if box[2] <= box[0] or box[3] <= box[1]:
                continue
            patch = picture.crop(box)
            patch.thumbnail((400, 100), Image.Resampling.NEAREST)
            for count, paper in patch.getcolors(40000):
                seen = [p + (i - p) * alpha / 255 for i, p in zip(ink, paper)]
                light, dark = sorted([luminance(seen), luminance(paper)], reverse=True)
                ratios.append(((light + .05) / (dark + .05), count))
        if not ratios:
            continue
        # The darkest or brightest hundredth is grain, not the background a reader sees.
        ratios.sort()
        skip = sum(count for _, count in ratios) / 100
        for ratio, count in ratios:
            skip -= count
            if skip < 0:
                break
        readings.append({"text": text["text"], "ratio": round(ratio, 2), "min": text["min"]})
    return readings


def compare(path, baseline, tolerance):
    reference = baseline / path.name
    if not reference.is_file():
        return {"issue": "missing baseline"}
    with Image.open(reference) as before, Image.open(path) as after:
        if before.size != after.size:
            return {"issue": "size changed", "before": before.size, "after": after.size}
        red, green, blue = ImageChops.difference(before.convert('RGB'), after.convert('RGB')).split()
        mask = ImageChops.lighter(red, ImageChops.lighter(green, blue)).point(
            lambda channel: 255 if channel > tolerance else 0)
        changed = mask.histogram()[255]
        if changed:
            overlay = Image.blend(after.convert("RGB"), Image.new("RGB", after.size, "white"), .72)
            overlay.paste((225, 0, 94), mask=mask)
            overlay.save(path.with_suffix(".diff.png"))
            return {"issue": "changed pixels", "count": changed, "bounds": mask.getbbox()}


def audit(args):
    url = args.target if args.target.startswith(("http://", "https://")) else Path(args.target).resolve().as_uri()
    args.out.mkdir(parents=True, exist_ok=False)
    report = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width in args.widths:
            page = browser.new_page(viewport={"width": width, "height": args.height},
                                    device_scale_factor=args.scale,
                                    reduced_motion="no-preference" if args.motion else "reduce")
            failures = []
            page.on("pageerror", lambda _: failures.append({"issue": "page error"}))
            response = page.goto(url, wait_until="load")
            if response and not response.ok:
                failures.append({"issue": "HTTP error", "status": response.status})
            page.evaluate("document.fonts.ready")
            if args.click:
                page.locator(args.click).click(timeout=5000)
            page.wait_for_timeout(args.settle)
            row = page.evaluate(PROBE)
            row.update(browser=browser.version, motion=args.motion, tolerance=args.tolerance)
            path = args.out / f"{width}x{args.height}@{args.scale}.png"
            page.screenshot(path=path, full_page=True)
            if args.spacing:
                page.evaluate(f"() => {{ {SPACING}; spacingView() }}")
                page.wait_for_timeout(900 if args.motion else 0)
                page.screenshot(path=path.with_suffix(".spacing.png"), full_page=True)
            row["overArt"] = contrast_over_art(page)
            failures += [{"issue": "low contrast over artwork", **text} for text in row["overArt"]
                         if text["ratio"] < text["min"]]
            if args.baseline:
                delta = compare(path, args.baseline, args.tolerance)
                if delta:
                    failures.append(delta)
            row["findings"].extend(failures)
            report.append(row)
            page.close()
        browser.close()
    (args.out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({row["width"]: [f["issue"] for f in row["findings"]] for row in report}))
    return int(any(row["findings"] for row in report))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target")
    parser.add_argument("--out", type=Path, required=True, help="New directory for private evidence")
    parser.add_argument("--widths", type=lambda s: [int(x) for x in s.split(",")], default=[320,390,768,1440])
    parser.add_argument("--height", type=int, default=900)
    parser.add_argument("--scale", type=int, choices=[1,2,3], default=1)
    parser.add_argument("--click", help="Unique CSS selector for a safe local interaction")
    parser.add_argument("--motion", action="store_true")
    parser.add_argument("--settle", type=int, default=300, help="Wait after load or click in milliseconds")
    parser.add_argument("--spacing", action="store_true", help="Also save each view with its spacing drawn on top")
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--tolerance", type=int, default=0, help="Allowed difference per 8-bit RGB channel")
    options = parser.parse_args()
    if not 0 <= options.tolerance < 255 or min(options.widths) <= 0 or options.height <= 0:
        parser.error("Use positive dimensions and tolerance between 0 and 254")
    raise SystemExit(audit(options))
