"""Exercise the skill's local examples with Python Playwright, without network access."""
import argparse
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from zipfile import ZipFile
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent / "ui-ux-master"
PROBE = (ROOT / "scripts/inspect.js").read_text()
PAGES = ["camera", "pinefall", "rind", "sky", "print", "app", "queue", "duo", "post", "chart"]
SCREEN = [(320,640), (390,844), (679,760), (680,760), (681,760),
          (740,680), (741,680), (768,1012), (800,360), (820,640), (821,640), (1440,900)]


SCREEN += [(w+delta,820) for w in [360,539,600,679,680,700,740,800,820]
           for delta in [-1,0,1] if w+delta not in {size[0] for size in SCREEN}]
SCREEN = list(dict.fromkeys(SCREEN))


def check_bundle(folder):
    mit = (ROOT.parent / "LICENSE").read_text()
    for name in ["Design-studies.html", "Pocket-35.html", "Pinefall.html", "Rind.html", "Overprint.html"]:
        html = (folder / name).read_text()
        assert mit in html and (ROOT / "assets/OFL.txt").read_text() in html
    with ZipFile(folder / "ui-ux-master.zip") as archive:
        assert archive.read("ui-ux-master/LICENSE").decode() == mit
        assert archive.testzip() is None
        for path in ROOT.rglob("*"):
            if path.is_file() and not path.name.startswith("."):
                assert archive.read(str(path.relative_to(ROOT.parent))) == path.read_bytes()
    for path in ROOT.rglob("*.md"):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            assert target.startswith("https://") or (path.parent / target).is_file(), (path, target)


def visit(page, name, size=(1024, 750)):
    page.set_viewport_size(dict(zip(("width","height"),size)))
    page.goto((ROOT / "assets" / f"{name}.html").as_uri())
    page.evaluate("document.fonts.ready")
    assert page.evaluate("Array.from(document.fonts).some(f => f.family==='DM' && f.status==='loaded')")


def check_geometry(page):
    page.set_content("""<button style="width:12px;height:12px"></button>
        <div style="width:12px;white-space:nowrap;overflow:hidden">long label</div>
        <div data-rail="a">One</div><div style="margin-left:2px" data-rail="a">Two</div>
        <div style="width:2400px">Wide</div>""")
    issues = {item["issue"] for item in page.evaluate(PROBE)["findings"]}
    assert {"page overflow","small target","clipped text","misaligned rail"} <= issues, issues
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
    page.set_content("<p>Shared rules")
    page.add_style_tag(path=ROOT / "assets/system.css")
    assert not page.evaluate(PROBE)["findings"]
    for name in ['before','after']:
        page.set_viewport_size(dict(width=390,height=560))
        page.goto((ROOT.parent / 'audit' / f'{name}.html').as_uri())
        flags = {item["issue"] for item in page.evaluate(PROBE)["findings"]}
        assert flags == ({"low contrast","ancestor clips text box","misaligned rail","small target",
                          "overlapping controls","off-scale spacing"} if name=='before' else set()), flags
    failures = []
    for name in PAGES:
        visit(page,name)
        assert page.locator("[data-rail]").count() >= 2, name
        for width, height in SCREEN:
            page.set_viewport_size({"width":width,"height":height})
            findings = page.evaluate(PROBE)["findings"]
            if findings:
                failures.append((name,width,findings))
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


def check_camera(page):
    for finish in ["Moss", "Chalk", "Ember"]:
        page.get_by_role("button", name=finish).click()
        expect(page.locator("#finish")).to_have_text(finish)
        expect(page.locator("body")).to_have_attribute("data-finish", finish)
        expect(page.locator(".swatch[aria-pressed=true]")).to_have_count(1)
    page.locator(".action").click()
    expect(page).to_have_url(re.compile("#lens$"))
    controls = page.locator(".settings")
    top = controls.evaluate("el => el.offsetTop")
    for stop in ["5.6", "11", "2.8"]:
        page.locator(f'[data-stop="{stop}"]').click()
        assert controls.evaluate("el => el.offsetTop") == top
        radius = float(page.locator("#iris").get_attribute("r"))
        assert not page.evaluate(PROBE)["findings"]
        assert abs(radius - 63 * 2.8 / float(stop)) < 0.001
    page.locator('a[href="#top"]').click()
    expect(page).to_have_url(re.compile("#top$"))


