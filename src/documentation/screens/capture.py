# src/documentation/screens/capture.py
"""
Take the guide screenshots listed in shots.yaml. Runs in WSL, outside Docker,
against the local site; needs only Playwright and PyYAML (requirements-capture.txt).

    python3 src/documentation/screens/capture.py              # every shot
    python3 src/documentation/screens/capture.py S0-01 S0-03  # some shots
    python3 src/documentation/screens/capture.py --list

For each scene used by the selected shots, it first rebuilds that scene's demo
content with `seed_guide_scenes` inside the python container (--seed-cmd), so
every picture shows exactly the content shots.yaml describes. Then it logs in
as the shot's account, opens the screen at a fixed window size and 100% zoom,
runs the shot's steps, rings what `highlight` names, shows the local address
as `display_host`, and writes static/documentation/screens/<id>.png.
Exit codes: 0 all taken, 1 some shots failed, 2 setup problem.
"""
import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

import spec as shots   # same folder; no Django needed

REPO_ROOT = shots.SCREENS_DIR.parents[2]        # .../fommes (src/documentation/screens -> repo)
DEFAULT_SEED = "docker-compose exec -T python python manage.py seed_guide_scenes"
LOGIN_PATH = "/wt/cms/login/"
RING = "#f97316"

PREPARE_JS = """
([hosts, shown]) => {
  const style = document.createElement('style');
  style.textContent = `
    #djDebug, #djDebugToolbarHandle { display: none !important; }
    *, *::before, *::after { transition: none !important; animation: none !important; caret-color: transparent !important; }`;
  document.head.appendChild(style);
  const pairs = [];
  for (const h of hosts) { pairs.push(['https://' + h, 'https://' + shown], ['http://' + h, 'https://' + shown], [h, shown]); }
  const fix = s => pairs.reduce((t, [a, b]) => t.split(a).join(b), s);
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) { if (hosts.some(h => n.nodeValue.includes(h))) n.nodeValue = fix(n.nodeValue); }
  for (const el of document.querySelectorAll('input, textarea')) {
    if (el.value && hosts.some(h => el.value.includes(h))) el.value = fix(el.value);
  }
}
"""

RING_JS = """
([box, color]) => {
  const pad = 6, w = box.width + 2 * pad, h = box.height + 2 * pad;
  const ring = document.createElement('div');
  ring.className = 'guide-shot-ring';
  Object.assign(ring.style, {
    position: 'absolute', zIndex: 2147483647, pointerEvents: 'none', boxSizing: 'border-box',
    left: (box.x + window.scrollX - pad) + 'px', top: (box.y + window.scrollY - pad) + 'px',
    width: w + 'px', height: h + 'px', border: '3px solid ' + color,
    borderRadius: (w / h < 3 && h / w < 3) ? '50%' : '14px',
  });
  document.body.appendChild(ring);
}
"""


def parse_args():
    p = argparse.ArgumentParser(description="Take the guide screenshots listed in shots.yaml.")
    p.add_argument("ids", nargs="*", help="Shot ids (default: all).")
    p.add_argument("--base-url", default="http://localhost:8081", help="Local admin (backend) address.")
    p.add_argument("--frontend-url", default="http://localhost:8081", help="Local public site address (Next.js behind nginx).")
    p.add_argument("--seed-cmd", default=DEFAULT_SEED, help="Command that runs seed_guide_scenes.")
    p.add_argument("--compose-dir", default=str(REPO_ROOT), help="Where --seed-cmd runs (docker-compose folder).")
    p.add_argument("--no-seed", action="store_true", help="Use the demo content as it is.")
    p.add_argument("--headed", action="store_true", help="Show the browser while capturing.")
    p.add_argument("--list", action="store_true", help="List shots and exit.")
    return p.parse_args()


def fail(message, code=2):
    print(message, file=sys.stderr)
    sys.exit(code)


