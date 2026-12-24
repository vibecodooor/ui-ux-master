"""After Hours"""
from playwright.sync_api import expect
from . import visit

LANDMARK = "#disc"


def actions(page):
    visit(page, "post", (1080, 1350))
    expect(page.locator(LANDMARK)).to_be_attached()
