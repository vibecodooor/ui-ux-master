"""The Lake Loop"""
from playwright.sync_api import expect
from . import visit

LANDMARK = "#profile"


def actions(page):
    visit(page, "chart", (1600, 900))
    expect(page.locator(LANDMARK)).to_be_attached()
