# Paired release checklist — portal change → guide update

Run this whenever a user-facing change alters a screen, a label or a task. Prepare the guide update for the same release and have both changes ready for review before publishing either one. If they cannot go out together, stop and flag the gap before publishing the portal change.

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
8. **Review and check both PRs**, then publish them as one release. The matching guide does not need separate approval while the Portal is pre-launch. Hold both if either is not ready. This rule does not approve a Production Portal release or a PR preview.
9. **Check both public sites after release**: replay the changed task from the guide link and record the verified portal revision and guide PR together. Do not report the release complete before both match.

Keep the guide and portal on the same user-facing release. If the guide falls behind, say so on the guide home page status note until it catches up.