def seed(args, scene):
    """Rebuild the scene; False (with the reason printed) when that fails."""
    if args.no_seed:
        return True
    cmd = shlex.split(args.seed_cmd) + ([scene] if scene else ["--reset"])
    print(f"-- scene {scene or '(none)'}: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=args.compose_dir, text=True, capture_output=True)
    print(result.stdout.rstrip())
    if result.returncode != 0:
        lines = [l for l in result.stderr.strip().splitlines() if l.strip()]
        print(f"   scene {scene} FAILED: {lines[-1] if lines else 'see above'}", file=sys.stderr)
        return False
    return True


def read_local(name):
    path = shots.LOCAL_DIR / name
    if not path.exists():
        fail(f"{path} is missing; run seed_guide_scenes once (or drop --no-seed).")
    return json.loads(path.read_text(encoding="utf-8"))


def login(browser, args, spec, account):
    """A browser tab signed in as `account` (or not signed in, for "anonymous")."""
    view = spec.get("viewport") or {}
    context = browser.new_context(viewport={"width": view.get("width", 1440), "height": view.get("height", 900)},
                                  device_scale_factor=view.get("scale", 1), locale="en-GB")
    page = context.new_page()
    if account == shots.ANONYMOUS:
        return page
    page.goto(args.base_url + LOGIN_PATH)
    sign_in(page, account)
    if LOGIN_PATH in page.url:
        fail(f"Login as {account} failed at {args.base_url}.")
    return page


def sign_in(page, account):
    """Fill in and send the sign-in form on the current page (one retry if it is slow to appear)."""
    accounts = read_local("accounts.json")
    if account not in accounts:
        fail(f"No password for account {account} in screens/local/accounts.json; run seed_guide_scenes.")
    for attempt in (1, 2):
        try:
            page.wait_for_selector("input[name=username]", timeout=15000)
            break
        except Exception:
            if attempt == 2:
                raise
            page.reload()
    page.fill("input[name=username]", accounts[account]["login"])
    page.fill("input[name=password]", accounts[account]["password"])
    page.click("button[type=submit], input[type=submit]")
    page.wait_for_load_state("networkidle")


def run_step(page, step):
    (kind, value), = step.items()
    if kind == "sign_in":                                  # the sign-in form, as a person fills it in
        sign_in(page, value)
    elif kind == "click":
        page.locator(value).first.click()
    elif kind == "click_if":                               # click only when it is there
        target = page.locator(value).first
        if target.count() and target.is_visible():
            target.click()
    elif kind == "hover":
        page.locator(value).first.hover()
    elif kind == "fill":
        for selector, text in value.items():
            page.locator(selector).first.fill(str(text))
    elif kind == "type":                                   # rich-text editors: click, type, leave the field
        for selector, text in value.items():
            page.locator(selector).first.click()
            page.keyboard.type(str(text))
            page.evaluate("() => document.activeElement && document.activeElement.blur()")
            page.wait_for_timeout(400)                     # the editor stores its text on leaving
    elif kind == "select":
        for selector, option in value.items():
            page.locator(selector).first.select_option(str(option))
    elif kind == "wait":
        page.wait_for_timeout(int(value))
    elif kind == "press":
        page.keyboard.press(value)
    elif kind == "wait_for":
        page.locator(value).first.wait_for()
    elif kind == "scroll_to":
        page.locator(value).first.scroll_into_view_if_needed()
    page.wait_for_load_state("networkidle")


def take(page, args, spec, shot_id, shot, ids):
    try:
        path = shot["open"].format(**ids)
    except KeyError as exc:
        raise RuntimeError(f"`open` names {exc}, which scene {shot.get('scene')!r} does not build")
    base = args.frontend_url if shot.get("site") == "frontend" else args.base_url
    page.goto(base + path)
    page.wait_for_load_state("networkidle")
    for step in shot.get("steps") or []:
        run_step(page, step)
    page.evaluate("() => document.querySelectorAll('.guide-shot-ring').forEach(r => r.remove())")
    hosts = [urlsplit(args.base_url).netloc, urlsplit(args.frontend_url).netloc] + list(spec.get("local_hosts") or [])
    page.evaluate(PREPARE_JS, [hosts, spec.get("display_host", "fommes.org")])

    if shot.get("hide"):
        page.add_style_tag(content=", ".join(shot["hide"]) + " { visibility: hidden !important; }")

    clip = None
    crop = shot.get("crop")
    if not crop and shot.get("highlight"):                 # bring what is ringed into the window
        page.locator(shot["highlight"][0]).first.scroll_into_view_if_needed()
    if crop:
        target = page.locator(crop).first
        target.scroll_into_view_if_needed()
        box = target.bounding_box()
        margin = shot.get("margin", 16)
        view = page.viewport_size
        x, y = max(box["x"] - margin, 0), max(box["y"] - margin, 0)
        clip = {"x": x, "y": y,
                "width": min(box["x"] + box["width"] + margin, view["width"]) - x,
                "height": min(box["y"] + box["height"] + margin, view["height"]) - y}
    for selector in shot.get("highlight") or []:
        box = page.locator(selector).first.bounding_box()
        if box is None:
            raise RuntimeError(f"highlight {selector!r} is not visible")
        page.evaluate(RING_JS, [box, RING])
    page.wait_for_timeout(150)
    shots.PNG_DIR.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(shots.png_path(shot_id)), clip=clip, animations="disabled")


