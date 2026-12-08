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
        for key in ["k1d", "k2d", "k3d", "k4d", "k5", "k5d", "sDegree", "commEyebrow", "n9", "ft"]:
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

for must in [
    'id="formation"', 'class="language-meter"', 'class="domain-chip"',
    'id="work-together"', 'id="communication"', 'data-i="commEyebrow"', 'data-i="formTitle"', 'data-i="workTitle"',
    'Lycée Fadhel Ben Achour', 'ISI Gabès', 'ESPRIT',
]:
    if must not in html:
        errs.append(f"missing portfolio section or detail: {must}")
if 'data-n="2">2' not in html:
    errs.append("experience stat should render its value before JavaScript")
if 'data-n="4">4' not in html:
    errs.append("language stat should render four before JavaScript")
if 'Bac+5' not in html or 'data-i="sDegree"' not in html:
    errs.append("education stat should identify the engineering degree in progress")
if 'data-n="9">9' in html or '"s2"' in html:
    errs.append("certificate count should not appear in profile stats")
if 'aria-valuenow="75"' not in html:
    errs.append("language proficiency bars need accessible values")
if match:
    for lang in ["en", "fr", "de", "sv", "no", "nl", "ar"]:
        for key in ["formTitle", "workTitle", "formEsprit", "formIsi", "formBac", "focusCyber", "focusCloud", "focusAI", "viewBadge", "loginRequired"]:
            if not translations.get(lang, {}).get(key):
                errs.append(f"missing {key} translation for {lang}")

credential_urls = [
    "5e30364e-25b0-4ed4-b3c5-86ffd8444274",
    "6ae9eae6f88c7cc4d40a49cb",
    "f359009b00a1863c",
    "downloadown=1",
    "188F87D63C0E5BE823B31463896D47C3AA630686A13D1438755755C4276DAF0A",
    "1542ffc3-0613-4696-ba15-023a379be284",
    "1d0cf0ac-eda5-4aa2-b08f-b439c55a953c",
    "5d2d4ab3-5ca8-40f5-9694-a805b19b87e0",
    "1f1fc530-7296-4a9e-8bd8-ec3306547cee",
]
for credential_url in credential_urls:
    if credential_url not in html:
        errs.append(f"missing credential link: {credential_url}")
for badge in ["aws-academy-cloud-security", "cisco-ethical-hacker", "cisco-cyberops-associate", "cisco-junior-cybersecurity-analyst", "cisco-cybersecurity-defense-analyst", "oracle-oci-ai-foundations"]:
    if not (root / "assets" / "badges" / f"{badge}.png").is_file():
        errs.append(f"missing credential artwork: {badge}")
if ".cc{display:flex;flex-wrap:nowrap" not in html:
    errs.append("hero contact details should stay on one horizontal row")
for mark in ['assets/logos/cisco.svg', 'assets/logos/splunk.svg', 'assets/logos/n8n.svg', 'assets/badges/aws-academy-cloud-security.png', 'assets/badges/oracle-oci-ai-foundations.png']:
    if f'<img src="{mark}" alt="">' not in html:
        errs.append(f"missing relevant hero badge or platform mark: {mark}")
if "overflow-x:auto;width:100%;min-width:0" not in html:
    errs.append("hero contact row should scroll horizontally on narrow screens")
section_order = [html.index(f'<section id="{section}"') for section in ["expertise", "experience", "formation"]]
if section_order != sorted(section_order):
    errs.append("section order should be What I do, experience, then education")
nav_order = [html.index(f'href="#{section}"') for section in ["expertise", "experience", "formation", "skills"]]
if nav_order != sorted(nav_order):
    errs.append("navigation order should follow the What I do, experience, education sequence")
if html.count('class="language-meter"') != 4:
    errs.append("communication section should show four language proficiency meters")
if "Honest status" in html:
    errs.append("removed Honest status section is still present")
if 'href="https://wa.me/21695019701"' not in html:
    errs.append("phone contact should open WhatsApp")
if "#contact .work-panel{max-width:960px;margin:auto;text-align:center}" not in html:
    errs.append("contact panel should be centered")
if "--glow-x" not in html or "prefers-reduced-motion: reduce" not in html:
    errs.append("pointer glow should respect reduced-motion settings")
for logo in ["wazuh.svg", "thehive.svg", "cortex.svg", "misp.png", "groq.svg"]:
    if not (root / "assets" / "logos" / logo).is_file():
        errs.append(f"missing platform or tool logo: {logo}")

print("\n".join(errs) or "all checks passed")
sys.exit(1 if errs else 0)
