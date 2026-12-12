# colourstrings-portal-guide

> **This is the `next-version` branch**: a staged draft of the guide for the next portal release, walked against the upcoming build on 12 December 2026. `main` stays matched to the currently hosted portal. Merge this branch only when that portal version ships, then re-verify every screen against the hosted portal and bump `VERSION`.

The user guide for the Colourstrings Music School staff and parent portal, published as its own site:

- Guide: https://nickcaplan.github.io/colourstrings-portal-guide/
- Portal it documents (test build, demo data): https://colourstrings-portal.pages.dev/staff/ and https://colourstrings-portal.pages.dev/parents/

Static HTML/CSS/JS, no build step needed for hosting. GitHub Pages serves the repo root from `main`.

## Editing the guide

1. Edit `scripts/build.py` — every page's content lives there so the header, menu and footer stay consistent.
2. Run `python3 scripts/build.py` to regenerate the HTML files in the repo root.
3. Screenshots live in `assets/shots/`. Take them from the portal test build only: invented demo data, never real people, and no QA/test wording visible. Downscale to 1200px wide max.
4. Run `node scripts/check-coverage.mjs` (or `npm test`) before committing.
5. Commit and push to `main`; Pages republishes in about a minute.

## Keeping the guide in sync with the portal

The portal changes often; the guide must change with it. See:

- `docs/SCREEN-MAP.md` — which portal screen each guide page covers, and when it was last verified.
- `docs/RELEASE-CHECKLIST.md` — the paired-release checklist: what to do here when a portal release changes a screen.
- `docs/portal-routes.txt` — the portal routes the guide is expected to cover; checked by `scripts/check-coverage.mjs` in CI.

## Rules

- Demo data only in screenshots and examples. No real names, no real contact details, no access details.
- Document only what exists on the current test build. Unreleased features belong on the "Not live yet" page, never with instructions.
- No references to any automation tooling in this repo.
- The version line in the footer of every page says which portal build the guide matches; bump it in `scripts/build.py` (`VERSION`) whenever the guide is re-verified.
