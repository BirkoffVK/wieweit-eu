"use client";
// Sprint 12 – izbornik liga u zaglavlju (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige).
// Bundesliga i Regio lige; ✓ = danas odigrano (na ovom uređaju), 🔒 = bez Aboa/probe (Regio).
// Odabir šalje LIGA_EVENT – Spiel.tsx učita ligu i iznova složi igru (bez ponovnog učitavanja stranice).
// Kasnije ovdje dolaze i privatne lige (tablica nad Bundesligom) – vidi A_Doku/AC_Sprint/12_Jedna_aplikacija_lige.md.
import { useEffect, useRef, useState } from "react";
import { LIGA_EVENT, LIGEN, SPIEL_ID, ligaInfo, ligaName } from "@/lib/liga";
import { ABO_EVENT } from "@/lib/abo";
import { SERVER_AKTIV, meinStatus, type AboStatus } from "@/lib/server";
import { heutigerTagFuer, speicherKeyFuer } from "./spiel/allgemein";

// stanje pretplate jednom za sve izbornike na stranici; ABO_EVENT ga osvježava
let statusP: Promise<AboStatus | null> | null = null;
const status = () => (statusP ??= SERVER_AKTIV ? meinStatus().catch(() => null) : Promise.resolve(null));
if (typeof window !== "undefined") window.addEventListener(ABO_EVENT, () => (statusP = null));

function heuteGespielt(id: string, start: string | undefined): boolean {
  try {
    return !!localStorage.getItem(speicherKeyFuer(id, heutigerTagFuer(start)));
  } catch {
    return false;
  }
}

export default function LigaWahl() {
  const [offen, setOffen] = useState(false);
  const [st, setSt] = useState<AboStatus | null>(null);
  const ref = useRef<HTMLDivElement>(null);
  const aktiv = ligaInfo(SPIEL_ID);

  useEffect(() => {
    if (!offen) return;
    status().then(setSt);
    const zu = (e: MouseEvent | KeyboardEvent) => {
      if (e instanceof KeyboardEvent ? e.key === "Escape" : !ref.current?.contains(e.target as Node)) setOffen(false);
    };
    document.addEventListener("mousedown", zu);
    document.addEventListener("keydown", zu);
    return () => {
      document.removeEventListener("mousedown", zu);
      document.removeEventListener("keydown", zu);
    };
  }, [offen]);

  if (LIGEN.length < 2) return null;
  const gesperrt = (art: string, id: string) => SERVER_AKTIV && art === "regio" && !!st && !st.spiele.includes(id);

  return (
    <div className="liga-wahl" ref={ref}>
      <button type="button" className="liga-knopf" aria-haspopup="listbox" aria-expanded={offen} onClick={() => setOffen(!offen)}>
        {aktiv?.art === "regio" ? (
          <>
            <span className="liga-praefix">Regio </span>
            {aktiv.kurz || aktiv.name}
          </>
        ) : (
          ligaName(aktiv)
        )}{" "}
        <span aria-hidden>▾</span>
      </button>
      {offen && (
        <ul className="liga-liste" role="listbox" aria-label="Bundesliga oder Regio-Liga wählen">
          {LIGEN.map((s) => {
            const zu = gesperrt(s.art, s.id);
            const fertig = heuteGespielt(s.id, s.start);
            return (
              <li key={s.id}>
                <button
                  type="button"
                  role="option"
                  aria-selected={s.id === SPIEL_ID}
                  className={s.id === SPIEL_ID ? "an" : ""}
                  onClick={() => {
                    setOffen(false);
                    if (s.id !== SPIEL_ID) window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }));
                  }}
                >
                  <span>{ligaName(s)}</span>
                  <span className="liga-zeichen">
                    {fertig ? <span title="Heute gefahren">✓</span> : null}
                    {zu ? <span title="Mit dem Abo">🔒</span> : null}
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
      )}
    </div>
  );
}
