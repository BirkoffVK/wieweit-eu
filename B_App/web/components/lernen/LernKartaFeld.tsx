"use client";
// Sprint 94-05 (Kresimir 16. 12. 2026): karta Lernena u igri – objavljena karta jezika koji se uči (lern_karta_lesen), umjesto karte Njemačke
// s gradovima. Napredak: osvojene stanice (sve riječi savladane; Brojevi: zahlFertig) i prijeđeni dio linija u boji, ostalo blijedo;
// ime samo osvojene i sljedeće stanice (aktualna). Kadar: otvorena linija (njezine stanice + središte), u izborniku cijela mreža.
// 94-06: tijekom učenja vlak na dionici prema stanici lekcije (akt + zug).
import { useMemo } from "react";
import { BROJEVI, type LernKartaDaten, type Tocka } from "@/lib/lernKarta";
import { aktuelleStation, type LernDaten, type LernStand } from "@/lib/lernen";
import { ZAHLEN_LINIE, ZAHLEN_STATIONEN } from "@/lib/zahlen";
import { LernKartaSvg, type KartaStanica } from "./LernKartaSvg";
import { istFertig, zahlFertig } from "./konstanten";

export type LernKartaIgra = { daten: LernKartaDaten; stanice: Record<string, [number, number, string | null]> };

const RUB = 70;

export function LernKartaFeld({
  karta,
  daten,
  stand,
  linie,
  cijela = false,
  oznaka,
  akt,
  zug,
}: {
  karta: LernKartaIgra;
  daten: LernDaten;
  stand: LernStand;
  linie: string;
  /** izbornik linija: cijela mreža */
  cijela?: boolean;
  oznaka?: string;
  /** 94-06: tijekom učenja – stanica lekcije (stalna do kraja vožnje) i napredak 0…1 (vlak od prethodne stanice do nje) */
  akt?: string | null;
  zug?: number;
}) {
  const stanice = useMemo(
    () =>
      Object.fromEntries(
        Object.entries(karta.stanice).map(([id, [x, y, ime]]): [string, KartaStanica] => [
          id,
          { x: Number(x), y: Number(y), linie: id.startsWith(`${ZAHLEN_LINIE}-`) ? BROJEVI : id.split("-")[0], ime },
        ])
      ),
    [karta]
  );
  const osvojeno = useMemo(() => new Set(Object.keys(stanice).filter((id) => istFertig(daten, stand, id))), [stanice, daten, stand]);
  const aktualna =
    akt !== undefined
      ? akt
      : linie === ZAHLEN_LINIE
        ? (ZAHLEN_STATIONEN.find((s) => !zahlFertig(stand, s.id))?.id ?? null)
        : (aktuelleStation(daten, stand, linie)?.id ?? null);
  // 94-06: vlak na dionici linije od prethodne točke (stanica ili polazište linije) do stanice lekcije, po napretku vožnje
  const zugTocka = useMemo((): Tocka | null => {
    if (zug === undefined || !aktualna || !stanice[aktualna]) return null;
    const s = stanice[aktualna];
    const l = karta.daten.linije.find((x) => x.id === s.linie);
    if (!l) return null;
    const k = l.punkte.findIndex((p) => Math.round(p[0]) === Math.round(s.x) && Math.round(p[1]) === Math.round(s.y));
    const prije = k > 0 ? l.punkte[k - 1] : k === 0 && l.zatvoreno ? l.punkte[l.punkte.length - 1] : null;
    if (!prije) return [s.x, s.y];
    const f = Math.max(0, Math.min(1, zug));
    return [prije[0] + (s.x - prije[0]) * f, prije[1] + (s.y - prije[1]) * f];
  }, [zug, aktualna, stanice, karta]);
  // kadar: stanice otvorene linije i središte (+ rub); cijela mreža u izborniku
  const viewBox = useMemo((): [number, number, number, number] | undefined => {
    if (cijela) return undefined;
    const lk = linie === ZAHLEN_LINIE ? BROJEVI : linie;
    const tocke = [...Object.values(stanice).filter((s) => s.linie === lk), { x: karta.daten.centar[0], y: karta.daten.centar[1] }];
    if (tocke.length < 2) return undefined;
    const x0 = Math.min(...tocke.map((t) => t.x)) - RUB;
    const y0 = Math.min(...tocke.map((t) => t.y)) - RUB;
    const x1 = Math.max(...tocke.map((t) => t.x)) + RUB * 2.5; // desno mjesto za natpise
    const y1 = Math.max(...tocke.map((t) => t.y)) + RUB;
    return [x0, y0, x1 - x0, y1 - y0];
  }, [cijela, linie, stanice, karta]);
  return (
    <LernKartaSvg daten={karta.daten} stanice={stanice} osvojeno={osvojeno} aktualna={aktualna} imena="napredak" viewBox={viewBox} oznaka={oznaka} zug={zugTocka} />
  );
}
