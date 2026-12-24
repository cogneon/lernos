(function () {
  var canvas = document.getElementById("lo-circles");
  if (!canvas) return;
  var ctx = canvas.getContext("2d");
  var hero = canvas.closest(".lo-hero");
  var pauseBtn = document.querySelector(".lo-hero__pause");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var running = !reduce;
  var W = 0, H = 0, dpr = 1, raf = 0, last = 0, time = 0;
  var nextEvent = 6000;
  var circles = [], outside = [], allPeople = [];
  // Zum Ausprobieren: Anzahl und Tempo der Hero-Animation
  var CONFIG = {
    circlesDesktop: 18,      // Anzahl Gruppen auf breiten Bildschirmen
    circlesMobile: 10,       // Anzahl Gruppen auf schmalen Bildschirmen
    soloPeopleDesktop: 50,   // Einzelpersonen ohne Circle (breit)
    soloPeopleMobile: 32,    // Einzelpersonen ohne Circle (schmal)
    moveSpeed: 0.035,        // Bewegungstempo der Gruppen
    rotationSpeed: 0.0012    // Drehtempo der Personen im Kreis
  };

  function rand(a, b) { return a + Math.random() * (b - a); }
  function makePerson(angleOffset) {
    var p = { x: 0, y: 0, jitter: rand(-0.14, 0.14), rf: rand(0.88, 1.16), alpha: 1, init: false };
    return p;
  }
  function rightBounds() {
    var left = W > 760 ? W * 0.42 : W * 0.04;
    return { left: left, right: W - 18 };
  }
  function newCircle(x, y, members, state) {
    if (typeof members === "number") {
      var arr = [];
      for (var i = 0; i < members; i++) arr.push(makePerson(i * 2 * Math.PI / members));
      members = arr;
    }
    var m = members || [];
    var c = {
      x: x, y: y, vx: rand(-0.08, 0.08), vy: rand(-0.08, 0.08),
      baseR: m.length <= 2 ? rand(18, 26) : rand(26, 39), r: 28,
      rot: rand(0, Math.PI * 2), vr: rand(0.018, 0.045) * (Math.random() < 0.5 ? -1 : 1),
      phase: rand(0, Math.PI * 2), alpha: state === "born" ? 0.01 : 1,
      state: state || "active", members: m
    };
    c.members.forEach(function (p) {
      if (!p.init) {
        p.x = x + Math.cos(rand(0, 6.28)) * rand(12, 34);
        p.y = y + Math.sin(rand(0, 6.28)) * rand(12, 34);
        p.init = true;
      }
    });
    return c;
  }
  function seed() {
    circles = []; outside = []; allPeople = [];
    var area = rightBounds(), areaW = area.right - area.left;
    var count = W > 760 ? CONFIG.circlesDesktop : CONFIG.circlesMobile;
    var sizes = [5, 4, 5, 2, 4, 5, 4, 2, 5, 4, 5, 2, 4, 5, 4, 5];
    var cols = Math.max(2, Math.round(Math.sqrt(count * areaW / Math.max(200, H - 80))));
    var rows = Math.ceil(count / cols);
    var cellW = areaW / cols, cellH = (H - 60) / rows;
    for (var i = 0; i < count; i++) {
      var col = i % cols, row = Math.floor(i / cols);
      var cx = area.left + cellW * (col + 0.5) + rand(-cellW * 0.28, cellW * 0.28);
      var cy = 35 + cellH * (row + 0.5) + rand(-cellH * 0.28, cellH * 0.28);
      var c = newCircle(cx, cy, sizes[i % sizes.length]);
      circles.push(c);
      allPeople.push.apply(allPeople, c.members);
    }
    var outCount = W > 760 ? CONFIG.soloPeopleDesktop : CONFIG.soloPeopleMobile;
    for (var j = 0; j < outCount; j++) {
      var ox = Math.random() < 0.8 ? rand(area.left, area.right) : rand(0, W);
      outside.push({ x: ox, y: Math.random() * H, vx: rand(-0.07, 0.07), vy: rand(-0.07, 0.07), r: rand(1, 2.2) });
    }
  }
  function updateCircle(c, dt, t) {
    c.x += c.vx * dt * CONFIG.moveSpeed; c.y += c.vy * dt * CONFIG.moveSpeed;
    c.vx += rand(-0.0012, 0.0012) * dt; c.vy += rand(-0.0012, 0.0012) * dt;
    var sp = Math.hypot(c.vx, c.vy), maxSpeed = 0.14;
    if (sp > maxSpeed) { c.vx *= maxSpeed / sp; c.vy *= maxSpeed / sp; }
    var b = rightBounds(), margin = c.baseR + 14;
    var minX = b.left + margin, maxX = Math.max(minX + 10, b.right - margin);
    if (c.x < minX) { c.x = minX; c.vx = Math.abs(c.vx); }
    if (c.x > maxX) { c.x = maxX; c.vx = -Math.abs(c.vx); }
    if (c.y < margin + 8) { c.y = margin + 8; c.vy = Math.abs(c.vy); }
    if (c.y > H - margin - 8) { c.y = H - margin - 8; c.vy = -Math.abs(c.vy); }
    c.rot += c.vr * dt * CONFIG.rotationSpeed;
    c.r = c.baseR * (1 + 0.15 * Math.sin(c.phase + t * 0.2));
    var n = c.members.length;
    for (var i = 0; i < n; i++) {
      var p = c.members[i];
      var a = c.rot + i * Math.PI * 2 / n + p.jitter;
      var tx = c.x + Math.cos(a) * c.r * p.rf;
      var ty = c.y + Math.sin(a) * c.r * p.rf;
      p.x += (tx - p.x) * 0.008 * dt;
      p.y += (ty - p.y) * 0.008 * dt;
    }
  }
  function pickBy(pred) {
    var arr = circles.filter(pred);
    return arr.length ? arr[Math.floor(Math.random() * arr.length)] : null;
  }
  function addMember(c, p) {
    p.jitter = rand(-0.16, 0.16); p.rf = rand(0.88, 1.14);
    c.members.push(p); p.init = true;
  }
  function spare(p) {
    outside.push({ x: p.x, y: p.y, vx: rand(-0.07, 0.07), vy: rand(-0.07, 0.07), r: rand(1.1, 2.2) });
  }
  function logic(dt, t) {
    circles.forEach(function (c) {
      if (c.state === "dying") c.alpha = Math.max(0, c.alpha - dt * 0.00035);
      if (c.state === "born") { c.alpha = Math.min(1, c.alpha + dt * 0.00055); if (c.alpha >= 1) c.state = "active"; }
      if (c.state !== "dying") updateCircle(c, dt, t);
    });
    circles = circles.filter(function (c) { return !(c.state === "dying" && c.alpha <= 0); });

    nextEvent -= dt;
    if (nextEvent > 0) return;
    nextEvent = rand(4600, 8200);

    if (circles.length <= 6) return;
    var small = pickBy(function (c) { return c.state === "active" && c.members.length >= 4; });
    if (!small) return;
    var pool = small.members.slice();
    small.members = [];
    small.state = "dying";

    // Zwei Menschen füllen einen 4er-Circle auf fünf auf
    var four = pickBy(function (c) { return c !== small && c.state === "active" && c.members.length === 4; });
    if (four && pool.length) addMember(four, pool.shift());
    // Zwei Menschen verstärken ein Lerntandem zu viert
    var two = pickBy(function (c) { return c !== small && c.state === "active" && c.members.length === 2; });
    if (two && pool.length >= 2) { addMember(two, pool.shift()); addMember(two, pool.shift()); }
    // Aus den übrigen Menschen entsteht ein neuer Circle oder ein neues Tandem
    if (pool.length >= 5) {
      var area = rightBounds();
      var nc = newCircle(rand(area.left + 40, area.right - 40), rand(70, H - 70), pool.splice(0, 5), "born");
      circles.push(nc);
    } else if (pool.length >= 4) {
      var area2 = rightBounds();
      var nc2 = newCircle(rand(area2.left + 40, area2.right - 40), rand(70, H - 70), pool.splice(0, 4), "born");
      circles.push(nc2);
      if (pool.length) addMember(nc2, pool.shift());
    } else if (pool.length >= 2) {
      var area3 = rightBounds();
      circles.push(newCircle(rand(area3.left + 30, area3.right - 30), rand(60, H - 60), pool.splice(0, 2), "born"));
    }
    pool.forEach(spare);
  }
  function line(a, b, alpha, color, width) {
    ctx.strokeStyle = color; ctx.globalAlpha = alpha; ctx.lineWidth = width || 1;
    ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
  }
  function draw(t) {
    ctx.clearRect(0, 0, W, H);
    var i, j, k, p1, p2;
    // Verbindungen zu Punkten außerhalb von Circles
    for (i = 0; i < outside.length; i++) {
      var o = outside[i];
      if (running) {
        o.x += o.vx * 16 * 0.06; o.y += o.vy * 16 * 0.06;
        o.vx += rand(-0.001, 0.001); o.vy += rand(-0.001, 0.001);
        if (o.x < 0 || o.x > W) o.vx *= -1;
        if (o.y < 0 || o.y > H) o.vy *= -1;
        o.x = Math.max(0, Math.min(W, o.x)); o.y = Math.max(0, Math.min(H, o.y));
      }
      for (j = 0; j < circles.length; j++) {
        var c = circles[j];
        for (k = 0; k < c.members.length; k++) {
          p1 = c.members[k];
          if (Math.hypot(p1.x - o.x, p1.y - o.y) < 78) line(p1, o, 0.16 * c.alpha, "#ffb38a", 0.7);
        }
      }
    }
    for (i = 0; i < outside.length; i++) {
      for (j = i + 1; j < outside.length; j++) {
        if (Math.hypot(outside[i].x - outside[j].x, outside[i].y - outside[j].y) < 95) {
          line(outside[i], outside[j], 0.10, "#d6d6d2", 0.6);
        }
      }
    }
    // Kreisverbindungen
    for (i = 0; i < circles.length; i++) {
      for (j = i + 1; j < circles.length; j++) {
        var a = circles[i], b = circles[j];
        if (Math.hypot(a.x - b.x, a.y - b.y) < 230) {
          for (k = 0; k < a.members.length; k++) {
            for (var m = 0; m < b.members.length; m++) {
              p1 = a.members[k]; p2 = b.members[m];
              var d = Math.hypot(p1.x - p2.x, p1.y - p2.y);
              if (d < 105) line(p1, p2, (1 - d / 105) * 0.26 * a.alpha * b.alpha, "#d6d6d2", 0.7);
            }
          }
        }
      }
    }
    // Circles und Mitglieder
    for (i = 0; i < circles.length; i++) {
      var c2 = circles[i], mem = c2.members, n = mem.length;
      if (n > 1) {
        for (k = 0; k < n; k++) {
          line(mem[k], mem[(k + 1) % n], 0.32 * c2.alpha, "#ffffff", 1);
          if (n > 5 && k + 2 < n) line(mem[k], mem[k + 2], 0.12 * c2.alpha, "#ffffff", 0.7);
        }
      }
      for (k = 0; k < n; k++) {
        var p = mem[k];
        ctx.globalAlpha = 0.92 * c2.alpha;
        ctx.fillStyle = (k + i) % 3 === 0 ? "#ff7a1a" : "#f2f2ee";
        ctx.beginPath(); ctx.arc(p.x, p.y, 3.2, 0, Math.PI * 2); ctx.fill();
      }
    }
    for (i = 0; i < outside.length; i++) {
      ctx.globalAlpha = 0.55; ctx.fillStyle = "#ffb38a";
      ctx.beginPath(); ctx.arc(outside[i].x, outside[i].y, outside[i].r, 0, Math.PI * 2); ctx.fill();
    }
    ctx.globalAlpha = 1;
  }
  function fitHero() {
    var top = hero.getBoundingClientRect().top + window.scrollY;
    hero.style.minHeight = Math.max(360, window.innerHeight - top) + "px";
  }
  function size() {
    fitHero();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = hero.clientWidth; H = hero.clientHeight;
    canvas.width = Math.max(1, Math.floor(W * dpr));
    canvas.height = Math.max(1, Math.floor(H * dpr));
    canvas.style.width = W + "px"; canvas.style.height = H + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function loop(ts) {
    if (!last) last = ts;
    var dt = Math.min(50, ts - last); last = ts;
    if (running) { time += dt / 1000; logic(dt, time); }
    draw(time);
    if (running) raf = requestAnimationFrame(loop);
  }
  function start() { if (!raf && running) { last = 0; raf = requestAnimationFrame(loop); } }
  function stop() { if (raf) { cancelAnimationFrame(raf); raf = 0; } }
  size(); seed();
  // Startzustand: Menschen einlaufen lassen
  circles.forEach(function (c) { updateCircle(c, 1, 0); });
  draw(0);
  if (running) start();
  else if (pauseBtn) pauseBtn.setAttribute("aria-pressed", "true");
  window.addEventListener("resize", function () { size(); seed(); draw(0); if (running) start(); });
  if (pauseBtn) {
    pauseBtn.addEventListener("click", function () {
      running = !running;
      pauseBtn.setAttribute("aria-pressed", String(!running));
      if (running) start(); else stop();
    });
  }
})();
