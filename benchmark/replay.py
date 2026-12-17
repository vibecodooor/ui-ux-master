"""Render the published first responses in isolated offline Chromium pages."""
from collections import Counter
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright, expect

HERE = Path(__file__).resolve().parent
probe = (HERE.parent / 'ui-ux-master/scripts/inspect.js').read_text()


def exercise(page, name, guided):
    if name == 'glow':
        images = set()
        for v in [10, 100, 50]:
            page.get_by_text(f'{v}%', exact=True).click()
            images.add(page.locator('.room' if guided else '.stage').screenshot())
        assert len(images) == 3
    if name == 'studio':
        for count in range(1,5):
            if count > 1:
                page.get_by_role('button', name='Add a seat').click()
            expect(page.locator('#tot')).to_have_text(f'${24*count}')
        if not guided:
            page.locator('#name').fill('Sample')
            page.locator('#email').fill('sample@example.invalid')
        page.get_by_text('Review booking', exact=True).click()
        expect(page.locator('#rt')).to_be_visible()
        expect(page.locator('#rt')).to_have_text('$96')
    if name == 'pantry':
        tabs = page.get_by_role('tab')
        expect(tabs).to_have_count(3)
        for i in range(3):
            tabs.nth(i).click()
            page.locator('textarea').fill(f'Note {i}')
        for i in range(3):
            tabs.nth(i).click()
            expect(page.locator('textarea')).to_have_value(f'Note {i}')


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for mode in ['plain', 'guided']:
            for name in ['glow','studio','pantry']:
                for width in [390,1280]:
                    key = f'{mode}-{name}-{width}'
                    page = browser.new_page(offline=True, reduced_motion='reduce',
                                            viewport={'width':width, 'height':844})
                    page.set_default_timeout(2200)
                    page.route('**/*',lambda route:route.abort())
                    page.set_content((HERE / mode / f'{name}.html.txt').read_text())
                    page.screenshot(path=out / f'{key}.png',full_page=True)
                    row = page.evaluate(probe)
                    checks = Counter(f['issue'] for f in row['findings'])
                    try:
                        exercise(page,name,mode=='guided')
                        flow = 'pass'
                    except Exception as exc:
                        flow = str(exc).splitlines()[0]
                    results[key] = dict(flow=flow, flags=checks)
                    page.close()
        browser.close()
    print(json.dumps(results,indent=2))
    (out / 'results.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__ == '__main__':
    run(Path(sys.argv[1]))
