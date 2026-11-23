"use client";
// Navigacija (odluka Kresimira 19. 11. 2026, Sprint 04e): Heute · Reisen · Karte · Mehr; Sprint 13: + Ligen (privatne lige).
// Na mobitelu fiksna traka dolje, na računalu u zaglavlju (.navi u globals.css).
// „Reisen“ je zasebna stranica (Cloudflare Worker, /de/reisen/ – Sprint 04f), pa je poveznica, ne prikaz u igri.
// „fahrgast“ otvara ikona 👤, „regeln“ ikona ❓ u zaglavlju; Stammtisch i Statistik su izašli (statistika je na Fahrgast).
// Sprint 15 (odluka Kresimira 20. 11. 2026): privatne lige = „Freundesligen“; u navigaciji kratko „Freunde“ (prijedlog Claude,
// potvrdio Kresimir – „Freundesligen“ je predugo za 5 stavki na 360 px); prikaz se i dalje zove „ligen“.
import { SPIEL_ID } from "@/lib/liga";

export type Ansicht = "heute" | "ligen" | "karte" | "mehr" | "fahrgast" | "regeln";

// lokalno (npm run mobil) nema Workera: NEXT_PUBLIC_WIEWEIT_REISEN_URL može pokazati npr. na `npx wrangler dev`
export const REISEN_URL = process.env.NEXT_PUBLIC_WIEWEIT_REISEN_URL || "/de/reisen/";
// Sprint 17 (R1): Reisen aktivne lige – Bundesliga /de/reisen/, Regio /de/regio/<ime>/reisen/ (isti oblik kao Worker)
export function reisenUrl(spielId: string = SPIEL_ID): string {
  if (!spielId.startsWith("de-regio-")) return REISEN_URL;
  return `${REISEN_URL.replace(/\/de\/reisen\/$/, "")}/de/regio/${spielId.slice("de-regio-".length)}/reisen/`;
}

const PUNKTE: ({ id: Ansicht; reisen?: undefined } | { id: "reisen"; reisen: true })[] = [
  { id: "heute" },
  { id: "ligen" },
  { id: "reisen", reisen: true },
  { id: "karte" },
  { id: "mehr" },
];
const ANZEIGE: Record<string, { emoji: string; name: string }> = {
  heute: { emoji: "🎫", name: "Heute" },
  ligen: { emoji: "👥", name: "Freunde" },
  reisen: { emoji: "🚆", name: "Reisen" },
  karte: { emoji: "🗺️", name: "Karte" },
  mehr: { emoji: "⚙️", name: "Mehr" },
};

// Sprint 19c: marke = broj na stavci (👥 Freunde: duela gdje si na potezu – „Du bist dran“, samo u igri, bez e-pošte)
export default function Navi({
  aktiv,
  setAktiv,
  versteckt,
  marke,
}: {
  aktiv: Ansicht;
  setAktiv: (a: Ansicht) => void;
  versteckt?: boolean;
  marke?: Partial<Record<Ansicht, number>>;
}) {
  return (
    <nav className={versteckt ? "navi versteckt" : "navi"} aria-label="Navigation">
      {PUNKTE.map((p) => {
        const a = ANZEIGE[p.id];
        const zahl = p.reisen ? 0 : (marke?.[p.id as Ansicht] ?? 0);
        const inhalt = (
          <>
            <span className="navi-emoji" aria-hidden>
              {a.emoji}
              {zahl > 0 && <span className="navi-marke">{zahl > 9 ? "9+" : zahl}</span>}
            </span>
            <span className="navi-name">{a.name}</span>
            {zahl > 0 && <span className="sr">, du bist in {zahl} {zahl === 1 ? "Duell" : "Duellen"} dran</span>}
          </>
        );
        if (p.reisen)
          return (
            <a key={p.id} href={reisenUrl()}>
              {inhalt}
            </a>
          );
        return (
          <button key={p.id} className={p.id === aktiv ? "an" : ""} aria-current={p.id === aktiv ? "page" : undefined} onClick={() => setAktiv(p.id as Ansicht)}>
            {inhalt}
          </button>
        );
      })}
    </nav>
  );
}
