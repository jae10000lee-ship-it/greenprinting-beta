#!/usr/bin/env python3
"""PRO html -> index.html (웹앱 태그 넣기) + sw.js 캐시 이름 갱신.
사용: python3 tools/pwa.py <PRO html 경로> <버전 예: v113>"""
import re, sys, pathlib
src, ver = sys.argv[1], sys.argv[2]
root = pathlib.Path(__file__).resolve().parent.parent
h = pathlib.Path(src).read_text(encoding="utf-8")
HEAD = ('<link rel="manifest" href="manifest.webmanifest">'
        '<meta name="theme-color" content="#1F6E4A">'
        '<meta name="mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-title" content="그린프린팅">'
        '<link rel="apple-touch-icon" href="icons/apple-180.png">'
        '<link rel="icon" type="image/png" href="icons/icon-192.png">')
TAIL = (root / "tools" / "pwa-snippet.html").read_text(encoding="utf-8")
assert h.count("</head>") >= 1 and h.count("</body>") >= 1
h = h.replace("</head>", HEAD + "</head>", 1)
i = h.rfind("</body>")
h = h[:i] + TAIL + h[i:]
(root / "index.html").write_text(h, encoding="utf-8")
sw = (root / "sw.js").read_text(encoding="utf-8")
sw = re.sub(r"const VER='[^']*'", "const VER='gp-%s'" % ver, sw, count=1)
(root / "sw.js").write_text(sw, encoding="utf-8")
print("ok", ver, len(h))
