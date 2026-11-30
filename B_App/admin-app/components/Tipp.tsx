"use client";
// ⓘ uz karticu (Sprint 45, uputa u aplikaciji): dodir otvara 1–2 rečenice. Tekst i oznaka iz datoteke jezika.
// Vlastita mala komponenta – React komponente igre se ne dijele (svaka aplikacija ima svoj React); tekstovi i stil dolaze iz web/.
import { useId, useState } from "react";

export function Tipp({ text, label }: { text: string; label: string }) {
  const [offen, setOffen] = useState(false);
  const id = useId();
  return (
    <span className="a-tipp">
      <button type="button" className="a-tipp-knopf" aria-label={label} aria-expanded={offen} aria-controls={id} onClick={() => setOffen((o) => !o)}>
        ⓘ
      </button>
      {offen && (
        <span id={id} role="note" className="a-tipp-text">
          {text}
        </span>
      )}
    </span>
  );
}
