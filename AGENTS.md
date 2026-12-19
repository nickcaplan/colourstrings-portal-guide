# Legacy Guide redirect rules

The active User guide lives in `guide/` inside the Colourstrings Portal repo. This repository only keeps old URLs working. Leave it and its Pages site intact. Maintain the 23 existing HTML paths, their page-specific destinations and the no-script fallback; do not point everyone at the Guide homepage. Leave existing asset links available.

Regenerate via `node scripts/build-redirects.mjs`, check `npm test` and `npm run test:browser`, and review changes in a PR. Do not merge any redirect until the new target is verified live through the Portal release gate. A change here does not permit an app deployment, Production cutover, or deletion or archival of this repo.
