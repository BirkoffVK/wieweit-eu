// Sprint 105-04 (Kresimir 24. 12. 2026): napredak u Učenju na računu. Igra i dalje radi iz preglednika (i bez veze); poslužitelj dobiva jedan
// upis po vožnji i vraća cijelo stanje samo kad ga je promijenio drugi uređaj. Pravila spajanja: supabase lern_sync (isto kao ovdje).
// Uz stanje se pamti čije je (uid), da se na zajedničkom uređaju ne prelije na tuđi račun, i koliko je dana / vožnji s OVOG uređaja
// (eigen + ono što je dodano nakon zadnjeg usklađivanja), da se isti upis poslan dvaput ne zbroji dvaput.
import type { LernStand, Sprache, WortStand } from "./lernen";

type Zahlen = { tage: Record<string, number>; fahrten: number };
type Meta = {
  uid: string;
  geraet: string;
  v: number;
  eigen: Zahlen; // s ovog uređaja, stanje pri zadnjem usklađivanju
  basis: Zahlen; // ukupno (svi uređaji) pri zadnjem usklađivanju
  neu: string[]; // riječi promijenjene od zadnjeg usklađivanja
  alles?: boolean; // poslati sve riječi (prvi put, nakon spajanja računa)
  offen?: boolean; // ima nešto za poslati
};
export type LernAntwort = { v: number; stand?: LernStand };
export type LernSenden = (p: { p_sprache: string; p_geraet: string; p_v: number; p_daten: unknown }) => Promise<LernAntwort>;
type Speicher = Pick<Storage, "getItem" | "setItem" | "removeItem" | "key" | "length">;

const STAND = (z: Sprache) => `wieweit:lernen:${z}`;
const META = "wieweit:lernen_sync:";
const ALT = "wieweit:lernen_alt:"; // neposlano drugog igrača na ovom uređaju: <uid>:<jezik>:<uređaj>

const lesen = <T>(s: Speicher, k: string): T | null => {
  try {
    return JSON.parse(s.getItem(k) ?? "null") as T | null;
  } catch {
    return null;
  }
};
const schreiben = (s: Speicher, k: string, v: unknown) => {
  try {
    s.setItem(k, JSON.stringify(v));
  } catch {}
};
const kljucevi = (s: Speicher, pocetak: string) => {
  const r: string[] = [];
  for (let i = 0; i < s.length; i++) {
    const k = s.key(i);
    if (k?.startsWith(pocetak)) r.push(k);
  }
  return r;
};
const leer = (): LernStand => ({ w: {}, tage: {} });
const hatEtwas = (st: LernStand | null) => !!st && [st.w, st.tage, st.z, st.k, st.zug].some((x) => x && Object.keys(x).length > 0);
const zahlen = (st: LernStand): Zahlen => ({ tage: { ...st.tage }, fahrten: st.fahrten ?? 0 });
const neueMeta = (uid: string): Meta => ({ uid, geraet: crypto.randomUUID(), v: 0, eigen: { tage: {}, fahrten: 0 }, basis: { tage: {}, fahrten: 0 }, neu: [], alles: true, offen: true });

/** a + (b − c), po danu; nikad ispod a */
function plusRazlika(a: Zahlen, b: Zahlen, c: Zahlen): Zahlen {
  const tage = { ...a.tage };
  for (const [d, n] of Object.entries(b.tage)) {
    const vise = n - (c.tage[d] ?? 0);
    if (vise > 0) tage[d] = (tage[d] ?? 0) + vise;
  }
  return { tage, fahrten: a.fahrten + Math.max(0, b.fahrten - c.fahrten) };
}

const mehr = <T extends { r: number; x: number; k?: number }>(a: Record<string, T> = {}, b: Record<string, T> = {}) => {
  const r = { ...a };
  for (const [k, n] of Object.entries(b)) {
    const o = r[k];
    const d = o ? n.r + n.x - (o.r + o.x) : 1;
    if (d > 0 || (d === 0 && (n.k ?? 0) > (o.k ?? 0))) r[k] = n;
  }
  return r;
};
const groesser = (a: Record<string, number> = {}, b: Record<string, number> = {}) => {
  const r = { ...a };
  for (const [k, n] of Object.entries(b)) if (!(k in r) || n > r[k]) r[k] = n;
  return r;
};

/** odgovor ili kraj vožnje: zapamtiti što treba poslati (stanje samo sprema standSpeichern) */
export function lernGeaendert(ziel: Sprache, kod?: string, s: Speicher = localStorage) {
  const m = lesen<Meta>(s, META + ziel);
  if (!m) return; // prvo usklađivanje ionako šalje sve
  if (m.offen && (!kod || m.alles || m.neu.includes(kod))) return;
  schreiben(s, META + ziel, { ...m, offen: true, neu: kod && !m.alles && !m.neu.includes(kod) ? [...m.neu, kod] : m.neu });
}

const nutzlast = (st: LernStand, m: Meta) => {
  const eigen = plusRazlika(m.eigen, zahlen(st), m.basis);
  const w: Record<string, WortStand> = m.alles ? st.w : Object.fromEntries(m.neu.filter((k) => st.w[k]).map((k) => [k, st.w[k]]));
  return { eigen, daten: { w, z: st.z ?? {}, k: st.k ?? {}, zug: st.zug ?? {}, tage: eigen.tage, fahrten: eigen.fahrten } };
};

