import { useEffect, useState } from "react";
import { TESTMODUS, TESTMODUS_EVENT, testmodusSetzen } from "@/lib/testmodus";
// Sprint 12 – zajednički dijelovi igre dana (iz starog Spiel.tsx). Sve što ovisi o ligi čita se pri pozivu
// (lib/liga.ts – žive vrijednosti), nikad u konstanti modula.
import type { Antwort, Ergebnis, Regeln, Tag } from "@/lib/typen";
import type { Segment } from "../Karte";
import type { Eintritt } from "@/lib/felder";
import type { Ende } from "@/lib/fahrt";
import { fahrzeugById } from "@/lib/netz";
import type { HinPaket } from "@/lib/server";
import { D, SPEICHER_PREFIX } from "@/lib/spieldaten";

export const LEER = new Set<string>();
// Varijanta C (25. 11. 2026): „Heute“ u navigaciji vraća s Tagesbilanza na početnu (C2)
export const HEUTE_EVENT = "wieweit:heute";
export const REPLAY_SCHRITT_MS = 750; // trajanje jednog odgovora u Replayu
// Testmodus (Sprint 39, odluka Kresimira 27. 11. 2026): testne mogućnosti (izbor dana, „Tag zurücksetzen“, „Feier testen“,
// broj kao odgovor = km vozila, 0 = ništa, erkennung-ispis) samo za prijavljene račune s popisa `testmodus_emails`
// (Admin → Einstellungen). Vrijednost postavlja lib/server.ts (bin_tester) nakon prijave; bez servera (lokalni razvoj) uvijek true.
// Komponente čitaju `useTestmodus()`; `TESTMODUS` je živa vrijednost za kod izvan komponenti.
export { TESTMODUS, TESTMODUS_EVENT, testmodusSetzen };
export function useTestmodus(): boolean {
  const [an, setAn] = useState(TESTMODUS);
  useEffect(() => {
    setAn(TESTMODUS);
    const f = () => setAn(TESTMODUS);
    window.addEventListener(TESTMODUS_EVENT, f);
    return () => window.removeEventListener(TESTMODUS_EVENT, f);
  }, []);
  return an;
}

// Rückfahrt je izbačen (odluka Kresimira 20. 11. 2026): igra dana ima samo Hinfahrt
export type Phase = "start" | "lesen" | "frage" | "fahrt" | "karte" | "ende";
export type Offen = { art: "hin"; paket: HinPaket };
// stanje spremanja na serveru: lokal = prototip bez servera; pruefe = traži se službena vožnja dana;
// bereit = nema je još; sendet; offiziell; anderes = drugi uređaj je bio brži; spass; offline; fehler
export type Speicher = "lokal" | "pruefe" | "bereit" | "sendet" | "offiziell" | "anderes" | "spass" | "offline" | "fehler";
// spremljeno stanje dana u pregledniku (stari zapisi mogu imati i rueck/rueckEnde/phase "wende" – čitaju se kao kraj dana)
export type Gespeichert = {
  sig: string;
  von: string;
  nach: string;
  hin: Ergebnis[];
  hinEnde: Ende | null;
  phase: "ende";
  // Supabase način (Sprint 02c)
  offiziell?: boolean; // službena vožnja dana je na serveru
  spass?: boolean; // ova runda se ne sprema („Nur zum Spaß“)
  offen?: Offen | null; // predaja koja još nije potvrđena (ponovni pokušaj istim request_id)
};

// v3: Tagesdreieck (Sprint 01) – stara stanja sa 6 stanica se ne učitavaju; ključ po ligi (glavna igra: wieweit:de:v3:tag:N)
export const speicherKey = (tag: number) => `${SPEICHER_PREFIX}v3:tag:${tag}`;
// 25. 12. 2026 (Kresimir): službena vožnja u tijeku – sprema se pri svakom koraku; nakon ponovnog učitavanja nastavlja se ondje gdje je
// igrač stao (vrijeme pitanja teče dalje, pa osvježavanje ne daje ni novi početak ni više vremena)
export type Lauf = {
  sig: string;
  i: number;
  phase: "lesen" | "frage" | "karte";
  deadline: number;
  start: number; // Date.now() pri polasku
  erg: Ergebnis[];
  antworten: Record<number, { idx: number; a: Antwort }>; // priznati odgovori sa servera (popis pitanja ih u igri nema)
  anteile: Record<number, number>;
  ohneGrund: Record<number, "zeit" | "skip">;
};
const laufKey = (tag: number) => `${speicherKey(tag)}:lauf`;
export function laufLesen(tag: number): Lauf | null {
  try {
    const l = JSON.parse(localStorage.getItem(laufKey(tag)) ?? "null") as Lauf | null;
    return l && Array.isArray(l.erg) && typeof l.i === "number" ? l : null;
  } catch {
    return null;
  }
}
export function laufSpeichern(tag: number, l: Lauf | null) {
  try {
    if (l) localStorage.setItem(laufKey(tag), JSON.stringify(l));
    else localStorage.removeItem(laufKey(tag));
  } catch {}
}
// nakon ponoći: jučerašnja vožnja u tijeku (krenula u zadnjih 60 min) dovršava se kao vožnja tog dana
export function startTag(): number {
  const heute = heutigerTag();
  const l = laufLesen(heute - 1);
  return l && Date.now() - l.start < 3600_000 ? heute - 1 : heute;
}
export const speicherKeyFuer = (spiel: string, tag: number) => `wieweit:${spiel}:v3:tag:${tag}`;