def main():
    sys.stdout.reconfigure(line_buffering=True)            # keep output in order when piped
    args = parse_args()
    spec = shots.load()
    errors = shots.validate(spec)
    if errors:
        fail("shots.yaml problems:\n  " + "\n  ".join(errors))
    selected = args.ids or list(spec["shots"])
    unknown = [i for i in selected if i not in spec["shots"]]
    if unknown:
        fail(f"Unknown shot(s): {', '.join(unknown)}")
    if args.list:
        for i in selected:
            s = spec["shots"][i]
            print(f"{i}: {s['title']} [{s['account']}, scene {s.get('scene') or '-'}]{' (draft)' if s.get('draft') else ''}")
        return

    by_scene = {None: []}                                   # shots without a scene first
    for i in selected:
        by_scene.setdefault(spec["shots"][i].get("scene"), []).append(i)
    if not by_scene[None]:
        del by_scene[None]

    from playwright.sync_api import sync_playwright

    failed = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=not args.headed)
        for scene, ids_ in by_scene.items():
            if not seed(args, scene):
                failed.extend(ids_)
                for shot_id in ids_:
                    print(f"   {shot_id}: FAILED: scene {scene} could not be built", file=sys.stderr)
                continue
            page_ids = {}
            if scene:
                built = read_local("scene-ids.json")
                page_ids = dict(built["pages"])
                for key, url in (built.get("urls") or {}).items():       # {url_<key>}: the page's path
                    if url:
                        page_ids[f"url_{key}"] = urlsplit(url).path
            sessions = {}
            for shot_id in ids_:
                shot = spec["shots"][shot_id]
                try:
                    if shot["account"] not in sessions:
                        sessions[shot["account"]] = login(browser, args, spec, shot["account"])
                    take(sessions[shot["account"]], args, spec, shot_id, shot, page_ids)
                    print(f"   {shot_id}: {shot['title']} -> {shots.png_path(shot_id).name}")
                except Exception as exc:              # keep going; report at the end
                    failed.append(shot_id)
                    print(f"   {shot_id}: FAILED: {exc}", file=sys.stderr)
            for page in sessions.values():
                page.context.close()
        browser.close()
    print(f"\n{len(selected) - len(failed)} of {len(selected)} shot(s) taken into {shots.PNG_DIR}.")
    if failed:
        print(f"Failed: {', '.join(failed)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
