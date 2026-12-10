// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Sprint 61-03b (odluke Kresimira 4. 12. 2026): generator trasa dana – jedna vožnja Von → cilj po danu, uvijek jedan smjer.
// Izvor istine za server (supabase:sync → Edge Function fahrt, radnja „trassen“ iz admina). Mreža i pravila dolaze iz baze
// (netz_orte, netz_kanten, spiele.trasse). Pravila kao dosad (plan.mjs / trassen.mjs): krivudava trasa preko 1–2 usputna grada,
// min_km–max_km kroz mrežu, Von i cilj barem min_luft km zračno, nijedna stanica dvaput, okret najviše 120°,
// zaobilaznost po mogućnosti ≤ 1,45 × najkraći put. Von ravnomjerno po kolodvorima, isti Von ne unutar 7 dana; cilj ne jučerašnji.
// 61-03c: generira trase za zadane datume (rupe u planu i nove dane na kraju). Postojeće trase se ne diraju; brojanje korištenja
// iz svih postojećih; isti Von ne unutar 7 dana PRIJE ni POSLIJE datuma, cilj ne isti kao dan prije ili poslije.

export type NetzOrt = { id: string; typ: string; lat: number; lon: number; endpunkt: boolean };
export type NetzKante = { a: string; b: string; km: number };
export type TrassenRegeln = { min_km: number; max_km: number; min_luft: number };
export type Trasse = { ueber: string[]; km: number; ids: string[] };
export type TagTrasse = { datum: string; tag: number; von: string; ziel: string; trasse: Trasse };

const MAX_KNICK = 120;
const MAX_UMWEG = 1.45;
const SPERRE_VON = 7;