// Dani su apsolutni i ne ponavljaju se (odluka 17. 11.): Tag 1 = start lige (content/spiele.yaml), od lokalne ponoći
export function heutigerTagFuer(start: string | undefined): number {
  const [j, m, d] = (start || "2026-11-01").split("-").map(Number); // 109-08: i prazan početak (igra bez dana)
  const heute = new Date();
  heute.setHours(0, 0, 0, 0);
  return Math.round((heute.getTime() - new Date(j, m - 1, d).getTime()) / 86400000) + 1;
}
export const heutigerTag = () => heutigerTagFuer(D.spiel?.start);

// 37-13 (odluka Kresimira 27. 11. 2026): ponovna vožnja – prijelaz na drugi dan (i ligu) „nur zum Spaß“
export const TAG_EVENT = "wieweit:tag"; // detail: broj dana aktivne lige
let tagWunsch: number | null = null; // dan za ligu koja se tek učitava (Spiel ga preuzme pri pokretanju)
export function tagWunschNehmen(): number | null {
  const n = tagWunsch;
  tagWunsch = null;
  return n;
}
// Tag N za datum JJJJ-MM-DD u ligi s početkom start
export function tagFuerDatum(start: string | undefined, d: string): number {
  const [j, m, t] = (start ?? "2026-11-01").split("-").map(Number);
  const [j2, m2, t2] = d.split("-").map(Number);
  return Math.round((Date.UTC(j2, m2 - 1, t2) - Date.UTC(j, m - 1, t)) / 86400000) + 1;
}
// spielStart: početak lige (SpielInfo.start); ligaEvent: naziv događaja za promjenu lige (lib/liga LIGA_EVENT)
export function tagFahren(spiel: string, d: string, aktiv: string, spielStart: string | undefined, ligaEvent: string) {
  const n = tagFuerDatum(spielStart, d);
  if (spiel === aktiv) window.dispatchEvent(new CustomEvent(TAG_EVENT, { detail: n }));
  else {
    tagWunsch = n;
    window.dispatchEvent(new CustomEvent(ligaEvent, { detail: spiel }));
  }
}

// potpis dana (pitanja i trasa) – spremljena igra vrijedi samo za isti dan
export const signatur = (tag: Tag) =>
  tag.fragen.map((f) => `${f.id}:${f.anzahl_antworten ?? f.antworten.length}`).join("|") + `|${tag.von}>${tag.ziel}:${tag.trasse.ids.length}`;

// nova polja između dva km (za Fahrtenbuch i prikaz nakon odgovora)
export function neueFelder(folge: Eintritt[], vonKm: number, bisKm: number, ausser: Set<string>): string[] {
  return folge.slice(1).filter((e) => e.km > vonKm + 1e-6 && e.km <= bisKm + 1e-6 && !ausser.has(e.id)).map((e) => e.id);
}

// dionice po vozilu duž trase; live = odgovor koji se upravo vozi
export function segmenteAus(e: Ergebnis[], n: number, Lmax: number, R: Regeln, live: { idx: number; pos: number } | null): Segment[] {
  const out: Segment[] = [];
  let km = 0;
  const m = live ? live.idx : n;
  for (let k = 0; k < m; k++) {
    const f = fahrzeugById(e[k]?.fahrzeug, R);
    const bis = Math.min(Lmax, km + (e[k]?.km || 0));
    if (f && bis > km) out.push({ von: km, bis, farbe: f.farbe, e: f.emoji });
    km = bis;
  }
  if (live) {
    const f = fahrzeugById(e[live.idx]?.fahrzeug, R);
    if (f && live.pos > km) out.push({ von: km, bis: live.pos, farbe: f.farbe, e: f.emoji });
  }
  return out;
}
