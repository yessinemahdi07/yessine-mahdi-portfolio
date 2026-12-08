# Yessine Mahdi — Portfolio

A dependency-free personal portfolio built with semantic HTML, CSS and vanilla JavaScript.

## Live site

https://yessinemahdi07.github.io/yessine-mahdi-portfolio/

Netlify production site: https://yessine-mahdi-portfolio.netlify.app/

## Stack and design

- One static HTML page with local photo and CV assets; no build step or runtime framework.
- White editorial layout with violet accents, cool blue and mint section tints, and Fraunces / Inter / JetBrains Mono with system fallbacks.
- Seven interface languages (English, French, German, Swedish, Norwegian, Dutch and Arabic with RTL layout).
- Profile, education timeline, language proficiency meters, project tool marks and a collaboration/contact close.
- Cybersecurity, cloud and AI focus areas; local SVG platform marks and linked credential cards with issuer badge artwork.
- Brand marks in `assets/logos/` come from Simple Icons or upstream project repositories; brand names and marks remain the property of their owners. Badge images are issuer artwork and link to the corresponding credential pages.
- Scroll reveals, counters and hover states respect `prefers-reduced-motion`; keyboard focus is visible.
- Email actions open a Gmail compose window. CV actions download the supplied PDF.

## Run locally

```powershell
python -m http.server 8000
python tests/check.py
```

Then open `http://localhost:8000`.

## Deploy

GitHub Pages deploys the repository root on pushes to `main` through `.github/workflows/deploy.yml`. The CI workflow runs the static checks on pushes and pull requests. `netlify.toml` remains available for a separate Netlify deployment.

## Security and content

- No API keys, credentials or server-side secrets are required.
- Personal contact details and the CV are intentionally part of the public portfolio.
- IELTS and DELF are listed as planned, not completed.
- LiveYours is described as a personal, single-user prototype; its status notes should remain accurate.
- Translations are machine-assisted; native-speaker review is recommended.
