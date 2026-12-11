# Decisions

## 11 December 2026 — guide site created

- **Separate repo and site.** Nick asked for a standalone user guide site, hosted separately from the portal, "a bit like ReadMe or other technical documentation", delightful and simple. New repo `nickcaplan/colourstrings-portal-guide`, GitHub Pages hosting. His instruction: "You don't need permissions for this."
- **GitHub Pages over Cloudflare Pages.** Public repo, so Pages is free with no build minutes (Cloudflare's monthly build cap is a known constraint). Deploy-from-branch means no CI build step and no workflow minutes either.
- **Public repo.** Pages on a private repo needs a paid plan. Nothing private is published: invented demo data only, no access details.
- **Hand-rolled static site over a docs framework.** No dependencies, no build step, anyone can edit `scripts/build.py` and regenerate. Matches the "keep scripts simple" rule from other repos.
- **Content generated from one source.** Pages are defined in `scripts/build.py` and generated into the repo root, so navigation and the version footer cannot drift between pages.
- **Only verified, live behaviour is documented.** Each page was written against the test build walked in a real browser on 11 Dec 2026. Unreleased features are listed on `not-yet-live.html` without instructions, so the guide never promises screens that do not exist.
- **Sync mechanism.** `docs/SCREEN-MAP.md` + `docs/portal-routes.txt` + `scripts/check-coverage.mjs` (CI). The check fails when a portal route has no guide page; it does not couple the two repos and blocks nothing in the portal repo.

## Open

- The portal's in-app "Take a tour" is being built; when it ships, the guide's getting-started page should link it.
- Invoices/finance pages arrive when the portal's finance workflows ship.
