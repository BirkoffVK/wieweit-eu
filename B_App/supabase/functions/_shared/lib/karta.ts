// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Sprint 78-00f (Kresimir 10. 12. 2026: sadržaj bez builda): geometrija karte – izvor istine za server (supabase:sync → Edge „karta_objavi“).
// Isto kao dosadašnji web/scripts/felder.mjs + projekcija iz build-data.mjs: kolodvori u koordinatama karte (SVG), polja (tarifne zone) =
// Voronoi oko svih točaka mreže, površina = presjek ćelije s regijama karte u km² (ekvivalentna projekcija); manja mjesta (putokaz) na karti.
// Rezultat se sprema u bazu (karta_geometrie, spiel_felder) na gumb „Objavi mrežu“ u adminu – igra, Edge i Worker čitaju bazu.

const R_ERDE = 6371.0088;

type Tocka = [number, number];
export type Proj = { lon0: number; lat0: number; top: number; k: number };
export type Obris = { w: number; h: number; proj: Proj; laender: { d: string; iso?: string; name?: string }[]; nachbarn?: unknown[]; seen?: unknown[] };
export type KartaOrt = { id: string; name: string; typ: string; lat: number; lon: number };
export type Feld = { id: string; d: string; a: number; bl: string | null; nb: string[]; f?: number };
export type Klein = { n: string; c: string; p: number; lon: number; lat: number };

// "M1,2L3,4Z M…" → [[ [x,y], … ], …]
function ringe(d: string): Tocka[][] {
  const out: Tocka[][] = [];
  for (const teil of d.split(/[Mm]/).map((s) => s.trim()).filter(Boolean)) {
    const pts = teil
      .replace(/[Zz]/g, "")
      .split(/[L]/)
      .map((p) => p.trim())
      .filter(Boolean)
      .map((p) => p.split(",").map(Number) as Tocka);
    if (pts.length >= 3) out.push(pts);
  }
  return out;
}

function signFlaeche(ring: Tocka[]): number {
  let s = 0;
  for (let i = 0; i < ring.length; i++) {
    const [x1, y1] = ring[i], [x2, y2] = ring[(i + 1) % ring.length];
    s += x1 * y2 - x2 * y1;
  }
  return s / 2;
}

