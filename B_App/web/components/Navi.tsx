"use client";
// Navigacija s 5 gumba (odluka 16./17. 11.): na mobitelu fiksna traka dolje, na računalu u zaglavlju.
// Ista komponenta, mjesto bira CSS (.navi u globals.css).
// „fahrgast“ nema gumb u traci – otvara ga ikona 👤 u zaglavlju (02e)
export type Ansicht = "heute" | "karte" | "statistik" | "stammtisch" | "mehr" | "fahrgast";

const PUNKTE: { id: Ansicht; emoji: string; name: string }[] = [
  { id: "heute", emoji: "🎫", name: "Heute" },
  { id: "karte", emoji: "🗺️", name: "Karte" },
  { id: "statistik", emoji: "📊", name: "Statistik" },
  { id: "stammtisch", emoji: "🍻", name: "Stammtisch" },
  { id: "mehr", emoji: "⚙️", name: "Mehr" },
];

export default function Navi({ aktiv, setAktiv, versteckt }: { aktiv: Ansicht; setAktiv: (a: Ansicht) => void; versteckt?: boolean }) {
  return (
    <nav className={versteckt ? "navi versteckt" : "navi"} aria-label="Navigation">
      {PUNKTE.map((p) => (
        <button key={p.id} className={p.id === aktiv ? "an" : ""} aria-current={p.id === aktiv ? "page" : undefined} onClick={() => setAktiv(p.id)}>
          <span className="navi-emoji" aria-hidden>
            {p.emoji}
          </span>
          <span className="navi-name">{p.name}</span>
        </button>
      ))}
    </nav>
  );
}
