"""Render editable samples with an installed Playwright Chromium."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CANVASES = {"post": (1080, 1350), "chart": (1600, 900)}


def export(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name in CANVASES:
        if (folder / f"{name}.png").exists():
            raise FileExistsError(f"Choose a new folder to preserve {name}.png")
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, (width, height) in CANVASES.items():
            page = browser.new_page(viewport={"width": width, "height": height},
                                    device_scale_factor=1, offline=True, reduced_motion="reduce")
            page.goto((ASSETS / f"{name}.html").as_uri())
            page.evaluate("document.fonts.ready")
            if not page.evaluate("Array.from(document.fonts).some(f => f.family === 'DM' && f.status === 'loaded')"):
                raise RuntimeError("The bundled font did not load")
            art = page.locator("body > svg")
            box = art.bounding_box()
            if not box or (box["width"], box["height"]) != (width, height):
                raise ValueError(f"{name} has unexpected bounds {box}")
            with (folder / f"{name}.png").open("xb") as file:
                file.write(art.screenshot())
            page.close()
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    export(parser.parse_args().folder)