function rng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const seedAus = (s: string) => [...s].reduce((h, c) => (Math.imul(h, 31) + c.charCodeAt(0)) >>> 0, 2166136261);
const datumPlus = (iso: string, n: number) => {
  const d = new Date(`${iso}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
};

// datumi za koje treba trasa: rupe od Taga 1 do zadnje postojeće trase + `dazu` novih dana nakon nje
export function fehlendeDaten(start: string, bisher: { datum: string }[], dazu: number): string[] {
  const da = new Set(bisher.map((b) => b.datum));
  const letzte = bisher.reduce((m, b) => (b.datum > m ? b.datum : m), datumPlus(start, -1));
  const out: string[] = [];
  for (let d = start; d <= letzte; d = datumPlus(d, 1)) if (!da.has(d)) out.push(d);
  for (let i = 1; i <= dazu; i++) out.push(datumPlus(letzte, i));
  return out;
}
export const tagNummer = (start: string, datum: string) => Math.round((Date.parse(`${datum}T12:00:00Z`) - Date.parse(`${start}T12:00:00Z`)) / 86_400_000) + 1;

export function trassenErzeugen(opt: {
  orte: NetzOrt[];
  kanten: NetzKante[];
  regeln: TrassenRegeln;
  bisher: { datum: string; von: string; ziel: string }[];
  start: string;
  daten: string[];
  spiel: string;
  // 74-06d (Kresimir 9. 12. 2026, razina B): ruta jednog dana iz admina – izabrano polazište i/ili cilj (izbor admina ne podliježe
  // pravilu „isti Von ne unutar 7 dana“ ni „cilj ne kao susjedni dan“; km, zračna linija, kut i bez ponavljanja vrijede); seed = drugi prijedlog
  wunschVon?: string;
  wunschZiel?: string;
  seed?: string;
}): TagTrasse[] {
  const { orte: liste, kanten, regeln, bisher } = opt;
  const orte = Object.fromEntries(liste.map((o) => [o.id, o]));
  const ids = Object.keys(orte);
  const nachbarn: Record<string, [string, number][]> = Object.fromEntries(ids.map((id) => [id, []]));
  const kmKante: Record<string, number> = {};
  for (const { a, b, km } of kanten) {
    if (!orte[a] || !orte[b]) continue;
    nachbarn[a].push([b, km]);
    nachbarn[b].push([a, km]);
    kmKante[a + "|" + b] = kmKante[b + "|" + a] = km;
  }
  // najkraći putovi iz svake stanice (mreža je mala – ~100 stanica)
  const alle: Record<string, { dist: Record<string, number>; vor: Record<string, string> }> = {};
  for (const von of ids) {
    const dist: Record<string, number> = { [von]: 0 };
    const vor: Record<string, string> = {};
    const offen = new Set(ids);
    while (offen.size) {
      let u: string | null = null;
      for (const x of offen) if (dist[x] !== undefined && (u === null || dist[x] < dist[u])) u = x;
      if (u === null) break;
      offen.delete(u);
      for (const [v, km] of nachbarn[u])
        if (dist[u] + km < (dist[v] ?? Infinity)) {
          dist[v] = dist[u] + km;
          vor[v] = u;
        }
    }
    alle[von] = { dist, vor };
  }
  const pfad = (von: string, nach: string) => {
    const p = [nach];
    while (p[0] !== von) p.unshift(alle[von].vor[p[0]]);
    return p;
  };
  const luft = (a: string, b: string) => {
    const A = orte[a], B = orte[b];
    const p1 = (A.lat * Math.PI) / 180, p2 = (B.lat * Math.PI) / 180;
    const dp = p2 - p1, dl = ((B.lon - A.lon) * Math.PI) / 180;
    return 2 * 6371 * Math.asin(Math.sqrt(Math.sin(dp / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) ** 2));
  };
  const laenge = (p: string[]) => p.slice(1).reduce((s, id, i) => s + kmKante[p[i] + "|" + id], 0);
  const xy = (id: string) => [orte[id].lon * Math.cos((51 * Math.PI) / 180), orte[id].lat];
  const knick = (a: string, b: string, c: string) => {
    const [ax, ay] = xy(a), [bx, by] = xy(b), [cx, cy] = xy(c);
    const ux = bx - ax, uy = by - ay, vx = cx - bx, vy = cy - by;
    const cos = (ux * vx + uy * vy) / (Math.hypot(ux, uy) * Math.hypot(vx, vy) || 1);
    return (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
  };
  const ok = (p: string[]) => {
    if (new Set(p).size !== p.length) return false;
    const km = laenge(p);
    if (km < regeln.min_km || km > regeln.max_km) return false;
    for (let i = 1; i < p.length - 1; i++) if (knick(p[i - 1], p[i], p[i + 1]) > MAX_KNICK) return false;
    return true;
  };

  const kandidaten = ids.filter((id) => orte[id].endpunkt && alle[id]);
  const ueberKandidaten = ids.filter((id) => orte[id].typ !== "natur");
  const einsatzVon: Record<string, number> = Object.fromEntries(kandidaten.map((k) => [k, 0]));
  const einsatzZiel: Record<string, number> = Object.fromEntries(kandidaten.map((k) => [k, 0]));
  for (const b of bisher) {
    if (b.von in einsatzVon) einsatzVon[b.von]++;
    if (b.ziel in einsatzZiel) einsatzZiel[b.ziel]++;
  }
  // plan po datumu (postojeći + novi, puni se usput) – susjedi za pravila Von / cilj
  const plan = new Map(bisher.map((b) => [b.datum, { von: b.von, ziel: b.ziel }]));
  // ponovljivo: sjeme iz igre i prvog datuma
  const rand = rng(seedAus(`${opt.spiel}|${opt.daten[0] ?? opt.start}${opt.seed ? "|" + opt.seed : ""}`));
  const { wunschVon, wunschZiel } = opt;
  if (wunschVon && !alle[wunschVon]) throw new Error(`unbekannt ${wunschVon}`);
  if (wunschZiel && !alle[wunschZiel]) throw new Error(`unbekannt ${wunschZiel}`);
  if (wunschVon && wunschZiel && (wunschVon === wunschZiel || luft(wunschVon, wunschZiel) < regeln.min_luft)) throw new Error("luft");
  const mischen = <T,>(arr: T[]) => {
    const a = [...arr];
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  };
  const trasse = (von: string, nach: string): Trasse | null => {
    const direkt = alle[von].dist[nach];
    if (!direkt) return null;
    const gefunden = new Map<string, Trasse & { umweg: number }>();
    for (let p = 0; p < 500; p++) {
      const ueber = mischen(ueberKandidaten.filter((x) => x !== von && x !== nach)).slice(0, p < 250 ? 1 : 2);
      ueber.sort((x, y) => alle[von].dist[x] - alle[von].dist[y]);
      const punkte = [von, ...ueber, nach];
      let weg = [von];
      for (let i = 1; i < punkte.length; i++) weg = weg.concat(pfad(punkte[i - 1], punkte[i]).slice(1));
      const key = weg.join(">");
      if (!gefunden.has(key) && ok(weg)) gefunden.set(key, { ids: weg, ueber, km: Math.round(laenge(weg)), umweg: laenge(weg) / direkt });
    }
    const l = [...gefunden.values()];
    if (!l.length) return null;
    const gut = l.filter((t) => t.umweg <= MAX_UMWEG);
    const t = gut.length ? mischen(gut)[0] : l.sort((x, y) => x.umweg - y.umweg)[0];
    return { ueber: t.ueber, km: t.km, ids: t.ids };
  };

  const neu: TagTrasse[] = [];
  for (const datum of [...opt.daten].sort()) {
    const tag = tagNummer(opt.start, datum);
    const nahVon = new Set<string>();
    for (let i = -SPERRE_VON; i <= SPERRE_VON; i++) {
      const x = i ? plan.get(datumPlus(datum, i)) : undefined;
      if (x) nahVon.add(x.von);
    }
    const nachbarZiel = new Set([plan.get(datumPlus(datum, -1))?.ziel, plan.get(datumPlus(datum, 1))?.ziel].filter(Boolean) as string[]);
    let gewaehlt: TagTrasse | null = null;
    // 74-06d: oba izabrana → jedan pokušaj (trasse() sam isproba 500 kombinacija usputnih gradova)
    const versuche = wunschVon && wunschZiel ? 1 : 4000;
    for (let p = 0; p < versuche && !gewaehlt; p++) {
      const von = wunschVon ?? mischen(kandidaten.filter((k) => !nahVon.has(k) && (!wunschZiel || (k !== wunschZiel && luft(k, wunschZiel) >= regeln.min_luft))))
        .slice(0, 12)
        .sort((x, y) => einsatzVon[x] - einsatzVon[y])[0];
      if (!von) break;
      const ziel = wunschZiel ?? mischen(kandidaten.filter((k) => k !== von && (wunschVon || !nachbarZiel.has(k)) && luft(von, k) >= regeln.min_luft))
        .slice(0, 12)
        .sort((x, y) => einsatzZiel[x] - einsatzZiel[y])[0];
      if (!ziel) continue;
      const t = trasse(von, ziel);
      if (t) gewaehlt = { datum, tag, von, ziel, trasse: t };
    }
    if (!gewaehlt) throw new Error(`keine Strecke ${regeln.min_km}–${regeln.max_km} km für ${datum}`);
    einsatzVon[gewaehlt.von]++;
    einsatzZiel[gewaehlt.ziel]++;
    plan.set(datum, { von: gewaehlt.von, ziel: gewaehlt.ziel });
    neu.push(gewaehlt);
  }
  return neu;
}
