// Sprint 52 (odluka Kresimira 2. 12. 2026): „Lernen“ se čita IZ BAZE – zajednička struktura + paket po jeziku (samo materinji i ciljni).
// Na uređaju (IndexedDB) se drži samo ono što igrač treba; promjena jezika učita novi paket i obriše stare. Ponovno učitavanje tek kad se
// promijeni verzija u bazi (lern_version). Bez baze (lokalni razvoj) rezerva je statična datoteka public/daten/lernen.json (npm run lernen).
import { SERVER_AKTIV, lernRpc } from "./server";
import type { LernBegriff, LernDaten, LernStation, Sprache } from "./lernen";

type Struktur = {
  version: string;
  stationen: [string, string, string, number, string[], Partial<Record<Sprache, string>>][];
  begriffe: Record<string, [string, string, string[], string[]]>; // vrsta, podrucje, gleich, distraktori opisa (šifre)
};
type Paket = {
  sprache: string;
  version: string;
  w: Record<string, [string, string, string[]]>; // prikaz, lema, krivi zapisi
  s: Record<string, [string, string, string, string[]][]>; // satz_id, rečenica, rješenje, oblici distraktora
  b: Record<string, [string, string[] | null]>; // opis, distraktori ako se u ovom jeziku razlikuju
};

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
        for (const k of r.result as string[]) if (k.startsWith("paket:") && !behalten.includes(k.slice(6))) st.delete(k);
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

/** sadržaj za materinji i ciljni jezik – iz baze (s predmemorijom na uređaju) ili, bez baze, iz statične datoteke */
export async function lernDatenLaden(sprachen: Sprache[]): Promise<LernDaten> {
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
  const struktur = await holen<Struktur>("struktur", v.struktur, () => lernRpc<Struktur>("lern_struktur"));
  const pakete = await Promise.all(nur.map((sp) => holen<Paket>(`paket:${sp}`, v.sprachen?.[sp], () => lernRpc<Paket>("lern_paket", { p_sprache: sp }))));
  void aufraeumen(nur);
  return zusammensetzen(struktur, pakete);
}

function zusammensetzen(st: Struktur, pakete: Paket[]): LernDaten {
  const begriffe: LernBegriff[] = Object.entries(st.begriffe).map(([kod, [vrsta, , gleich, fAbl]]) => {
    const b: LernBegriff = { kod, vrsta, meaning: "", gleich, w: {}, s: {} };
    for (const p of pakete) {
      const sp = p.sprache as Sprache;
      const w = p.w[kod];
      if (w) b.w[sp] = { anzeige: w[0], lemma: w[1], falsch: w[2] ?? [] };
      const s = p.s[kod];
      if (s?.length) b.s[sp] = s.map(([, satz, loesung, abl]) => ({ satz, loesung, ablenker: abl ?? [] }));
      const o = p.b[kod];
      if (o?.[0]) (b.b ??= {})[sp] = { text: o[0], ablenker: o[1] ?? fAbl };
    }
    return b;
  });
  const stationen: LernStation[] = st.stationen.map(([id, linie, zone, nr, kods, ort]) => ({ id, linie, zone, nr, kods, ort: ort ?? {} }));
  const linien = [...new Set(stationen.map((s) => s.linie))].map((id) => ({ id }));
  return { linien, stationen, begriffe };
}
