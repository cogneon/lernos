(function () {
  var grid = document.querySelector('[data-sortable="toolbox"]');
  if (!grid) return;
  var select = document.getElementById("lo-sort-key");
  var dirBtn = document.getElementById("lo-sort-dir");
  var langFilter = document.getElementById("lo-lang-filter");
  if (!select || !dirBtn || !langFilter) return;
  var cards = Array.from(grid.querySelectorAll(".lo-guide"));

  function dateValue(text) {
    var parts = (text || "").split(".");
    return parts.length === 3 ? Number(parts[2] + parts[1] + parts[0]) || 0 : 0;
  }
  function value(card, key) {
    if (key === "date") return dateValue(card.dataset.sortDate);
    if (key === "stars") return Number(card.dataset.sortStars || 0);
    return (card.dataset.sortTitle || "").toLowerCase();
  }
  function setDirection(dir) {
    dirBtn.dataset.dir = dir;
    dirBtn.textContent = dir === "desc" ? "Absteigend ↓" : "Aufsteigend ↑";
  }
  function languagesOf(card) {
    return (card.dataset.sortLanguages || "").split(",").filter(Boolean);
  }
  function buildLanguageFilter() {
    var langs = {};
    cards.forEach(function (card) {
      languagesOf(card).forEach(function (l) { langs[l] = true; });
    });
    Object.keys(langs).sort().forEach(function (lang) {
      var label = document.createElement("label");
      label.className = "lo-langfilter__item";
      var input = document.createElement("input");
      input.type = "checkbox";
      input.value = lang;
      input.checked = true;
      input.addEventListener("change", apply);
      var span = document.createElement("span");
      span.textContent = lang.toUpperCase();
      label.appendChild(input);
      label.appendChild(span);
      langFilter.appendChild(label);
    });
  }
  function apply() {
    var key = select.value;
    var dir = dirBtn.dataset.dir === "desc" ? -1 : 1;
    cards.sort(function (a, b) {
      var av = value(a, key), bv = value(b, key);
      var cmp = key === "stars" || key === "date"
        ? av - bv
        : String(av).localeCompare(String(bv), "de", { sensitivity: "base" });
      return cmp * dir;
    });
    cards.forEach(function (card) { grid.appendChild(card); });
    var active = Array.from(langFilter.querySelectorAll("input:checked")).map(function (i) { return i.value; });
    cards.forEach(function (card) {
      var langs = languagesOf(card);
      var show = active.length === 0 || langs.some(function (l) { return active.indexOf(l) !== -1; });
      card.style.display = show ? "" : "none";
    });
  }
  buildLanguageFilter();
  select.addEventListener("change", function () {
    setDirection(select.value === "title" ? "asc" : "desc");
    apply();
  });
  dirBtn.addEventListener("click", function () {
    setDirection(dirBtn.dataset.dir === "desc" ? "asc" : "desc");
    apply();
  });
  apply();
})();
