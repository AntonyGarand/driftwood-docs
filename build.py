#!/usr/bin/env python3
"""Build the Driftwood user guide.

Reads:
  content/*.html          the hand-written text of each page (HTML fragments)
  data/screenshots.json   one entry per screenshot: file, note, caption, sections, visible_text
  data/feature-map.md     the feature map (all features, grouped by menu)

Writes the finished pages (*.html) into the repository root, ready for GitHub Pages.

Usage:
  python build.py                     rebuild every page
  python build.py --images DIR        first convert DIR/*.png to images/*.webp (only names
                                      that are listed in data/screenshots.json), then rebuild

Placeholders inside content/*.html:
  {{shot NAME}} ... {{/shot}}   a screenshot with the text between the tags beside it
  {{fig NAME}}                  a screenshot with only its caption
  {{notices}}                   the two notices (unofficial; emulator screenshots)
  {{features}}                  the full, filterable feature reference
  {{guide-list}}                the ordered list of guide pages
NAME is the screenshot's file name without extension, e.g. tour-01.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_TITLE = "Driftwood user guide"
VERSION = "Driftwood 2.3.1 (build 53)"
REPO_URL = "https://github.com/AntonyGarand/driftwood-docs"

# Pages in the order a new owner meets things: (file, nav title, page title, short description)
PAGES = [
    ("index", "Start here", "Driftwood user guide",
     "What Driftwood is, what you need, and how this guide is ordered."),
    ("home-screen", "The Home screen", "The Home screen",
     "The top bar, the Home cards and the floating buttons."),
    ("quick-settings", "Quick settings (swipe down)", "Quick settings: swipe down from the top edge",
     "The hidden sheet you pull down from the top of the screen."),
    ("dock", "The dock and its spaces", "The dock, the five spaces and the shortcut strip",
     "Home, Drive, Media, Car and Apps, and the strip at the end of the dock."),
    ("profiles", "Who's driving", "Who's driving: driver profiles",
     "The driver question at start, and what a profile keeps."),
    ("first-start", "First start: tour and Drive check", "First start: the ten-step tour and the Drive check",
     "Installing, the first-start tour step by step, and checking that driving features are set up."),
    ("day-one", "Settings for day one", "Settings to look at on day one",
     "The settings worth checking first, in priority order."),
    ("drive", "Drive: Navigate, Route, Charge", "The Drive space: Navigate, Route and Charge",
     "Turn-by-turn navigation, trip planning and chargers."),
    ("media", "Media: Listen, Watch", "The Media space: Listen and Watch",
     "Music from apps or Bluetooth, karaoke, and video while parked."),
    ("car", "Car: Controls, Battery, Climate, Road", "The Car space: Controls, Battery, Climate and Road",
     "The car's health, the battery dashboard and history, climate and Road view."),
    ("apps", "Apps: Apps, Store, Help, Send to car", "The Apps space: Apps, Store, Help and Send to car",
     "Every installed app, the Driftwood Store, the built-in guide and file transfer from a phone."),
    ("settings", "Settings reference", "Settings reference: all 33 groups",
     "Every Settings group, in the order of the list, with its rows."),
    ("features", "Feature reference", "Feature reference",
     "All features of Driftwood with their IDs, searchable and filterable."),
    ("developer", "Developer tools (advanced)", "Developer tools (advanced users)",
     "Dashcam (test) and the developer tools page, shown only with Developer options on."),
    ("about", "About this guide", "About this guide",
     "The version documented, how the screenshots were taken, and the disclaimer."),
    ("changelog", "What's new (changelog)", "What's new in Driftwood",
     "What changed between Driftwood builds: builds 53, 44, 39, 38 and 30."),
]

# Caption edits: replace the manifest caption where it needs to be clearer or more exact.
# Empty since build 38: every picture uses the caption of the reviewed screenshot manifest.
CAPTION_EDITS = {
}

# Notes about the emulator, shown under a caption where the picture could confuse a reader.
EMULATOR_NOTES = {
    "home": "The \"Demo car\" chip and the 12.7 V reading are sample values from the emulator.",
    "quick-settings": "\"AndroidWifi\", \"Demo car\" and 12.6 V are emulator values; on the car you see your own network and readings.",
    "tab-navigate": "The emulator has no Ocean Live sign-in, so it shows the sign-in prompt instead of the map.",
    "tab-charge": "The list of chargers near the emulator's position and “– kW” for the unnamed stations come from "
                  "the emulator, whose car data is the Demo car. On a car the list is around the car.",
    "tab-battery": "Many values show \"--\" because the demo car sends no live data. The dashboard's 78 % and 344 km "
                   "and the Charging line's 60 % and 178 mi are separate demo values, in different units.",
    "battery-charging-card": "\"Not in Demo\" and the greyed charge-limit and charge-rate buttons appear because "
                             "the emulator runs the demo car.",
    "battery-details": "Dashes and \"Updated: never\" are expected here: the demo car sends no live pack data. "
                       "Charge and range differ from the dashboard picture: all of them are demo values.",
    "battery-history": "The trip list is empty because the emulator has never driven.",
    "tab-car": "The values come from the demo car, not from a real Ocean.",
    "tab-climate": "The values come from the demo car; tags such as \"unconfirmed\" mark readings not yet checked on a car.",
    "tab-road": "No vehicles are shown because the emulator has no driver-assist data.",
    "media-bluetooth": "\"This car has no Bluetooth adapter for Driftwood\" is the emulator speaking; it has no Bluetooth.",
    "set-01-car-data": "On the car, the source can also be the car's own head unit.",
    "set-08-camping-mode": "The line “Parking brake: The car reports code 0 (its meaning is not confirmed on this car yet). "
                           "Check the parking brake lamp” shows a value of the emulator's simulated car.",
    "set-09-fisker-s-launcher": "“Fisker's launcher: not found on this screen” appears above the commands because the "
                                "emulator has no Fisker app.",
    "set-10-charging": "\"Not in Demo\" and the dimmed controls appear because the emulator runs the demo car.",
    "set-11-tires": "“Off” on the four tire warning lamps, “code 0 (before: code 0)” for the calibration and "
                    "the greyed “Reset tire pressures” with “Not in Demo” are the emulator's demo car.",
    "set-18-wi-fi": "\"AndroidWifi\" is the emulator's network.",
    "set-05-start-with-the-car": "The app list is the emulator's; on the car you see the apps installed there.",
    "apps-shortcuts": "The apps in the grid are the emulator's own (Calculator, Dev Tools, ICC Simulator and so on).",
    "tab-apps": "The apps in the grid are the emulator's own.",
    "drive-check": "The crosses are expected on the emulator; on the car each item should read as a tick once set up.",
    "tour-03": "The “Car data bridge” check reads “On” and has no Set up button because the emulator's simulator "
               "already answers the bridge; on a car without the bridge the step shows the button.",
    "tour-04": "\"Not yet\" reflects the emulator at the time of the picture.",
    "send-to-car": "The code and the address change every time, and the pale strips at the top and bottom are "
                   "Android's own bars.",
    "dev-adb-on-this-car": "\"ADB didn't answer\" is the emulator's status, not a problem.",
    "dev-boot-lock": "\"Unknown\" and the build line come from the emulator.",
    "dev-performance": "The frame numbers come from the emulator and look much worse than on a car.",
    "dev-car-data-vhal": "“1627 properties” is the emulator simulator's count (a car's bridge reports more).",
    "set-30-updates": "The Status line “Installing the Driftwood app 2.4.1 (build 57) Seat heat: 1 is low and... "
                      "(it restarts)” is the app's own status line on the emulator. It names a newer build than the "
                      "one this guide describes; this guide does not describe build 57.",
    "set-03-driver-display": "The emulator is taken for the car, so the picture shows the group for the car's own "
                             "driver display, with “Google Maps and Waze” and its Allow button.",
    "set-31-about": "The version reads “Driftwood app 2.3.1 (build 53)”, the build this guide describes.",
    "watch-ai-box-wifi": "The emulator has no AI box, so the page can only say that it is looking. With a box, it "
                         "shows the box's picture.",
    "watch-ai-box-usb": "The emulator has no AI box, so the page asks you to plug one in.",
    "dev-remote-diagnostics": "Taken with Developer options on.",
    "dev-commands": "Taken with Developer options on; “Reconnect automatically” is off, as after the update. "
                    "The addresses are placeholders.",
    "dev-network-check": "Taken with Developer options on, before a check has run; the computer address is a "
                         "placeholder.",
    "dev-app-library": "Taken with Developer options on; the Library ID is cut short until you tap “Show full ID”.",
}

NOTICES = """<div class="notices">
<div class="notice notice-unofficial" role="note">
<p><strong>Unofficial guide.</strong> This is a community-made guide. It is not affiliated with, endorsed by or
supported by Fisker, nor by the Ocean Live project that makes Driftwood.</p>
</div>
<div class="notice notice-emulator" role="note">
<p><strong>About the screenshots.</strong> Every picture was taken on an Android emulator running
<strong>Driftwood 2.3.1 (build 53)</strong>, not in a car, in the app's dark night look (the default “Driftwood”
theme is light by day and dark at night). The pictures therefore show a <em>Demo car</em> and
placeholder texts where a real car shows real values: for example “Sign in to Ocean Live”,
“Not in Demo”, dashes instead of readings, and 12.6 V or 12.7 V for the
12 V battery. The thin Android bars at the very top and bottom of each picture belong to the emulator.</p>
</div>
</div>"""


# ---------------------------------------------------------------- helpers

def esc(s):
    return html.escape(s, quote=True)


def load_shots():
    data = json.loads((ROOT / "data" / "screenshots.json").read_text(encoding="utf-8"))
    return {Path(s["file"]).stem: s for s in data["screenshots"]}


def caption_of(name, shot):
    return CAPTION_EDITS.get(name, shot["caption"])


def figure(name, shots, used):
    if name not in shots:
        raise SystemExit(f"Unknown screenshot in content: {name}")
    used.add(name)
    s = shots[name]
    cap = caption_of(name, s)
    w, h = s.get("width", 1080), s.get("height", 1920)
    emu = EMULATOR_NOTES.get(name)
    emu_html = f'<span class="emu"><span class="emu-label">Emulator:</span> {esc(emu)}</span>' if emu else ""
    return (
        f'<figure class="shot" id="shot-{name}">'
        f'<a class="zoom" href="images/{name}.webp">'
        f'<img src="images/{name}.webp" alt="{esc(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
        f'<span class="visually-hidden"> (open full size)</span></a>'
        f'<figcaption>{esc(cap)}{emu_html}</figcaption></figure>'
    )


def render_content(text, shots, used):
    def shot_block(m):
        return (f'<div class="pair">{figure(m.group(1), shots, used)}'
                f'<div class="pair-text">{m.group(2).strip()}</div></div>')

    text = re.sub(r"\{\{shot ([\w-]+)\}\}(.*?)\{\{/shot\}\}", shot_block, text, flags=re.S)
    text = re.sub(r"\{\{fig ([\w-]+)\}\}",
                  lambda m: f'<div class="pair solo">{figure(m.group(1), shots, used)}</div>', text)
    text = text.replace("{{notices}}", NOTICES)
    if "{{guide-list}}" in text:
        items = "".join(
            f'<li><a href="{f}.html">{esc(nav)}</a>: {esc(desc)}</li>'
            for f, nav, _t, desc in PAGES[1:])
        text = text.replace("{{guide-list}}", f'<ol class="guide-list">{items}</ol>')
    if "{{features}}" in text:
        text = text.replace("{{features}}", render_features())
    return text


# ---------------------------------------------------------------- feature map

def inline_md(s, link_ids=True):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    if link_ids:
        s = re.sub(r"\b([A-Z]{2,5}-\d{2})\b", r'<a href="#\1">\1</a>', s)
    return s


def slug(s):
    s = re.sub(r"[^\w\s-]", "", s.lower()).strip()
    return re.sub(r"[\s]+", "-", s)


def parse_feature_map():
    """Return (blocks, count). Blocks: ('h', level, text) / ('p', text) / ('table', header, rows)."""
    lines = (ROOT / "data" / "feature-map.md").read_text(encoding="utf-8").splitlines()
    blocks, i, count = [], 0, 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("|"):
            tbl = []
            while i < len(lines) and lines[i].startswith("|"):
                tbl.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            header, rows = tbl[0], [r for r in tbl[2:]]
            if header[0] == "ID":
                count += len(rows)
            blocks.append(("table", header, rows))
            continue
        m = re.match(r"^(#{1,4}) (.*)", line)
        if m:
            blocks.append(("h", len(m.group(1)), m.group(2)))
        elif line.strip() and line.strip() != "---" and not line.startswith("- ["):
            blocks.append(("p", line))
        i += 1
    return blocks, count


def render_features():
    blocks, count = parse_feature_map()
    out = []
    # Skip the document title, App/Purpose lines and the contents list: the page has its own.
    started = False
    areas = []
    for b in blocks:
        if b[0] == "h" and b[1] == 2 and b[2] != "Contents":
            started = True
        if not started:
            continue
        if b[0] == "h":
            if b[2] == "Contents":
                continue
            level = b[1] + 0  # ## -> h2, ### -> h3
            hid = "fm-" + slug(b[2])
            if b[1] == 2 and re.match(r"\d+\.", b[2]):
                areas.append((hid, b[2]))
                out.append(f'</section><section class="fm-area" id="{hid}">' if areas[:-1] else
                           f'<section class="fm-area" id="{hid}">')
                out.append(f'<h2>{inline_md(b[2], False)}</h2>')
            elif b[1] == 2:
                out.append(f'<h2 id="{hid}">{inline_md(b[2], False)}</h2>')
            else:
                out.append(f'<h{level} id="{hid}">{inline_md(b[2], False)}</h{level}>')
        elif b[0] == "p":
            out.append(f'<p>{inline_md(b[1])}</p>')
        else:
            _, header, rows = b
            is_feat = header[0] == "ID"
            cls = "fm-table" if is_feat else "legend"
            th = "".join(f'<th scope="col">{esc(h)}</th>' for h in header)
            body = []
            for r in rows:
                if is_feat:
                    fid = r[0]
                    tds = [f'<th scope="row"><a class="fid" href="#{fid}">{esc(fid)}</a></th>'] + \
                          [f"<td>{inline_md(c)}</td>" for c in r[1:]]
                    body.append(f'<tr id="{fid}" class="feat">{"".join(tds)}</tr>')
                else:
                    body.append("<tr>" + "".join(f"<td>{inline_md(c, False)}</td>" for c in r) + "</tr>")
            out.append(f'<div class="table-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead>'
                       f'<tbody>{"".join(body)}</tbody></table></div>')
    if areas:
        out.append("</section>")
    options = "".join(f'<option value="{hid}">{esc(t)}</option>' for hid, t in areas)
    tags = ["Car", "Any", "HW", "Dev", "Park", "Bridge", "Sign-in", "Net", "OBD", "Cam"]
    tag_opts = "".join(f'<option value="{t}">{t}</option>' for t in tags)
    controls = f"""<form class="fm-filter" role="search" onsubmit="return false">
