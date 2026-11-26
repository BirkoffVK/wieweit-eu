"use client";
// Sprint 12 – izbornik liga u zaglavlju (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige).
// Bundesliga i Regio lige; ✓ = danas odigrano (na ovom uređaju). Sprint 25: bez 🔒 – Regio je besplatan uz prijavu (odluka 23. 11.).
// Odabir šalje LIGA_EVENT – Spiel.tsx učita ligu i iznova složi igru (bez ponovnog učitavanja stranice).
// Kasnije ovdje dolaze i privatne lige (tablica nad Bundesligom) – vidi A_Doku/AC_Sprint/12_Jedna_aplikacija_lige.md.
import { useEffect, useRef, useState } from "react";
import { LIGA_EVENT, LIGEN, SPIEL_ID, ligaInfo, ligaName, regioOffen, regioWiederOffen } from "@/lib/liga";
import { heutigerTagFuer, speicherKeyFuer } from "./spiel/allgemein";
import { SERVER_AKTIV, meineFahrten } from "@/lib/server";
import { heuteDatum } from "@/lib/speicher";

import { t } from "@/lib/texte";
function heuteGespielt(id: string, start: string | undefined): boolean {
  try {
    return !!localStorage.getItem(speicherKeyFuer(id, heutigerTagFuer(start)));
  } catch {
    return false;
  }
}

// Sprint 37-05 (dopuna, odluke Kresimira 26. 11. 2026): lige koje su danas otvorene, bez trenutne – za gumbe u Tagesbilanzu;
// fertig = danas već odvežena (lokalno ili na serveru) → gumb ostaje kao „✓ …“ i vodi na Tagesbilanz te lige
export function useOffeneLigenHeute(aktiv = true): { liga: (typeof LIGEN)[number]; fertig: boolean }[] {
  const [server, setServer] = useState<Set<string> | null>(SERVER_AKTIV ? null : new Set());
  useEffect(() => {
    if (!aktiv || !SERVER_AKTIV) return;
    meineFahrten()
      .then((f) => setServer(new Set(f.filter((x) => x.datum === heuteDatum() && !x.superseded_at).map((x) => x.spiel))))
      .catch(() => setServer(new Set()));
  }, [aktiv]);
  if (!aktiv || !server) return [];
  return LIGEN.filter((s) => s.id !== SPIEL_ID && regioOffen(s)).map((s) => ({ liga: s, fertig: heuteGespielt(s.id, s.start) || server.has(s.id) }));
}

// Test 24. 11. 2026: izbor lige je samo ovdje (u Mehr više nema popisa) – drugi gumbi ga otvaraju ovim događajem
export const LIGA_WAHL_OEFFNEN = "wieweit:liga-wahl";

export default function LigaWahl() {
  const [offen, setOffen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const auf = () => {
      window.scrollTo(0, 0);
      setOffen(true);
    };
    window.addEventListener(LIGA_WAHL_OEFFNEN, auf);
    return () => window.removeEventListener(LIGA_WAHL_OEFFNEN, auf);
  }, []);
  const aktiv = ligaInfo(SPIEL_ID);
  // Sprint 29 (L7): „heute gefahren“ i sa servera (drugi uređaj, prijavljeni igrač), ne samo iz ovog preglednika
  const [serverHeute, setServerHeute] = useState<Set<string>>(new Set());
  useEffect(() => {
    if (!offen || !SERVER_AKTIV) return;
    meineFahrten()
      .then((f) => setServerHeute(new Set(f.filter((x) => x.datum === heuteDatum() && !x.superseded_at).map((x) => x.spiel))))
      .catch(() => {});
  }, [offen]);

  useEffect(() => {
    if (!offen) return;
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

  return (
    <div className="liga-wahl" ref={ref}>
      <button type="button" className="liga-knopf" aria-haspopup="listbox" aria-expanded={offen} onClick={() => setOffen(!offen)}>
        {aktiv?.art === "regio" ? (
          <>
            <span className="liga-praefix">{t("liga.regio_praefix")} </span>
            {aktiv.kurz || aktiv.name}
          </>
        ) : (
          ligaName(aktiv)
        )}{" "}
        <span aria-hidden>▾</span>
      </button>
      {offen && (
        <ul className="liga-liste" role="listbox" aria-label={t("liga.wahl_aria")}>
          {LIGEN.map((s) => {
            const fertig = heuteGespielt(s.id, s.start) || serverHeute.has(s.id);
            // Test 24. 11. 2026 (odluka Kresimira): Regio liga otvorena samo na dan svog trokuta; ostale vidljive, ne mogu se igrati
            const zu = !regioOffen(s);
            const wieder = zu ? regioWiederOffen(s) : null;
            return (
              <li key={s.id}>
                <button
                  type="button"
                  role="option"
                  aria-selected={s.id === SPIEL_ID}
                  aria-disabled={zu || undefined}
                  disabled={zu && s.id !== SPIEL_ID}
                  className={[s.id === SPIEL_ID ? "an" : "", zu ? "zu" : ""].join(" ").trim()}
                  onClick={() => {
                    setOffen(false);
                    if (s.id !== SPIEL_ID) window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }));
                  }}
                >
                  <span>{ligaName(s)}</span>
                  <span className="liga-zeichen">
                    {fertig ? <span title={t("liga.heute_gefahren")}>✓</span> : null}
                    {zu ? <span className="leise klein">{wieder ? t("liga.ab", { datum: wieder }) : t("liga.heute_zu")}</span> : null}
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
