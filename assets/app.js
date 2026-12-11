// Guide menu toggle and search filter.
(function () {
  var toggle = document.getElementById('nav-toggle');
  var sidebar = document.getElementById('sidebar');
  var search = document.getElementById('nav-search');

  if (toggle && sidebar) {
    toggle.addEventListener('click', function () {
      var open = sidebar.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    sidebar.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') sidebar.classList.remove('open');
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
