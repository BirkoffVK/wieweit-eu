"use client";
// Navigacija (odluka Kresimira 19. 11. 2026, Sprint 04e): Heute · Reisen · Karte · Mehr; Sprint 13: + Ligen (privatne lige).
// Na mobitelu fiksna traka dolje, na računalu u zaglavlju (.navi u globals.css).
// „Reisen“ je zasebna stranica (Cloudflare Worker, /de/reisen/ – Sprint 04f), pa je poveznica, ne prikaz u igri.
// „fahrgast“ otvara ikona 👤, „regeln“ ikona ❓ u zaglavlju; Stammtisch i Statistik su izašli (statistika je na Fahrgast).
// Sprint 15 (odluka Kresimira 20. 11. 2026): privatne lige = „Freundesligen“; u navigaciji kratko „Freunde“ (prijedlog Claude,
// potvrdio Kresimir – „Freundesligen“ je predugo za 5 stavki na 360 px); prikaz se i dalje zove „ligen“.
export type Ansicht = "heute" | "ligen" | "karte" | "mehr" | "fahrgast" | "regeln";

// lokalno (npm run mobil) nema Workera: NEXT_PUBLIC_WIEWEIT_REISEN_URL može pokazati npr. na `npx wrangler dev`
export const REISEN_URL = process.env.NEXT_PUBLIC_WIEWEIT_REISEN_URL || "/de/reisen/";

const PUNKTE: ({ id: Ansicht; href?: undefined } | { id: "reisen"; href: string })[] = [
  { id: "heute" },
  { id: "ligen" },
  { id: "reisen", href: REISEN_URL },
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

export default function Navi({ aktiv, setAktiv, versteckt }: { aktiv: Ansicht; setAktiv: (a: Ansicht) => void; versteckt?: boolean }) {
  return (
    <nav className={versteckt ? "navi versteckt" : "navi"} aria-label="Navigation">
      {PUNKTE.map((p) => {
        const a = ANZEIGE[p.id];
        const inhalt = (
          <>
            <span className="navi-emoji" aria-hidden>
              {a.emoji}
            </span>
            <span className="navi-name">{a.name}</span>
          </>
        );
        if (p.href)
          return (
            <a key={p.id} href={p.href}>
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
