// Sprint 52 (odluka Kresimira 2. 12. 2026): „Lernen“ se čita IZ BAZE – zajednička struktura + paket po jeziku (samo materinji i ciljni).
// Na uređaju (IndexedDB) se drži samo ono što igrač treba; promjena jezika učita novi paket i obriše stare. Ponovno učitavanje tek kad se
// promijeni verzija u bazi (lern_version). Bez baze (lokalni razvoj) rezerva je statična datoteka public/daten/lernen.json (npm run lernen).
import { SERVER_AKTIV, lernRpc } from "./server";
import { LERN_SPRACHEN, type LernBegriff, type LernDaten, type LernStation, type Sprache } from "./lernen";

type Struktur = {
  version: string;
  stationen: [string, string, string, number, string[], Partial<Record<Sprache, string>>][];
  begriffe: Record<string, [string, string, string[], string[]]>; // vrsta, podrucje, gleich, distraktori opisa (šifre)
};
type Paket = {
  sprache: string;
  version: string;
  w: Record<string, [string, string, string[]]>; // prikaz, lema, krivi zapisi
  s?: Record<string, [string, string, string, string[]][]>; // satz_id, rečenica, rješenje, oblici distraktora (73-08b: zasebno po liniji)
  b: Record<string, [string, string[] | null]>; // opis, distraktori ako se u ovom jeziku razlikuju
};
type Saetze = { sprache: string; linie: string; version: string; s: NonNullable<Paket["s"]> };

// ---------- IndexedDB (jednostavno spremište ključ → vrijednost; greške se gutaju – tada bez predmemorije) ----------
const DB = "wieweit-lernen";
function db(): Promise<IDBDatabase | null> {
  return new Promise((ok) => {
    try {
      const r = indexedDB.open(DB, 1);
      r.onupgradeneeded = () => r.result.createObjectStore("kv");
      r.onsuccess = () => ok(r.result);
      r.onerror = () => ok(null);
    } catch {
      ok(null);
    }
  });
}
async function lesen<T>(k: string): Promise<T | undefined> {
  const d = await db();
  if (!d) return undefined;
  return new Promise((ok) => {
    try {
      const r = d.transaction("kv").objectStore("kv").get(k);
      r.onsuccess = () => ok(r.result as T | undefined);
      r.onerror = () => ok(undefined);
    } catch {
      ok(undefined);
    }
  });
}
async function schreiben(k: string, v: unknown): Promise<void> {
  const d = await db();
  if (!d) return;
  await new Promise<void>((ok) => {
    try {
      const tx = d.transaction("kv", "readwrite");
      tx.objectStore("kv").put(v, k);
      tx.oncomplete = () => ok();
      tx.onerror = () => ok();
    } catch {
      ok();
    }
  });
}
/** briše pakete jezika koji više nisu potrebni (promjena jezika) */
async function aufraeumen(behalten: string[]): Promise<void> {
  const d = await db();
  if (!d) return;
  await new Promise<void>((ok) => {
    try {
      const tx = d.transaction("kv", "readwrite");
      const st = tx.objectStore("kv");
      const r = st.getAllKeys();
      r.onsuccess = () => {
        // 73-08b: i „basis:<jezik>“ i „saetze:<jezik>:<linija>“; stari „paket:<jezik>“ (cijeli paket s rečenicama) se briše uvijek
        for (const k of r.result as string[]) {
          const sp = /^(?:basis|saetze):([^:]+)/.exec(k)?.[1];
          if (k.startsWith("paket:") || (sp && !behalten.includes(sp))) st.delete(k);
        }
      };
      tx.oncomplete = () => ok();
      tx.onerror = () => ok();
    } catch {
      ok();
    }
  });
}

async function holen<T extends { version: string }>(key: string, version: string | undefined, laden: () => Promise<T>): Promise<T> {
  const alt = await lesen<T>(key);
  if (alt && version && alt.version === version) return alt;
  const neu = await laden();
  await schreiben(key, neu);
  return neu;
}

// 73-08b: verzije jezika iz zadnjeg lern_version – iste vrijede za rečenice po liniji
let versionen: Record<string, string> = {};

/** sadržaj za materinji i ciljni jezik – iz baze (s predmemorijom na uređaju) ili, bez baze, iz statične datoteke.
 * 73-08: `vorab` dobiva samo strukturu (linije i stanice, bez riječi) čim stigne – izbornik linija ne čeka pakete jezika;
 * paketi se učitavaju istodobno sa strukturom. 73-08b: paket jezika bez rečenica (lern_paket_basis, ~0,9 MB umjesto 2,3 MB) –
 * rečenice linije učitava lernSaetzeLaden kad se linija otvori. */