// Sutherland–Hodgman: proizvoljan poligon (subjekt) rezan konveksnim poligonom (clip)
function schneiden(subjekt: Tocka[], clip: Tocka[]): Tocka[] {
  let out = subjekt;
  const n = clip.length;
  const orient = Math.sign(signFlaeche(clip)) || 1;
  for (let i = 0; i < n && out.length; i++) {
    const a = clip[i], b = clip[(i + 1) % n];
    const innen = (p: Tocka) => orient * ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) >= 0;
    const schnitt = (p: Tocka, q: Tocka): Tocka => {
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

// Voronoi ćelija točke i: okvir rezan poluravninama prema svim ostalim točkama; za svaku stranicu indeks susjeda (-1 = okvir)
function zelle(i: number, punkte: Tocka[], box: Tocka[]): { p: Tocka; nb: number }[] {
  let poly = box.map((p) => ({ p, nb: -1 }));
  const [px, py] = punkte[i];
  for (let j = 0; j < punkte.length; j++) {
    if (j === i) continue;
    const [qx, qy] = punkte[j];
    const mx = (px + qx) / 2, my = (py + qy) / 2;
    const nx = qx - px, ny = qy - py; // unutra: (x - m)·n ≤ 0
    const f = (p: Tocka) => (p[0] - mx) * nx + (p[1] - my) * ny;
    const neu: { p: Tocka; nb: number }[] = [];
    for (let k = 0; k < poly.length; k++) {
      const A = poly[k], B = poly[(k + 1) % poly.length];
      const fa = f(A.p), fb = f(B.p);
      if (fa <= 0) neu.push(A);
      if ((fa <= 0) !== (fb <= 0)) {
        const t = fa / (fa - fb);
        const S: Tocka = [A.p[0] + t * (B.p[0] - A.p[0]), A.p[1] + t * (B.p[1] - A.p[1])];
        neu.push({ p: S, nb: fa <= 0 ? j : A.nb });
      }
    }
    poly = neu;
  }
  return poly;
}

/** lon/lat → koordinate karte (isto kao dosadašnji build-data.mjs) */
export function projektor(proj: Proj) {
  const C = Math.cos((proj.lat0 * Math.PI) / 180);
  return (lon: number, lat: number): Tocka => [+((lon - proj.lon0) * C * proj.k).toFixed(1), +((proj.top - lat) * proj.k).toFixed(1)];
}

/** Polja (Voronoi) za kolodvore u koordinatama karte. */
export function felderBerechnen(opt: { orte: { id: string; x: number; y: number }[]; laender: Obris["laender"]; w: number; h: number; proj: Proj }) {
  const { orte, laender, w, h, proj } = opt;
  const C = Math.cos((proj.lat0 * Math.PI) / 180);
  const rad = Math.PI / 180;
  const ea = ([x, y]: Tocka): Tocka => {
    const lon = x / (C * proj.k) + proj.lon0, lat = proj.top - y / proj.k;
    return [R_ERDE * lon * rad, R_ERDE * Math.sin(lat * rad)];
  };
  const km2 = (ring: Tocka[]) => signFlaeche(ring.map(ea));
  const punkte = orte.map((o) => [o.x, o.y] as Tocka);
  const M = 400;
  const box: Tocka[] = [[-M, -M], [w + M, -M], [w + M, h + M], [-M, h + M]];
  const landRinge = laender.map((l) => ({ iso: l.iso ?? null, ringe: ringe(l.d), km2: 0 }));
  let gesamt = 0;
  for (const l of landRinge) {
    let s = 0;
    for (const r of l.ringe) s += km2(r);
    l.km2 = Math.abs(s);
    gesamt += l.km2;
  }
  const felder: Feld[] = orte.map((o, i) => {
    const z = zelle(i, punkte, box);
    const poly = z.map((e) => e.p);
    const nachbarn = [...new Set(z.map((e) => e.nb).filter((nb) => nb >= 0))].map((nb) => orte[nb].id);
    const proLand: Record<string, number> = {};
    let a = 0;
    for (const l of landRinge) {
      let s = 0;
      for (const r of l.ringe) {
        const c = schneiden(r, poly);
        if (c.length >= 3) s += km2(c);
      }
      const v = Math.abs(s);
      if (v > 0.5 && l.iso) proLand[l.iso] = v;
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
  return { felder, flaeche_km2: Math.round(gesamt), summe_km2: felder.reduce((s, f) => s + f.a, 0), farben: Math.max(...farbe, 0) + 1 };
}

/** Cijela geometrija karte za spremanje u bazu (karta_geometrie). */
export function kartaGeometrie(opt: { obris: Obris; orte: KartaOrt[]; kanten: [string, string, number][]; klein: Klein[]; land: string | string[]; kleinMin?: number }) {
  const laender = new Set(Array.isArray(opt.land) ? opt.land : [opt.land]); // 87-05: IR karta – više država
  const P = projektor(opt.obris.proj);
  const orte = opt.orte.map((o) => {
    const [x, y] = P(o.lon, o.lat);
    return { id: o.id, name: o.name, x, y, typ: o.typ };
  });
  const F = felderBerechnen({ orte, laender: opt.obris.laender, w: opt.obris.w, h: opt.obris.h, proj: opt.obris.proj });
  const min = opt.kleinMin ?? 15000;
  const klein = opt.klein
    .filter((o) => laender.has(o.c) && o.p >= min && !/Bauerschaft|Siedlung/.test(o.n))
    .map((o) => {
      const [x, y] = P(o.lon, o.lat);
      return { n: o.n, x, y };
    });
  return { netz: { orte, kanten: opt.kanten }, felder: F.felder, flaeche_km2: F.flaeche_km2, summe_km2: F.summe_km2, farben: F.farben, klein };
}
