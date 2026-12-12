# Decisions

## 11 December 2026 — guide site created

- **Separate repo and site.** Nick asked for a standalone user guide site, hosted separately from the portal, "a bit like ReadMe or other technical documentation", delightful and simple. New repo `nickcaplan/colourstrings-portal-guide`, GitHub Pages hosting. His instruction: "You don't need permissions for this."
- **GitHub Pages over Cloudflare Pages.** Public repo, so Pages is free with no build minutes (Cloudflare's monthly build cap is a known constraint). Deploy-from-branch means no CI build step and no workflow minutes either.
- **Public repo.** Pages on a private repo needs a paid plan. Nothing private is published: invented demo data only, no access details.
- **Hand-rolled static site over a docs framework.** No dependencies, no build step, anyone can edit `scripts/build.py` and regenerate. Matches the "keep scripts simple" rule from other repos.
- **Content generated from one source.** Pages are defined in `scripts/build.py` and generated into the repo root, so navigation and the version footer cannot drift between pages.
- **Only verified, live behaviour is documented.** Each page was written against the test build walked in a real browser on 11 Dec 2026. Unreleased features are listed on `not-yet-live.html` without instructions, so the guide never promises screens that do not exist.
- **Sync mechanism.** `docs/SCREEN-MAP.md` + `docs/portal-routes.txt` + `scripts/check-coverage.mjs` (CI). The check fails when a portal route has no guide page; it does not couple the two repos and blocks nothing in the portal repo.

## 12 December 2026 — screenshot view toggle and no-login links

- **Mobile/Desktop toggle on every screenshot.** Nick: "give the screenshots a mobile / desktop toggle so people can click between them". Each figure now has a Mobile/Desktop pill; the default view follows the reader's device (phone width shows the mobile capture, wider screens the desktop one), and the toggle overrides it per figure. Replaces the "Show desktop screenshot" expander on phones. Full-size links now sit under whichever view is showing.
- **Guide links point at the no-login explore page.** Nick hit a sign-in wall from the guide's staff/parents portal links and said they "serve no purpose right now". The homepage, every footer and the signing-in page now link to the guest experience (the staging explore page) instead of the sign-in pages. Portal authentication itself is unchanged.

## Open

- The portal's in-app "Take a tour" is being built; when it ships, the guide's getting-started page should link it.
- Invoices/finance pages arrive when the portal's finance workflows ship.
