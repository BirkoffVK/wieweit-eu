// 17. 12. 2026 (Kresimir, smjer A „nebo i dubina“ + malo života): povremeni prolasci iza sadržaja – jedan izvor za igru (Pozadina.tsx ga učitava)
// i stranice Workera (seiten.ts, isti put /pozadina-zivot.js iz web/out). Izgled je u web/app/kopf.css (.pz-zivot, .pz-akter …).
// Svakih 30–60 s jedan prolazak (nikad dva ista zaredom): dan (svijetla tema) – jato ptica, ptica, leptir, avion; noć (tamna) – šišmiši,
// zvijezda padalica, avion sa svjetlima. Samo dok na stranici postoji pozadina (body > .pozadina; na velikoj karti je nema).
// Ništa kad: prekidač animacije u Putniku (wieweit:animacija = "0" / data-anim="0"), sustav „manje kretanja“, kartica u pozadini.
// Samo transform/opacity, jedan element odjednom; element se uklanja nakon prolaska.
(function () {
  if (window.__pzZivot) return;
  window.__pzZivot = true;

  var NS = "http://www.w3.org/2000/svg";
  var rnd = function (a, b) { return a + Math.random() * (b - a); };
  var zadnji = "";

  function pozadina() { return document.querySelector("body > .pozadina"); }
  function smije() {
    var p = pozadina();
    if (!p || document.hidden || p.getAttribute("data-anim") === "0") return false;
    try { if (localStorage.getItem("wieweit:animacija") === "0") return false; } catch (e) {}
    return !(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  }
  function sloj() {
    var z = document.querySelector("body > .pz-zivot");
    if (!z) {
      z = document.createElement("div");
      z.className = "pz-zivot";
      z.setAttribute("aria-hidden", "true");
      var p = pozadina();
      if (p) p.after(z); else document.body.prepend(z);
    }
    // boje zemlje (--pz-a, --pz-b4) su na .pozadina, a sloj je izvan nje – prenesi ih (IR karta mijenja boje po zemlji)
    var pz = pozadina();
    if (pz) ["--pz-a", "--pz-b4"].forEach(function (k) { var v = pz.style.getPropertyValue(k); if (v) z.style.setProperty(k, v); });
    return z;
  }
  function svg(w, h, vb, html) {
    var s = document.createElementNS(NS, "svg");
    s.setAttribute("width", w); s.setAttribute("height", h); s.setAttribute("viewBox", vb);
    s.innerHTML = html;
    return s;
  }
  // akter: putuje vodoravno preko ekrana na visini y (px), t sekundi; lijevo = zdesna nalijevo
  function akter(lik, o) {
    var vw = window.innerWidth, lijevo = Math.random() < 0.5;
    var a = document.createElement("div");
    a.className = "pz-akter" + (lijevo ? " lijevo" : "");
    var x0 = -o.sirina - 40, x1 = vw + 40;
    var dy = o.dy || 0;
    // pojas leta (njihanje + pomak); zauzet → druga visina, nigdje mjesta → ovaj put bez prolaska
    var amp = o.amp || 6, vis = o.visina || 12, puno = zauzeto(), pojas = function (y) { return [y + Math.min(0, dy) - amp, y + Math.max(0, dy) + vis + amp]; };
    var dno = vh() - tloV() - 12, pr = pojas(o.y);
    for (var i = 0; i < 30 && !slobodno(pr[0], pr[1], puno); i++) { o.y = rnd(0, dno - vis); pr = pojas(o.y); }
    if (!slobodno(pr[0], pr[1], puno)) return;
    a.style.setProperty("--x0", (lijevo ? x1 : x0) + "px");
    a.style.setProperty("--x1", (lijevo ? x0 : x1) + "px");
    a.style.setProperty("--y0", o.y + "px");
    a.style.setProperty("--y1", o.y + dy + "px");
    a.style.setProperty("--t", o.t + "s");
    var val = document.createElement("div");
    val.className = "pz-val";
    val.style.setProperty("--a", (o.amp || 6) + "px");
    val.style.setProperty("--v", (o.per || 3) + "s");
    var l = document.createElement("div");
    l.className = "pz-lik";
    l.style.width = o.sirina + "px";
    l.style.height = (o.visina || 12) + "px";
    l.appendChild(lik);
    val.appendChild(l);
    a.appendChild(val);
    pusti(a, o.t, pr[0], pr[1]);
  }
  // 106-15 (P6, Kresimir 27. 12. 2026): nikad preko teksta ni gumba. Kartice su neprozirne (lik prolazi iza njih), pa smeta samo tekst
  // koji stoji izravno na pozadini: pojas leta mora biti bez njega – pri polasku i dok lik leti (listanje, promjena sadržaja).
  function pokriven(el) {
    for (; el && el !== document.body && el !== document.documentElement; el = el.parentElement) {
      var m = /rgba?\(([^)]+)\)/.exec(getComputedStyle(el).backgroundColor);
      var d = m ? m[1].split(/[\s,/]+/) : null;
      if (!d || d.length < 4 || parseFloat(d[3]) > 0.9) return true;
    }
    return false;
  }
  function zauzeto() {
    var out = [], h = window.innerHeight, w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), r = document.createRange(), n;
    while ((n = w.nextNode())) {
      var p = n.parentElement;
      if (!n.nodeValue.trim() || !p || p.closest(".pozadina, .pz-zivot, script, style, select")) continue;
      r.selectNodeContents(n);
      var b = r.getBoundingClientRect();
      if (b.width < 2 || b.height < 2 || b.bottom < 0 || b.top > h || pokriven(p)) continue;
      out.push([b.top - 6, b.bottom + 6]);
    }
    return out;
  }
  function slobodno(y1, y2, z) { return !(z || zauzeto()).some(function (b) { return b[0] < y2 && b[1] > y1; }); }
  function pusti(el, t, y1, y2) {
    var z = sloj();
    z.appendChild(el);
    var ceka = 0;
    var pazi = function () {
      if (ceka) return;
      ceka = setTimeout(function () { ceka = 0; if (el.parentNode && !slobodno(y1, y2)) gotovo(); }, 120);
    };
    var sat = setInterval(pazi, 1500);
    window.addEventListener("scroll", pazi, true);
    window.addEventListener("resize", pazi);
    var gotovo = function () {
      clearInterval(sat);
      window.removeEventListener("scroll", pazi, true);
      window.removeEventListener("resize", pazi);
      if (el.parentNode) el.parentNode.removeChild(el);
    };
    el.addEventListener("animationend", function (e) { if (e.target === el) gotovo(); });
    setTimeout(gotovo, (t + 2) * 1000);
  }

  var vh = function () { return window.innerHeight; };
  var tloV = function () { return Math.min(200, Math.max(90, vh() * 0.18)); }; // visina krajolika (kopf.css .pz-krajolik)

  // 17. 12. 2026 (Kresimir): svaki prolazak ima svoju os visine – vodoravnu crtu oko koje se njiše i malo pomiče (dy).
  // Nebo od vrha do krajolika dijeli se na tri pojasa; gornja polovina je pod sadržajem, pa donji pojas dobiva najviše prolazaka.
  // Pojasi u udjelu visine ekrana (dolje = od 55 % do krajolika). Težine [gore, sredina, dolje] po liku; pojas prethodnog prolaska dobiva pola težine.
  var POJASI = [[0.04, 0.33], [0.33, 0.55], [0.55, 1]];
  var zadnjiPojas = -1;
  function os(tezine, visinaLika) {
    var izbor = tezine.map(function (t, i) { return i === zadnjiPojas ? t / 2 : t; });
    var zbroj = izbor.reduce(function (a, b) { return a + b; }, 0), r = Math.random() * zbroj, i = 0;
    while (i < 2 && r >= izbor[i]) { r -= izbor[i]; i++; }
    zadnjiPojas = i;
    var dno = vh() - tloV() - visinaLika - 12; // najniža os: tik iznad krajolika
    var od = POJASI[i][0] * vh(), d = Math.min(POJASI[i][1] * vh(), dno);
    return rnd(Math.min(od, dno), d);
  }

  function ptica(x, y, s, kasni) {
    var p = svg(22 * s, 10 * s, "0 0 22 10", '<path d="M1 3 Q6 -1 11 6 Q16 -1 21 3" style="animation-delay:' + kasni + 's"/>');
    p.setAttribute("class", "pz-ptica");
    p.style.left = x + "px"; p.style.top = y + "px";
    return p;
  }
  var LIKOVI = {
    jato: function () {
      var g = document.createElement("div"), n = 3 + Math.floor(Math.random() * 3);
      for (var i = 0; i < n; i++) {
        var k = i === 0 ? 0 : Math.ceil(i / 2) * (i % 2 ? 1 : -1);
        g.appendChild(ptica(60 - Math.abs(k) * 16 + rnd(-3, 3), 18 + k * 11 + rnd(-2, 2), rnd(0.8, 1), -rnd(0, 0.45)));
      }
      akter(g, { sirina: 90, visina: 50, y: os([1, 3, 6], 50), t: rnd(20, 28), amp: 6, per: 4, dy: rnd(-25, 15) });
    },
    ptica: function () {
      var g = document.createElement("div");
      g.appendChild(ptica(0, 0, 1.1, 0));
      akter(g, { sirina: 26, visina: 12, y: os([1, 3, 6], 12), t: rnd(13, 18), amp: 10, per: 2.5, dy: rnd(-30, 20) });
    },
    leptir: function () {
      var boje = ["var(--pz-a)", "var(--gelb)", "var(--pz-b4)", "#E9A3C9"];
      var s = svg(22, 19, "0 0 16 14",
        '<g class="krila"><path d="M8 7 C4 0 0 1 1 6 C1.5 8 5 8 8 7Z M8 7 C12 0 16 1 15 6 C14.5 8 11 8 8 7Z"/>' +
        '<path d="M8 7.5 C5 9 3 13 5.5 13 C7 13 8 10 8 7.5Z M8 7.5 C11 9 13 13 10.5 13 C9 13 8 10 8 7.5Z"/></g>' +
        '<line class="tijelo" x1="8" y1="4.5" x2="8" y2="11"/>');
      s.setAttribute("class", "pz-leptir");
      s.style.setProperty("--lb", boje[Math.floor(Math.random() * boje.length)]);
      akter(s, { sirina: 22, visina: 19, y: os([0, 1, 5], 19), t: rnd(22, 30), amp: 16, per: 1.1, dy: rnd(-20, 20) });
    },
    avion: function () {
      var g = document.createElement("div");
      g.className = "pz-avion";
      var trag = document.createElement("span");
      trag.className = "trag";
      g.appendChild(trag);
      g.appendChild(svg(36, 15, "0 0 28 12",
        // nos desno (crtež gleda nadesno, krila zakošena unatrag); let nalijevo zrcali .pz-akter.lijevo .pz-lik
        '<path class="trup" d="M27 6 L24 5 L18 5 L14 0.5 L11.5 0.5 L13.5 5 L5 5 C2 5 0.5 5.6 0.5 6 C0.5 6.4 2 7 5 7 L13.5 7 L11.5 11.5 L14 11.5 L18 7 L24 7Z"/>' +
        '<circle class="sv" cx="12.5" cy="1.2" r="1"/><circle class="sv bijelo" cx="1.5" cy="6" r="0.9"/>'));
      akter(g, { sirina: 36, visina: 15, y: os([2, 3, 5], 15), t: rnd(42, 58), amp: 1, per: 6, dy: -rnd(5, 25) });
    },
    sismisi: function () {
      var g = document.createElement("div"), n = Math.random() < 0.5 ? 1 : 2;
      for (var i = 0; i < n; i++) {
        var b = svg(20, 10, "0 0 20 10", '<path style="animation-delay:-' + rnd(0, 0.13).toFixed(2) + 's" d="M10 3 L11 1.5 L11.5 3.2 C13 2 16 1 19.5 2.5 C17.5 3.5 17 5 17.5 7 C16 5.8 14.5 6 13.5 7.5 C12.5 6.2 11 6.5 10 8 C9 6.5 7.5 6.2 6.5 7.5 C5.5 6 4 5.8 2.5 7 C3 5 2.5 3.5 0.5 2.5 C4 1 7 2 8.5 3.2 L9 1.5Z"/>');
        b.setAttribute("class", "pz-sismis");
        b.style.left = i * 34 + "px"; b.style.top = i * 14 + "px";
        g.appendChild(b);
      }
      akter(g, { sirina: 60, visina: 30, y: os([1, 3, 6], 30), t: rnd(8, 12), amp: 22, per: 0.7, dy: rnd(-30, 30) });
    },
    padalica: function () {
      var p = document.createElement("div");
      p.className = "pz-padalica";
      p.style.setProperty("--x0", rnd(0.35, 0.95) * window.innerWidth + "px");
      var puno = zauzeto(), y0 = 0, ok = false;
      for (var i = 0; i < 12 && !ok; i++) { y0 = Math.max(0, os([2, 3, 5], 0) - 160); ok = slobodno(y0, y0 + 162, puno); } // pada 160 px – os je visina na kojoj se gasi
      if (!ok) return;
      p.style.setProperty("--y0", y0 + "px");
      pusti(p, 1.2, y0, y0 + 162);
    },
  };
  var DAN = ["jato", "jato", "ptica", "leptir", "leptir", "avion"];
  var NOC = ["sismisi", "sismisi", "padalica", "padalica", "padalica", "avion"];

  function prolaz() {
    if (smije()) {
      var popis = document.documentElement.getAttribute("data-theme") === "dunkel" ? NOC : DAN;
      var izbor = popis.filter(function (x) { return x !== zadnji; });
      zadnji = izbor[Math.floor(Math.random() * izbor.length)];
      try { LIKOVI[zadnji](); } catch (e) {}
    } else if (!pozadina()) {
      var z = document.querySelector("body > .pz-zivot");
      if (z) z.remove();
    }
    setTimeout(prolaz, rnd(30, 60) * 1000);
  }
  setTimeout(prolaz, rnd(8, 15) * 1000);
})();
