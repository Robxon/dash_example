"""Optional local Chromium checks. Installs no software and contacts only the demo."""
from pathlib import Path
import json
import logging
import sys
import threading
import time

from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

from app import create_app


def exercise(browser, mode):
    from flask import request
    original = mode == "original"
    grouped = mode == "grouped"
    app = create_app(original=original, grouped=grouped, events=True)
    delayed = threading.Event()

    @app.server.before_request
    def delay_label():
        if delayed.is_set() and request.path.endswith("_dash-update-component"):
            if "total.children" in request.get_json()["output"]:
                time.sleep(1.5)

    server = make_server("127.0.0.1", 0, app.server, threaded=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    page.set_default_timeout(10000)
    traffic, phases = [], {}

    def record(req):
        if req.url.endswith("_dash-update-component"):
            traffic.append(len(req.post_data.encode("utf-8")))

    page.on("request", record)

    def state():
        return page.evaluate("""() => ({
            label: document.querySelector('#total').innerText,
            alert: document.querySelector('#error').innerText,
            cells: [...document.querySelectorAll('#orders-table th, #orders-table td')].map(n => n.innerText),
            chart: [...document.querySelectorAll('#orders-plot .main-svg text')].map(n => n.textContent)
        })""")

    def change(control):
        page.get_by_text(control, exact=True).first.click()

    def checkpoint(name, control, label, alert=""):
        traffic.clear()
        start = time.perf_counter()
        if control is None:
            page.goto(f"http://127.0.0.1:{server.server_port}/")
        else:
            change(control)
        page.wait_for_function("""([label, alert]) =>
            document.querySelector('#total').innerText === label &&
            document.querySelector('#error').innerText === alert &&
            document.querySelectorAll('#orders-plot .main-svg text').length > 0""",
            arg=[label, alert])
        reached = time.perf_counter() - start
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(150)
        ui = state()
        assert ui["label"] == label and ui["alert"] == alert and ui["cells"]
        phases[name] = dict(requests=len(traffic), request_body_bytes=sum(traffic),
                            label_and_alert_ms=round(reached * 1000), ui=ui)
        return ui

    try:
        small = checkpoint("startup", None, "245 orders")
        large = checkpoint("large", "10 weeks", "1,410 orders")
        checkpoint("reject_a", "Invalid A", large["label"], "Cannot deliver negative quantities.")
        checkpoint("reject_b", "Invalid B", large["label"], "Choose 0 or 25.")
        assert checkpoint("repair", "None", large["label"]) == large
        if original:
            return phases

        delayed.set()
        change("2 weeks")
        page.wait_for_timeout(650)
        phases["delayed"] = state()
        change("10 weeks")
        page.wait_for_timeout(2400)
        delayed.clear()
        assert state() == large, "An older response overwrote the latest view"

        failed = []

        def intercept(route):
            if not failed and "total.children" in route.request.post_data_json["output"]:
                failed.append(True)
                route.abort()
            else:
                route.continue_()

        page.route("**/_dash-update-component", intercept)
        change("2 weeks")
        page.wait_for_timeout(1100)
        stale = state()
        assert failed and stale["label"] == large["label"]
        phases["lost_response"] = stale
        assert stale["cells"] == (large if grouped else small)["cells"]
        checkpoint("retry", "+25", "295 orders")
        assert checkpoint("restored", "None", small["label"]) == small
        return phases
    finally:
        page.close()
        server.shutdown()
        thread.join()
        server.server_close()


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if path and path.exists():
        raise SystemExit("Choose a fresh report path")
    logging.getLogger("werkzeug").setLevel(logging.ERROR)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        try:
            runs = {mode: exercise(browser, mode) for mode in ("original", "separate", "grouped")}
        finally:
            browser.close()
    for case, expected in runs["original"].items():
        for mode in ("separate", "grouped"):
            assert runs[mode][case]["ui"] == expected["ui"], (mode, case)
    if path:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as file:
            json.dump(runs, file, indent=2)
    for mode, run in runs.items():
        print(mode, "startup requests", run["startup"]["requests"],
              "body bytes", run["startup"]["request_body_bytes"])


if __name__ == "__main__":
    main()
