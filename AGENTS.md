# AGENTS.md — working rules for this repo

Read `README.md` first, then `docs/decisions.md`.

## Non-negotiables

- Edit page content in `scripts/build.py` and regenerate (`python3 scripts/build.py`). Never hand-edit the generated root HTML files; the next build overwrites them.
- Every fact on a page must be verified against the current portal test build before publishing. Walk the screen, then write the steps.
- Screenshots come only from the portal test build (invented demo data). Never show real names, real contact details, internal access details, or QA/test wording. Reject any screenshot showing test entries.
- Unreleased portal features go on `not-yet-live.html` as a bullet, with no instructions.
- Keep the footer version line honest: bump `VERSION` in `scripts/build.py` when re-verifying against a new portal build.
- Update `docs/SCREEN-MAP.md` with every page change.

## Checks before saying done

- `npm test` (the route coverage check) is green.
- Open the changed pages at desktop (1440px) and phone (360px) widths, light mode, and look at them.
- Check every image loads and every internal link resolves (CI checks the links too).
- After pushing, verify the live Pages site, not just the local files.

## Deploy

Push to `main`. GitHub Pages (deploy from branch, repo root) republishes automatically. No build minutes are used.
