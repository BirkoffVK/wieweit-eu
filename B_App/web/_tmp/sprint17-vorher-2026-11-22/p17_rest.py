AENDERUNGEN = {
"worker/src/klient.ts": [
(r'''  var link = el.getAttribute("data-link") || "";''', r'''  var link = el.getAttribute("data-link") || "";
  // Sprint 17: liga dana (Regio dnevne stranice) – fahrt vraća vožnju te lige
  var spiel = el.getAttribute("data-spiel") || "de";'''),
(r'''    body: JSON.stringify({ aktion: "fahrt", datum: datum })''', r'''    body: JSON.stringify({ aktion: "fahrt", datum: datum, spiel: spiel })'''),
],
"worker/src/bahnhof.ts": [
(r'''import { datumKurz, datumLang, esc, frageKarte, rahmen, slug, zahl, zelle, type Frage, type Umgebung, type Zelle } from "./seiten";''',
 r'''import { datumKurz, datumLang, esc, frageKarte, rahmen, reisenBasis, slug, zahl, zelle, type Frage, type Umgebung, type Zelle } from "./seiten";'''),
(r'''// dan u trokutu: Bundesliga ima stranicu dana (/de/reisen/…); stranice dana Regio liga dolaze u Sprintu 17
const tagLink = (s: SpielInfo, datum: string) => (s.art === "haupt" ? `/de/reisen/${datum}/` : null);''',
 r'''// dan u trokutu: stranica dana lige (Sprint 17: i Regio – /de/regio/<ime>/reisen/<datum>/)
const tagLink = (s: SpielInfo, datum: string): string | null => `${reisenBasis(s)}${datum}/`;'''),
(r'''        .join("")}</ol>${s.art === "regio" ? `<p class="leise klein">Die Tagesseiten der Regio-Ligen folgen.</p>` : ""}`;''',
 r'''        .join("")}</ol>`;'''),
],
"worker/src/stil.ts": [
(r'''.raster > div > .kachel + .kachel { margin-top: 0; }
`;''', r'''.raster > div > .kachel + .kachel { margin-top: 0; }

/* Sprint 17 – Reisen za sve lige: kartice kolodvora (R5), „Regio heute“ (R4), „Am selben Tag“ (R6) */
.ort-karten { display: grid; gap: 10px; margin: 4px 0 14px; }
@media (min-width: 640px) { .ort-karten { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.ort-karte { display: flex; flex-direction: column; background: var(--flaeche); border: 1px solid var(--linie); border-radius: 14px; overflow: hidden; color: var(--tinte); text-decoration: none; box-shadow: var(--schatten); min-height: 44px; }
.ort-karte:hover { border-color: var(--teal-hell); }
.ort-karte img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; background: var(--flaeche-2); }
.ort-text { display: flex; flex-direction: column; gap: 2px; padding: 10px 14px 12px; }
.ort-text b { font-size: 1.05rem; }
.ort-mehr { margin-top: 4px; color: var(--teal-hell); font-weight: 600; }
.liga-karten { display: grid; gap: 10px; margin-bottom: 12px; }
@media (min-width: 640px) { .liga-karten { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 980px) { .liga-karten { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.liga-karten .kachel { margin: 0; }
.liga-links { display: flex; gap: 8px; flex-wrap: wrap; margin: 0; }
.am-selben { margin-top: 16px; }
`;'''),
],
"web/components/Navi.tsx": [
(r'''// lokalno (npm run mobil) nema Workera: NEXT_PUBLIC_WIEWEIT_REISEN_URL može pokazati npr. na `npx wrangler dev`
export const REISEN_URL = process.env.NEXT_PUBLIC_WIEWEIT_REISEN_URL || "/de/reisen/";''',
 r'''// lokalno (npm run mobil) nema Workera: NEXT_PUBLIC_WIEWEIT_REISEN_URL može pokazati npr. na `npx wrangler dev`
export const REISEN_URL = process.env.NEXT_PUBLIC_WIEWEIT_REISEN_URL || "/de/reisen/";
// Sprint 17 (R1): Reisen aktivne lige – Bundesliga /de/reisen/, Regio /de/regio/<ime>/reisen/ (isti oblik kao Worker)
export function reisenUrl(spielId: string = SPIEL_ID): string {
  if (!spielId.startsWith("de-regio-")) return REISEN_URL;
  return `${REISEN_URL.replace(/\/de\/reisen\/$/, "")}/de/regio/${spielId.slice("de-regio-".length)}/reisen/`;
}'''),
(r'''export type Ansicht = "heute" | "ligen" | "karte" | "mehr" | "fahrgast" | "regeln";''',
 r'''import { SPIEL_ID } from "@/lib/liga";

export type Ansicht = "heute" | "ligen" | "karte" | "mehr" | "fahrgast" | "regeln";'''),
(r'''const PUNKTE: ({ id: Ansicht; href?: undefined } | { id: "reisen"; href: string })[] = [
  { id: "heute" },
  { id: "ligen" },
  { id: "reisen", href: REISEN_URL },
  { id: "karte" },
  { id: "mehr" },
];''', r'''const PUNKTE: ({ id: Ansicht; reisen?: undefined } | { id: "reisen"; reisen: true })[] = [
  { id: "heute" },
  { id: "ligen" },
  { id: "reisen", reisen: true },
  { id: "karte" },
  { id: "mehr" },
];'''),
(r'''        if (p.href)
          return (
            <a key={p.id} href={p.href}>''', r'''        if (p.reisen)
          return (
            <a key={p.id} href={reisenUrl()}>'''),
],
"web/components/spiel/Tagesbilanz.tsx": [
(r'''import { REISEN_URL } from "../Navi";''', r'''import { reisenUrl } from "../Navi";'''),
(r'''            Alle Fahrten des Tages gibt es nach Mitternacht unter <a href={REISEN_URL}>Reisen</a>.''',
 r'''            Alle Fahrten des Tages gibt es nach Mitternacht unter <a href={reisenUrl()}>Reisen</a>.'''),
],
}
