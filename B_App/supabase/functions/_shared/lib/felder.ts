// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Polja (tarifne zone) i bodovanje površinom. Bez DOM-a – kasnije prelazi na server.
// Pravila (odluke 16./17. 11. 2026):
// - polje se računa čim vlak uđe u njega; polazno polje se računa odmah pri polasku (odluka 17. 11.)
// - Endstation = polje u kojem je vlak stao
// - ocjena = % od mogućeg na izabranoj trasi (Hin: sva polja puta Von → Nach; Rück: nova polja povratnog puta)
// - Rückfahrt traži drugi put kroz mrežu: veze i polja iz Hinfahrta jako penalizirani
import type { Feld, Netz, PfadPunkt } from "./typen.ts";
import { pfadFinden, position } from "./netz.ts";

export type Eintritt = { id: string; km: number };
export type Wertung = { km2: number; moeglich: number; proz: number; ids: string[] };

// kazne za Rückfahrt (množitelji duljine veze)
const STRAFE_KANTE = 6; // veza kojom se vozilo na Hinfahrtu
const STRAFE_FELD = 3; // ulazak u polje osvojeno na Hinfahrtu

export function feldMap(felder: Feld[]): Record<string, Feld> {
  return Object.fromEntries(felder.map((f) => [f.id, f]));
}

// Voronoi: točka pripada polju najbliže stanice
export function feldBei(netz: Netz, x: number, y: number): string {
  let best = netz.orte[0].id, bd = Infinity;
  for (const o of netz.orte) {
    const d = (o.x - x) ** 2 + (o.y - y) ** 2;
    if (d < bd) {
      bd = d;
      best = o.id;
    }
  }
  return best;
}

// redoslijed polja duž puta s km prvog ulaska (prvo = polazno polje, km 0)
export function feldFolge(netz: Netz, pfad: PfadPunkt[], schritt = 0.5): Eintritt[] {
  const L = pfad[pfad.length - 1].km;
  const beiKm = (km: number) => {
    const p = position(pfad, km);
    return feldBei(netz, p.x, p.y);
  };
  const out: Eintritt[] = [{ id: beiKm(0), km: 0 }];
  const gesehen = new Set([out[0].id]);
  let vorKm = 0, vorId = out[0].id;
  for (let km = schritt; vorKm < L; km += schritt) {
    const k = Math.min(km, L);
    const id = beiKm(k);
    if (id !== vorId) {
      // granicu suzi bisekcijom
      let a = vorKm, b = k;
      for (let n = 0; n < 12; n++) {
        const m = (a + b) / 2;
        if (beiKm(m) === vorId) a = m;
        else b = m;
      }
      if (!gesehen.has(id)) {
        gesehen.add(id);
        out.push({ id, km: b });
      }
      vorId = id;
    }
    vorKm = k;
  }
  return out;
}

// polja u kojima je vlak bio do km, uključivo polazno (bez već osvojenih – za Rück: polja Hinfahrta)
export function eroberteIds(folge: Eintritt[], km: number, ausser: Set<string> = new Set()): string[] {
  return folge.filter((e) => e.km <= km + 1e-6 && !ausser.has(e.id)).map((e) => e.id);
}

export function moeglicheIds(folge: Eintritt[], ausser: Set<string> = new Set()): string[] {
  return folge.filter((e) => !ausser.has(e.id)).map((e) => e.id);
}

export function flaeche(ids: Iterable<string>, FM: Record<string, Pick<Feld, "a">>): number {
  let s = 0;
  for (const id of ids) s += FM[id]?.a ?? 0;
  return s;
}

export function wertung(folge: Eintritt[], km: number, FM: Record<string, Pick<Feld, "a">>, ausser: Set<string> = new Set()): Wertung {
  const ids = eroberteIds(folge, km, ausser);
  const km2 = flaeche(ids, FM);
  const moeglich = flaeche(moeglicheIds(folge, ausser), FM);
  return { km2, moeglich, proz: moeglich ? (100 * km2) / moeglich : 0, ids };
}

// Endstation: polje (= stanica) u kojem je vlak stao
export function endFeld(netz: Netz, pfad: PfadPunkt[], km: number): string {
  const p = position(pfad, Math.min(km, pfad[pfad.length - 1].km));
  return feldBei(netz, p.x, p.y);
}

// Rückfahrt: od Endstation natrag do polazne, drugim putem koliko god je moguće
export function rueckPfadFinden(netz: Netz, start: string, ziel: string, hinPfad: PfadPunkt[], hinStopKm: number, hinErobert: Set<string>): PfadPunkt[] {
  const gefahren = new Set<string>();
  for (let i = 1; i < hinPfad.length; i++) {
    if (hinPfad[i - 1].km >= hinStopKm) break;
    const a = hinPfad[i - 1].id, b = hinPfad[i].id;
    gefahren.add(a + "|" + b);
    gefahren.add(b + "|" + a);
  }
  return pfadFinden(netz, start, ziel, (a, b, km) => {
    let w = km;
    if (gefahren.has(a + "|" + b)) w += km * STRAFE_KANTE;
    if (b !== ziel && hinErobert.has(b)) w += km * STRAFE_FELD;
    return w;
  });
}

// "x % Deutschlands": unija osvojenih polja kroz dane
export function anteilDeutschland(ids: Iterable<string>, FM: Record<string, Pick<Feld, "a">>, gesamtKm2: number): { km2: number; proz: number; n: number } {
  const set = new Set(ids);
  const km2 = flaeche(set, FM);
  return { km2, proz: (100 * km2) / gesamtKm2, n: set.size };
}
