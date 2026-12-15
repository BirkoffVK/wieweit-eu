// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Tijek i izračun vožnje dana – bez DOM-a i bez globalnih podataka.
// Isti kod koriste igra (components/Spiel.tsx) i server (supabase/functions/fahrt, kopija preko `npm run supabase:sync`),
// da službeni rezultat na serveru bude točno onakav kakav igrač vidi.
import type { Antwort, Feld, Frage, Netz, PfadPunkt, Regeln, Tag } from "./typen.ts";
import { fahrzeugFuer, pfadAusIds } from "./netz.ts";
import { endFeld, flaeche, moeglicheIds, wertung, type Eintritt } from "./felder.ts";

// verzija izračuna (spremljena uz službenu vožnju; povećati kad se pravilo bodovanja promijeni)
export const RECHEN_VERSION = 3; // 2 = kontinuirano bodovanje (Sprint 09e, 19. 11. 2026); 3 = proz po km trase (73-02, 8. 12. 2026)
export const ZEITZONE = "Europe/Berlin";

// kraj vožnje: km = mjesto zaustavljanja duž vlastite trase; station = polje u kojem je vlak stao (Endstation);
// km2/moeglich/ids = osvojena polja (karta, „N Felder erobert“); proz = % prijeđene trase po km (73-02, odluka Kresimira 8. 12. 2026)
export type Ende = {
  roh: number;
  station: string;
  km: number;
  radar?: boolean;
  km2: number;
  moeglich: number;
  proz: number;
  ids: string[];
};

export const summe = (e: { km?: number }[]) => e.reduce((s, x) => s + (x?.km || 0), 0);

// 87-09 (R8, Kresimir 13. 12. 2026: „skalirati 8/6“): km odgovora su udio trase kalibriran na 8 pitanja; dan s n pitanja množi sve km
// (odgovori, raketa, prag radara) s 8 / n – cilj je jednako dostižan. Dan s 8 pitanja: faktor isti kao prije (stare vožnje se ne mijenjaju).
export const BASIS_FRAGEN = 8;
export const fahrtFaktor = (L: number, R: Regeln, n: number) => (L / R.ziel_km) * (BASIS_FRAGEN / Math.max(1, n || BASIS_FRAGEN));

// Sprint 60: jedna trasa dana Von → cilj (krivudava, iz plana), ista za sve igrače
export function tagPfad(netz: Netz, tag: Tag): PfadPunkt[] {
  return pfadAusIds(netz, tag.trasse.ids);
}

// km jednog odgovora (Sprint 09e, odluka Kresimira 19. 11. 2026): kontinuirano iz rijetkosti –
// km = trasa × (km_anteil_min + (km_anteil_max − km_anteil_min) × s); faktor = trasa / ziel_km.
// Vozilo je samo prikaz raspona; Raketa (jackpot) zadržava svoj fiksni km. Ništa/isteklo vrijeme = fehlversuch_km.
export function kmAnteil(s: number, R: Regeln): number {
  const min = R.km_anteil_min ?? 0.015;
  const max = R.km_anteil_max ?? 0.125;
  return min + (max - min) * Math.min(1, Math.max(0, s));
}
export function kmFuer(a: Antwort | null | undefined, R: Regeln, faktor: number): { fahrzeug: string | null; km: number } {
  if (!a) return { fahrzeug: null, km: R.fehlversuch_km };
  const fz = fahrzeugFuer(a, R);
  if (a.j) return { fahrzeug: fz.id, km: fz.km * faktor };
  return { fahrzeug: fz.id, km: kmAnteil(a.s, R) * R.ziel_km * faktor };
}

type FM = Record<string, Pick<Feld, "a">>;

// kraj vožnje iz zbroja km (radar iznad radar_ab_km × faktor: rezultat se ne priznaje)
export function endeBerechnen(roh: number, o: { netz: Netz; pfad: PfadPunkt[]; folge: Eintritt[]; FM: FM; R: Regeln; von: string; n?: number }): Ende {
  const L = o.pfad[o.pfad.length - 1].km;
  const faktor = fahrtFaktor(L, o.R, o.n ?? BASIS_FRAGEN); // 87-09: n = broj pitanja dana
  if (roh > o.R.radar_ab_km * faktor)
    return { roh, station: o.von, km: 0, radar: true, km2: 0, moeglich: flaeche(moeglicheIds(o.folge), o.FM), proz: 0, ids: [] };
  const stop = Math.min(roh, L);
  return { roh, station: endFeld(o.netz, o.pfad, stop), km: stop, ...wertung(o.folge, stop, o.FM), proz: L ? (100 * stop) / L : 0 };
}

// Testmodus: broj → odgovor s vozilom te duljine (osnovni km iz pravila (baza, spiel_regeln) ili skalirani km s karte).
// Ako kategorija nema odgovor za to vozilo, uzima se odgovor s najbližim vozilom.
export function testAntwort(f: Frage, zahl: number, faktor: number, R: Regeln): number | null {
  const alle = [...R.fahrzeuge, R.jackpot];
  const ziel = alle.find((x) => x.km === zahl) ?? alle.find((x) => Math.round(x.km * faktor) === zahl);
  if (!ziel) return null;
  let best: number | null = null;
  let bd = Infinity;
  f.antworten.forEach((a, idx) => {
    if (!a) return; // Sprint 25 (O1): mjesta bez odgovora (null)
    const d = Math.abs(fahrzeugFuer(a, R).km - ziel.km);
    if (d < bd) {
      bd = d;
      best = idx;
    }
  });
  return best;
}

// ---------- vrijeme (sve po Europe/Berlin, isto u pregledniku i na serveru) ----------

function zonenOffsetMs(ms: number, zone: string): number {
  const p = Object.fromEntries(
    new Intl.DateTimeFormat("en-US", {
      timeZone: zone,
      hourCycle: "h23",
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
    })
      .formatToParts(new Date(ms))
      .map((x) => [x.type, x.value])
  );
  return Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute, +p.second) - Math.floor(ms / 1000) * 1000;
}

// lokalni datum (YYYY-MM-DD) u zoni
export function zonenDatum(ms: number, zone = ZEITZONE): string {
  return new Intl.DateTimeFormat("en-CA", { timeZone: zone, year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date(ms));
}

// trenutak (ms) za lokalno vrijeme „HH:MM“ zadanog datuma u zoni
export function wandzeitMs(datum: string, hhmm: string, zone = ZEITZONE): number {
  const [y, m, d] = datum.split("-").map(Number);
  const [h, mi] = hhmm.split(":").map(Number);
  const guess = Date.UTC(y, m - 1, d, h, mi);
  const off = zonenOffsetMs(guess, zone);
  let t = guess - off;
  const off2 = zonenOffsetMs(t, zone);
  if (off2 !== off) t = guess - off2;
  return t;
}
