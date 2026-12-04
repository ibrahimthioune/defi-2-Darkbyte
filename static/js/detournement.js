/* RIM RESSOURCES — onglets interactifs du détournement Brandak (vanilla JS). */
(function () {
  'use strict';

  function initTabs(container) {
    var tabs = Array.prototype.slice.call(container.querySelectorAll('[data-tab]'));
    var panels = Array.prototype.slice.call(container.querySelectorAll('[data-panel]'));
    if (!tabs.length || !panels.length) return;

    function select(name) {
      tabs.forEach(function (tab) {
        var active = tab.getAttribute('data-tab') === name;
        tab.setAttribute('aria-selected', String(active));
        tab.setAttribute('tabindex', active ? '0' : '-1');
        tab.classList.toggle('bg-rim-navy', active);
        tab.classList.toggle('text-rim-paper', active);
      });
      panels.forEach(function (panel) {
        var active = panel.getAttribute('data-panel') === name;
        panel.classList.toggle('hidden', !active);
        panel.setAttribute('tabindex', active ? '0' : '-1');
      });
    }

    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () { select(tab.getAttribute('data-tab')); });
    });

    // Support clavier (flèches).
    container.addEventListener('keydown', function (e) {
      var current = document.activeElement;
      var idx = tabs.indexOf(current);
      if (idx === -1) return;
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        e.preventDefault();
        var next = e.key === 'ArrowRight' ? (idx + 1) % tabs.length : (idx - 1 + tabs.length) % tabs.length;
        tabs[next].focus();
        select(tabs[next].getAttribute('data-tab'));
      }
    });

    select(tabs[0].getAttribute('data-tab'));
  }

  function init() {
    document.querySelectorAll('[data-tabs]').forEach(initTabs);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
