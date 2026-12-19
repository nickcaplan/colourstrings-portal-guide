import {readFile,readdir,writeFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
const root=new URL('../',import.meta.url);
const portal='https://colourstrings-portal.pages.dev';
const files=(await readdir(root)).filter(name=>/^[a-z0-9-]+\.html$/.test(name)).sort();
assert.equal(files.length,23,'Keep all the old Guide article URLs');
for(const file of files){
  const slug=file==='index.html'?'':file.slice(0,-5);
  const target=`${portal}/guide/${slug}`;
  const body=`<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Colourstrings Portal guide has moved</title>
  <link rel="canonical" href="${target}">
  <noscript><meta http-equiv="refresh" content="0; url=${target}"></noscript>
</head>
<body>
  <main>
    <h1>The Colourstrings Portal guide has moved</h1>
    <p><a data-guide-destination href="${target}">Open this page in the Portal guide</a></p>
  </main>
  <script src="assets/guide-moved.js"></script>
</body>
</html>
`;
  const url=new URL(file,root);
  if(process.argv.includes('--check'))assert.equal(await readFile(url,'utf8'),body,`${file}: legacy route changed or is not regenerated`);
  else await writeFile(url,body);
}
console.log(`Verified ${files.length} legacy Guide destinations`);
