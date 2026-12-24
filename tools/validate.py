#!/usr/bin/env python3
"""Validate generated pages, local assets, HTML structure, CSS and JS."""
import pathlib, re, sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
pages = sorted(ROOT.rglob("*.html"))
pages = [p for p in pages if "V2" not in p.parts and ".git" not in p.parts and "tools" not in p.parts]

VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
class Check(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.refs = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for key in ("href", "src", "poster"):
            if d.get(key): self.refs.append((key, d[key]))
        if d.get("srcset"):
            for part in d["srcset"].split(","):
                self.refs.append(("srcset", part.strip().split()[0]))
        if tag not in VOID: self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID: return
        if not self.stack or self.stack[-1] != tag:
            errors.append(f"Unbalanced </{tag}> in {{}}")
        else:
            self.stack.pop()

for page in pages:
    text = page.read_text(encoding="utf-8")
    if "\ufffd" in text:
        errors.append(f"Replacement character in {page.relative_to(ROOT)}")
    c = Check()
    c.feed(text)
    if c.stack:
        errors.append(f"Unclosed tags {c.stack} in {page.relative_to(ROOT)}")
    err_refs = []
    for kind, ref in c.refs:
        if ref.startswith(("http:", "https:", "data:", "mailto:", "tel:", "#")): continue
        u = urlsplit(ref)
        path = unquote(u.path)
        if path.startswith("/"):
            target = (ROOT / path.lstrip("/")).resolve()
        else:
            target = (page.parent / path).resolve() if path else page
        if not target.exists():
            err_refs.append(f"{kind}={ref}")
    errors.extend(f"{page.relative_to(ROOT)}: missing {r}" for r in set(err_refs))

css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
if css.count("{") != css.count("}"):
    errors.append("CSS brace mismatch")
if "\ufffd" in css:
    errors.append("Replacement character in CSS")

js = (ROOT / "assets" / "site.js").read_text(encoding="utf-8")
if js.count("{") != js.count("}") or js.count("(") != js.count(")"):
    errors.append("JS bracket mismatch")

# Check exact navbar & hero rules are present
for block in [".site-header.is-compact .nav-shell {", ".hero .stage {", ".hero .left-content {", ".js-ready .nav-links.is-open {"]:
    if block not in css:
        errors.append(f"Missing exact CSS block: {block}")
for asset in ["tools/navbar.html", "tools/hero.html", "assets/site.js"]:
    if not (ROOT / asset).exists():
        errors.append(f"Missing asset: {asset}")

print(f"Checked {len(pages)} pages, {len(set(css.split()))} CSS tokens, {len(js)} JS bytes")
if errors:
    print("ERRORS:")
    for e in errors[:60]: print(" -", e)
    sys.exit(1)
print("ALL OK")
