// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
// Zajedničke konstante, pomoćne funkcije i hook useAbo.
import { useEffect, useState } from "react";
import { ZAHLEN_LINIE, ZAHLEN_STATIONEN, ZAHL_FERTIG } from "@/lib/zahlen";
import { BROJEVI_FARBE, LINIEN_FARBEN } from "@/lib/lernKarta";
import { ABO_EVENT } from "@/lib/abo";
import { meinStatus, SERVER_AKTIV } from "@/lib/server";
import { t, type TextKey } from "@/lib/texte";
import type { LernKartaIgra } from "./LernKartaFeld";
import { heute, stationFertig, type LernDaten, type LernFrage, type LernStand, type Sprache } from "@/lib/lernen";

export const ZIEL_KLJUC = "wieweit:lernen:ziel";

export const LINIE_KLJUC = "wieweit:lernen:linie";

// 94-07 (Kresimir 17. 12. 2026): ime stanice s karte jezika (riječ lekcije, Brojevi: matematički naziv) umjesto grada Njemačke;
// „?“ dok stanica nije osvojena ni na redu (O1); bez objavljene karte „Stanica N“
export function stanicaIme(karta: LernKartaIgra | null, s: { id: string; nr: number }, vidljivo: boolean): string {
  const ime = karta?.stanice[s.id]?.[2];
  if (!ime) return t("lernen.station", { n: s.nr });
  return vidljivo ? ime.charAt(0).toLocaleUpperCase() + ime.slice(1) : "?";
}

// boje linija kao na planu S-Bahna (linija = tema); 94-03: jedan izvor s kartom Lernena (lib/lernKarta.ts)
export const FARBEN = LINIEN_FARBEN;

export const ZAHLEN_FARBE = BROJEVI_FARBE;

export const zahlAntwort = (st: LernStand, id: string, richtig: boolean): LernStand => {
  const alt = st.z?.[id] ?? { r: 0, x: 0 };
  const tag = heute();
  return {
    ...st,
    z: { ...st.z, [id]: { r: alt.r + (richtig ? 1 : 0), x: alt.x + (richtig ? 0 : 1) } },
    tage: { ...st.tage, [tag]: (st.tage[tag] ?? 0) + 1 },
  };
};

export const linienFarbe = (id: string) => FARBEN[(Number(id) - 1 + FARBEN.length) % FARBEN.length];

export const SPRACH_NAME: Record<Sprache, TextKey> = { de: "lernen.sprache_de", hr: "lernen.sprache_hr", en: "lernen.sprache_en" };

// ime linije (područja); nova linija = novi ključ ovdje i u de-DE.json
export const LINIE_NAME: Record<string, TextKey> = {
  "01": "lernen.linie_01",
  "02": "lernen.linie_02",
  "03": "lernen.linie_03",
  "04": "lernen.linie_04",
  "05": "lernen.linie_05",
  "06": "lernen.linie_06",
  "07": "lernen.linie_07",
  "08": "lernen.linie_08",
  "09": "lernen.linie_09",
  "10": "lernen.linie_10",
};

export const TYP_TEXT: Record<LernFrage["typ"], TextKey> = {
  erkennen: "lernen.typ_erkennen",
  umgekehrt: "lernen.typ_umgekehrt",
  schreibweise: "lernen.typ_schreibweise",
  luecke: "lernen.typ_luecke",
  beschreibung: "lernen.typ_beschreibung",
  zahlwort: "lernen.typ_zahlwort",
  wortzahl: "lernen.typ_wortzahl",
  rechnen: "lernen.typ_rechnen",
  zahlschreib: "lernen.typ_schreibweise",
  ordinal: "lernen.typ_ordinal",
  uhr: "lernen.typ_uhr",
  preis: "lernen.typ_preis",
};

// linija „Brojevi“ (generator, lib/zahlen.ts): naziv stanice po rasponu
export const ZAHL_NAME: Record<string, TextKey> = {
  "Z-1": "lernen.z_1",
  "Z-2": "lernen.z_2",
  "Z-3": "lernen.z_3",
  "Z-4": "lernen.z_4",
  "Z-5": "lernen.z_5",
  "Z-6": "lernen.z_6",
  "Z-7": "lernen.z_7",
  "Z-8": "lernen.z_8",
  "Z-9": "lernen.z_9",
  "Z-10": "lernen.z_10",
  "Z-11": "lernen.z_11",
  "Z-12": "lernen.z_12",
  "Z-13": "lernen.z_13",
  "Z-14": "lernen.z_14",
};

export const zahlFertig = (st: LernStand, id: string) => {
  const z = st.z?.[id];
  return !!z && z.r >= ZAHL_FERTIG.richtig && z.r / Math.max(1, z.r + z.x) >= ZAHL_FERTIG.quote;
};

let datenPromise: Promise<LernDaten> | null = null;
export const datenLaden = () =>
  (datenPromise ??= fetch("/daten/lernen.json").then((r) => {
    if (!r.ok) throw new Error(String(r.status));
    return r.json() as Promise<LernDaten>;
  }));

export function useAbo(): boolean | null {
  const [abo, setAbo] = useState<boolean | null>(SERVER_AKTIV ? null : true); // lokalni prototip: sve otvoreno
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    const laden = () =>
      void meinStatus()
        .then((st) => setAbo(!!st && (st.premium || !!st.abo?.aktiv || !!st.probe?.aktiv)))
        .catch(() => setAbo(false));
    laden();
    window.addEventListener(ABO_EVENT, laden); // 105-11: Abo kupljen, otkazan ili istekao dok je igra otvorena
    return () => window.removeEventListener(ABO_EVENT, laden);
  }, []);
  return abo;
}

export type VorFahrt = { linie: string; fertig: string[]; akt: string | null; stufen: Record<string, number>; zug: number };

export const stationenDer = (d: LernDaten, linie: string): { id: string; nr: number }[] =>
  linie === ZAHLEN_LINIE ? ZAHLEN_STATIONEN.map((s) => ({ id: s.id, nr: s.nr })) : d.stationen.filter((s) => s.linie === linie).map((s) => ({ id: s.id, nr: s.nr }));

export const istFertig = (d: LernDaten, st: LernStand, id: string) => {
  if (id.startsWith(`${ZAHLEN_LINIE}-`)) return zahlFertig(st, id);
  const s = d.stationen.find((x) => x.id === id);
  return !!s && stationFertig(st, s);
};

export function vorFahrtAus(d: LernDaten, st: LernStand, linie: string): VorFahrt {
  const ids = stationenDer(d, linie).map((s) => s.id);
  const stufen = Object.fromEntries(Object.entries(st.w).map(([k, w]) => [k, w.k]));
  return { linie, fertig: ids.filter((id) => istFertig(d, st, id)), akt: ids.find((id) => !istFertig(d, st, id)) ?? null, stufen, zug: st.zug?.[linie] ?? 0 };
}

export const KONFETTI = ["#F2B705", "#1C6E8C", "#E8743B", "#3FAD6A", "#B0386E", "#5B3F8C"];

