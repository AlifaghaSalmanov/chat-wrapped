#!/usr/bin/env python3
"""src.html + vendor/sql.js -> index.html (tək fayl, internetsiz işləyir).

İstifadə:  python3 build.py
"""
import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "src.html").read_text(encoding="utf-8")
js = (HERE / "vendor" / "sql-wasm.js").read_text(encoding="utf-8").replace("</script", "<\\/script")
wasm = base64.b64encode((HERE / "vendor" / "sql-wasm.wasm").read_bytes()).decode()
license_text = (HERE / "vendor" / "LICENSE-sql.js").read_text(encoding="utf-8").strip()

assert src.count("/*__SQLJS__*/") == 1 and src.count("/*__WASM__*/") == 1
assert "*/" not in license_text

header = "/* sql.js 1.17.0 — https://github.com/sql-js/sql.js\n\n" + license_text + "\n*/\n"
out = src.replace("/*__SQLJS__*/", header + js).replace("/*__WASM__*/", wasm)
(HERE / "index.html").write_text(out, encoding="utf-8")
print(f"index.html: {len(out.encode()) / 1e6:.2f} MB")