def check_pinefall(page):
    for index, name in [(2, "Night"), (0, "Dawn"), (1, "Dusk")]:
        button = page.get_by_role("button", name=name)
        button.click()
        expect(button).to_have_attribute("aria-pressed", "true")
        expect(page.locator("canvas").nth(index)).to_have_class("active")
        page.wait_for_function("document.querySelector('canvas.active').width > 0")
    page.locator("#inside").click()
    expect(page.locator("dialog")).to_be_visible()
    page.keyboard.press("Escape")
    expect(page.locator("dialog")).not_to_be_visible()


def check_rind(page):
    for arrow, name in [("#next","Key lime"), ("#next","Ruby grapefruit"),
                        ("#next","Blood orange"), ("#prev","Ruby grapefruit")]:
        page.locator(arrow).click()
        expect(page.locator("h1")).to_have_text(name)
        expect(page.locator("#name")).to_have_text(name.upper())
        page.locator("#facts").click()
        expect(page.locator("dialog h2")).to_have_text(name)
        expect(page.locator("#ingredients")).to_contain_text(name.split()[-1])
        page.locator(".close").click()
        expect(page.locator("dialog")).not_to_be_visible()


def check_actions(page):
    visit(page, "pinefall", (1280,720))
    check_pinefall(page)
    visit(page, "rind", (1280,720))
    check_rind(page)
    visit(page, "camera", (1280,720))
    check_camera(page)
    visit(page,"app",(390,844))
    button = page.locator("button")
    page.keyboard.press("Alt+Tab" if page.context.browser.browser_type.name == "webkit" else "Tab")
    expect(button).to_be_focused()
    assert button.evaluate("el=>parseFloat(getComputedStyle(el).outlineWidth)>=2")
    page.keyboard.press("Space")
    expect(button).to_have_attribute("aria-pressed","true")
    button.click()
    expect(button).to_have_text("Save hike")
    assert not page.evaluate(PROBE)["findings"]
    visit(page,"print",(375,750))
    for label in ["blue on lilac","burgundy on pink","pine on butter yellow"]:
        page.locator("main button").click()
        expect(page.locator("#color")).to_contain_text(label)
    visit(page,"sky",(375,750))
    assert page.evaluate("document.getAnimations().length") == 0
    page.locator("#open").press("Enter")
    message = page.locator("#letter")
    expect(message).to_be_focused()
    message.fill("The light is blue")
    page.keyboard.press("Escape")
    expect(page.locator("#open")).to_be_focused()
    page.locator("#open").press("Enter")
    expect(message).to_have_value("The light is blue")
    page.evaluate("Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject()}})")
    page.locator("#copy").click()
    expect(page.locator("output")).to_contain_text("selected text")
    page.locator("#close").click()
    visit(page,"duo",(900,640))
    page.get_by_text("Oxeye daisy").click()
    note = page.locator("textarea")
    note.fill("A new field note")
    note.evaluate("el=>el.setSelectionRange(5,5)")
    for width in [460,640,900,679,680,320]:
        page.set_viewport_size({"width":width,"height":640})
        expect(note).to_be_visible()
        expect(note).to_be_focused()
        assert note.evaluate("el=>el.selectionStart") == 5
        expect(note).to_have_value("A new field note")
    page.locator("#back").click()
    page.get_by_text("Lavender").click()
    expect(note).to_have_value("")
    page.locator("#back").click()
    page.get_by_text("Oxeye daisy").click()
    expect(note).to_have_value("A new field note")
    page.get_by_text("Save note").click()
    expect(page.get_by_role("status")).to_have_text("Saved")
    visit(page,"queue",(1024,700))
    page.get_by_role("button",name="In review",exact=True).click()
    page.get_by_role("button",name="Approve After Hours").click()
    expect(page.get_by_role("button",name="Approve The Lake Loop")).to_be_focused()
    page.get_by_role("button",name="Approved",exact=True).click()
    page.get_by_role("button",name="Undo approval for After Hours").click()
    page.locator("input").fill("no-such-job")
    page.locator("#reset").click()
    expect(page.locator(".job:visible")).to_have_count(4)
    expect(page.locator("input")).to_be_focused()


