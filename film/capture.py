"""Record real Chromium input. The arrow cursor is the only thing added to a page."""
import base64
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


def open_browser(pw):
    """The scenes need a real GPU on a Mac. Elsewhere Chromium decides."""
    metal = ["--use-angle=metal", "--ignore-gpu-blocklist"] if sys.platform == "darwin" else []
    return pw.chromium.launch(channel="chromium", args=["--mute-audio", *metal])


class Take:
    """One page, one clock. Every action names the second it happens."""

    def __init__(self, browser, url, width, height):
        self.page = browser.new_page(viewport=dict(width=width, height=height), device_scale_factor=1920 / width if width > 900 else 1.5,
                                     offline=True)
        self.page.set_default_timeout(4000)
        self.page.add_init_script(CURSOR)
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
        self.page.close()
        assert len(self.frames) > 1, path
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


def camera(t):
    t.click(.8, "#moss")
    t.click(1.7, "#ember")
    t.scroll(2.3, t.top("#lens"), .8)
    t.click(3.9, '[data-stop="11"]')
    t.click(5.0, '[data-stop="2.8"]')


def rind(t):
    t.until(.35)
    t.glide(760, 380, .35)
    t.page.mouse.down()
    t.glide(560, 372, .5)
    t.page.mouse.up()
    t.until(1.9)
    t.glide(780, 380, .4)
    t.page.mouse.down()
    t.glide(560, 372, .5)
    t.page.mouse.up()


def pinefall(t):
    t.click(.7, "#night")
    t.click(2.3, "#dawn")


def press(t):
    t.page.evaluate("document.querySelector('.press').scrollIntoView({block: 'center'})")
    t.click(.6, "#play")


def fold(t):
    inner = t.page.frame_locator("iframe")
    inner.get_by_text("Lavender").click()
    t.click(.6, inner.locator("textarea"), .55, .6)
    t.until(.8)
    line = "The bees found it before I did."
    for i, letter in enumerate(line):
        if i == 10:
            t.page.evaluate("document.querySelector('#device').classList.add('closed')")
        if i == 23:
            t.page.evaluate("document.querySelector('#device').classList.remove('closed')")
        t.page.keyboard.type(letter)
        t.page.wait_for_timeout(98)


def app(t):
    t.click(1.0, "button")


def phone(t):
    t.click(.8, "#next", .5, .8)


def note(t):
    t.click(.8, "#back")
    t.click(1.6, "text=Oxeye daisy")


def still(t):
    pass


BRIEFS = ROOT / "benchmark"
CLOCK = "2027-04-17T08:30:00"
SHOTS = {
    "fan": (fan, BRIEFS / "fan/with.html", 1280, 720, 5),
    "fan-without": (fan_without, BRIEFS / "fan/without.html", 1280, 720, 5),
    "bakery": (bakery, BRIEFS / "bakery/with.html", 1280, 720, 4),
    "tide": (tide, BRIEFS / "tide/with.html", 390, 844, 4),
    "camera": (camera, STUDIES / "camera.html", 1280, 720, 6),
    "rind": (rind, STUDIES / "rind.html", 1280, 720, 4),
    "pinefall": (pinefall, STUDIES / "pinefall.html", 1280, 720, 4),
    "press": (press, STUDIES / "print.html", 1280, 720, 4),
    "fold": (fold, ROOT / "film/fold.html", 1280, 720, 6),
    "app": (app, STUDIES / "app.html", 390, 844, 5),
    "phone": (phone, STUDIES / "rind.html", 390, 844, 5),
    "note": (note, STUDIES / "duo.html", 390, 844, 5),
    "post": (still, STUDIES / "post.html", 800, 1000, 5),
    "chart": (still, STUDIES / "chart.html", 1280, 720, 5),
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
        browser = open_browser(pw)
        for name in sys.argv[2:] or SHOTS:
            act, path, width, height, seconds = SHOTS[name]
            take = Take(browser, path.as_uri(), width, height)
            act(take)
            take.save(dest / f"{name}.mp4", seconds)
        if not sys.argv[2:]:
            pairs(browser, dest)
        browser.close()