<div class="field"><label for="fm-q">Search features</label>
<input id="fm-q" type="search" placeholder="ID, name or words, e.g. SET-04, charger, Park" autocomplete="off"></div>
<div class="field"><label for="fm-area">Area</label>
<select id="fm-area"><option value="">All areas</option>{options}</select></div>
<div class="field"><label for="fm-need">Needs</label>
<select id="fm-need"><option value="">Anything</option>{tag_opts}</select></div>
<p class="fm-count" id="fm-count" aria-live="polite">{count} features</p>
</form>"""
    toc = "".join(f'<li><a href="#{hid}">{esc(t)}</a></li>' for hid, t in areas)
    return (controls + f'<nav class="fm-toc" aria-label="Feature areas"><ul>{toc}</ul></nav>'
            + "\n".join(out))


# ---------------------------------------------------------------- layout

def layout(idx, body):
    f, nav, title, desc = PAGES[idx]
    navitems = []
    for j, (pf, pnav, _t, _d) in enumerate(PAGES):
        cur = ' aria-current="page"' if j == idx else ""
        cls = ' class="adv"' if pf == "developer" else ""
        navitems.append(f'<li{cls}><a href="{pf}.html"{cur}><span class="num">{j}</span> {esc(pnav)}</a></li>'
                        if j else f'<li><a href="index.html"{cur}>{esc(pnav)}</a></li>')
    prev_link = next_link = ""
    if idx > 0:
        p = PAGES[idx - 1]
        prev_link = f'<a class="prev" href="{p[0]}.html"><span>Previous</span> {esc(p[1])}</a>'
    if idx < len(PAGES) - 1:
        n = PAGES[idx + 1]
        next_link = f'<a class="next" href="{n[0]}.html"><span>Next</span> {esc(n[1])}</a>'
    full_title = title if f == "index" else f"{title} | {SITE_TITLE}"
    script = '<script src="assets/site.js" defer></script>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)} Unofficial, community-made guide to {VERSION} for the Fisker Ocean.">
<meta name="color-scheme" content="light dark">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
{script}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<a class="brand" href="index.html"><img src="assets/icon.svg" alt="" width="28" height="28"> {SITE_TITLE}</a>
<span class="badge">Unofficial · {VERSION}</span>
<details class="menu"><summary>Contents</summary>
<nav aria-label="Guide pages (menu)"><ol>{"".join(navitems)}</ol></nav></details>
</header>
<div class="wrap">
<nav class="sidebar" aria-label="Guide pages"><ol>{"".join(navitems)}</ol></nav>
<main id="main" tabindex="-1">
<h1>{esc(title)}</h1>
{body}
<nav class="pager" aria-label="Previous and next page">{prev_link}{next_link}</nav>
</main>
</div>
<footer class="site-footer">
<p>Unofficial community guide to {VERSION}. Not affiliated with Fisker or with Ocean Live.
Screenshots taken on an Android emulator. <a href="about.html">About this guide</a> ·
<a href="{REPO_URL}">Source on GitHub</a></p>
</footer>
<dialog id="lightbox" aria-label="Screenshot at full size">
<form method="dialog"><button class="lb-close" aria-label="Close">×</button></form>
<img alt="">
<p class="lb-cap"></p>
<a class="lb-open" href="#">Open the image file</a>
</dialog>
</body>
</html>
"""


