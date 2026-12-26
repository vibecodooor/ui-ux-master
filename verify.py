"""Exercise the examples with Python Playwright, without network access."""
import argparse
import re
from importlib import import_module
from functools import partial
from io import BytesIO
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from zipfile import ZipFile
from PIL import Image
from playwright.sync_api import sync_playwright, expect
from bundle import NAMES
from checks import skill
from checks import EXAMPLES, PROBE, ROOT, contrast_over_art, readable, try_states, visit

PAGES = list(NAMES)
CHECKS = {name: import_module(f"checks.{name}") for name in PAGES}
SCREEN = [(320,640), (390,844), (679,760), (680,760), (681,760),
          (740,680), (741,680), (768,1012), (800,360), (820,640), (821,640), (1440,900)]


SCREEN += [(w+delta,820) for w in [360,539,600,679,680,700,740,800,820]
           for delta in [-1,0,1] if w+delta not in {size[0] for size in SCREEN}]
SCREEN = list(dict.fromkeys(SCREEN))


def check_bundle(folder):
    mit = (ROOT.parent / "LICENSE").read_text()
    for name in ["Design-studies", *NAMES.values()]:
        html = (folder / f"{name}.html").read_text()
        assert mit in html and (EXAMPLES / "assets/OFL.txt").read_text() in html
    with ZipFile(folder / "ui-ux-master.zip") as archive:
        assert archive.read("ui-ux-master/LICENSE").decode() == mit
        assert archive.testzip() is None
        for path in ROOT.rglob("*"):
            if path.is_file() and not path.name.startswith("."):
                assert archive.read(str(path.relative_to(ROOT.parent))) == path.read_bytes()
    for path in ROOT.rglob("*.md"):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            assert target.startswith("https://") or (path.parent / target).is_file(), (path, target)


