# Colourstrings Portal guide: legacy address

The guide now ships at `/guide/` with the [Colourstrings Portal](https://github.com/nickcaplan/colourstrings-portal-app). Keep this repository and its Pages site available so previously shared guide links reach the corresponding new page. Do not archive or delete it without an explicit decision.

The static redirect pages preserve the old root and article paths. In a normal browser the tiny redirect script preserves query strings and chapter anchors. Without JavaScript the meta redirect or visible link still opens the matching chapter. Older direct image links still resolve from this repository.

Generate the pages with `node scripts/build-redirects.mjs`. `npm test` checks all the destinations and `npm run test:browser` checks navigation with and without JavaScript. Only publish these redirects after the new full Guide is verified live.
