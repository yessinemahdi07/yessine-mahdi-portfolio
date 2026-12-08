"""Static checks for local assets, public links, language coverage and banned content."""
import json
import re
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text(encoding="utf-8")
errs = []

for ref in re.findall(r'(?:src|href)="(assets/[^"]+)"', html):
    if not (root / ref).exists():
        errs.append(f"missing {ref}")

for word in ["codealpha", "barcode"]:
    if word in html.lower():
        errs.append(f"banned content: {word}")

for lang in ["en", "fr", "de", "sv", "no", "nl", "ar"]:
    if f'"{lang}":' not in html:
        errs.append(f"missing language {lang}")

match = re.search(r'var T=(\{.*?\}),L="en";', html, re.S)
if not match:
    errs.append("language dictionary is not parseable")
else:
    translations = json.loads(match.group(1))
    for lang in ["en", "fr", "de", "sv", "no", "nl", "ar"]:
        for key in ["k1d", "k2d", "k3d", "k4d", "k5", "k5d"]:
            if not translations.get(lang, {}).get(key):
                errs.append(f"missing {key} translation for {lang}")

if html.count('<bdi dir="ltr">+216 95 019 701</bdi>') != 2:
    errs.append("isolated LTR phone numbers missing from hero and contact")
if ".skip{position:fixed;inset-inline-start:-999px" not in html:
    errs.append("skip link may expand the page horizontally")

for must in ["IELTS", "DELF", "github.com/yessinemahdi07", "linkedin.com/in/yassine-mahdi"]:
    if must not in html:
        errs.append(f"missing {must}")

if 'href="assets/yessine_mahdi_cv.pdf"' not in html:
    errs.append("CV download link missing")
if "https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=" not in html:
    errs.append("Gmail compose link missing")
if 'href="mailto:' in html:
    errs.append("email contact should use Gmail compose")
if re.search(r"(api[_-]?key|secret|password)\s*[:=]", html, re.I):
    errs.append("possible secret")
if html.count("<html") != 1 or "</html>" not in html:
    errs.append("malformed html")

print("\n".join(errs) or "all checks passed")
sys.exit(1 if errs else 0)
