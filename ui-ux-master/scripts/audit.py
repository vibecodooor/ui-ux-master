"""Audit one trusted local page or URL. Install playwright, Pillow and Playwright Chromium."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

PROBE = Path(__file__).with_name("inspect.js").read_text()
SPACING = Path(__file__).with_name("spacing.js").read_text()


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
