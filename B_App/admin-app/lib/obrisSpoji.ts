// Sprint 87-05 (12. 12. 2026): obris Interrail karte = spoj obrisa država i dijelova (obrisi_zemalja, Natural Earth).
// Svaki izvorni obris ima svoju projekciju (lon0, lat0, top, k); putanje se vraćaju u zemljopisne koordinate i projiciraju u novu projekciju
// nad cijelom regijom (isto pravilo kao tools/obrisi_ne.py: rub 2 %, najviše 960 px, pojednostavljenje 0,25 px).
// Dio regije = cijela država (DE) ili jedinica admin_1 iz obrisa države (CH-GE) ili zaseban redak (US-AK). Ostale jedinice djelomično
// uključene države postaju susjedi; susjedi koji su u regiji otpadaju.
import type { Obris, Proj } from "@web/lib/karta";

type T = [number, number];
type Crta = { name: string; d: string };
export type IzvorObris = { land: string; naziv: string; obris: Obris & { nachbarn?: Crta[]; seen?: Crta[] } };

const MAX_PX = 960;
const EPS = 0.25;

function ringe(d: string): T[][] {
  return d
    .split(/[Mm]/)
    .map((s) => s.replace(/[Zz]/g, "").trim())
    .filter(Boolean)
    .map((s) => s.split("L").map((p) => p.trim().split(",").map(Number) as T))
    .filter((r) => r.length >= 3 && r.every(([x, y]) => Number.isFinite(x) && Number.isFinite(y)));
}

// px izvora → [lon, lat]
function natrag(proj: Proj): (p: T) => T {
  const C = Math.cos((proj.lat0 * Math.PI) / 180);
  return ([x, y]) => [x / (C * proj.k) + proj.lon0, proj.top - y / proj.k];
}

function dp(pts: T[], eps: number): T[] {
  if (pts.length < 3) return pts;
  const [x1, y1] = pts[0], [x2, y2] = pts[pts.length - 1];
  const dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy);
  let i = 0, dm = 0;
  for (let j = 1; j < pts.length - 1; j++) {
    const d = L > 1e-9 ? Math.abs(dy * pts[j][0] - dx * pts[j][1] + x2 * y1 - y2 * x1) / L : Math.hypot(pts[j][0] - x1, pts[j][1] - y1);
    if (d > dm) (i = j), (dm = d);
  }
  return dm > eps ? [...dp(pts.slice(0, i + 1), eps).slice(0, -1), ...dp(pts.slice(i), eps)] : [pts[0], pts[pts.length - 1]];
}

