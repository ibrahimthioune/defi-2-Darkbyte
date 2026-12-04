/* RIM RESSOURCES — recherche par nom + filtrage côté client (vanilla JS). */
(function () {
  'use strict';

  function norm(value) {
    return (value || '')
      .toString()
      .toLowerCase()
      .normalize('NFD')
      .replace(/[̀-ͯ]/g, ''); // retire les accents
  }

  function initFilter(root) {
    var list = root.querySelector('[data-filter-list]');
    if (!list) return;

    var cards = Array.prototype.slice.call(root.querySelectorAll('[data-ressource-card]'));
    var empty = root.querySelector('[data-filter-empty]');
    var countEl = root.querySelector('[data-filter-count]');
    var searchInput = root.querySelector('[data-filter-search]');

    var sectorSelect =
      root.querySelector('[data-sector-filter]') ||
      document.querySelector('[data-sector-filter]');

    function apply() {
      var query = norm(searchInput && searchInput.value).trim();
      var sector = sectorSelect ? sectorSelect.value : '';
      var visible = 0;

      cards.forEach(function (card) {
        var haystack = norm(
          (card.getAttribute('data-name') || '') + ' ' +
          (card.getAttribute('data-keywords') || '')
        );
        var nameOk = query === '' || haystack.indexOf(query) !== -1;
        var sectorOk = sector === '' || card.getAttribute('data-sector') === sector;
        var show = nameOk && sectorOk;
        card.classList.toggle('hidden', !show);
        if (show) visible++;
      });

      if (empty) empty.classList.toggle('hidden', visible !== 0);
      if (countEl) {
        countEl.textContent = visible + ' ressource' + (visible > 1 ? 's' : '') +
          ' affichée' + (visible > 1 ? 's' : '');
      }
    }

    if (searchInput) searchInput.addEventListener('input', apply);
    if (sectorSelect) sectorSelect.addEventListener('change', apply);

    // Ne pas soumettre le formulaire de filtre local en JS (on filtre en direct).
    var form = searchInput && searchInput.closest('form');
    if (form && form.hasAttribute('data-local-filter')) {
      form.addEventListener('submit', function (e) { e.preventDefault(); });
    }

    apply();
  }

  function init() {
    // Pages à rendu serveur (Recherche) exclues : elles gèrent déjà l'état.
    document.querySelectorAll('[data-filter-root]:not([data-server-results])').forEach(initFilter);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
