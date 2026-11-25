// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Mreža (Netzplan): najkraći put između stanica, položaj po km, vozila.
import type { Antwort, Fahrzeug, Klein, KleinAufPfad, Netz, PfadPunkt, Regeln, Station } from "./typen.ts";

export function stationMap(netz: Netz): Record<string, Station> {
  return Object.fromEntries(netz.orte.map((o) => [o.id, o]));
}

// najkraći put kroz mrežu; kosten = težina veze za traženje (npr. kazne za Rückfahrt),
// km u rezultatu su uvijek stvarni km duž puta
export function pfadFinden(
  netz: Netz,
  von: string,
  nach: string,
  kosten: (a: string, b: string, km: number) => number = (_a, _b, km) => km
): PfadPunkt[] {
  const st = stationMap(netz);
  const nb: Record<string, [string, number][]> = {};
  for (const o of netz.orte) nb[o.id] = [];
  for (const [a, b, km] of netz.kanten) {
    nb[a].push([b, km]);
    nb[b].push([a, km]);
  }
  const dist: Record<string, number> = { [von]: 0 };
  const vor: Record<string, string> = {};
  const offen = new Set(netz.orte.map((o) => o.id));
  while (offen.size) {
    let u: string | null = null;
    for (const x of offen) if (dist[x] !== undefined && (u === null || dist[x] < dist[u])) u = x;
    if (u === null || u === nach) break;
    offen.delete(u);
    for (const [v, km] of nb[u]) {
      const w = dist[u] + kosten(u, v, km);
      if (w < (dist[v] ?? Infinity)) {
        dist[v] = w;
        vor[v] = u;
      }
    }
  }
  const ids: string[] = [nach];
  while (ids[0] !== von) ids.unshift(vor[ids[0]]);
  let km = 0;
  return ids.map((id, i) => {
    if (i) km += nb[ids[i - 1]].find(([x]) => x === id)![1];
    return { ...st[id], km };
  });
}

// trasa iz plana (popis stanica redom) → točke s km duž puta
export function pfadAusIds(netz: Netz, ids: string[]): PfadPunkt[] {
  const st = stationMap(netz);
  const km: Record<string, number> = {};
  for (const [a, b, k] of netz.kanten) km[a + "|" + b] = km[b + "|" + a] = k;
  let summe = 0;
  return ids.map((id, i) => {
    if (i) summe += km[ids[i - 1] + "|" + id] ?? Math.hypot(st[id].x - st[ids[i - 1]].x, st[id].y - st[ids[i - 1]].y);
    return { ...st[id], km: summe };
  });
}

export function position(p: { km: number; x: number; y: number }[], km: number): { x: number; y: number } {
  if (km <= p[0].km) return { x: p[0].x, y: p[0].y };
  for (let i = 1; i < p.length; i++) {
    if (km <= p[i].km) {
      const a = p[i - 1], b = p[i];
      const t = (km - a.km) / (b.km - a.km || 1);
      return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t };
    }
  }
  const z = p[p.length - 1];
  return { x: z.x, y: z.y };
}

export function stueck(p: PfadPunkt[], a: number, b: number): string {
  const von = Math.min(a, b), bis = Math.max(a, b);
  if (bis <= von) return "";
  const pts = [position(p, von)];
  for (const q of p) if (q.km > von && q.km < bis) pts.push(q);
  pts.push(position(p, bis));
  return pts.map((q, i) => `${i ? "L" : "M"}${q.x.toFixed(1)},${q.y.toFixed(1)}`).join("");
}

export function linie(p: { x: number; y: number }[]): string {
  return p.map((q, i) => `${i ? "L" : "M"}${q.x},${q.y}`).join("");
}

// manja mjesta uz put (≤ ~9 km od dionice), s km duž puta
export function kleinAufPfad(p: PfadPunkt[], klein: Klein[]): KleinAufPfad[] {
  const out: KleinAufPfad[] = [];
  for (const k of klein) {
    if (p.some((s) => Math.hypot(s.x - k.x, s.y - k.y) < 9)) continue;
    let best: { d: number; km: number } | null = null;
    for (let i = 1; i < p.length; i++) {
      const a = p[i - 1], b = p[i];
      const dx = b.x - a.x, dy = b.y - a.y, L2 = dx * dx + dy * dy || 1;
      const t = ((k.x - a.x) * dx + (k.y - a.y) * dy) / L2;
      if (t <= 0.04 || t >= 0.96) continue;
      const d = Math.hypot(a.x + t * dx - k.x, a.y + t * dy - k.y);
      if (d <= 8 && (!best || d < best.d)) best = { d, km: Math.round(a.km + t * (b.km - a.km)) };
    }
    if (best) out.push({ ...k, km: best.km });
  }
  out.sort((a, b) => a.km - b.km);
  // razmak barem 10 km
  const gefiltert: KleinAufPfad[] = [];
  for (const k of out) if (!gefiltert.length || k.km - gefiltert[gefiltert.length - 1].km >= 10) gefiltert.push(k);
  return gefiltert;
}

// mjesto u kojem je igrač (zadnje prođeno u smjeru vožnje)
export function ortBei(p: PfadPunkt[], klein: KleinAufPfad[], km: number, rueck = false): string {
  const alle = [...p.map((s) => ({ name: s.name, km: s.km })), ...klein.map((k) => ({ name: k.n, km: k.km }))];
  if (!rueck) {
    let best = alle[0];
    for (const a of alle) if (a.km <= km + 0.01 && a.km >= best.km) best = a;
    return best.name;
  }
  let best = { name: p[p.length - 1].name, km: Infinity };
  for (const a of alle) if (a.km >= km - 0.01 && a.km < best.km) best = a;
  return best.name;
}

export function naechsteStation(p: PfadPunkt[], km: number): PfadPunkt {
  return p.reduce((best, s) => (Math.abs(s.km - km) < Math.abs(best.km - km) ? s : best), p[0]);
}

export function voraus(p: PfadPunkt[], km: number, rueck: boolean, n = 3): PfadPunkt[] {
  return rueck ? p.filter((s) => s.km < km - 0.5).reverse().slice(0, n) : p.filter((s) => s.km > km + 0.5).slice(0, n);
}

// Hin i Rück imaju istu logiku (odluka 17. 11.): rjeđi odgovor vozi dalje, jackpot = Rakete
export function fahrzeugFuer(a: Antwort, R: Regeln): Fahrzeug {
  if (a.j) return R.jackpot;
  let f = R.fahrzeuge[0];
  for (const x of R.fahrzeuge) if (a.s >= (x.ab_seltenheit ?? 0)) f = x;
  return f;
}

export function fahrzeugById(id: string | null | undefined, R: Regeln): Fahrzeug | null {
  if (!id) return null;
  if (id === R.jackpot.id) return R.jackpot;
  return R.fahrzeuge.find((f) => f.id === id) ?? null;
}

// mjesto (stanica ili manje mjesto) najbliže zadanom km – za pregled dosega
export function ortNahe(p: PfadPunkt[], klein: KleinAufPfad[], km: number): string {
  const alle = [...p.map((s) => ({ name: s.name, km: s.km })), ...klein.map((k) => ({ name: k.n, km: k.km }))];
  return alle.reduce((best, a) => (Math.abs(a.km - km) < Math.abs(best.km - km) ? a : best), alle[0]).name;
}
