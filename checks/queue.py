"""Proof"""
from playwright.sync_api import expect
from . import visit

LANDMARK = ".job"


def actions(page):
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