# ---------------------------------------------------------------- images

def import_pngs(src_dir, shots):
    from PIL import Image
    src = Path(src_dir)
    n = 0
    for name in shots:
        png = src / f"{name}.png"
        if png.exists():
            im = Image.open(png).convert("RGB")
            im.save(ROOT / "images" / f"{name}.webp", "WEBP", quality=80, method=6)
            shots[name]["width"], shots[name]["height"] = im.size
            n += 1
    print(f"Converted {n} PNG files to WebP.")


def main():
    shots = load_shots()
    if "--images" in sys.argv:
        import_pngs(sys.argv[sys.argv.index("--images") + 1], shots)
    used = set()
    for idx, (f, *_rest) in enumerate(PAGES):
        src = ROOT / "content" / f"{f}.html"
        body = render_content(src.read_text(encoding="utf-8"), shots, used)
        (ROOT / f"{f}.html").write_text(layout(idx, body), encoding="utf-8", newline="\n")
    missing = sorted(set(shots) - used)
    for name in shots:
        if not (ROOT / "images" / f"{name}.webp").exists():
            print(f"WARNING: images/{name}.webp is missing")
    _b, count = parse_feature_map()
    print(f"Built {len(PAGES)} pages; {len(used)} of {len(shots)} screenshots used; {count} features.")
    if missing:
        print("Screenshots not used on any page:", ", ".join(missing))


if __name__ == "__main__":
    main()
