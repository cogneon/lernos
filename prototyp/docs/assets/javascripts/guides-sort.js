(function () {
  var grid = document.querySelector('[data-sortable="toolbox"]');
  if (!grid) return;
  var select = document.getElementById("lo-sort-key");
  var dirBtn = document.getElementById("lo-sort-dir");
  if (!select || !dirBtn) return;

  function dateValue(text) {
    var parts = (text || "").split(".");
    return parts.length === 3 ? Number(parts[2] + parts[1] + parts[0]) || 0 : 0;
  }
  function value(card, key) {
    if (key === "date") return dateValue(card.dataset.sortDate);
    if (key === "stars") return Number(card.dataset.sortStars || 0);
    if (key === "languages") return (card.dataset.sortLanguages || "").toLowerCase();
    return (card.dataset.sortTitle || "").toLowerCase();
  }
  function apply() {
    var key = select.value;
    var dir = dirBtn.dataset.dir === "desc" ? -1 : 1;
    var cards = Array.from(grid.querySelectorAll(".lo-guide"));
    cards.sort(function (a, b) {
      var av = value(a, key), bv = value(b, key);
      var cmp = (key === "date" || key === "stars")
        ? av - bv
        : String(av).localeCompare(String(bv), "de", { sensitivity: "base" });
      return cmp * dir;
    });
    cards.forEach(function (card) { grid.appendChild(card); });
  }
  select.addEventListener("change", apply);
  dirBtn.addEventListener("click", function () {
    var desc = dirBtn.dataset.dir !== "desc";
    dirBtn.dataset.dir = desc ? "desc" : "asc";
    dirBtn.textContent = desc ? "Absteigend ↓" : "Aufsteigend ↑";
    apply();
  });
})();
