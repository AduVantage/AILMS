"""Run against a disposable development instance with Playwright Chromium."""

import os
from uuid import uuid4
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    browser = w.chromium.launch(channel=os.getenv("BROWSER_CHANNEL") or None)
    p = browser.new_page(viewport={"width": 1280, "height": 820})
    base = os.getenv("ACADEMY_URL", "http://127.0.0.1:3000")
    p.goto(base)

    def click(text):
        p.get_by_text(text, exact=True).first.click()

    p.locator("article").first.wait_for()
    click("Sign in ↗")
    click("Create a test account")
    p.locator("[name=name]").fill("pilot" + uuid4().hex[:12])
    p.locator("[name=password]").fill(uuid4().hex)
    p.get_by_role("button", name="Create account", exact=True).click()
    p.locator("article").filter(has_text="O Level Physics").locator("button").click()
    click("Start preview →")
    click("Try the experiment →")
    for x, y, answer in [(10, 2, 5), (20, 5, 4), (50, 10, 5), (0, 8, 0)]:
        p.locator("input[type=range]").first.fill(str(x))
        p.locator("input[type=range]").last.fill(str(y))
        assert p.locator("output").inner_text() == f"{answer} m/s²"
    p.locator("textarea").fill("Saved note")
    p.get_by_label("Bookmark this lesson").check()
    click("Save progress")
    p.get_by_text("Progress saved").wait_for()
    p.reload()
    p.get_by_text("Sign out", exact=True).wait_for()
    click("My learning")
    p.locator("article button").first.click()
    click("Resume lesson →")
    assert p.locator("textarea").input_value() == "Saved note"
    assert p.get_by_label("Bookmark this lesson").is_checked()
    click("Check understanding →")
    p.locator("input[type=number]").fill("20")
    click("Submit answer")
    p.get_by_text("Try again.", exact=False).wait_for()
    if os.getenv("TUTOR_PROVIDER") == "demo":
        p.get_by_label("Your question").fill("What should I check?")
        click("Ask for 1 test credit")
        p.get_by_text("Which part of the formula", exact=False).wait_for()
        p.get_by_text("4 test credits left", exact=False).wait_for()
    click("Show a prepared hint")
    p.locator("input[type=number]").fill("4")
    click("Submit answer")
    p.get_by_text("Correct.", exact=False).wait_for()
    p.set_viewport_size({"width": 390, "height": 840})
    assert p.evaluate("document.body.scrollWidth") == 390
    click("← Course outline")
    click("Enrol free")
    p.get_by_text("Enrolled", exact=True).wait_for()
    click("Start timed practice")
    p.locator('input[name="motion"]').fill("4")
    p.locator('input[name="traction"]').fill("27")
    click("Finish practice")
    p.get_by_text("2 of 2 correct", exact=True).wait_for()
    assert p.evaluate("document.body.scrollWidth") == 390
    click("Start lesson →")
    p.get_by_role("heading", name="Designing for acceleration").wait_for()
    click("Try the experiment →")
    click("Check understanding →")
    p.locator("input[type=number]").fill("27")
    click("Submit answer")
    p.get_by_text("Correct.", exact=False).wait_for()
    click("My learning")
    p.get_by_text("2 of 2 passed · Enrolled").wait_for()
    click("Explore")
    assert p.evaluate("document.body.scrollWidth") == 390
    p.set_viewport_size({"width": 1280, "height": 820})
    p.on("pageerror",lambda e:print("Page error",str(e)[:250]))
    p.on("console",lambda msg:print("Console",msg.text[:250]) if msg.type=="error" else None)
    p.locator("article").filter(has_text="Python & SQL").locator("button").click()
    click("Enrol free")
    p.get_by_text("Enrolled", exact=True).wait_for()
    for start, solution in [
        ("Start preview →", "print(sum(amounts))"),
        ("Start lesson →", "SELECT SUM(amount) FROM sales;"),
    ]:
        click(start)
        click("Try the experiment →")

        def execute(expected):
            click("Run code")
            try:
                p.locator(".lab pre").filter(has_text=expected).wait_for(timeout=11000)
            except Exception:
                print("Lab response",p.locator(".lab pre").inner_text()[:300])
                raise

        execute("Try again")
        p.get_by_label("Lab code").fill(solution)
        execute("40")
        p.get_by_label("Order A").fill("20")
        execute("45")
        click("Reset code")
        execute("Try again")
        click("← Course outline")
    browser.close()
    print("Learner journey passed")
