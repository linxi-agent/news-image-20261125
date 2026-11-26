#!/usr/bin/env python3
"""Render + hard-validate the 20261125 poster (headless-shell CLI route)."""
import hashlib, json, re, subprocess
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
CHROME = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell"

data = json.loads((HERE / "data.json").read_text())
tpl = (HERE / "template.html").read_text()

# ---- pre-render validation: reject, never crop ----
assert 1 + len(data["secondaries"]) + len(data["briefs"]) == 15, "event count must be 15"
assert len(data["lead"]["headline"]) <= 64, "headline over 64 chars"
assert len(data["secondaries"]) == 4 and len(data["briefs"]) == 10
for s in data["secondaries"]:
    assert s["head"] and s["text"], "secondary missing field"
for b in data["briefs"]:
    assert b["tag"] and b["text"], "brief missing field"
body_chars = sum(len(p) for p in data["lead"]["body"])
assert 1000 <= body_chars <= 1900, f"lead body {body_chars} chars out of range"
print(f"pre-checks ok: 15 events, headline {len(data['lead']['headline'])} chars, lead body {body_chars} chars")

built = HERE / "built.html"
built.write_text(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False)))

def chrome(args):
    return subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-sandbox",
                           "--hide-scrollbars", *args], check=True, capture_output=True, text=True)

def shot(out):
    chrome(["--window-size=1024,1024", "--force-device-scale-factor=1",
            f"--screenshot={out}", "--virtual-time-budget=5000", built.as_uri()])

shot(HERE / "entry-v1.png")
shot(HERE / "entry-v1b.png")
a, c = (HERE / "entry-v1.png").read_bytes(), (HERE / "entry-v1b.png").read_bytes()
assert a == c, "double render differs"
print("double-render byte-identical:", hashlib.sha256(a).hexdigest()[:16], f"({len(a)} bytes)")

dom = chrome(["--window-size=1024,1024", "--dump-dom", "--virtual-time-budget=5000", built.as_uri()]).stdout
m = re.search(r'id="metrics"[^>]*>(.*?)</div>', dom, re.S)
assert m, "metrics missing"
met = json.loads(m.group(1))
print("metrics:", met)
assert met["font"] > 0, "lead body never fit"
assert abs(met["gap"]) <= 14, f"fill gap {met['gap']}px"
assert met["overflow"] <= 1, f"horizontal overflow {met['overflow']}px"
assert met["briefsBottom"] <= 998, f"briefs spill: bottom {met['briefsBottom']}"

im = Image.open(HERE / "entry-v1.png")
assert im.size == (1024, 1024), im.size
im.resize((256, 256)).save(HERE / "entry-v1-small.png")
print("OK: 1024x1024, all hard validations passed")
