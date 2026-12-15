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

/** Spoji obrise za dijelove regije. Vraća novi obris i dijelove za koje obris nije nađen. */
export function obrisSpoji(dijelovi: string[], izvori: IzvorObris[]): { obris: Obris; fali: string[] } {
  const poLand = new Map(izvori.map((x) => [x.land, x.obris]));
  const geo: { name: string; iso: string; r: T[][] }[] = []; // jedinice regije u lon/lat
  const susjedi: { name: string; r: T[][]; eps: number }[] = [];
  const seen: { name: string; r: T[][] }[] = [];
  const fali: string[] = [];
  const uzeto = new Set<string>(); // jedinice već uključene

  const izObrisa = (o: Obris, uzmi: (iso: string) => boolean, susjediOstalo: boolean) => {
    const nb = natrag(o.proj);
    for (const l of o.laender) {
      const iso = l.iso ?? "";
      const r = ringe(l.d).map((x) => x.map(nb));
      if (uzmi(iso)) {
        if (!uzeto.has(iso)) geo.push({ name: l.name ?? iso, iso, r }), uzeto.add(iso);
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
      izObrisa(o, (iso) => cijela || moji.includes(iso), !cijela);
      for (const d of moji) if (!imaJedinicu.has(d) && !poLand.has(d)) fali.push(d);
    } else if (cijela) fali.push(land);
    // dio kao zaseban redak (US-AK)
    for (const d of moji) {
      const od = poLand.get(d);
      if (od && !uzeto.has(d)) izObrisa(od, () => true, false);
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

  const laender = geo.map((g) => ({ name: g.name, iso: g.iso, d: put(g.r) })).filter((l) => l.d);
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
