// AUTOMATSKI KOPIRANO iz web/lib/ (npm run supabase:sync) – ne uređivati ovdje.
// Tijek i izračun jedne vožnje (Hin/Rück) – bez DOM-a i bez globalnih podataka.
// Isti kod koriste igra (components/Spiel.tsx) i server (supabase/functions/fahrt, kopija preko `npm run supabase:sync`),
// da službeni rezultat na serveru bude točno onakav kakav igrač vidi.
import type { Antwort, Feld, Frage, Netz, PfadPunkt, Regeln, Tag } from "./typen.ts";
import { fahrzeugFuer, pfadAusIds, pfadFinden } from "./netz.ts";
import { endFeld, flaeche, moeglicheIds, rueckPfadFinden, wertung, type Eintritt } from "./felder.ts";

// verzija izračuna (spremljena uz službenu vožnju; povećati kad se pravilo bodovanja promijeni)
export const RECHEN_VERSION = 2; // 2 = kontinuirano bodovanje (Sprint 09e, 19. 11. 2026)
export const ZEITZONE = "Europe/Berlin";

// kraj vožnje: km = mjesto zaustavljanja duž vlastite trase; station = polje u kojem je vlak stao (Endstation);
// km2/moeglich/proz/ids = bodovanje površinom
export type Ende = {
  roh: number;
  station: string;
  km: number;
  radar?: boolean;
  meister?: boolean;
  km2: number;
  moeglich: number;
  proz: number;
  ids: string[];
};

export const summe = (e: { km?: number }[]) => e.reduce((s, x) => s + (x?.km || 0), 0);

// Hinfahrt: krivudava trasa iz plana (usputni gradovi), ne najkraći put
export function hinPfad(netz: Netz, tag: Tag, von: string, nach: string): PfadPunkt[] {
  const t = tag.trassen[`${von}>${nach}`];
  return t ? pfadAusIds(netz, t.ids) : pfadFinden(netz, von, nach);
}

// lokalno pitanje: prvo mjesto na trasi koje ga toga dana ima (bilo koje mjesto na trasi; odluka 17. 11.)
export function lokalesOrt(tag: Tag, pfad: PfadPunkt[] | null): string | null {
  if (!pfad) return null;
  for (const p of pfad) if (tag.routenfrage.je_ort?.[p.id]?.length) return p.id;
  return null;
}

export function hinFragen(tag: Tag, pfad: PfadPunkt[], routenfragen?: Record<string, Frage>): Frage[] {
  const f = [...tag.hin];
  const ort = lokalesOrt(tag, pfad);
  const rf = ort && routenfragen ? routenfragen[tag.routenfrage.je_ort[ort][0]] : undefined;
  if (rf) f[tag.routenfrage.platz - 1] = rf;
  return f;
}

// Rückfahrt: prvo mjesto povratnog puta s pitanjem (Endstation, pa prema Von); isto mjesto kao na Hinu → drugo pitanje
export function rueckFragen(tag: Tag, rPfad: PfadPunkt[] | null, hinP: PfadPunkt[], routenfragen?: Record<string, Frage>): Frage[] {
  const f = [...tag.rueck];
  const ort = lokalesOrt(tag, rPfad);
  if (!ort || !routenfragen) return f;
  const codes = tag.routenfrage.je_ort[ort];
  const code = ort === lokalesOrt(tag, hinP) ? codes[1] : codes[0];
  const rf = code ? routenfragen[code] : undefined;
  if (rf) f[tag.routenfrage.rueck_platz - 1] = rf;
  return f;
}

// povratna trasa iz rezultata Hinfahrta (deterministična, pa se ne sprema); bez Rückfahrta kod radara
// ili kad vlak nije izašao iz polaznog polja
export function rueckPfadAus(netz: Netz, pfad: PfadPunkt[], von: string, hinEnde: Pick<Ende, "radar" | "station" | "km" | "ids"> | null): PfadPunkt[] | null {
  if (!hinEnde || hinEnde.radar || hinEnde.station === von) return null;
  return rueckPfadFinden(netz, hinEnde.station, von, pfad, hinEnde.km, new Set(hinEnde.ids));
}