def check_motion(page):
    visit(page, 'camera')
    page.locator('[data-stop="11"]').evaluate('button=>button.click()')
    radius = "Number(document.querySelector('#iris').getAttribute('r'))"
    page.wait_for_function(f'{radius}<62 && {radius}>17')
    start, redirected = page.evaluate('''() => {
        const iris = document.querySelector('#iris')
        const start = iris.r.baseVal.value
        document.querySelector('[data-stop="5.6"]').click()
        return [start, iris.r.baseVal.value]
    }''')
    assert abs(start-redirected)<.01
    page.wait_for_function(f'Math.abs({radius}-31.5)<.001')
    expect(page.locator('#blades')).to_have_attribute('transform','rotate(17)')
    visit(page,'pinefall')
    page.locator('#night').click()
    alpha = "Number(getComputedStyle(document.querySelectorAll('canvas')[2]).opacity)"
    page.wait_for_function(f'{alpha}>.05 && {alpha}<.9')
    page.locator('#dawn').click()
    page.wait_for_function(f'{alpha}===0')
    visit(page,'rind')
    page.mouse.move(510,330)
    page.mouse.down()
    page.mouse.move(360,330,steps=6)
    page.mouse.up()
    expect(page.locator('h1')).to_have_text('Key lime')
    assert page.locator('#can').evaluate('el=>el.getAnimations().length===1')
    page.locator('#next').click()
    expect(page.locator('h1')).to_have_text('Ruby grapefruit')
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_function('document.getAnimations().length===0')
    page.locator('#prev').click()
    assert not page.evaluate('document.getAnimations().length')
    visit(page,'print')
    page.locator('#play').click()
    expect(page.locator('output')).to_have_text('100%')
    page.emulate_media(reduced_motion='no-preference')
    page.locator('#play').click()
    page.wait_for_function("parseFloat(document.querySelector('#pull').value)<98")
    page.wait_for_function("parseFloat(document.querySelector('#pull').value)>3")
    page.locator('#play').click()
    paused=page.locator('#pull').input_value()
    page.wait_for_timeout(100)
    assert page.locator('#pull').input_value()==paused
    page.locator('#pull').press('Home')
    expect(page.locator('output')).to_have_text('0%')
    page.locator('#pull').press('End')
    expect(page.locator('output')).to_have_text('100%')


def check_gallery(page, path):
    page.set_viewport_size({"width":1080,"height":820})
    page.goto(path.resolve().as_uri())
    frame = page.frame_locator("iframe")
    for i, locator in enumerate(["#camera","#times","#product","#open","figure","img",".job","#note","#disc","#profile"]):
        page.locator("nav button").nth(i).click()
        expect(frame.locator(locator).first).to_be_attached()
        expect(frame.locator("body")).to_have_css("font-family",re.compile("DM"))
        if locator == "#camera":
            frame.locator("#moss").click()
            expect(frame.locator("#finish")).to_have_text("Moss")
        if locator == "#times":
            frame.locator("#night").click()
            expect(frame.locator("#night")).to_have_attribute("aria-pressed","true")
        if locator == "#product":
            frame.locator("#next").click()
            expect(frame.locator("h1")).to_have_text("Key lime")
        if locator == "#note":
            note=frame.locator("#note")
            note.fill("Draft")
            page.get_by_label("Preview width").select_option("390")
            expect(frame.locator("#back")).to_be_visible()
            page.get_by_label("Preview width").select_option("900")
            expect(frame.locator("nav")).to_be_visible()
            expect(note).to_have_value("Draft")
    page.locator("nav button").nth(6).click()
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


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check_links():
    """Every relative link, and every link to our own site, points at a file in this repository."""
    site = "https://vibecodooor.github.io/ui-ux-master/"
    for path in [*ROOT.parent.glob("*.md"), *ROOT.parent.glob("*/README.md")]:
        for target in re.findall(r'\]\(([^)\s]+)\)|(?:src|srcset|href)="([^"]+)"', path.read_text()):
            target = "".join(target).split("#")[0]
            base = ROOT.parent if target.startswith(site) else path.parent
            target = target.removeprefix(site)
            assert target.startswith("https://") or (base / target).exists(), (path.name, target)


