// Existing Pages CI entry point, now checking legacy routes rather than duplicated content.
process.argv.push('--check');
await import('./build-redirects.mjs');