// 87-14b: jedinice jedne države (px) → vanjski rub države. Bez biblioteke: jedinice se ispune u mrežu (ćelija 1/RAST px, par-nepar po
// retku), rupe uže od ćelije zatvaraju se (proširi pa suzi), rub između punih i praznih ćelija slaže se u petlje (puna ćelija uvijek desno).
const RAST = 2;
function drzavaRub(rs: T[][]): T[][] {
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  for (const r of rs) for (const [x, y] of r) (x0 = Math.min(x0, x)), (y0 = Math.min(y0, y)), (x1 = Math.max(x1, x)), (y1 = Math.max(y1, y));
  if (!Number.isFinite(x0)) return [];
  x0 = Math.floor(x0) - 2, y0 = Math.floor(y0) - 2;
  const W = Math.ceil((x1 - x0 + 2) * RAST), H = Math.ceil((y1 - y0 + 2) * RAST);
  let g = new Uint8Array(W * H);
  const xs: number[] = [];
  for (let j = 0; j < H; j++) {
    const y = y0 + (j + 0.5) / RAST;
    for (const r of rs) {
      xs.length = 0;
      for (let i = 0, k = r.length - 1; i < r.length; k = i++) {
        const [ax, ay] = r[k], [bx, by] = r[i];
        if (ay > y !== by > y) xs.push(ax + ((y - ay) * (bx - ax)) / (by - ay));
      }
      xs.sort((a, b) => a - b);
      for (let n = 0; n + 1 < xs.length; n += 2) {
        const a = Math.max(0, Math.ceil((xs[n] - x0) * RAST - 0.5)), b = Math.min(W - 1, Math.floor((xs[n + 1] - x0) * RAST - 0.5));
        for (let i = a; i <= b; i++) g[j * W + i] = 1;
      }
    }
  }
  // zatvaranje rupa između jedinica (neovisno pojednostavljene granice): proširi pa suzi za jednu ćeliju
  const morf = (src: Uint8Array, siri: boolean) => {
    const d = new Uint8Array(W * H);
    for (let j = 1; j < H - 1; j++)
      for (let i = 1; i < W - 1; i++) {
        const p = j * W + i;
        const s = src[p - 1] + src[p + 1] + src[p - W] + src[p + W] + src[p];
        d[p] = siri ? (s > 0 ? 1 : 0) : s === 5 ? 1 : 0;
      }
    return d;
  };
  g = morf(morf(g, true), false);
  const pun = (i: number, j: number) => i >= 0 && j >= 0 && i < W && j < H && g[j * W + i] === 1;
  // rubni bridovi: iz vrha (i, j) u smjeru tako da je puna ćelija desno
  const izlaz = new Map<number, number[]>(); // vrh → smjerovi 0 desno, 1 dolje, 2 lijevo, 3 gore
  const V = (i: number, j: number) => j * (W + 1) + i;
  const dodaj = (i: number, j: number, s: number) => {
    const v = V(i, j);
    const l = izlaz.get(v);
    if (l) l.push(s);
    else izlaz.set(v, [s]);
  };
  for (let j = 0; j <= H; j++)
    for (let i = 0; i <= W; i++) {
      if (pun(i, j - 1) !== pun(i, j)) (pun(i, j) ? dodaj(i, j, 0) : dodaj(i + 1, j, 2)); // vodoravni brid iznad ćelije (i, j)
      if (pun(i - 1, j) !== pun(i, j)) (pun(i, j) ? dodaj(i, j + 1, 3) : dodaj(i, j, 1)); // okomiti brid lijevo od ćelije (i, j)
    }
  const DX = [1, 0, -1, 0], DY = [0, 1, 0, -1];
  const petlje: T[][] = [];
  for (const [start, l0] of izlaz) {
    while (l0.length) {
      let v = start, s = l0.pop()!;
      const p: T[] = [];
      for (let n = 0; n < 4 * W * H; n++) {
        const i = v % (W + 1), j = Math.floor(v / (W + 1));
        p.push([x0 + i / RAST, y0 + j / RAST]);
        v = V(i + DX[s], j + DY[s]);
        if (v === start && !(izlaz.get(v)?.length)) break;
        const l = izlaz.get(v);
        if (!l?.length) break;
        // na sjecištu (dva izlaza) skreni desno ako može – puna ćelija ostaje desno
        const k = l.indexOf((s + 1) % 4) >= 0 ? l.indexOf((s + 1) % 4) : l.indexOf(s) >= 0 ? l.indexOf(s) : 0;
        s = l.splice(k, 1)[0];
      }
      // ploha (px²) – otoci manji od 1 px otpadaju
      let a = 0;
      for (let i = 0, k = p.length - 1; i < p.length; k = i++) a += p[k][0] * p[i][1] - p[i][0] * p[k][1];
      if (Math.abs(a / 2) >= 1) petlje.push(p);
    }
  }
  return petlje;
}

/** Spoji obrise za dijelove regije. Vraća novi obris i dijelove za koje obris nije nađen.
 *  87-14b: poDrzavi (kontinent) – jedinice svake države spojene u jedan obris države (iso = država). */
