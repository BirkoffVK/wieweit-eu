// Sprint 102 (Kresimir 23. 12. 2026: „kolodvori i veze koji ne sudjeluju u današnjoj vožnji potpuno nestaju; igra ih ni ne učitava“).
// Igra više ne dobiva mrežu karte (igra_daten.netz = samo nazivi), nego za svaki dan koridor rute (baza: rute.koridor, tage_koridori):
// kolodvori dovoljno blizu trase da mogu biti najbliži nekoj njezinoj točki + veze trase. Polja uz trasu (feldFolge / feldBei – najbliži
// kolodvor) zato izlaze ISTA kao s cijelom mrežom; server (fahrt) i dalje računa s cijelom mrežom iz karta_geometrie.
// Samo preglednik – nije na popisu datoteka za server (scripts/supabase-sync.mjs).
import type { Netz, PfadPunkt, Station, Tag } from "./typen";

/** koridor rute: h = hash mreže, o = kolodvori [id, x, y] (kolodvori trase uvijek unutra), k = veze trase [a, b, km] */
export type Koridor = { h?: string; o: [string, number, number][]; k: [string, string, number][] };

const PRAZNO: Netz = { orte: [], kanten: [] };
const CACHE = new WeakMap<Koridor, Netz>();

/** Mreža dana za računanje (vožnja, polja, kraj vožnje, karte lige). Nazivi i vrsta iz ST (getter: prijevod naziva stiže i kasnije). */
export function tagNetz(tag: Tag | undefined, ST: Record<string, Station>): Netz {
  const k = tag?.koridor;
  if (!k) return PRAZNO;
  let n = CACHE.get(k);
  if (!n) {
    const orte: Station[] = k.o.map(([id, x, y]) => ({
      id,
      x,
      y,
      get name() {
        return ST[id]?.name ?? id;
      },
      get typ() {
        return ST[id]?.typ ?? "stadt";
      },
    }));
    n = { orte, kanten: k.k };
    CACHE.set(k, n);
  }
  return n;
}

/** Mreža za crtanje: kolodvori trase redom do km (tijekom vožnje – cilj tek na kraju) ili svi, veze između uzastopnih vidljivih. */
export function netzAusPfad(pfade: (PfadPunkt[] | null | undefined)[], doKm = Infinity): Netz {
  const orte = new Map<string, Station>();
  const kanten: [string, string, number][] = [];
  for (const p of pfade) {
    let vor: PfadPunkt | null = null;
    for (const t of p ?? []) {
      if (t.km > doKm + 1e-6) break;
      if (!orte.has(t.id)) orte.set(t.id, t);
      if (vor) kanten.push([vor.id, t.id, t.km - vor.km]);
      vor = t;
    }
  }
  return { orte: [...orte.values()], kanten };
}

export const LEERES_NETZ = PRAZNO;
