// Sprint 79-01 (Kresimir 10. 12. 2026: „ja radim sam“): prvo punjenje mreže nove karte u adminu – isto kao dosad tools/netz.py + ručni izbor.
// Kandidati (GeoNames preko Edgea) → pokrajina iz obrisa karte → prijedlog po stanovnicima i razmaku (svaka pokrajina barem najveće mjesto) →
// veze (Gabrielov graf + najdulja veza, nepovezani dijelovi spojeni najkraćom vezom) → dopuna iz Wikidate (Q, izvorni naziv, Wikipedija).
import { projektor, type Obris } from "@web/lib/karta";

export type Kandidat = { gn: string; name: string; lat: number; lon: number; einwohner: number; fc: string; admin1: string };
export type Mjesto = Kandidat & { land: string | null; izvor?: { karta: string; ort: string } }; // izvor: kolodvor s karte države (IR karta)
export type Dopuna = { q: string; name: string | null; wiki: string | null };
type T = [number, number];

const KM_PO_STUPNJU = 111.2;

export function hav(a: { lat: number; lon: number }, b: { lat: number; lon: number }): number {
  const r = Math.PI / 180;
  const dp = (b.lat - a.lat) * r, dl = (b.lon - a.lon) * r;
  const h = Math.sin(dp / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dl / 2) ** 2;
  return 2 * 6371 * Math.asin(Math.sqrt(h));
}

// "M1,2L3,4Z M…" → prstenovi (isti zapis kao obris u bazi)
function ringe(d: string): T[][] {
  return d
    .split(/[Mm]/)
    .map((s) => s.replace(/[Zz]/g, "").trim())
    .filter(Boolean)
    .map((s) => s.split("L").map((p) => p.trim().split(",").map(Number) as T))
    .filter((r) => r.length >= 3);
}
function innen(p: T, ring: T[]): boolean {
  let ja = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [xi, yi] = ring[i], [xj, yj] = ring[j];
    if (yi > p[1] !== yj > p[1] && p[0] < ((xj - xi) * (p[1] - yi)) / (yj - yi) + xi) ja = !ja;
  }
  return ja;
}

/** Pokrajina točke: regija obrisa u kojoj leži (land = dio iza „AT-“); obalne točke tik izvan obrisa → najbliža regija do 15 km. */
export function pokrajine(obris: Obris, punaSifra = false) {
  const P = projektor(obris.proj);
  // 87-05: IR karta (više država) – puna šifra (CH-BE ≠ DE-BE)
  const reg = obris.laender.map((l) => ({ land: (punaSifra ? l.iso : (l.iso ?? "").split("-").pop()) || null, r: ringe(l.d) }));
  return (lon: number, lat: number): string | null | undefined => {
    const p = P(lon, lat);
    for (const x of reg) {
      let u = false;
      for (const r of x.r) if (innen(p, r)) u = !u;
      if (u) return x.land;
    }
    let best: string | null | undefined = undefined;
    let dmin = (15 / KM_PO_STUPNJU) * obris.proj.k;
    for (const x of reg)
      for (const r of x.r)
        for (const q of r) {
          const d = Math.hypot(q[0] - p[0], q[1] - p[1]);
          if (d < dmin) (dmin = d), (best = x.land);
        }
    return best; // undefined = izvan karte
  };
}

/** Površina obrisa u km² (za zadani razmak). */
export function povrsina(obris: Obris): number {
  let a = 0;
  for (const l of obris.laender)
    for (const r of ringe(l.d)) {
      let s = 0;
      for (let i = 0; i < r.length; i++) {
        const [x1, y1] = r[i], [x2, y2] = r[(i + 1) % r.length];
        s += x1 * y2 - x2 * y1;
      }
      a += s / 2; // rupe imaju suprotan smjer
    }
  return (Math.abs(a) / obris.proj.k ** 2) * KM_PO_STUPNJU ** 2;
}

/** Zadani razmak i najdulja veza: mala zemlja 30 km (Kresimir 10. 12.), velika razmjerno veći. */
export function zadano(obris: Obris, n: number) {
  const min = Math.max(30, Math.round((0.7 * Math.sqrt(povrsina(obris) / Math.max(n, 1))) / 5) * 5);
  return { min, max: Math.max(150, min * 4) };
}

/** Razmak po veličini (Kresimir 15. 12. 2026: „izbor kolodvora mora uzimati u obzir veličinu grada“): grad veličine N-tog najvećeg
 *  kandidata traži min km; veći grad manje (do 0,3 × min – Düsseldorf uz Köln), manji više (do 2 × min – selo samo u stvarno praznom kraju).
 *  Dva grada smiju biti bliže od razmaka manjeg grada samo do razmaka većeg. */
