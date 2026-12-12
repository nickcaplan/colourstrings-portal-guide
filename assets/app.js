// Guide menu toggle and search filter.
(function () {
  var toggle = document.getElementById('nav-toggle');
  var sidebar = document.getElementById('sidebar');
  var search = document.getElementById('nav-search');

  if (toggle && sidebar) {
    toggle.addEventListener('click', function () {
      var open = sidebar.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.classList.toggle('nav-open', open);
    });
    sidebar.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        sidebar.classList.remove('open');
        document.body.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  var themeBtn = document.getElementById('theme-toggle');
  if (themeBtn) {
    var applyTheme = function (t) {
      document.documentElement.setAttribute('data-theme', t);
      themeBtn.textContent = t === 'dark' ? '\u2600\uFE0F' : '\u263E';
      themeBtn.setAttribute('aria-label', t === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
    };
    applyTheme(document.documentElement.getAttribute('data-theme') || 'light');
    themeBtn.addEventListener('click', function () {
      var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('guide-theme', next); } catch (e) {}
      applyTheme(next);
    });
  }

  if (search && sidebar) {
    search.addEventListener('input', function () {
      var q = search.value.trim().toLowerCase();
      var groups = sidebar.querySelectorAll('.nav-group');
      sidebar.querySelectorAll('li a').forEach(function (a) {
        var hit = !q || a.textContent.toLowerCase().indexOf(q) !== -1;
        a.classList.toggle('hidden-by-search', !hit);
      });
      groups.forEach(function (g) {
        var list = g.nextElementSibling;
        var anyVisible = list && Array.prototype.some.call(
          list.querySelectorAll('a'),
          function (a) { return !a.classList.contains('hidden-by-search'); }
        );
        g.classList.toggle('group-hidden', !anyVisible);
      });
    });
  }
})();
