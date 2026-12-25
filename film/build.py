"""Build the film from this repository: record, score, render and encode. Nothing is played."""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

FILM = Path(__file__).resolve().parent
ROOT = FILM.parent
SECONDS = 52
LOOP = 22


def run(*command):
    subprocess.run([str(part) for part in command], check=True)


def collect(cut, drawn):
    """Put everything the composition loads beside it."""
    if drawn:
        (cut / "shots").mkdir()
        for name in ("title.mp4", "close.mp4"):
            shutil.copy(drawn / name, cut / "shots")
    tools = cut.parent / "tools"
    run("npm", "install", "--silent", "--prefix", tools, "--ignore-scripts", "gsap@3.14.2")
    shutil.copy(tools / "node_modules/gsap/dist/gsap.min.js", cut)
    shutil.copy(FILM / "index.html", cut)
    shutil.copy(ROOT / "examples/assets/dm.woff2", cut)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name in ("before", "after"):
            page = browser.new_page(viewport=dict(width=390, height=560), device_scale_factor=2.5, reduced_motion="reduce")
            page.goto((ROOT / f"audit/{name}.html").as_uri())
            page.evaluate("document.fonts.ready")
            page.screenshot(path=cut / f"{name}.png")
        browser.close()
    run(sys.executable, FILM / "capture.py", cut / "shots")
    run(sys.executable, FILM / "score.py", cut / "score.wav")


def check_counts():
    """The film may only show gap counts that the trial measured."""
    shown = re.search(r"const GAPS=(\{.*?\})\n", (FILM / "index.html").read_text())[1]
    shown = json.loads(re.sub(r"(\w+):", r'"\1":', shown))
    results = json.loads((ROOT / "benchmark/results-3.1.json").read_text())
    measured = {page: [results[f"{page} {side}"]["1280"]["gaps"] for side in ("without", "with")] for page in shown}
    assert shown == measured, f"film {shown}, measured {measured}"


def encode(movie, cut):
    master = movie / "UI-UX-Master.mp4"
    run("ffmpeg", "-loglevel", "error", "-n", "-i", movie / "silent.mp4", "-i", cut / "score.wav", "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-t", SECONDS,
        "-c:a", "aac", "-b:a", "224k", "-movflags", "+faststart", master)
    run("ffmpeg", "-loglevel", "error", "-n", "-i", master, "-vf", "scale=1280:720:flags=lanczos", "-c:v", "libx264",
        "-preset", "slow", "-crf", "23", "-c:a", "aac", "-b:a", "144k", "-movflags", "+faststart", movie / "trailer.mp4")
    frames = movie / "loop"
    frames.mkdir()
    run("ffmpeg", "-loglevel", "error", "-i", master, "-t", LOOP, "-vf", "fps=10,scale=960:540:flags=lanczos", frames / "%03d.png")
    run("img2webp", "-loop", "0", "-kmin", "5", "-kmax", "10", "-o", movie / "loop.webp", "-lossy", "-q", "72", "-m", "4", "-d", "100", *sorted(frames.glob("*.png")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path, help="New folder for the clips and the finished film")
    parser.add_argument("--drawn", type=Path, help="Folder with title.mp4 and close.mp4 from an earlier build")
    args = parser.parse_args()
    movie = args.movie.resolve()
    check_counts()
    cut = movie / "cut"
    cut.mkdir(parents=True)
    collect(cut, args.drawn)
    run("npx", "--yes", "hyperframes@0.10.15", "render", cut, "--workers", 3, "--fps", 30, "--output", movie / "silent.mp4")
    encode(movie, cut)
