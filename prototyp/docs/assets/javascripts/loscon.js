(function () {
  var el = document.querySelector(".lo-countdown[data-countdown]");
  if (!el) return;
  var target = new Date(el.getAttribute("data-countdown")).getTime();
  var out = {
    d: document.getElementById("lo-cd-days"), h: document.getElementById("lo-cd-hours"),
    m: document.getElementById("lo-cd-min"), s: document.getElementById("lo-cd-sec")
  };
  function pad(n) { return String(Math.max(0, n)).padStart(2, "0"); }
  function tick() {
    var diff = target - Date.now();
    if (diff <= 0) {
      if (out.d) out.d.textContent = "0";
      if (out.h) out.h.textContent = "00";
      if (out.m) out.m.textContent = "00";
      if (out.s) out.s.textContent = "00";
      return;
    }
    var sec = Math.floor(diff / 1000);
    if (out.d) out.d.textContent = String(Math.floor(sec / 86400));
    if (out.h) out.h.textContent = pad(Math.floor(sec % 86400 / 3600));
    if (out.m) out.m.textContent = pad(Math.floor(sec % 3600 / 60));
    if (out.s) out.s.textContent = pad(sec % 60);
  }
  tick();
  setInterval(tick, 1000);
})();