def check_probe(page):
    page.set_content("""<button style="width:12px;height:12px"></button>
        <div style="width:12px;white-space:nowrap;overflow:hidden">long label</div>
        <div data-rail="a">One</div><div style="margin-left:2px" data-rail="a">Two</div>
        <div style="width:2400px">Wide</div>""")
    issues = {item["issue"] for item in page.evaluate(PROBE)["findings"]}
    assert {"page overflow","small target","clipped text","misaligned rail"} <= issues, issues
    # A radio button is pressed through its label. Words for a screen reader are not cut off.
    for height, expected in [(44, []), (30, ["small target"])]:
        page.set_content(f"""<style>label{{display:inline-block;min-width:60px;height:{height}px}}
            legend{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}</style>
            <fieldset><legend>Where are you?</legend><label><input type="radio">Here</label></fieldset>""")
        assert [item["issue"] for item in page.evaluate(PROBE)["findings"]] == expected, height
    page.set_content("""<button data-boundary style="color:black;background:#eee;border:none">Test</button>
       <div data-gap style="display:flex"><i>A</i><i style="margin-right:20px">B</i><i>C</i></div>""")
    issues = {item["issue"] for item in page.evaluate(PROBE)["findings"]}
    assert {"low boundary contrast","uneven spacing"} <= issues
    # The authored value decides, wherever it hides. Fluid values, em and undeclared scales stay out.
    page.set_content("""<style>:root{--spacing-scale:0 4 8 16;--type-scale:16 24;--pad:15px}
        .a{padding:14px 8px} .b{gap:var(--pad)} @media(min-width:1px){.c{margin-top:-.5625rem}} .d{font:700 15px/2 serif}
        .fine{padding:clamp(7px,2vw,9px) 1rem;margin:0 auto 1.3em;font-size:1.5rem;scroll-margin:7px}</style>
        <p style="gap:5px">Text</p>""")
    found = [(f["issue"], f["px"]) for f in page.evaluate(PROBE)["findings"]]
    assert found == [("off-scale spacing",14),("off-scale spacing",15),("off-scale spacing",9),
                     ("off-scale type",15),("off-scale spacing",5)], found
    page.set_content("<style>p{padding:13px;font-size:15px}</style><p>Text")
    result = page.evaluate(PROBE)
    assert not result["findings"] and result["authored"] == {"spacing":{"13":1},"type":{"15":1}}, result
    # A list may pass under a fixed bar. A button that no scroll position uncovers is a defect.
    page.set_viewport_size(dict(width=390,height=500))
    for bar, end, stuck in [("bottom:0",80,False), ("bottom:0",0,True), ("top:0",80,True)]:
        page.set_content(f"""<style>body{{margin:0}} button{{display:block;width:100%;height:60px}}
          nav{{position:fixed;{bar};width:100%}}</style><nav><button>Orders</button></nav>
          <main style="padding-bottom:{end}px">{"<button>Bake</button>"*20}</main>""")
        seen = set()
        for y in [0,30,5000]:
            page.evaluate("y => scrollTo(0,y)", y)
            seen |= {item["issue"] for item in page.evaluate(PROBE)["findings"]}
        assert seen == ({"overlapping controls"} if stuck else set()), (bar, end, seen)
    # Over artwork the pixels decide. Half of this one is white. A solid button on top of it is judged by its own fill.
    page.set_content("""<style>body{margin:0;height:900px} div{height:60px;font:700 20px/60px sans-serif;color:#fff}
        div{background:linear-gradient(90deg,#112 50%,#fff 50%)} button{background:#112;color:#fff;border:0;font:16px sans-serif}
        .gone{opacity:.2;margin-top:200px;background:#112} .drawn{color:transparent}</style>
        <div data-over-art>Dark</div><div data-over-art style="text-align:right">Lost <button>Kept</button></div>
        <div class="gone" data-over-art>Faint</div><div class="drawn" data-over-art>Painted</div>""")
    page.evaluate("scrollTo(0, 100)")
    read = {text["text"]: text["ratio"] >= text["min"] for text in contrast_over_art(page)}
    assert page.evaluate("scrollY") == 100
    assert read == {"Dark": True, "Lost": False, "Kept": True, "Faint": False}, read
    assert page.evaluate("document.querySelectorAll('style').length") == 1
    # A fixed picture changes with the scroll position. Text is judged where it is read.
    page.set_content("""<style>body{margin:0} p{margin:0 0 1500px;font:20px sans-serif;color:#fff}
        div{position:fixed;inset:0;z-index:-1;background:#112}</style><div></div><p data-over-art>First</p><p data-over-art>Last</p>
        <script>onscroll = () => document.querySelector('div').style.background = scrollY > 900 ? '#fff' : '#112'</script>""")
    assert {t["text"]: t["ratio"] >= t["min"] for t in contrast_over_art(page)} == {"First": True, "Last": False}
    # Every choice is tried. Words keep their type and a control stays under the pointer. A plain button is never pressed.
    for style, mark, expected in [
            ("h1{font-weight:calc(300 + var(--on) * 200)}", "", ["type changes with a choice"]),
            ("h1{width:max-content;scale:calc(1 + var(--on) * .2)}", "", ["type changes with a choice"]),
            ("h1{font-weight:calc(300 + var(--on) * 200)}", "data-live-type", []),
            ("h1{margin-bottom:calc(var(--on) * 40px)}", "", ["control moves when used"]),
            ("p{color:rgb(calc(var(--on) * 230) calc(var(--on) * 230) calc(var(--on) * 230))}", "", ["low contrast"]),
            ("fieldset{accent-color:red}", "", [])]:
        page.set_content(f'''<style>:root{{--on:0}} label,button,input{{display:inline-block;min-width:60px;height:60px}} {style}</style>
            <h1 {mark}>Held</h1><fieldset><label>Low<input type="radio" name="s" checked></label><label>High<input type="radio" name="s"></label></fieldset>
            <p>Words</p><button onclick="document.body.remove()">Delete</button>
            <script>document.querySelectorAll('input').forEach((el, i) => el.onchange = () => document.documentElement.style.setProperty('--on', i))</script>''')
        tried = try_states(page)
        assert (tried["tried"], [item["issue"] for item in tried["findings"]]) == (2, expected), (style, tried)
    # An earlier choice may take a later one away.
    page.set_content("""<style>button{width:60px;height:60px}</style><div id="all"><button aria-pressed="false" onclick="all.innerHTML='<p>Gone</p>'">One</button>
        <button aria-pressed="false">Two</button></div>""")
    assert try_states(page)["findings"] == []
    page.set_content("<p>Shared rules")
    page.add_style_tag(path=EXAMPLES / "assets/system.css")
    assert not page.evaluate(PROBE)["findings"]
    for name in ['before','after']:
        page.set_viewport_size(dict(width=390,height=560))
        page.goto((ROOT.parent / 'audit' / f'{name}.html').as_uri())
        flags = {item["issue"] for item in page.evaluate(PROBE)["findings"]}
        assert flags == ({"low contrast","ancestor clips text box","misaligned rail","small target",
                          "overlapping controls","off-scale spacing"} if name=='before' else set()), flags


