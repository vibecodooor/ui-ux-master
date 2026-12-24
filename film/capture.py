"""Record real Chromium input. The arrow cursor is the only thing added to a page."""
import base64
import json
import re
import subprocess
import sys
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "ui-ux-master/assets"
SPACING = (ROOT / "ui-ux-master/scripts/spacing.js").read_text()
CURSOR = """
if (top === self) addEventListener('DOMContentLoaded', () => {
  const arrow = document.createElement('div')
  arrow.innerHTML = `<svg width="30" height="36" viewBox="0 0 30 36"><path d="M3 2v25l6.4-5.6 4.3 10.2 5-2.1-4.3-10H23z"
    fill="#111" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/></svg>`
  arrow.style.cssText = 'position:fixed;left:0;top:0;z-index:2147483647;pointer-events:none;translate:-60px -60px'
  arrow.firstChild.style.cssText = 'display:block;width:30px;height:36px;transform:none;background:none;border:0;box-shadow:none;margin:0;transform-origin:3px 2px'
  document.documentElement.append(arrow)
  const place = (x, y) => (arrow.style.translate = `${x - 3}px ${y - 2}px`)
  window.cursorTo = place
  window.cursorPress = () => arrow.firstChild.animate([{ scale: 1 }, { scale: 0.78 }, { scale: 1 }], 260)
  new MutationObserver(() => {
    const open = document.querySelector('dialog[open]')
    const host = open || document.documentElement
    if (arrow.parentNode !== host) host.append(arrow)
  }).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['open'] })
})
"""


# Vesper presses any headline into its wall. The title cards change the words and hide the rest of the page.
HEADLINE = """
new MutationObserver((_, watch) => {
  const headline = document.querySelector('h1')
  if (!headline?.nextElementSibling) return
  watch.disconnect()
  headline.innerHTML = WORDS
  document.head.append(Object.assign(document.createElement('style'), {
    textContent: '.panel, .hero header { visibility: hidden } * { cursor: none !important }' }))
}).observe(document, { childList: true, subtree: true })
"""


def open_browser(pw, scale=None):
    """The scenes need a real GPU on a Mac. Elsewhere Chromium decides. A recording has full size only with a forced scale."""
    metal = ["--use-angle=metal", "--ignore-gpu-blocklist"] if sys.platform == "darwin" else []
    size = [f"--force-device-scale-factor={scale}"] if scale else []
    return pw.chromium.launch(channel="chromium", args=["--mute-audio", *metal, *size])


