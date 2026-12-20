// Driftwood user guide: image light box and feature filter. The site works without this script.
(function () {
  "use strict";

  // ---- Light box: open screenshots at full size in a dialog.
  function setupLightbox() {
    var dlg = document.getElementById("lightbox");
    if (!dlg || typeof dlg.showModal !== "function") return;
    var img = dlg.querySelector("img");
    var cap = dlg.querySelector(".lb-cap");
    var open = dlg.querySelector(".lb-open");
    var opener = null;

    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a.zoom");
      if (!a || e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      var fig = a.closest("figure");
      var thumb = a.querySelector("img");
      opener = a;
      img.src = a.getAttribute("href");
      img.alt = thumb ? thumb.alt : "";
      var fc = fig && fig.querySelector("figcaption");
      cap.textContent = fc ? fc.textContent : "";
      open.href = a.getAttribute("href");
      dlg.showModal();
    });
    // Click on the backdrop or on the picture closes the dialog.
    dlg.addEventListener("click", function (e) {
      if (e.target === dlg || e.target === img) dlg.close();
    });
    dlg.addEventListener("close", function () {
      img.removeAttribute("src");
      if (opener) opener.focus();
    });
  }

  // ---- Feature reference filter.
  function setupFilter() {
    var q = document.getElementById("fm-q");
    if (!q) return;
    var area = document.getElementById("fm-area");
    var need = document.getElementById("fm-need");
    var count = document.getElementById("fm-count");
    var rows = Array.prototype.slice.call(document.querySelectorAll("tr.feat"));
    var areas = Array.prototype.slice.call(document.querySelectorAll("section.fm-area"));
    rows.forEach(function (r) {
      r._text = r.textContent.toLowerCase();
      var cells = r.querySelectorAll("td");
      r._needs = (cells[cells.length - 1].textContent || "").split(/[,()]| or /).map(function (s) { return s.trim(); });
    });

    function apply() {
      var words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
      var a = area.value, n = need.value, shown = 0;
      rows.forEach(function (r) {
        var inArea = !a || r.closest("section.fm-area").id === a;
        var ok = inArea && words.every(function (w) { return r._text.indexOf(w) !== -1; }) &&
          (!n || r._needs.indexOf(n) !== -1);
        r.hidden = !ok;
        if (ok) shown++;
      });
      document.querySelectorAll(".fm-area .table-wrap").forEach(function (t) {
        var tb = t.querySelector("table.fm-table");
        if (tb) t.hidden = !tb.querySelector("tr.feat:not([hidden])");
      });
      areas.forEach(function (s) {
        s.hidden = !s.querySelector("tr.feat:not([hidden])");
      });
      count.textContent = shown + (shown === 1 ? " feature" : " features") +
        (shown === rows.length ? "" : " of " + rows.length);
      var params = new URLSearchParams();
      if (q.value) params.set("q", q.value);
      if (a) params.set("area", a);
      if (n) params.set("needs", n);
      var qs = params.toString();
      history.replaceState(null, "", qs ? "?" + qs + location.hash : location.pathname + location.hash);
    }

    var p = new URLSearchParams(location.search);
    if (p.get("q")) q.value = p.get("q");
    if (p.get("area")) area.value = p.get("area");
    if (p.get("needs")) need.value = p.get("needs");
    q.addEventListener("input", apply);
    area.addEventListener("change", apply);
    need.addEventListener("change", apply);
    if (q.value || area.value || need.value) apply();
  }

  document.addEventListener("DOMContentLoaded", function () {
    setupLightbox();
    setupFilter();
  });
})();
