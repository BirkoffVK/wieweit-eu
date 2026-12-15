"use client";
// Navigacija (odluka Kresimira 19. 11. 2026, Sprint 04e): Heute · Reisen · Karte · Mehr; Sprint 13: + Ligen (privatne lige).
// Na mobitelu fiksna traka dolje, na računalu u zaglavlju (.navi u globals.css).
// „Reisen“ je zasebna stranica (Cloudflare Worker, /de/reisen/ – Sprint 04f), pa je poveznica, ne prikaz u igri.
// „fahrgast“ otvara ikona 👤, „regeln“ ikona ❓ u zaglavlju; Stammtisch i Statistik su izašli (statistika je na Fahrgast).
// Sprint 15 (odluka Kresimira 20. 11. 2026): privatne lige = „Freundesligen“; u navigaciji kratko „Freunde“ (prijedlog Claude,
// potvrdio Kresimir – „Freundesligen“ je predugo za 5 stavki na 360 px); prikaz se i dalje zove „ligen“.
import { SPIEL_ID, ligaInfo, startPfad } from "@/lib/liga";
import { IconDuell, IconFreunde, IconHeute, IconLernen, IconMehr, IconReisen } from "./Icons";

import { t, tn, type TextKey } from "@/lib/texte";
// Test 24. 11. 2026: „erfolge“ = vlastita stranica Erfolge & Bahnpunkte (iz Fahrgasta)
export type Ansicht = "heute" | "ligen" | "duell" | "karte" | "mehr" | "fahrgast" | "regeln" | "erfolge" | "statistik" | "lernen"; // 37-10: stranica Statistik (iz Fahrgasta); Sprint 52: Lernen
export const ANSICHTEN: Ansicht[] = ["heute", "ligen", "duell", "karte", "mehr", "fahrgast", "regeln", "erfolge", "statistik", "lernen"];

// lokalno (npm run mobil) nema Workera: NEXT_PUBLIC_WIEWEIT_REISEN_URL može pokazati npr. na `npx wrangler dev`
export const REISEN_URL = process.env.NEXT_PUBLIC_WIEWEIT_REISEN_URL || "";
// Sprint 17 (R1): Reisen aktivne lige (Sprint 60: samo glavna igra)
// 57-05: Reisen na putanji igre (/de/reisen/, /hr/reisen/ …)
export function reisenUrl(spielId: string = SPIEL_ID): string {
  return REISEN_URL || `${startPfad(ligaInfo(spielId)?.pfad)}reisen/`;
}

// Sprint 52 (odluka Kresimira 1. 12. 2026): Lernen je dio glavne igre; NEXT_PUBLIC_WIEWEIT_LERNEN=0 ga skriva
const LERNEN_IN_NAVI = process.env.NEXT_PUBLIC_WIEWEIT_LERNEN !== "0";
// Sprint 29 (D1, odluka Kresimira 23. 11. 2026): „Duell“ u navigaciji umjesto „Karte“ (Karte je u Fahrgastu)
const PUNKTE: ({ id: Ansicht; reisen?: undefined } | { id: "reisen"; reisen: true })[] = [
  { id: "heute" },
  { id: "ligen" },
  { id: "duell" },
  // 83-01 (Kresimir 12. 12. 2026): Reisen izlazi iz navigacije (4 gumba) – ulaz je pločica u Putniku (Fahrgast.tsx)
  // Sprint 52: Lernen u navigaciji (izravno i ?ansicht=lernen)
  ...(LERNEN_IN_NAVI ? [{ id: "lernen" as Ansicht }] : []),
  // Odluka Kresimira 26. 11. 2026: „Mehr“ izlazi iz navigacije (sadržaj je u zaglavlju i na dnu Fahrgasta)
];
// Sprint 31 (NAV-01): vlastite ikone umjesto emojija
const ANZEIGE: Record<string, { icon: React.ReactNode; name: TextKey }> = {
  heute: { icon: <IconHeute className="navi-icon" />, name: "navi.heute" },
  ligen: { icon: <IconFreunde className="navi-icon" />, name: "navi.freunde" },
  duell: { icon: <IconDuell className="navi-icon" />, name: "navi.duell" },
  reisen: { icon: <IconReisen className="navi-icon" />, name: "navi.reisen" },
  lernen: { icon: <IconLernen className="navi-icon" />, name: "navi.lernen" },
  mehr: { icon: <IconMehr className="navi-icon" />, name: "navi.mehr" },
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
    <nav className={versteckt ? "navi versteckt" : "navi"} aria-label={t("navi.aria")}>
      {PUNKTE.map((p) => {
        const a = ANZEIGE[p.id];
        const zahl = p.reisen ? 0 : (marke?.[p.id as Ansicht] ?? 0);
        const inhalt = (
          <>
            <span className="navi-emoji" aria-hidden>
              {a.icon}
              {zahl > 0 && <span className="navi-marke">{zahl > 9 ? "9+" : zahl}</span>}
            </span>
            <span className="navi-name">{t(a.name)}</span>
            {zahl > 0 && <span className="sr">{tn("navi.sr_dran", zahl)}</span>}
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
