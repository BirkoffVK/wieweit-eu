// Polja (tarifne zone): Voronoi oko svih točaka mreže, odrezano granicom Njemačke.
// Računa se pri buildu (build-data.mjs) u koordinatama karte (SVG), površina u km².
// - oblik polja (d) = Voronoi ćelija odrezana samo okvirom karte; granicu Njemačke reže <clipPath> u igri
// - površina (a) = presjek ćelije sa svih 16 Bundeslanda, preračunat u km² (ekvivalentna projekcija)

const R_ERDE = 6371.0088;

// "M1,2L3,4Z M…" → [[ [x,y], … ], …]
function ringe(d) {
  const out = [];
  for (const teil of d.split(/[Mm]/).map((s) => s.trim()).filter(Boolean)) {
    const pts = teil
      .replace(/[Zz]/g, "")
      .split(/[L]/)
      .map((p) => p.trim())
      .filter(Boolean)
      .map((p) => p.split(",").map(Number));
    if (pts.length >= 3) out.push(pts);
  }
  return out;
}

// Sutherland–Hodgman: proizvoljan poligon (subjekt) rezan konveksnim poligonom (clip)
function schneiden(subjekt, clip) {
  let out = subjekt;
  const n = clip.length;
  // orijentacija clip poligona
  const orient = Math.sign(signFlaeche(clip)) || 1;
  for (let i = 0; i < n && out.length; i++) {
    const a = clip[i], b = clip[(i + 1) % n];
    const innen = (p) => orient * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) >= 0;
    const schnitt = (p, q) => {
      const dx = q[0] - p[0], dy = q[1] - p[1];
      const ex = b[0] - a[0], ey = b[1] - a[1];
      const t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / (dx * ey - dy * ex);
      return [p[0] + t * dx, p[1] + t * dy];
    };
    const ein = out;
    out = [];
    for (let k = 0; k < ein.length; k++) {
      const p = ein[k], q = ein[(k + 1) % ein.length];
      const pi = innen(p), qi = innen(q);
      if (pi) out.push(p);
      if (pi !== qi) out.push(schnitt(p, q));
    }
  }
  return out;
}

function signFlaeche(ring) {
  let s = 0;
  for (let i = 0; i < ring.length; i++) {
    const [x1, y1] = ring[i], [x2, y2] = ring[(i + 1) % ring.length];
    s += x1 * y2 - x2 * y1;
  }
  return s / 2;
}

// Voronoi ćelija točke i: okvir rezan poluravninama prema svim ostalim točkama.
// Vraća poligon i za svaku stranicu indeks susjeda (-1 = okvir).
function zelle(i, punkte, box) {
  let poly = box.map((p) => ({ p, nb: -1 }));
  const [px, py] = punkte[i];
  for (let j = 0; j < punkte.length; j++) {
    if (j === i) continue;
    const [qx, qy] = punkte[j];
    const mx = (px + qx) / 2, my = (py + qy) / 2;
    const nx = qx - px, ny = qy - py; // unutra: (x - m)·n ≤ 0
    const f = (p) => (p[0] - mx) * nx + (p[1] - my) * ny;
    const neu = [];
    for (let k = 0; k < poly.length; k++) {
      const A = poly[k], B = poly[(k + 1) % poly.length]; // stranica A→B nosi A.nb
      const fa = f(A.p), fb = f(B.p);
      if (fa <= 0) neu.push(A);
      if ((fa <= 0) !== (fb <= 0)) {
        const t = fa / (fa - fb);
        const S = [A.p[0] + t * (B.p[0] - A.p[0]), A.p[1] + t * (B.p[1] - A.p[1])];
        // ulazak u unutrašnjost: nova točka nastavlja stranicu A; izlazak: od nje kreće bisektrisa (susjed j)
        neu.push({ p: S, nb: fa <= 0 ? j : A.nb });
      }
    }
    poly = neu;
  }
  return poly;
}

export function felderBerechnen({ orte, laender, w, h, proj }) {
  const { lon0, lat0, top, k } = proj;
  const C = Math.cos((lat0 * Math.PI) / 180);
  const rad = Math.PI / 180;
  // karta → ekvivalentna cilindrična projekcija (km), za površinu
  const ea = ([x, y]) => {
    const lon = x / (C * k) + lon0, lat = top - y / k;
    return [R_ERDE * lon * rad, R_ERDE * Math.sin(lat * rad)];
  };
  const km2 = (ring) => signFlaeche(ring.map(ea));

  const punkte = orte.map((o) => [o.x, o.y]);
  const M = 400;
  const box = [
    [-M, -M],
    [w + M, -M],
    [w + M, h + M],
    [-M, h + M],
  ];
  const landRinge = laender.map((l) => ({ iso: l.iso, name: l.name, ringe: ringe(l.d) }));

  let gesamt = 0;
  for (const l of landRinge) {
    let s = 0;
    for (const r of l.ringe) s += km2(r);
    l.km2 = Math.abs(s);
    gesamt += l.km2;
  }

  const felder = orte.map((o, i) => {
    const z = zelle(i, punkte, box);
    const poly = z.map((e) => e.p);
    const nachbarn = [...new Set(z.map((e) => e.nb).filter((nb) => nb >= 0))].map((nb) => orte[nb].id);
    // površina na kopnu po Bundeslandu (signed suma prstenova → otoci +, rupe −)
    const proLand = {};
    let a = 0;
    for (const l of landRinge) {
      let s = 0;
      for (const r of l.ringe) {
        const c = schneiden(r, poly);
        if (c.length >= 3) s += km2(c);
      }
      const v = Math.abs(s);
      if (v > 0.5) proLand[l.iso] = v;
      a += v;
    }
    const bl = Object.entries(proLand).sort((x, y) => y[1] - x[1])[0]?.[0] ?? null;
    const d = poly.map((p, q) => `${q ? "L" : "M"}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join("") + "Z";
    return { id: o.id, d, a: Math.round(a), bl, nb: nachbarn };
  });

  // bojanje (susjedna polja različite boje), pohlepno od polja s najviše susjeda
  const idx = Object.fromEntries(felder.map((f, i) => [f.id, i]));
  const farbe = new Array(felder.length).fill(-1);
  const reihenfolge = felder.map((_, i) => i).sort((x, y) => felder[y].nb.length - felder[x].nb.length);
  for (const i of reihenfolge) {
    const belegt = new Set(felder[i].nb.map((id) => farbe[idx[id]]));
    let c = 0;
    while (belegt.has(c)) c++;
    farbe[i] = c;
  }
  felder.forEach((f, i) => (f.f = farbe[i]));

  const summe = felder.reduce((s, f) => s + f.a, 0);
  return { felder, deutschland_km2: Math.round(gesamt), summe_km2: summe, farben: Math.max(...farbe) + 1 };
}