export function razmakPoVelicini(mjesta: { einwohner: number }[], n: number, minKm: number) {
  const po = mjesta.map((m) => m.einwohner).sort((a, b) => b - a);
  const ref = Math.max(1, po[Math.min(n, po.length) - 1] ?? 1);
  const r = (m: { einwohner: number }) => minKm * Math.min(2, Math.max(0.3, Math.sqrt(ref / Math.max(1, m.einwohner))));
  return (a: { lat: number; lon: number; einwohner: number }, b: { lat: number; lon: number; einwohner: number }) => hav(a, b) >= Math.min(r(a), r(b));
}

/** Prijedlog: najprije najveće mjesto svake pokrajine, zatim po stanovnicima – razmak od već izabranih ovisi o veličini (razmakPoVelicini). */
export function predlozi(mjesta: Mjesto[], n: number, minKm: number): Set<string> {
  const po = [...mjesta].sort((a, b) => b.einwohner - a.einwohner);
  const izbor: Mjesto[] = [];
  const daleko = razmakPoVelicini(mjesta, n, minKm);
  const slobodno = (m: Mjesto) => izbor.every((x) => daleko(x, m));
  const pokr = new Set<string>();
  for (const m of po) {
    if (izbor.length >= n) break;
    if (m.land && !pokr.has(m.land) && slobodno(m)) (izbor.push(m), pokr.add(m.land));
  }
  for (const m of po) {
    if (izbor.length >= n) break;
    if (!izbor.includes(m) && slobodno(m)) izbor.push(m);
  }
  return new Set(izbor.map((m) => m.gn));
}

// 22. 12. 2026 (Kresimir: „generator uzima trase preko mora kad je trasa preko kopna moguća“): veza smije imati najviše 30 km mora;
// dulje samo kad drugačije nije moguće (otok) – i tada prijelaz s najmanje mora (najkraći trajekt), ne najkraća zračna veza.
export const MORE_MAX_KM = 30;
type Geo = { lat: number; lon: number };
type MoreMjera = (a: Geo, b: Geo) => number;

/** km veze preko vode: kopno = obris karte + susjedne države (nachbarn), jezera (seen) su voda. Maska na canvasu, oko 1 km po pikselu;
 *  točka izvan karte broji se kao kopno. */
export function moreMjera(obris: Obris): MoreMjera {
  const P = projektor(obris.proj);
  const s = Math.min(KM_PO_STUPNJU / obris.proj.k, 8000 / Math.max(obris.w, obris.h)); // piksela po jedinici karte
  const w = Math.ceil(obris.w * s), h = Math.ceil(obris.h * s);
  const cv = document.createElement("canvas");
  cv.width = w;
  cv.height = h;
  const ctx = cv.getContext("2d")!;
  ctx.scale(s, s);
  const dio = (x: unknown) => (x as { d?: string })?.d ?? "";
  for (const d of [...obris.laender.map((l) => l.d), ...(obris.nachbarn ?? []).map(dio)]) if (d) ctx.fill(new Path2D(d), "evenodd");
  ctx.globalCompositeOperation = "destination-out";
  for (const d of (obris.seen ?? []).map(dio)) if (d) ctx.fill(new Path2D(d), "evenodd");
  const px = ctx.getImageData(0, 0, w, h).data;
  const voda = (x: number, y: number) => {
    const i = Math.floor(x * s), j = Math.floor(y * s);
    return i >= 0 && j >= 0 && i < w && j < h && px[(j * w + i) * 4 + 3] < 128;
  };
  return (a, b) => {
    const km = hav(a, b);
    const [x1, y1] = P(a.lon, a.lat), [x2, y2] = P(b.lon, b.lat);
    const n = Math.max(1, Math.ceil(km));
    let v = 0;
    for (let k = 0; k <= n; k++) if (voda(x1 + ((x2 - x1) * k) / n, y1 + ((y2 - y1) * k) / n)) v++;
    return (v * km) / (n + 1);
  };
}

/** Veze bez više od 30 km mora; nepovezani dijelovi (otoci) spajaju se vezom s najmanje mora (cijena = 10 × more + km), dok nije sve jedno. */
export function bezMora(orte: Geo[], kanten: [number, number, number][], more?: MoreMjera): [number, number, number][] {
  const n = orte.length;
  const cache = new Map<number, number>();
  const voda = (i: number, j: number) => {
    if (!more) return 0;
    const k = Math.min(i, j) * n + Math.max(i, j);
    let v = cache.get(k);
    if (v === undefined) cache.set(k, (v = more(orte[i], orte[j])));
    return v;
  };
  const out = kanten.filter(([a, b]) => voda(a, b) <= MORE_MAX_KM);
  // povezanost: union-find, pa najjeftinija veza između dviju komponenti dok nije sve jedno
  const p = orte.map((_, i) => i);
  const f = (x: number): number => (p[x] === x ? x : (p[x] = f(p[x])));
  for (const [a, b] of out) p[f(a)] = f(b);
  if (new Set(orte.map((_, i) => f(i))).size <= 1) return out;
  const parovi: [number, number, number][] = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) parovi.push([i, j, hav(orte[i], orte[j])]);
  parovi.sort((x, y) => x[2] - y[2]);
  for (;;) {
    let best: [number, number, number] | null = null, cijena = Infinity;
    for (const [i, j, km] of parovi) {
      if (km >= cijena) break; // cijena ≥ km – dalje nema jeftinijeg
      if (f(i) === f(j)) continue;
      const c = 10 * voda(i, j) + km;
      if (c < cijena) (cijena = c), (best = [i, j, km]);
    }
    if (!best) break;
    out.push([best[0], best[1], Math.round(best[2])]);
    p[f(best[0])] = f(best[1]);
  }
  return out;
}