export async function lernDatenLaden(sprachen: Sprache[], vorab?: (d: LernDaten) => void): Promise<LernDaten> {
  const nur = [...new Set(sprachen)];
  if (!SERVER_AKTIV) {
    const r = await fetch("/daten/lernen.json");
    if (!r.ok) throw new Error(String(r.status));
    return (await r.json()) as LernDaten;
  }
  let v: { struktur?: string; sprachen?: Record<string, string> } = {};
  try {
    v = await lernRpc("lern_version", { p_sprachen: nur });
  } catch {
    // bez veze: koristi što je na uređaju
  }
  const strukturP = holen<Struktur>("struktur", v.struktur, () => lernRpc<Struktur>("lern_struktur"));
  versionen = v.sprachen ?? {};
  const paketeP = Promise.all(nur.map((sp) => holen<Paket>(`basis:${sp}`, v.sprachen?.[sp], () => lernRpc<Paket>("lern_paket_basis", { p_sprache: sp }))));
  const struktur = await strukturP;
  vorab?.(zusammensetzen(struktur, []));
  const pakete = await paketeP;
  void aufraeumen(nur);
  return zusammensetzen(struktur, pakete);
}

/** 73-08b: rečenice linije (vježba „Lücke“) za zadane jezike – upisuju se u pojmove učitanog sadržaja (jednom po liniji i jeziku).
 * Bez baze (statična datoteka) rečenice su već u sadržaju. */
// 106-17 k: pamti se poziv, ne tek završetak – istodobno otvaranje iste linije ne učitava dvaput (dva poziva = dva jezika: materinji i ciljni)
const geladen = new WeakMap<LernDaten, Map<string, Promise<void>>>();
export async function lernSaetzeLaden(d: LernDaten, linie: string, sprachen: Sprache[]): Promise<void> {
  if (!SERVER_AKTIV) return;
  const pozivi = geladen.get(d) ?? new Map<string, Promise<void>>();
  geladen.set(d, pozivi);
  const nachKod = new Map(d.begriffe.map((b) => [b.kod, b]));
  await Promise.all(
    [...new Set(sprachen)].map((sp) => {
      const k = `${sp}:${linie}`;
      const uTijeku = pozivi.get(k);
      if (uTijeku) return uTijeku;
      const novi = (async () => {
      const p = await holen<Saetze>(`saetze:${sp}:${linie}`, versionen[sp], () => lernRpc<Saetze>("lern_saetze", { p_sprache: sp, p_linie: linie }));
      for (const [kod, liste] of Object.entries(p.s)) {
        const b = nachKod.get(kod);
        if (b && liste.length) b.s[sp as Sprache] = liste.map(([, satz, loesung, abl]) => ({ satz, loesung, ablenker: abl ?? [] }));
      }
      })();
      pozivi.set(k, novi);
      novi.catch(() => pozivi.delete(k)); // neuspjeh: sljedeće otvaranje pokušava ponovno
      return novi;
    })
  );
}

function zusammensetzen(st: Struktur, pakete: Paket[]): LernDaten {
  const begriffe: LernBegriff[] = Object.entries(st.begriffe).map(([kod, [vrsta, , gleich, fAbl]]) => {
    const b: LernBegriff = { kod, vrsta, meaning: "", gleich, w: {}, s: {} };
    for (const p of pakete) {
      const sp = p.sprache as Sprache;
      const w = p.w[kod];
      if (w) b.w[sp] = { anzeige: w[0], lemma: w[1], falsch: w[2] ?? [] };
      const s = p.s?.[kod];
      if (s?.length) b.s[sp] = s.map(([, satz, loesung, abl]) => ({ satz, loesung, ablenker: abl ?? [] }));
      const o = p.b[kod];
      if (o?.[0]) (b.b ??= {})[sp] = { text: o[0], ablenker: o[1] ?? fAbl };
    }
    return b;
  });
  const stationen: LernStation[] = st.stationen.map(([id, linie, zone, nr, kods]) => ({ id, linie, zone, nr, kods }));
  const linien = [...new Set(stationen.map((s) => s.linie))].map((id) => ({ id }));
  return { linien, stationen, begriffe };
}

/** 79 (Kresimir 11. 12. 2026): jezici Lernena iz baze (admin › Igre i karte › Jezici, stupac „Lernen“); bez baze rezerva LERN_SPRACHEN.
 *  Zadnji popis se pamti na uređaju – izbornik se odmah prikaže, osvježi se u pozadini. */
const SPRACHEN_KLJUC = "wieweit:lernen:sprachen";
export function lernSprachenGespeichert(): Sprache[] {
  try {
    const l = JSON.parse(localStorage.getItem(SPRACHEN_KLJUC) ?? "null") as unknown;
    if (Array.isArray(l) && l.length && l.every((x) => typeof x === "string")) return l as Sprache[];
  } catch {}
  return LERN_SPRACHEN;
}
// 90-17: jezik Lernena → jezik sučelja (hr → hr-HR) za zastavu u paru „materinji → učim“; bez servera prazno (bez zastava)
export async function lernSprachenUi(): Promise<Record<string, string>> {
  if (!SERVER_AKTIV) return {};
  const m = await lernRpc<Record<string, string>>("lern_sprachen_ui");
  return m && typeof m === "object" ? m : {};
}

export async function lernSprachenLaden(): Promise<Sprache[]> {
  if (!SERVER_AKTIV) return LERN_SPRACHEN;
  const l = await lernRpc<string[]>("lern_sprachen");
  if (!Array.isArray(l) || !l.length) return LERN_SPRACHEN;
  try {
    localStorage.setItem(SPRACHEN_KLJUC, JSON.stringify(l));
  } catch {}
  return l;
}