def check_site(browser):
    """Read the front page over HTTP, the way a visitor gets it."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=ROOT.parent))
    server.handle_error = lambda *args: None  # A browser may drop a request when it moves on.
    Thread(target=server.serve_forever, daemon=True).start()
    page = browser.new_page(reduced_motion="reduce")
    page.set_default_timeout(5000)
    problems = []
    # WebKit reports this notice for the published fan page, which we keep as it was delivered.
    notice = "ResizeObserver loop completed"
    page.on("pageerror", lambda exc: None if str(exc).startswith(notice) else problems.append(str(exc)))
    page.on("response", lambda reply: problems.append(reply.url) if reply.status >= 400 else None)
    for width in (320, 390, 768, 1280):
        page.set_viewport_size(dict(width=width, height=800))
        page.goto(f"http://127.0.0.1:{server.server_port}/")
        page.evaluate("document.fonts.ready")
        for picture in page.locator("img").all():
            if picture.is_visible():
                picture.scroll_into_view_if_needed()
                expect(picture).not_to_have_js_property("naturalWidth", 0)
        findings = page.evaluate(PROBE)["findings"]
        assert not findings, (width, findings)
    page.get_by_label("Move between").fill("80")
    expect(page.locator(".compare")).to_have_attribute("style", re.compile("80%"))
    layer = page.frame_locator("#proof").locator("[data-spacing-view]")
    expect(layer.locator("b").first).to_be_attached()
    page.locator("#spacing").click()
    expect(layer).to_have_count(0)
    page.get_by_role("button", name="Fold", exact=True).click()
    expect(page.locator("#fold")).to_have_text("Unfold")
    page.goto(f"http://127.0.0.1:{server.server_port}/#duo")
    page.reload()
    page.wait_for_url("**/Gallery.html#duo")
    page.close()
    server.shutdown()
    assert not problems, problems


def run(folder, webkit):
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
        check_geometry(page)
        check_actions(page)
        page.set_viewport_size({"width":390,"height":844})
        page.goto((folder / "Pocket-35.html").resolve().as_uri())
        check_camera(page)
        for name, check in [("Pinefall",check_pinefall), ("Rind",check_rind)]:
            page.goto((folder / f"{name}.html").resolve().as_uri())
            check(page)
        page.goto((folder / "Overprint.html").resolve().as_uri())
        page.locator("#play").click()
        expect(page.locator("output")).to_have_text("100%")
        check_gallery(page, ROOT / "Gallery.html")
        check_gallery(page, folder / "Design-studies.html")
        page.emulate_media(reduced_motion="no-preference")
        check_motion(page)
        visit(page,"sky")
        page.wait_for_function("document.getAnimations().every(a => a.playState === 'finished')", timeout=6500)
        expect(page.locator(".plane")).to_have_css("opacity","1")
        assert not errors, errors
        check_site(browser)
        print(browser.browser_type.name, browser.version, "passed",len(PAGES)*len(SCREEN),
              "layout cases, interaction checks, both galleries and the front page")
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--webkit")
    args = parser.parse_args()
    run(args.folder, args.webkit)
