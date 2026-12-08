#!/usr/bin/env python3
"""src.html + vendor/ (sql.js, şriftlər) -> index.html (tək fayl, heç bir serverə sorğu göndərmir).

İstifadə:  python3 build.py
"""
import base64, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE / "vendor"
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()

src = (HERE / "src.html").read_text(encoding="utf-8")
for mark in ("/*__FONTS__*/", "/*__SQLJS__*/", "/*__WASM__*/"):
    assert src.count(mark) == 1, mark

# sql.js
js = (V / "sql-wasm.js").read_text(encoding="utf-8").replace("</script", "<\\/script")
sql_license = (V / "LICENSE-sql.js").read_text(encoding="utf-8").strip()
assert "*/" not in sql_license
sqljs = "/* sql.js 1.17.0 — https://github.com/sql-js/sql.js\n\n" + sql_license + "\n*/\n" + js

# şriftlər: fonts.css-dəki url(fayl.woff2) -> data: URI
F = V / "fonts"
css = re.sub(r"url\(([\w.-]+\.woff2)\)", lambda m: f"url(data:font/woff2;base64,{b64(F / m[1])})",
             (F / "fonts.css").read_text(encoding="utf-8"))
assert "url(http" not in css and "</style" not in css
licenses = "\n\n".join(f"{p.name}\n\n{p.read_text(encoding='utf-8').strip()}" for p in sorted(F.glob("OFL-*.txt")))
assert "*/" not in licenses
fonts = "/* Inter və Space Grotesk — SIL Open Font License 1.1\n\n" + licenses + "\n*/\n" + css

out = src.replace("/*__FONTS__*/", fonts).replace("/*__SQLJS__*/", sqljs).replace("/*__WASM__*/", b64(V / "sql-wasm.wasm"))
(HERE / "index.html").write_text(out, encoding="utf-8")
print(f"index.html: {len(out.encode()) / 1e6:.2f} MB")