def check_layouts(page, names):
    failures = []
    for name in names:
        visit(page,name)
        assert page.locator("[data-rail]").count() >= 2, name
        for width, height in SCREEN:
            page.set_viewport_size({"width":width,"height":height})
            findings = page.evaluate(PROBE)["findings"]
            if findings:
                failures.append((name,width,findings))
        for width, height in [(390, 844), (1280, 720)]:
            page.set_viewport_size(dict(width=width, height=height))
            if findings := try_states(page)["findings"]:
                failures.append((name, width, findings))
            visit(page, name)
        if name in ["post","chart"]:
            assert page.evaluate("""() => [...document.querySelectorAll('svg text')].every(el=>{
              const rect=el.getBoundingClientRect(), box=el.ownerSVGElement.getBoundingClientRect()
              return rect.left>=box.left && rect.right<=box.right && rect.top>=box.top && rect.bottom<=box.bottom
            })"""), name
        if name in ["camera", "pinefall", "rind", "duo", "queue", "app", "print", "sky"]:
            page.set_viewport_size({"width":390, "height":780})
            page.evaluate("document.documentElement.style.fontSize = '200%'")
            page.evaluate("""() => {
              const heading = document.querySelector('h1')
              if (heading) heading.textContent = 'A longer title for the weekend edition'
            }""")
            issues = page.evaluate(PROBE)["findings"]
            if issues:
                failures.append((name, "large text", issues))
    assert not failures, {name: (width, findings[:2]) for name,width,findings in failures}


def check_gallery(page, path):
    page.set_viewport_size({"width":1080,"height":820})
    page.goto(path.resolve().as_uri())
    frame = page.frame_locator("iframe")
    for i, name in enumerate(PAGES):
        page.locator("nav button").nth(i).click()
        expect(frame.locator(CHECKS[name].LANDMARK).first).to_be_attached()
        expect(frame.locator("body")).to_have_css("font-family", re.compile("DM"))
        if hasattr(CHECKS[name], "gallery"):
            CHECKS[name].gallery(frame, page)
    page.locator("nav button").nth(PAGES.index("queue")).click()
    button = page.locator("#spacing")
    layer = frame.locator("[data-spacing-view]")
    if path.name == "Gallery.html":
        expect(button).to_be_hidden()
    else:
        button.click()
        expect(layer.locator("b").first).to_have_text("16")
        frame.get_by_role("button",name="In review",exact=True).click()
        expect(layer).to_have_count(1)
        button.click()
        expect(layer).to_have_count(0)
    page.set_viewport_size({"width":320,"height":720})
    page.locator("#picker").select_option("rind")
    expect(frame.locator("#product")).to_be_attached()
    assert not page.evaluate(PROBE)["findings"]


COUNT_FRAMES = """window.framesAsked = 0
window.askQuietly = window.requestAnimationFrame.bind(window)
window.requestAnimationFrame = (run) => { framesAsked++; return askQuietly(run) }"""
# Counted in frames, because one frame can take half a second on a machine without a graphics chip.
RESTS = """() => new Promise(done => {
  let frames = 0, quiet = 0, asked = framesAsked
  const next = () => {
    quiet = framesAsked === asked ? quiet + 1 : 0; asked = framesAsked
    if (quiet === 24 || ++frames === 150) done(quiet === 24); else askQuietly(next)
  }
  askQuietly(next) })"""
NO_WEBGL = """const get = HTMLCanvasElement.prototype.getContext
HTMLCanvasElement.prototype.getContext = function (kind, ...rest) { return /webgl/.test(kind) ? null : get.call(this, kind, ...rest) }"""


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    request_queue_size = 128  # With the usual five, a page full of pictures loses some of them.


def check_links():
    """Every relative link, and every link to our own site, points at a file in this repository."""
    site = "https://vibecodooor.github.io/ui-ux-master/"
    for path in [*ROOT.parent.glob("*.md"), *ROOT.parent.glob("*/README.md")]:
        for target in re.findall(r'\]\(([^)\s]+)\)|(?:src|srcset|href)="([^"]+)"', path.read_text()):
            target = "".join(target).split("#")[0]
            base = ROOT.parent if target.startswith(site) else path.parent
            target = target.removeprefix(site)
            assert target.startswith("https://") or (base / target).exists(), (path.name, target)


