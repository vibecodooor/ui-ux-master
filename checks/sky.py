"""Airletter"""
from io import BytesIO
from PIL import Image
from playwright.sync_api import expect
from . import contrast_over_art, luminance, visit

LANDMARK = "#open"
NOTE = "The light is blue"


def actions(page):
    """Write, close, reopen, copy, send and bring back. The words are never lost."""
    visit(page, "sky", (375, 750))
    assert page.evaluate("document.getAnimations().length") == 0
    opener, message, output = page.locator("#open"), page.locator("#letter"), page.locator("output")
    opener.press("Enter")
    expect(message).to_be_focused()
    expect(page.locator("#send")).to_be_disabled()
    expect(page.locator("#copy")).to_be_disabled()
    message.fill(NOTE)
    page.keyboard.press("Escape")
    expect(opener).to_be_focused()
    opener.press("Enter")
    expect(message).to_have_value(NOTE)
    page.evaluate("Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject()}})")
    page.locator("#copy").click()
    expect(output).to_contain_text("selected text")
    assert message.evaluate("box => box.value.slice(box.selectionStart, box.selectionEnd)") == NOTE
    page.locator("#send").press("Enter")
    expect(page.locator("dialog")).not_to_be_visible()
    expect(page.locator("#news")).to_contain_text("in the clouds")
    expect(opener).to_be_focused()
    expect(opener).to_have_text("Unfold your note")
    opener.press("Enter")
    expect(message).to_have_value(NOTE)
    page.locator("#close").click()
    expect(page.locator("dialog")).not_to_be_visible()


def motion(page):
    """A sheet that is called back turns around where it is, half folded or in the air."""
    page.emulate_media(reduced_motion="no-preference")
    visit(page, "sky")
    page.locator("#open").press("Enter")
    page.locator("#letter").fill(NOTE)
    page.wait_for_function("act.name === 'write' && act.u === 1")
    page.locator("#send").press("Enter")
    page.wait_for_function("act.name === 'fold' && act.q > .3")
    before, after = page.evaluate("() => { const fold = act.q; document.querySelector('#open').click(); return [fold, act.q] }")
    assert before == after, "the sheet jumps"
    expect(page.locator("#letter")).to_have_value(NOTE)
    page.wait_for_function("act.q === 0")
    page.locator("#send").press("Enter")
    page.wait_for_function("act.name === 'fold'")
    page.evaluate("act.time = .4")
    page.wait_for_function("act.name === 'fly'")
    page.evaluate("act.time = .4")
    page.wait_for_function("act.name === 'away' && act.hidden")
    expect(page.locator("#news")).to_contain_text("in the clouds")


def shot(page):
    return Image.open(BytesIO(page.locator(".sky").screenshot())).convert("RGB")


def scene(page):
    """The headline stands out from the sky it is drawn into, and the note is on the paper that carries it."""
    for size in [(390, 700), (900, 600), (1200, 760)]:
        page.set_viewport_size(dict(width=size[0], height=size[1]))
        page.wait_for_timeout(700)
        contrast_over_art(page)
        written = shot(page)
        page.evaluate("said = 0; draw()")
        empty, ratios = shot(page), []
        for a, b in zip(written.get_flattened_data(), empty.get_flattened_data()):
            if sum(a) - sum(b) > 90:
                ratios.append((luminance(a) + .05) / (luminance(b) + .05))
        ratios.sort()
        assert ratios[len(ratios) // 20] >= 3, ("headline", size, ratios[len(ratios) // 20])
        page.evaluate("said = 1; draw()")
    sheets = []
    for note in ["", "W" * 200]:
        page.evaluate("note => { letter.value = note; pose('fold', .1); }", note)
        sheets.append(sum(luminance(p) for p in shot(page).crop((450, 150, 750, 600)).get_flattened_data()))
    assert sheets[0] > sheets[1] + 200, ("no words on the sheet", sheets)
    page.evaluate("begin('fold', 1)")
    expect(page.locator("#news")).to_contain_text("in the clouds")
    page.wait_for_timeout(300)
    contrast_over_art(page)
    page.evaluate("letter.value = ''; pose('glide', 1); wake()")


def gallery(frame, page):
    frame.locator("#open").press("Enter")
    frame.locator("#letter").fill(NOTE)
    page.keyboard.press("Escape")
    frame.locator("#open").press("Enter")
    expect(frame.locator("#letter")).to_have_value(NOTE)
    frame.locator("#close").click()