export function obrisSpoji(dijelovi: string[], izvori: IzvorObris[], poDrzavi = false): { obris: Obris; fali: string[] } {
  const poLand = new Map(izvori.map((x) => [x.land, x.obris]));
  const geo: { name: string; iso: string; land: string; r: T[][] }[] = []; // jedinice regije u lon/lat (land = redak izvora, 87-14b)
  const susjedi: { name: string; r: T[][]; eps: number }[] = [];
  const seen: { name: string; r: T[][] }[] = [];
  const fali: string[] = [];
  const uzetoIso = new Set<string>(); // jedinice već uključene – samo za dio kao zaseban redak (US-AK); unutar obrisa države svaka jedinica
  // ulazi (NE ima istu šifru ili čak isti naziv za više jedinica: BA-BIH × 9, HR-12 × 2 – prije je otpadala)

  const izObrisa = (o: Obris, uzmi: (iso: string) => boolean, susjediOstalo: boolean, land: string) => {
    const nb = natrag(o.proj);
    for (const l of o.laender) {
      const iso = l.iso ?? "";
      const r = ringe(l.d).map((x) => x.map(nb));
      if (uzmi(iso)) {
        geo.push({ name: l.name ?? iso, iso, land, r }), uzetoIso.add(iso);
      } else if (susjediOstalo) susjedi.push({ name: l.name ?? iso, r, eps: 0.8 });
    }
    for (const n of (o.nachbarn ?? []) as Crta[]) susjedi.push({ name: n.name, r: ringe(n.d).map((x) => x.map(nb)), eps: 0.8 });
    for (const s of (o.seen ?? []) as Crta[]) seen.push({ name: s.name, r: ringe(s.d).map((x) => x.map(nb)) });
  };

  const drzave = new Set(dijelovi.map((d) => d.split("-")[0]));
  for (const land of drzave) {
    const o = poLand.get(land);
    const cijela = dijelovi.includes(land);
    const moji = dijelovi.filter((d) => d.startsWith(land + "-"));
    if (o) {
      const imaJedinicu = new Set(o.laender.map((l) => l.iso ?? ""));
      izObrisa(o, (iso) => cijela || moji.includes(iso), !cijela, land);
      for (const d of moji) if (!imaJedinicu.has(d) && !poLand.has(d)) fali.push(d);
    } else if (cijela) fali.push(land);
    // dio kao zaseban redak (US-AK)
    for (const d of moji) {
      const od = poLand.get(d);
      if (od && !uzetoIso.has(d)) izObrisa(od, () => true, false, land);
    }
  }
  // susjed s imenom države u regiji (cijele ili djelomično uključene) otpada – djelomičnu državu predstavljaju njezine ostale jedinice
  const imenaRegije = new Set(izvori.filter((x) => drzave.has(x.land)).map((x) => x.naziv));

  const sve = geo.flatMap((g) => g.r.flat());
  if (!sve.length) return { obris: { w: 0, h: 0, proj: { lon0: 0, lat0: 0, top: 0, k: 1 }, laender: [] }, fali };
  let lonMin = Infinity, lonMax = -Infinity, latMin = Infinity, latMax = -Infinity; // petlja – spread velikog niza prelijeva stog
  for (const [lon, lat] of sve) (lonMin = Math.min(lonMin, lon)), (lonMax = Math.max(lonMax, lon)), (latMin = Math.min(latMin, lat)), (latMax = Math.max(latMax, lat));
  const rand = Math.max(0.2, (lonMax - lonMin) * 0.02);
  lonMin -= rand, lonMax += rand, latMin -= rand, latMax += rand;
  const lat0 = Math.round(((latMin + latMax) / 2) * 100) / 100;
  const C = Math.cos((lat0 * Math.PI) / 180);
  const k = Math.round((MAX_PX / Math.max((lonMax - lonMin) * C, latMax - latMin)) * 1000) / 1000;
  const lon0 = Math.round(lonMin * 1000) / 1000, top = Math.round(latMax * 1000) / 1000;
  const W = Math.round((lonMax - lon0) * C * k), H = Math.round((top - latMin) * k);
  const P = ([lon, lat]: T): T => [(lon - lon0) * C * k, (top - lat) * k];
  const put = (rs: T[][], eps = EPS) =>
    rs
      .map((r) => dp(r.map(P), eps))
      .filter((p) => p.length >= 4)
      .map((p) => "M" + p.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join("L") + "Z")
      .join("");
  const uOkviru = (rs: T[][]) => rs.some((r) => r.some(([lon, lat]) => lonMin < lon && lon < lonMax && latMin < lat && lat < latMax));

  let laender = geo.map((g) => ({ name: g.name, iso: g.iso, d: put(g.r) })).filter((l) => l.d);
  if (poDrzavi) {
    // 87-14b: država = sve njezine jedinice; naziv iz izvora države
    const naziv = new Map(izvori.map((x) => [x.land, x.naziv]));
    const po = new Map<string, T[][]>();
    for (const g of geo) {
      const land = g.land;
      const rs = g.r.map((r) => dp(r.map(P), EPS / 2)).filter((r) => r.length >= 3);
      po.set(land, [...(po.get(land) ?? []), ...rs]);
    }
    laender = [...po]
      .map(([land, rs]) => ({
        name: naziv.get(land) ?? land,
        iso: land,
        d: drzavaRub(rs)
          .map((p) => dp([...p, p[0]], EPS * 2).slice(0, -1))
          .filter((p) => p.length >= 3)
          .map((p) => "M" + p.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join("L") + "Z")
          .join(""),
      }))
      .filter((l) => l.d);
  }
  // susjedi: bez država regije i bez jedinica regije; isti susjed iz više izvora → najdulji zapis
  const nb = new Map<string, string>();
  for (const s of susjedi) {
    if (imenaRegije.has(s.name) || !uOkviru(s.r)) continue;
    const d = put(s.r.filter((r) => uOkviru([r])), s.eps);
    if (d && d.length > (nb.get(s.name)?.length ?? 0)) nb.set(s.name, d);
  }
  const jezera = new Map<string, string>();
  for (const s of seen) {
    if (!uOkviru(s.r)) continue;
    const d = put(s.r, 0.5);
    if (d && d.length > (jezera.get(s.name)?.length ?? 0)) jezera.set(s.name, d);
  }
  const obris = {
    quelle: "Natural Earth (public domain), naturalearthdata.com",
    w: W, h: H, proj: { lon0, lat0, top, k }, laender,
    nachbarn: [...nb].map(([name, d]) => ({ name, d })),
    seen: [...jezera].map(([name, d]) => ({ name, d })),
  };
  return { obris, fali };
}
