(function () {
  function tabsOf(root, tabSel) {
    return Array.prototype.slice.call(root.querySelectorAll(tabSel));
  }

  function activate(tabs, panels, next, panelAttr) {
    tabs.forEach(function (tab, i) {
      var on = tab === next;
      tab.setAttribute("aria-selected", on ? "true" : "false");
      tab.tabIndex = on ? 0 : -1;
      if (panels[i]) panels[i].classList.toggle("is-on", on);
    });
    if (!panels.length) return;
    var id = next.getAttribute("aria-controls");
    panels.forEach(function (panel) {
      var match = id ? panel.id === id : panel.getAttribute(panelAttr) === next.getAttribute(panelAttr);
      panel.classList.toggle("is-on", match);
    });
  }

  function bind(root, tabSel, panelSel, panelAttr) {
    var tabs = tabsOf(root, tabSel);
    var panels = Array.prototype.slice.call(root.querySelectorAll(panelSel));
    if (!tabs.length || !panels.length) return;
    var current = tabs.filter(function (t) { return t.getAttribute("aria-selected") === "true"; })[0] || tabs[0];
    activate(tabs, panels, current, panelAttr);
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        activate(tabs, panels, tab, panelAttr);
      });
      tab.addEventListener("keydown", function (e) {
        var i = tabs.indexOf(tab);
        var next = null;
        if (e.key === "ArrowRight" || e.key === "ArrowDown") next = tabs[(i + 1) % tabs.length];
        if (e.key === "ArrowLeft" || e.key === "ArrowUp") next = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === "Home") next = tabs[0];
        if (e.key === "End") next = tabs[tabs.length - 1];
        if (!next) return;
        e.preventDefault();
        activate(tabs, panels, next, panelAttr);
        next.focus();
      });
    });
  }

  document.querySelectorAll("[data-ix]").forEach(function (root) {
    bind(root, '[role="tab"][data-ix-tab]', "[data-ix-panel]", "data-ix-panel");
  });
  document.querySelectorAll("[data-ix-more]").forEach(function (root) {
    bind(root, '[role="tab"][data-more-tab]', "[data-more-panel]", "data-more-panel");
  });
})();
