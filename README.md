# colourstrings-portal-guide

The user guide for the Colourstrings Music School staff and parent portal, published as its own site:

- Guide: https://nickcaplan.github.io/colourstrings-portal-guide/
- Portal it documents (no-login demo with fictional data): https://colourstrings-portal.pages.dev/explore/

Static HTML/CSS/JS, no build step needed for hosting. GitHub Pages serves the repo root from `main`.

## Editing the guide

1. Edit `scripts/build.py` — every page's content lives there so the header, menu and footer stay consistent.
2. Run `python3 scripts/build.py` to regenerate the HTML files in the repo root.
3. Screenshots live in `assets/shots/`. Take them from the portal test build only: invented demo data, never real people, and no QA/test wording visible. Downscale to 1200px wide max.
4. Run `node scripts/check-coverage.mjs` (or `npm test`) before committing.
5. Open a pull request and wait for the normal review and checks. Merge the matching guide update as part of the Portal release; GitHub Pages republishes `main`.

## Keeping the guide in sync with the portal

The Portal and its matching guide updates always go out together. See:

- `docs/SCREEN-MAP.md` — which portal screen each guide page covers, and when it was last verified.
- `docs/RELEASE-CHECKLIST.md` — the paired-release checklist: what to do here when a portal release changes a screen.
- `docs/portal-routes.txt` — the portal routes the guide is expected to cover; checked by `scripts/check-coverage.mjs` in CI.

## Rules

- Demo data only in screenshots and examples. No real names, no real contact details, no access details.
- Document only what exists on the current test build. Unreleased features belong on the "Not live yet" page, never with instructions.
- No references to any automation tooling in this repo.
- The version line in the footer of every page says which portal build the guide matches; bump it in `scripts/build.py` (`VERSION`) whenever the guide is re-verified.