/** Postojeća mreža karte (admin › Mreža, „Veze preko mora“): koje veze otpadaju i koje trajektne veze dolaze umjesto njih. */
export function popraviMore(orte: (Geo & { id: string })[], kanten: [string, string, number][], more: MoreMjera) {
  const idx = new Map(orte.map((o, i) => [o.id, i]));
  const k = kanten.filter(([a, b]) => idx.has(a) && idx.has(b)).map(([a, b, km]) => [idx.get(a)!, idx.get(b)!, Number(km)] as [number, number, number]);
  const kljuc = ([a, b]: [number, number, number]) => `${Math.min(a, b)}|${Math.max(a, b)}`;
  const nova = bezMora(orte, k, more);
  const ostaje = new Set(nova.map(kljuc));
  const bilo = new Set(k.map(kljuc));
  const ime = ([a, b, km]: [number, number, number]) => [orte[a].id, orte[b].id, km] as [string, string, number];
  return { weg: k.filter((x) => !ostaje.has(kljuc(x))).map(ime), neu: nova.filter((x) => !bilo.has(kljuc(x))).map(ime) };
}

/** Veze kao tools/netz.py (Gabrielov graf, ≤ maxKm), bez veza s više od 30 km mora, zatim komponente spojene (bezMora). [a, b, km] po indeksu. */
export function veze(orte: Geo[], maxKm: number, more?: MoreMjera): [number, number, number][] {
  const c = Math.cos((51 * Math.PI) / 180);
  const xy = orte.map((o) => [o.lon * c, o.lat] as T);
  const out: [number, number, number][] = [];
  for (let i = 0; i < orte.length; i++)
    for (let j = i + 1; j < orte.length; j++) {
      const km = hav(orte[i], orte[j]);
      if (km > maxKm) continue;
      const mx = (xy[i][0] + xy[j][0]) / 2, my = (xy[i][1] + xy[j][1]) / 2;
      const r2 = ((xy[i][0] - xy[j][0]) ** 2 + (xy[i][1] - xy[j][1]) ** 2) / 4;
      let prazno = true;
      for (let k = 0; k < orte.length && prazno; k++) if (k !== i && k !== j && (xy[k][0] - mx) ** 2 + (xy[k][1] - my) ** 2 < r2 * 0.98) prazno = false;
      if (prazno) out.push([i, j, Math.round(km)]);
    }
  return bezMora(orte, out, more);
}

export const typVon = (einwohner: number) => (einwohner >= 1_000_000 ? "metropole" : einwohner >= 100_000 ? "grossstadt" : "stadt");

/** Šifra kolodvora iz (latiničnog) naziva GeoNamesa: „St. Pölten“ → st_poelten; jedinstvena unutar popisa. */
export function sifre(nazivi: string[]): string[] {
  const vid = new Set<string>();
  return nazivi.map((n) => {
    let s = n
      .replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/Ä/g, "Ae").replace(/Ö/g, "Oe").replace(/Ü/g, "Ue").replace(/ß/g, "ss")
      .replace(/[Đđ]/g, "d").replace(/[Łł]/g, "l").replace(/[Øø]/g, "o").replace(/[Ææ]/g, "ae").replace(/[Þþ]/g, "th")
      .normalize("NFD").replace(/[̀-ͯ]/g, "")
      .toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_+|_+$/g, "").slice(0, 36);
    if (!/^[a-z]/.test(s)) s = `o_${s}`;
    if (s.length < 2) s = `${s}_x`;
    let k = s, i = 2;
    while (vid.has(k)) k = `${s}_${i++}`;
    vid.add(k);
    return k;
  });
}

