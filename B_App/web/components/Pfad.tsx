"use client";
// Test 24. 11. 2026 (odluke Kresimira, pravilo 1.1: igrač uvijek vidi gdje je i može natrag):
// na podstranici jedan redak „‹ Mehr › Fahrgast“ – ‹ i svaki korak vode natrag, zadnji korak je naslov stranice (h1).
// Na glavnoj stranici (bez koraka) samo naslov.
import { createContext, useContext } from "react";

import { t } from "@/lib/texte";
export type PfadSchritt = { text: string; gehe: () => void };
export const PfadKontext = createContext<PfadSchritt[]>([]);

// rechts: npr. Spitzname desno u istom retku (Fahrgast)
export function PfadZeile({ titel, schritte, nurLeser, rechts }: { titel: string; schritte?: PfadSchritt[]; nurLeser?: boolean; rechts?: React.ReactNode }) {
  const ctx = useContext(PfadKontext);
  const s = schritte ?? ctx;
  if (!s.length)
    return rechts ? (
      <div className="pfad">
        <h1 className="ansicht-titel">{titel}</h1>
        <span className="pfad-rechts">{rechts}</span>
      </div>
    ) : (
      <h1 className={nurLeser ? "sr" : "ansicht-titel"}>{titel}</h1>
    );
  const zurueck = s[s.length - 1];
  return (
    <nav className="pfad" aria-label={t("pfad.du_bist_hier")}>
      <button className="pfad-zurueck" onClick={zurueck.gehe} aria-label={t("pfad.zurueck_zu", { ziel: zurueck.text })}>
        ‹
      </button>
      <ol>
        {s.map((x, k) => (
          <li key={k}>
            <button className="link-knopf" onClick={x.gehe}>
              {x.text}
            </button>
          </li>
        ))}
        <li aria-current="page">
          <h1 className="ansicht-titel">{titel}</h1>
        </li>
      </ol>
      {rechts ? <span className="pfad-rechts">{rechts}</span> : null}
    </nav>
  );
}
