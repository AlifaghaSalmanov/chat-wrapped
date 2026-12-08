#!/usr/bin/env python3
"""Google Fonts-dan Inter və Space Grotesk woff2 fayllarını vendor/fonts/-a endirir (bir dəfəlik).

build.py bu faylları index.html-in içinə base64 kimi yerləşdirir, ona görə səhifə
heç bir şrift serverinə sorğu göndərmir. İstifadə:  python3 tools/fetch_fonts.py
"""
import re, urllib.request
from pathlib import Path

CSS_URL = ("https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700"
           "&family=Inter:wght@400;600;800;900&display=swap")
LICENSES = {"Inter": "https://raw.githubusercontent.com/google/fonts/main/ofl/inter/OFL.txt",
            "SpaceGrotesk": "https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/OFL.txt"}
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
OUT = Path(__file__).resolve().parent.parent / "vendor" / "fonts"

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
        return r.read()

css = get(CSS_URL).decode()
faces = {}   # (ailə, url) -> {subset, çəkilər, unicode-range}
for subset, body in re.findall(r"/\* ([\w-]+) \*/\s*@font-face \{(.*?)\}", css, re.S):
    fam = re.search(r"font-family: '([^']+)'", body)[1]
    url = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+\.woff2)\)", body)[1]
    f = faces.setdefault((fam, url), {"subset": subset, "w": set(), "range": re.search(r"unicode-range: ([^;]+);", body)[1]})
    f["w"].add(int(re.search(r"font-weight: (\d+)", body)[1]))

OUT.mkdir(parents=True, exist_ok=True)
for old in OUT.glob("*.woff2"): old.unlink()
rules = []
for (fam, url), f in faces.items():
    name = f"{fam.replace(' ', '')}-{f['subset']}.woff2"
    (OUT / name).write_bytes(get(url))
    w = f"{min(f['w'])} {max(f['w'])}" if len(f["w"]) > 1 else str(min(f["w"]))
    rules.append(f"@font-face {{ font-family: '{fam}'; font-style: normal; font-weight: {w}; font-display: swap;\n"
                 f"  src: url({name}) format('woff2');\n  unicode-range: {f['range']}; }}")
    print(f"{name:34} {w:8} {(OUT / name).stat().st_size // 1024:4} KB")
(OUT / "fonts.css").write_text("/* Google Fonts-dan endirilib: tools/fetch_fonts.py */\n" + "\n".join(rules) + "\n")
for fam, url in LICENSES.items():
    (OUT / f"OFL-{fam}.txt").write_bytes(get(url))
print("fonts.css:", len(rules), "@font-face")
