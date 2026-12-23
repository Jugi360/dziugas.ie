"""Static checks, no HTTP submissions and no deployment."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from collections import Counter
import json
import re
import struct
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGES = ["index.html", "services.html", "google-ads-for-dentists.html", "portal.html", "work.html", "about.html", "contact.html", "privacy.html", "404.html"]

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, name, attrs):
        self.tags.append((name, dict(attrs)))

pages = {name: Page(ROOT / name) for name in PAGES}
errors = []
refs_checked = 0
for name, page in pages.items():
    ids = [a["id"] for _, a in page.tags if a.get("id")]
    for value, count in Counter(ids).items():
        if count > 1:
            errors.append(f"{name}: duplicate id {value}")
    for tag, a in page.tags:
        for attr in ("for", "aria-controls", "aria-labelledby"):
            if attr in a and any(ref not in ids for ref in a[attr].split()):
                errors.append(f"{name}: missing {attr} {a[attr]}")
        for attr in ("href", "src"):
            ref = a.get(attr)
            if not ref:
                continue
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            path = unquote(url.path).lstrip("/") or name
            if path not in pages and not (ROOT / path).is_file():
                errors.append(f"{name}: missing local {attr} {ref}")
            elif url.fragment and path in pages:
                anchor_ids = {b.get("id") for _, b in pages[path].tags}
                # These are virtual contact tab routes handled by site.js.
                if (path, url.fragment) not in (("contact.html", "call"), ("contact.html", "message")) and url.fragment not in anchor_ids:
                    errors.append(f"{name}: broken fragment {ref}")
            refs_checked += 1
        if tag == "img" and "alt" not in a:
            errors.append(f"{name}: image without alt")
    head_links = [a for tag, a in page.tags if tag == "link"]
    if not any(a.get("rel") == "manifest" for a in head_links):
        errors.append(f"{name}: no manifest")
    if len([a for a in head_links if a.get("rel") == "canonical"]) != 1:
        errors.append(f"{name}: missing/duplicate canonical")
    for tag, a in page.tags:
        if tag == "form" and (a.get("method") != "post" or a.get("action") != "https://api.web3forms.com/submit"):
            errors.append(f"{name}: form must post to Web3Forms")
    for tag, a in page.tags:
        if tag == "input" and a.get("name") == "access_key" and not re.fullmatch(r"[0-9a-f-]{36}", a.get("value", "")):
            errors.append(f"{name}: Web3Forms access key missing or malformed")

assert any(a.get("name") == "robots" and "noindex" in a.get("content", "") for t, a in pages["404.html"].tags if t == "meta")
manifest = json.loads((ROOT / "manifest.webmanifest").read_text())
assert manifest["display"] == "standalone" and manifest["scope"] == "./"
for icon in manifest["icons"]:
    raw = (ROOT / icon["src"]).read_bytes()
    assert raw[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", raw[16:24])
    assert icon["sizes"] == f"{width}x{height}"
for path in re.findall(r"'([^']+\.(?:html|css|js|webmanifest|png|svg|webp|woff2))'", (ROOT / "sw.js").read_text()):
    assert (ROOT / path).exists(), f"Missing service-worker resource: {path}"
tree = ET.parse(ROOT / "sitemap.xml")
assert len(list(tree.getroot())) == 8
for link in tree.getroot():
    location = link.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc").text
    assert (urlsplit(location).path.lstrip("/") or "index.html") in pages and not location.endswith("404.html")
assert not errors, "\n".join(errors)
print(f"OK: {len(pages)} HTML pages, {refs_checked} local references, unique IDs/ARIA, form POST, manifest icons, cache allowlist and 8 sitemap entries.")