def check_scenes(browser, names):
    """Every WebGL picture renders, rests when nothing moves, stops offscreen and leaves the text readable."""
    for name in names:
        if "webgl2" not in (EXAMPLES / f"assets/{name}.html").read_text():
            continue
        errors = []
        page = browser.new_page(reduced_motion="reduce")
        page.set_default_timeout(20000)
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.add_init_script(COUNT_FRAMES)
        for size in [(390, 700), (900, 600)]:
            visit(page, name, size)
            page.wait_for_function("document.querySelector('[data-scene=ready]')")
            page.wait_for_timeout(300)
            colors = Image.open(BytesIO(page.locator("canvas").first.screenshot())).convert("RGB").resize((64, 64)).getcolors(4096)
            assert len(colors) > 40, (name, "the picture is blank")
            print(" ", name, size, readable(page))
        assert page.evaluate(RESTS), (name, "keeps drawing while nothing moves")
        if hasattr(CHECKS[name], "scene"):
            CHECKS[name].scene(page)
        page.emulate_media(reduced_motion="no-preference")
        page.evaluate("document.body.style.paddingBottom = '3000px'; scrollTo(0, 1e6)")
        page.wait_for_timeout(300)
        assert page.evaluate(RESTS), (name, "keeps drawing offscreen")
        assert not errors, (name, errors)
        page.close()


def check_live(page, home):
    """Every tested page opens on the front page, with and without the skill, and leads to the full page."""
    problems = []
    for width in (390, 1280):
        page.set_viewport_size(dict(width=width, height=800))
        page.goto(home)
        place = "() => { const box = document.querySelector('.sides').getBoundingClientRect(); return [box.x + scrollX, box.y + scrollY] }"
        at = page.evaluate(place)
        for brief in page.locator(".worlds button").all():
            brief.click()
            for side in ("With the skill", "Without"):
                page.get_by_role("button", name=side, exact=True).click()
                expect(page.locator(".live")).to_have_class(re.compile("shown"), timeout=20000)
                url = page.locator("#live").get_attribute("src")
                frame = page.locator("#live").element_handle().content_frame()
                if not frame.url.endswith(url) or len(frame.locator("body").inner_text()) < 60:
                    problems.append((width, url, "did not open"))
                expect(page.locator("#whole")).to_have_attribute("href", url)
            page.get_by_role("button", name="With the skill", exact=True).click()
            if page.evaluate(place) != at:
                problems.append((width, url, "the switch moved"))
    page.goto(home + "#difference")
    expect(page.locator("#difference tbody tr")).to_have_count(6)
    return problems


def check_fold_front(page, home):
    """Resize the same page. Keep the command in reach and the example on the far side of the fold."""
    cdp = page.context.new_cdp_session(page) if page.context.browser.browser_type.name == "chromium" else None
    page.goto(home)
    page.evaluate("document.fonts.ready")
    expect(page.locator(".live")).to_have_class(re.compile("shown"))
    for w, h, left, right, bottom in (
        (382, 580, 0, 0, 0), (385, 571, 0, 0, 0), (594, 368, 0, 0, 0),
        (951, 585, 0, 0, 34), (669, 867, 0, 0, 34), (951, 669, 0, 84, 34), (678, 466, 84, 0, 34),
    ):
        page.set_viewport_size(dict(width=w, height=h))
        if cdp:
            cdp.send("Emulation.setSafeAreaInsetsOverride", dict(insets=dict(top=0, left=left, right=right, bottom=bottom)))
        else:
            left = right = bottom = 0
        copy = page.locator("#copy").bounding_box()
        assert left <= copy["x"] and copy["x"] + copy["width"] <= w - right, (w, copy)
        assert 0 <= copy["y"] and copy["y"] + copy["height"] <= h - bottom, (w, copy)
        if w == 951:
            assert copy["x"] + copy["width"] < 475 - 20
            for selector in (".sides", ".live"):
                rect = page.locator(selector).bounding_box()
                assert rect["x"] >= 475 + 20 and rect["x"] + rect["width"] <= w - right, (w, selector, rect)
                assert rect["y"] + rect["height"] <= h - bottom, (h, selector, rect)
        if w == 669:
            assert copy["y"] + copy["height"] < 391 and page.locator(".worlds").bounding_box()["y"] > 391
    if cdp:
        cdp.send("Emulation.setSafeAreaInsetsOverride", dict(insets=dict(top=0, left=0, right=0, bottom=0)))
        cdp.detach()