class Take:
    """One page, one clock. Every action names the second it happens."""

    def __init__(self, pw, url, width, height, headline=None):
        scale = 1920 / width if width > 900 else 1.5
        self.browser = open_browser(pw, scale)
        self.page = self.browser.new_page(viewport=dict(width=width, height=height), device_scale_factor=scale, offline=True)
        self.page.set_default_timeout(4000)
        self.page.add_init_script(HEADLINE.replace("WORDS", json.dumps(headline)) if headline else CURSOR)
        self.frames = []
        self.at = (width * .62, height + 40)
        self.session = self.page.context.new_cdp_session(self.page)
        self.session.on("Page.screencastFrame", self.receive)
        self.page.goto(url)
        self.page.evaluate("document.fonts.ready")
        self.page.wait_for_timeout(350)
        self.session.send("Page.startScreencast", dict(format="jpeg", quality=96, everyNthFrame=1))
        self.start = time.time()

    def receive(self, event):
        self.frames.append((event["metadata"]["timestamp"], event["data"]))
        self.session.send("Page.screencastFrameAck", dict(sessionId=event["sessionId"]))

    def until(self, second):
        self.page.wait_for_timeout(max(1, 1000 * (self.start + second - time.time())))

    def glide(self, x, y, seconds=.42):
        """Ease out of one place and into the next, the way a hand does."""
        x0, y0 = self.at
        begin = time.time()
        while (t := min(1, (time.time() - begin) / seconds)) < 1:
            k = t * t * t * (10 - 15 * t + 6 * t * t)
            self.point(x0 + (x - x0) * k, y0 + (y - y0) * k)
            self.page.wait_for_timeout(9)
        self.point(x, y)

    def point(self, x, y):
        self.at = (x, y)
        self.page.mouse.move(x, y)
        self.page.evaluate("([x, y]) => window.cursorTo?.(x, y)", [x, y])

    def box(self, target):
        return (self.page.locator(target).first if isinstance(target, str) else target).bounding_box()

    def click(self, second, target, across=.8, down=.72):
        """Arrive just before the second and press beside the label, never on it."""
        self.until(second - .46)
        b = self.box(target)
        self.glide(b["x"] + b["width"] * across, b["y"] + b["height"] * down)
        self.until(second)
        self.page.evaluate("window.cursorPress?.()")
        self.page.mouse.down()
        self.page.wait_for_timeout(70)
        self.page.mouse.up()

    def scroll(self, second, top, seconds=.9):
        self.until(second)
        self.page.evaluate("""([top, ms]) => new Promise(done => {
            const from = scrollY, begin = performance.now()
            document.documentElement.style.scrollBehavior = 'auto'
            requestAnimationFrame(function step(now) {
              const t = Math.min(1, Math.max(0, (now - begin) / ms)), k = t * t * t * (10 - 15 * t + 6 * t * t)
              scrollTo(0, from + (top - from) * k)
              t < 1 ? requestAnimationFrame(step) : done()
            })})""", [top, seconds * 1000])

    def top(self, selector):
        return self.page.locator(selector).first.evaluate("el => el.getBoundingClientRect().top + scrollY")

    def save(self, path, seconds):
        self.until(seconds + .15)
        self.session.send("Page.stopScreencast")
        self.browser.close()
        assert len(self.frames) > 20 * seconds, (path, len(self.frames))
        command = ["ffmpeg", "-loglevel", "error", "-n", "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", "30",
                   "-i", "-", "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2:out_range=tv,setsar=1,format=yuv420p",
                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-g", "15", str(path)]
        with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
            cursor = 0
            for n in range(round(seconds * 30)):
                while cursor + 1 < len(self.frames) and self.frames[cursor + 1][0] - self.start <= n / 30:
                    cursor += 1
                encoder.stdin.write(base64.b64decode(self.frames[cursor][1]))
        assert encoder.returncode == 0
        print(path.stem, len(self.frames), "frames", flush=True)


def fan(t):
    t.click(.9, t.page.get_by_role("radio", name="2").locator("xpath=.."), .5, .8)
    t.click(2.3, t.page.get_by_role("radio", name="3").locator("xpath=.."), .5, .8)


def fan_without(t):
    t.click(.9, t.page.get_by_role("radio", name="2").locator("xpath=.."), .5, .9)
    t.click(2.3, t.page.get_by_role("radio", name="3").locator("xpath=.."), .5, .9)


def bakery(t):
    t.click(.8, '[aria-label^="Put in the oven: 28"]')
    t.click(1.9, '[aria-label^="Mark ready: Marek"]')


def tide(t):
    t.click(.9, "text=I’m walking over")


def drag(t, end, seconds):
    """Press, move and let go while the hand is still moving, so the page feels the speed."""
    t.page.mouse.down()
    t.glide(*end, seconds)
    t.page.mouse.up()


def swing(t):
    """Pull the lamp aside and let it go."""
    t.point(690, 120)
    t.until(.1)
    drag(t, (330, 190), .5)


def lamp(t):
    t.until(.3)
    t.glide(690, 130, .4)
    drag(t, (420, 260), .8)


def camera(t):
    t.until(.2)
    t.glide(900, 300, .35)
    drag(t, (660, 300), 1.0)
    t.click(2.2, "#moss")
    t.click(3.2, "#ember")


def app(t):
    figure = t.box("figure")
    y = figure["y"] + figure["height"] * .6
    t.until(.2)
    t.glide(figure["x"] + figure["width"] * .62, y, .35)
    drag(t, (figure["x"] + figure["width"] * .96, y), 1.8)
    t.until(2.6)
    t.glide(860, 360, .4)
    drag(t, (660, 360), 1.2)


def pinefall(t):
    t.until(.2)
    t.glide(500, 420, .35)
    drag(t, (760, 420), 1.4)
    t.click(2.8, "#dawn")


def rind(t):
    for start in (.3, 1.9):
        t.until(start)
        t.glide(800, 380, .35)
        drag(t, (600, 372), .3)


def sky(t):
    t.click(.6, "#open")
    t.until(1.1)
    for letter in "See you on Sunday.":
        t.page.keyboard.type(letter)
        t.page.wait_for_timeout(45)
    t.click(2.6, "#send")


def press(t):
    pull = t.box("#pull")
    t.until(.2)
    t.glide(pull["x"] + 4, pull["y"] + pull["height"] / 2, .35)
    drag(t, (pull["x"] + pull["width"] - 4, pull["y"] + pull["height"] / 2), 2.0)


def mineral(t):
    t.page.locator("nav button").nth(1).click()
    t.until(.2)
    t.glide(900, 330, .35)
    drag(t, (840, 330), .8)
    t.click(2.4, "nav button:nth-of-type(3)", .5, .6)


def proof(t):
    b = t.box("#loupe")
    t.until(.2)
    t.glide(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2, .35)
    drag(t, (b["x"] - 130, b["y"] + 200), 1.2)
    t.click(2.4, "button:has-text('Approve') >> nth=1")


def chart(t):
    t.until(.2)
    t.glide(260, 420, .3)
    t.glide(1060, 420, 2.4)


def post(t):
    t.until(.1)
    t.glide(120, 300, .4)
    t.glide(680, 420, 1.1)
    t.glide(300, 760, 1.1)


def fold(t):
    inner = t.page.frame_locator("iframe")
    inner.locator("nav button").nth(1).click()
    t.click(.6, inner.locator("textarea"), .55, .6)
    t.page.keyboard.press("End")
    t.until(.8)
    for i, letter in enumerate(" Found it below the bridge."):
        if i == 8:
            t.page.evaluate("document.querySelector('#device').classList.add('closed')")
        if i == 19:
            t.page.evaluate("document.querySelector('#device').classList.remove('closed')")
        t.page.keyboard.type(letter)
        t.page.wait_for_timeout(80)


BRIEFS = ROOT / "benchmark"
CLOCK = "2027-04-17T08:30:00"
SHOTS = {
    "fan": (fan, BRIEFS / "fan/with.html", 1280, 720, 5),
    "fan-without": (fan_without, BRIEFS / "fan/without.html", 1280, 720, 5),
    "bakery": (bakery, BRIEFS / "bakery/with.html", 1280, 720, 4),
    "tide": (tide, BRIEFS / "tide/with.html", 390, 844, 4),
    "title": (swing, STUDIES / "lamp.html", 1280, 720, 4, "UI/UX<br>Master"),
    "close": (swing, STUDIES / "lamp.html", 1280, 720, 7, "Make it<br>yours."),
    "lamp": (lamp, STUDIES / "lamp.html", 1280, 720, 4),
    "camera": (camera, STUDIES / "camera.html", 1280, 720, 4),
    "app": (app, STUDIES / "app.html", 1280, 720, 4),
    "pinefall": (pinefall, STUDIES / "pinefall.html", 1280, 720, 5),
    "rind": (rind, STUDIES / "rind.html", 1280, 720, 4),
    "sky": (sky, STUDIES / "sky.html", 1280, 720, 9),
    "press": (press, STUDIES / "print.html", 1280, 720, 4),
    "mineral": (mineral, STUDIES / "duo.html", 1280, 720, 4),
    "proof": (proof, STUDIES / "queue.html", 1280, 720, 4),
    "chart": (chart, STUDIES / "chart.html", 1280, 720, 4),
    "post": (post, STUDIES / "post.html", 800, 1000, 4),
    "fold": (fold, ROOT / "film/fold.html", 1280, 720, 5),
}


def pairs(browser, dest):
    """Both answers at the same size. The gaps of both are drawn against the skill's scale."""
    steps = re.search(r"--spacing-scale: ([\d ]+);", (STUDIES / "system.css").read_text())[1]
    for brief in ("tide", "bakery"):
        for side in ("without", "with"):
            page = browser.new_page(viewport=dict(width=1280, height=720), device_scale_factor=1.5, offline=True, reduced_motion="reduce")
            page.clock.install(time=CLOCK)
            page.goto((BRIEFS / brief / f"{side}.html").as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(500)
            page.screenshot(path=dest / f"{brief}-{side}.png")
            page.evaluate("steps => document.documentElement.style.setProperty('--spacing-scale', steps)", steps)
            page.evaluate(f"() => {{ {SPACING}; spacingView(document, true) }}")
            page.screenshot(path=dest / f"{brief}-{side}-gaps.png")
            page.close()


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        for name in sys.argv[2:] or SHOTS:
            act, path, width, height, seconds, *headline = SHOTS[name]
            take = Take(pw, path.as_uri(), width, height, *headline)
            act(take)
            take.save(dest / f"{name}.mp4", seconds)
        if not sys.argv[2:]:
            browser = open_browser(pw)
            pairs(browser, dest)
            browser.close()
