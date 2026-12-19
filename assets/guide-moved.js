const link = document.querySelector('a[data-guide-destination]');
if (link) {
  const target = new URL(link.href);
  if (target.origin === 'https://colourstrings-portal.pages.dev' && target.pathname.startsWith('/guide/')) {
    target.search = location.search;
    target.hash = location.hash;
    location.replace(target.href);
  }
}