def check_front(browser):
    """Read the front page over HTTP, the way a visitor gets it."""
    server = Server(("127.0.0.1", 0), partial(Quiet, directory=ROOT.parent))
    server.handle_error = lambda *args: None  # A browser may drop a request when it moves on.
    Thread(target=server.serve_forever, daemon=True).start()
    page = browser.new_page(reduced_motion="reduce")
    page.set_default_timeout(20000)  # Without a graphics chip the live example takes long to draw, and the next visit waits for it.
    problems = []
    # WebKit reports this notice for the published fan page, which we keep as it was delivered.
    notice = "ResizeObserver loop completed"
    page.on("pageerror", lambda exc: None if str(exc).startswith(notice) else problems.append(str(exc)))
    page.on("response", lambda reply: problems.append(reply.url) if reply.status >= 400 else None)
    for width in (1280, 768, 390, 320):
        page.set_viewport_size(dict(width=width, height=800))
        page.goto(f"http://127.0.0.1:{server.server_port}/")
        page.evaluate("document.fonts.ready")
        for picture in page.locator("img").all():
            if picture.is_visible():
                picture.scroll_into_view_if_needed()
                expect(picture).not_to_have_js_property("naturalWidth", 0, timeout=20000)
        findings = page.evaluate(PROBE)["findings"]
        assert not findings, (width, findings)
        if width == 390:
            assert not (findings := try_states(page)["findings"]), (width, findings)
        page.add_init_script(NO_WEBGL)  # After the widest size. The layout is the same without the pictures, and much faster.
    check_fold_front(page, f"http://127.0.0.1:{server.server_port}/")
    page.set_viewport_size(dict(width=1280, height=800))
    page.goto(f"http://127.0.0.1:{server.server_port}/#duo")
    page.reload()
    page.wait_for_url("**/Gallery.html#duo")
    problems += check_live(page, f"http://127.0.0.1:{server.server_port}/")
    page.close()
    server.shutdown()
    assert not problems, problems


def run(folder, webkit, only=None):
    """Everything, or one part: a single example, "gallery" for the probe, the bundle and the galleries, "front" for the front page, or "skill" for the skill's own commands."""
    names = [name for name in PAGES if only in (None, name)]
    gallery, front = only in (None, "gallery"), only in (None, "front")
    if only in (None, "skill"):
        skill.check()
        if only:
            return
    if gallery:
        check_bundle(folder)
        check_links()
    errors = []
    with sync_playwright() as pw:
        browser = pw.webkit.launch(executable_path=webkit) if webkit else pw.chromium.launch()
        page = browser.new_page(reduced_motion="reduce",offline=not webkit)
        page.route(re.compile("^https?://"), lambda route: route.abort())
        page.set_default_timeout(3000)
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.on("request", lambda req: errors.append(req.url) if req.url.startswith("http") else None)
        # Layout and controls must work without WebGL. That also keeps these many sizes quick on a machine without a GPU.
        page.add_init_script(NO_WEBGL)
        if gallery:
            check_probe(page)
        check_layouts(page, names)
        for name in names:
            CHECKS[name].actions(page)
        if gallery:
            page.set_viewport_size({"width":390,"height":844})
            for name, file in NAMES.items():
                page.goto((folder / f"{file}.html").resolve().as_uri())
                expect(page.locator(CHECKS[name].LANDMARK).first).to_be_attached()
                if hasattr(CHECKS[name], "controls"):
                    CHECKS[name].controls(page)
            check_gallery(page, EXAMPLES / "Gallery.html")
            check_gallery(page, folder / "Design-studies.html")
        page.emulate_media(reduced_motion="no-preference")
        for name in names:
            if hasattr(CHECKS[name], "motion"):
                CHECKS[name].motion(page)
        assert not errors, errors
        check_scenes(browser, names)
        if front:
            check_front(browser)
        done = [f"{len(names) * len(SCREEN)} layouts and the controls"] * bool(names) + ["both galleries"] * gallery + ["the front page"] * front
        print(browser.browser_type.name, browser.version, "passed", " and ".join(done))
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--webkit")
    parser.add_argument("--only", choices=[*PAGES, "skill", "gallery", "front"], help="Run one part, so several can run side by side")
    args = parser.parse_args()
    run(args.folder, args.webkit, args.only)