// polja koja se na Rücku ne računaju ponovno = osvojena na Hinu, OSIM Von-polja:
// povratak u Von-polje (Streckenmeister) donosi ga još jednom kao bonus (odluka 17. 11.)
export function hinSetAus(hinEnde: Pick<Ende, "ids"> | null, von: string): Set<string> {
  return new Set((hinEnde?.ids ?? []).filter((id) => id !== von));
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

// kraj Hinfahrta iz zbroja km (radar iznad radar_ab_km × faktor: rezultat se ne priznaje)
export function hinEndeBerechnen(roh: number, o: { netz: Netz; pfad: PfadPunkt[]; folge: Eintritt[]; FM: FM; R: Regeln; von: string }): Ende {
  const L = o.pfad[o.pfad.length - 1].km;
  const faktor = L / o.R.ziel_km;
  if (roh > o.R.radar_ab_km * faktor)
    return { roh, station: o.von, km: 0, radar: true, km2: 0, moeglich: flaeche(moeglicheIds(o.folge), o.FM), proz: 0, ids: [] };
  const stop = Math.min(roh, L);
  return { roh, station: endFeld(o.netz, o.pfad, stop), km: stop, ...wertung(o.folge, stop, o.FM) };
}

export function rueckEndeBerechnen(
  roh: number,
  o: { netz: Netz; rPfad: PfadPunkt[]; rFolge: Eintritt[]; FM: FM; R: Regeln; von: string; hinEnde: Pick<Ende, "station">; hinSet: Set<string> }
): Ende {
  const rL = o.rPfad[o.rPfad.length - 1].km;
  const rFaktor = rL / o.R.ziel_km;
  if (roh > o.R.radar_ab_km * rFaktor)
    return { roh, station: o.hinEnde.station, km: 0, radar: true, meister: false, km2: 0, moeglich: flaeche(moeglicheIds(o.rFolge, o.hinSet), o.FM), proz: 0, ids: [] };
  const stop = Math.min(roh, rL);
  const station = endFeld(o.netz, o.rPfad, stop);
  return { roh, station, km: stop, meister: station === o.von, ...wertung(o.rFolge, stop, o.FM, o.hinSet) };
}

// Testmodus: broj → odgovor s vozilom te duljine (osnovni km iz regeln.yaml ili skalirani km s karte).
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

// Rückfahrt (odluka 17. 11.): čeka se rueckfahrt_sperre_h sati nakon kraja Hinfahrta; tko završi Hin poslije
// rueckfahrt_spaetestens − sperre (19:30), čeka samo rueckfahrt_sperre_spaet_h (1 h). Pokretanje samo do rueckfahrt_spaetestens.
export function rueckRegeln(R: Regeln) {
  const sperreH = Number.isFinite(R.rueckfahrt_sperre_h) ? R.rueckfahrt_sperre_h : 4;
  const spaetH = Number.isFinite(R.rueckfahrt_sperre_spaet_h) ? R.rueckfahrt_sperre_spaet_h! : 1;
  const spaetestens = /^\d{1,2}:\d{2}$/.test(R.rueckfahrt_spaetestens ?? "") ? R.rueckfahrt_spaetestens! : "23:30";
  return { sperreH, spaetH, spaetestens };
}

export function rueckFenster(hinFertig: number, R: Regeln, zone = ZEITZONE): { ab: number; bis: number } {
  if (!hinFertig) return { ab: 0, bis: Infinity }; // stari zapisi bez vremena
  const { sperreH, spaetH, spaetestens } = rueckRegeln(R);
  const grenze = wandzeitMs(zonenDatum(hinFertig, zone), spaetestens, zone);
  const schwelle = grenze - sperreH * 3600000; // npr. 19:30
  const warten = hinFertig <= schwelle ? sperreH : spaetH;
  return { ab: hinFertig + warten * 3600000, bis: grenze };
}
