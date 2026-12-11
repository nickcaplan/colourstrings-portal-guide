# Paired release checklist — portal change → guide update

Run this whenever a portal release changes a screen the guide covers, or adds a screen.

1. **Walk the changed screen** on the deployed portal build (desktop and phone widths). Note exactly what changed: labels, steps, buttons, routes.
2. **Update the guide page** in `scripts/build.py`:
   - steps match what the screen does now;
   - new or changed screenshots from the deployed build (demo data only, no QA/test wording);
   - if a feature moved from "not live" to live, remove its bullet from `not-yet-live.html` content and write its page.
3. **Update `docs/SCREEN-MAP.md`**: verified date for the affected rows; add rows for new screens.
4. **Update `docs/portal-routes.txt`** if routes were added or renamed.
5. **Bump `VERSION`** in `scripts/build.py` to the portal build you verified against.
6. **Regenerate and check**: `python3 scripts/build.py && npm test`.
7. **Look at the pages** at desktop and phone widths before pushing.
8. **Push to `main`**, then verify the live guide site shows the change.

The guide and portal version lines should never disagree by more than one portal release. If the guide falls behind, say so on the guide home page status note until it catches up.
