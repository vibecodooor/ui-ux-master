"""Render a 65-second film or individual study frames without network access."""
import argparse
import base64
import subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "ui-ux-master" / "assets"
FPS = 30
SECONDS = 65
STILLS = [0.55, 1.8, 5, 7.65, 9.1, 11.9, 14.8, 16.8, 19.65,
          21.7, 23.2, 24.9, 27.9, 29.8, 30.6, 31.5, 32.8, 34.1,
          36.3, 39.9, 42.4, 43.5, 44.65, 46.9, 49.25, 50.35, 51.3, 53.1,
          54.45, 56.6, 57.9, 60.4, 63.8]


def load_studies():
    css = (ASSETS / 'system.css').read_text()
    font = base64.b64encode((ASSETS / 'dm.woff2').read_bytes()).decode()
    art = base64.b64encode((ASSETS / 'alps.svg').read_bytes()).decode()
    css = css.replace('dm.woff2', 'data:font/woff2;base64,' + font)
    pages = {}
    for file in ASSETS.glob('*.html'):
        markup = file.read_text().replace('alps.svg', 'data:image/svg+xml;base64,' + art)
        pages[file.stem] = markup.replace('<link rel="stylesheet" href="system.css" />', '<style>' + css + '</style>')
    return pages


def render(folder, stills):
    folder.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={'width': 1920, 'height': 1080},
                                reduced_motion='reduce', offline=True)
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto((HERE / 'stage.html').as_uri())
        page.evaluate('pages=>prepare(pages)', load_studies())
        if stills:
            for n, t in enumerate(STILLS):
                page.evaluate('t=>draw(t)', t)
                page.screenshot(path=folder / f'shot{n:02}.png')
        else:
            encoder = subprocess.Popen([
                'ffmpeg', '-v', 'error', '-nostdin', '-n', '-f', 'image2pipe', '-framerate', str(FPS),
                '-vcodec', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-threads', '6',
                str(folder / 'picture.mp4')], stdin=subprocess.PIPE)
            try:
                for n in range(SECONDS * FPS):
                    page.evaluate('t=>draw(t)', n / FPS)
                    encoder.stdin.write(page.screenshot(type='jpeg', quality=98))
                    if n % 90 == 0:
                        print(f'{n // FPS} s', flush=True)
            finally:
                encoder.stdin.close()
                if encoder.wait():
                    raise RuntimeError('Picture encode failed')
        if errors:
            raise RuntimeError(errors)
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--stills', action='store_true')
    args = parser.parse_args()
    render(args.folder, args.stills)
