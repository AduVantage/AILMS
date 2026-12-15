"""Exercise a disposable, isolated Course Factory over loopback."""

import socket, tempfile, threading, time
from pathlib import Path
import uvicorn
from playwright.sync_api import sync_playwright
from apps.factory.init import initialize
from apps.factory.server import create
from apps.api.releases import load_releases

with tempfile.TemporaryDirectory() as tmp, sync_playwright() as w:
    root = Path(tmp)
    initialize(root)
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    server = uvicorn.Server(uvicorn.Config(create(root), log_level="error"))
    t = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
    t.start()
    try:
        for _ in range(100):
            if server.started:
                break
            time.sleep(0.05)
        browser = w.chromium.launch()
        page = browser.new_page()
        page.set_default_timeout(6000)

        def click(name):
            page.get_by_role("button", name=name, exact=True).click()

        for role, action in [
            ("author", "Submit"),
            ("reviewer", "Approve"),
            ("publisher", "Publish"),
        ]:
            page.goto("http://127.0.0.1:" + str(sock.getsockname()[1]))
            page.get_by_label("Workstation key").fill((root / role).read_text())
            click("Open workspace")
            click("Data Analytics")
            if role == "author":
                page.get_by_label("Course description").fill(
                    "Practice pricing decisions."
                )
                click("Save draft")
                page.get_by_text("Draft saved.", exact=False).wait_for()
            page.get_by_label("Decision note").fill("Verified pilot")
            click(action)
            page.get_by_role("button", name=action, exact=True).wait_for(
                state="detached"
            )
        with page.expect_download() as event:
            page.get_by_text("Download release", exact=False).click()
        event.value.save_as(root / "pilot.json")
        assert (
            load_releases(root, (root / "release").read_text())[
                "analytics"
            ].course.revision
            == 2
        )
        browser.close()
        print("Editorial handoff passed")
    finally:
        server.should_exit = True
        t.join(3)