/** stanje na uređaju pripada drugom igraču → skloniti (neposlano se čuva za njega), pa kreće stanje ovog igrača */
function besitzer(ziel: Sprache, uid: string, s: Speicher): boolean {
  const m = lesen<Meta>(s, META + ziel);
  if (!m || m.uid === uid) return false;
  if (m.offen) schreiben(s, `${ALT}${m.uid}:${ziel}:${m.geraet}`, { m, st: lesen<LernStand>(s, STAND(ziel)) ?? leer() });
  s.removeItem(STAND(ziel));
  s.removeItem(META + ziel);
  return true;
}

/** Gost se prijavio na postojeći račun: ono što je na uređaju sada je njegovo. */
export function lernUmschreiben(alt: string, neu: string, s: Speicher = localStorage) {
  try {
    for (const k of kljucevi(s, META)) {
      const m = lesen<Meta>(s, k);
      if (m?.uid === alt) schreiben(s, k, { ...m, uid: neu, v: 0, alles: true, offen: true });
    }
    for (const k of kljucevi(s, `${ALT}${alt}:`)) {
      const x = lesen<{ m: Meta; st: LernStand }>(s, k);
      if (x) schreiben(s, `${ALT}${neu}:${k.slice(`${ALT}${alt}:`.length)}`, { ...x, m: { ...x.m, uid: neu, alles: true } });
      s.removeItem(k);
    }
  } catch {}
}

const uTijeku = new Map<string, Promise<LernStand | null>>();
/** Uskladi stanje jezika; vraća novo stanje ako se na uređaju promijenilo, inače null. Greška (nema veze) → ostaje za sljedeći put. */
export function lernSync(ziel: Sprache, uid: string, senden: LernSenden, s: Speicher = localStorage): Promise<LernStand | null> {
  const k = `${uid}:${ziel}`;
  const alt = uTijeku.get(k);
  if (alt) return alt;
  const p = sync(ziel, uid, senden, s).finally(() => uTijeku.delete(k));
  uTijeku.set(k, p);
  return p;
}

async function sync(ziel: Sprache, uid: string, senden: LernSenden, s: Speicher): Promise<LernStand | null> {
  const gewechselt = besitzer(ziel, uid, s);
  try {
    // ranije neposlano ovog igrača (npr. bio je bez veze kad se na uređaju prijavio netko drugi)
    for (const k of kljucevi(s, `${ALT}${uid}:${ziel}:`)) {
      const x = lesen<{ m: Meta; st: LernStand }>(s, k);
      if (x) await senden({ p_sprache: ziel, p_geraet: x.m.geraet, p_v: 0, p_daten: nutzlast(x.st, x.m).daten });
      s.removeItem(k);
    }
    const st = lesen<LernStand>(s, STAND(ziel)) ?? leer();
    let m = lesen<Meta>(s, META + ziel);
    if (!m) {
      m = neueMeta(uid);
      schreiben(s, META + ziel, m);
    }
    const n = nutzlast(st, m);
    const poslano = !!m.offen && hatEtwas(st);
    const r = await senden({ p_sprache: ziel, p_geraet: m.geraet, p_v: m.v, p_daten: poslano ? n.daten : null });

    // dok se čekalo, igrač je mogao odgovarati dalje (ili se odjaviti)
    const jetzt = lesen<LernStand>(s, STAND(ziel)) ?? leer();
    const mj = lesen<Meta>(s, META + ziel);
    if (!mj || mj.uid !== uid || mj.geraet !== m.geraet) return null;
    const ukupno = r.stand ? zahlen(r.stand) : zahlen(st);
    const neu = r.stand
      ? (() => {
          const z = plusRazlika(ukupno, zahlen(jetzt), zahlen(st));
          return { ...jetzt, w: mehr(jetzt.w, r.stand.w), z: mehr(jetzt.z, r.stand.z), k: groesser(jetzt.k, r.stand.k), zug: groesser(jetzt.zug, r.stand.zug), tage: z.tage, fahrten: z.fahrten };
        })()
      : jetzt;
    const gleich = (k: string) => JSON.stringify(st.w[k]) === JSON.stringify(jetzt.w[k]);
    const offeneWorte = m.alles ? Object.keys(jetzt.w).filter((k) => !gleich(k)) : mj.neu.filter((k) => !(poslano && m.neu.includes(k)) || !gleich(k));
    const nachher = JSON.stringify(st) !== JSON.stringify(jetzt);
    // poslužitelj nema ništa, a uređaj ima (npr. zapis obrisan) → sljedeći put sve
    const fehlt = !r.v && hatEtwas(jetzt);
    schreiben(s, META + ziel, {
      ...mj,
      v: r.v,
      eigen: poslano || !hatEtwas(st) ? n.eigen : m.eigen,
      basis: poslano || r.stand ? ukupno : m.basis,
      neu: fehlt ? [] : offeneWorte,
      alles: fehlt,
      offen: fehlt || offeneWorte.length > 0 || nachher,
    } satisfies Meta);
    if (r.stand) schreiben(s, STAND(ziel), neu);
    return r.stand || gewechselt ? neu : null;
  } catch {
    return gewechselt ? (lesen<LernStand>(s, STAND(ziel)) ?? leer()) : null;
  }
}
