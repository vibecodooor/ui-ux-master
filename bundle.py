"""Build the skill archive, the examples as single files and an offline gallery."""
import argparse
import base64
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).parent / "ui-ux-master"
EXAMPLES = ROOT.parent / "examples"
ASSETS = EXAMPLES / "assets"

NAMES = {"rind": "Rind", "camera": "Pocket-35", "pinefall": "Pinefall", "app": "Westward", "sky": "Airletter", "print": "Overprint",
         "duo": "Field-notes", "queue": "Proof", "lamp": "Vesper", "post": "After-Hours", "chart": "The-Lake-Loop"}


def data_url(name, mime):
    payload = base64.b64encode((ASSETS / name).read_bytes()).decode()
    return f"data:{mime};base64,{payload}"


def build(dest):
    dest.mkdir(parents=True, exist_ok=True)
    css = (ASSETS / "system.css").read_text().replace("dm.woff2", data_url("dm.woff2", "font/woff2"))
    pages = {}
    for page in ASSETS.glob("*.html"):
        pages[page.stem] = page.read_text().replace('<link rel="stylesheet" href="system.css" />', f"<style>{css}</style>")
    gallery = (EXAMPLES / "Gallery.html").read_text()
    license_text = (ASSETS / "OFL.txt").read_text()
    mit = (ROOT.parent / "LICENSE").read_text()
    notices = (f'<script type="text/plain" id="project-license">{mit}</script>\n'
               f'<script type="text/plain" id="font-license">{license_text}</script>\n')
    gallery = gallery.replace("</html>", notices + "</html>")
    for study, filename in NAMES.items():
        with (dest / f"{filename}.html").open("x") as file:
            file.write(pages[study].replace("</html>", notices + "</html>"))
    gallery = gallery.replace('<link rel="stylesheet" href="assets/system.css" />', f"<style>{css}</style>")
    spacing = (ROOT / "scripts/spacing.js").read_text()
    gallery = gallery.replace('<script src="../ui-ux-master/scripts/spacing.js"></script>', f"<script>{spacing}</script>")
    embedded = json.dumps(pages, ensure_ascii=False).replace("<", r"\u003c")
    gallery = gallery.replace("const sources = {}", "const sources = " + embedded)
    assert "scripts/spacing.js" not in gallery and 'href="assets/system.css"' not in gallery and "const sources = {}" not in gallery
    with (dest / "Design-studies.html").open("x") as file:
        file.write(gallery)
    with ZipFile(dest / "ui-ux-master.zip", "x", ZIP_DEFLATED) as archive:
        archive.write(ROOT.parent / "LICENSE", "ui-ux-master/LICENSE")
        for path in sorted(ROOT.rglob("*")):
            if path.is_file() and path.suffix in {".md", ".yaml", ".css", ".woff2", ".txt", ".svg", ".js", ".html", ".py"}:
                archive.write(path, path.relative_to(ROOT.parent))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    build(parser.parse_args().folder)
