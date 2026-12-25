"""Shared tools for the checks. Each example has its own module with the same names in it.

LANDMARK          a selector that proves the example loaded in the gallery
actions(page)     every working control, with reduced motion
motion(page)      interruption and timing, with motion on (optional)
scene(page)       what only a real WebGL picture can show (optional)
gallery(frame, page)  what must still work inside the gallery (optional)
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "ui-ux-master"
EXAMPLES = ROOT.parent / "examples"
sys.path.insert(0, str(ROOT / "scripts"))
sys.dont_write_bytecode = True  # Keeps the skill folder clean for the bundle.
from audit import contrast_over_art, luminance, try_states  # noqa: E402, F401
PROBE = (ROOT / "scripts/inspect.js").read_text()


def visit(page, name, size=(1024, 750)):
    page.set_viewport_size(dict(width=size[0], height=size[1]))
    page.goto((EXAMPLES / "assets" / f"{name}.html").as_uri())
    page.evaluate("document.fonts.ready")
    assert page.evaluate("Array.from(document.fonts).some(f => f.family==='DM' && f.status==='loaded')")


def readable(page, whole=True):
    """Text over the picture stays readable. Returns the weakest contrast of each."""
    texts = contrast_over_art(page, whole)
    weak = [text for text in texts if text["ratio"] < text["min"]]
    assert not weak, (weak, page.viewport_size)
    return {text["text"]: text["ratio"] for text in texts}