type Bind = Record<string, { value: string } | undefined>;
async function sparql(q: string): Promise<Bind[]> {
  const r = await fetch("https://query.wikidata.org/sparql", {
    method: "POST",
    headers: { Accept: "application/sparql-results+json", "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ query: q }),
  });
  if (!r.ok) throw new Error(`wikidata ${r.status}`);
  return ((await r.json()) as { results: { bindings: Bind[] } }).results.bindings;
}
const rijeci = (s: string) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
// isti naziv: rije\u010di kra\u0107eg su po\u010detak duljeg (Klagenfurt \u2194 Klagenfurt am W\u00f6rthersee; ne Vara\u017edin \u2194 Vara\u017edinska \u017eupanija)
const slaze = (a: string, b: string) => {
  const [x, y] = [rijeci(a), rijeci(b)].sort((p, q) => p.length - q.length);
  return x.length > 0 && x.every((w, i) => y[i] === w);
};
const latinica = (s: string) => /^[\p{Script=Latin}\p{N}\p{P}\p{Zs}]+$/u.test(s);

/** Wikidata po GeoNames ID-u (P1566): Q-broj, naziv na jeziku karte, članak Wikipedije na tom jeziku. Više stavki za isti ID → ona s najviše
 *  jezika (sitelinks). Kad se naziv ne slaže s GeoNamesom (npr. ID stoji na gradskom kotaru „Innere Stadt“ umjesto na Grazu), traži se mjesto
 *  istog imena u zemlji; jače (više jezika) pobjeđuje, inače ostaje naziv iz GeoNamesa. */
export async function wikidata(mjesta: { gn: string; name: string }[], jezik: string, land: string | string[]): Promise<Map<string, Dopuna & { sl: number }>> {
  const laender = (Array.isArray(land) ? land : [land]).map((x) => `"${x.replace(/[^A-Z]/g, "")}"`).join(" "); // 87-05: IR karta – više država
  const out = new Map<string, Dopuna & { sl: number }>();
  const uzmi = (b: Bind) => ({
    q: b.o!.value.split("/").pop()!,
    name: b.name?.value ?? null,
    wiki: b.wiki ? decodeURIComponent(b.wiki.value.split("/wiki/")[1] ?? "").replace(/_/g, " ") || null : null,
    sl: Number(b.sl?.value ?? 0),
  });
  const polja = `FILTER NOT EXISTS { ?o wdt:P576 ?kraj }
  ?o wikibase:sitelinks ?sl .
  OPTIONAL { ?o rdfs:label ?name . FILTER(lang(?name) = "${jezik}") }
  OPTIONAL { ?wiki schema:about ?o ; schema:isPartOf <https://${jezik}.wikipedia.org/> }`;
  for (let i = 0; i < mjesta.length; i += 150) {
    const dio = mjesta.slice(i, i + 150);
    for (const b of await sparql(`SELECT ?gn ?o ?name ?wiki ?sl WHERE {
  VALUES ?gn { ${dio.map((x) => `"${x.gn}"`).join(" ")} }
  ?o wdt:P1566 ?gn .
  ${polja}
}`)) {
      const x = uzmi(b), alt = out.get(b.gn!.value);
      if (!alt || x.sl > alt.sl) out.set(b.gn!.value, x);
    }
  }
  // provjera: naziv se ne slaže ili sporedna stavka (ID često stoji na katastarskoj općini istog imena, < 10 jezika) → mjesto istog imena u zemlji
  const sumnja = mjesta.filter((m) => {
    const d = out.get(m.gn);
    if (!d?.name || d.sl < 10) return true;
    return !slaze(d.name, m.name);
  });
  const esc = (s: string) => s.replace(/["\\]/g, "");
  for (let i = 0; i < sumnja.length; i += 60) {
    const dio = sumnja.slice(i, i + 60);
    const novi = new Map<string, Dopuna & { sl: number }>();
    for (const b of await sparql(`SELECT ?gn ?o ?name ?wiki ?sl WHERE {
  hint:Query hint:optimizer "None" .
  VALUES (?gn ?n) { ${dio.map((x) => `("${x.gn}" "${esc(x.name)}"@en)`).join(" ")} }
  ?o rdfs:label ?n .
  VALUES ?iso { ${laender} }
  ?o wdt:P17 ?land .
  ?land wdt:P297 ?iso .
  ?o wdt:P625 ?k .
  ${polja}
}`)) {
      const x = uzmi(b), alt = novi.get(b.gn!.value);
      if (!alt || x.sl > alt.sl) novi.set(b.gn!.value, x);
    }
    for (const m of dio) {
      const n = novi.get(m.gn), a = out.get(m.gn);
      if (n && (!a || n.sl >= a.sl)) out.set(m.gn, n);
      else if (a?.name && !slaze(a.name, m.name)) out.set(m.gn, { ...a, name: null }); // ostaje Q, naziv iz GeoNamesa
    }
  }
  return out;
}

/** Šifra iz izvornog naziva kad je latinicom (Wien → wien), inače iz GeoNamesa (Moskva). */
export const sifraIz = (geonames: string, izvorni: string | null) => (izvorni && latinica(izvorni) ? izvorni : geonames);
