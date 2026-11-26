"use client";
// Sprint 12 – izbor lige (odluka Kresimira 20. 11. 2026: jedna aplikacija za sve lige).
// Odluka Kresimira 26. 11. 2026 (18:48): izbornik u zaglavlju otpada – na Heute red tipki samo s danas otvorenim ligama
// (Bundesliga + Regio lige današnjeg trokuta), ✓ = danas odvoženo. Stari izbornik: B_App/_tmp/liga_wahl_alt/LigaWahl.tsx.
// Odabir šalje LIGA_EVENT – Spiel.tsx učita ligu i iznova složi igru (bez ponovnog učitavanja stranice).
import { useEffect, useState } from "react";
import { LIGA_EVENT, LIGEN, SPIEL_ID, ligaInfo, ligaName, regioOffen } from "@/lib/liga";
import { ChipLeiste } from "./DuellProfil";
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

// red tipki liga na Heute prije vožnje (odluka 26. 11., 19:13: na Tagesbilanzu ne – ondje su gumbi dolje).
// titel = red s h2 za čitač zaslona; kad je danas otvorena samo jedna liga – samo naslov (ili ništa).
export function LigaLeiste({ titel = false }: { titel?: boolean }) {
  const offen = LIGEN.filter((s) => s.id === SPIEL_ID || regioOffen(s));
  const [server, setServer] = useState<Set<string>>(new Set());
  useEffect(() => {
    if (!SERVER_AKTIV || offen.length < 2) return;
    meineFahrten()
      .then((f) => setServer(new Set(f.filter((x) => x.datum === heuteDatum() && !x.superseded_at).map((x) => x.spiel))))
      .catch(() => {});
  }, [offen.length]);
  const name = ligaName(ligaInfo(SPIEL_ID));
  if (offen.length < 2) return titel ? <h2 className="bilanz-liga">{name}</h2> : null;
  return (
    <div className="liga-leiste">
      {titel && <h2 className="sr">{name}</h2>}
      <ChipLeiste label={t("liga.wahl_aria")} anzahl={offen.length}>
        {offen.map((s) => {
          const an = s.id === SPIEL_ID;
          const fertig = heuteGespielt(s.id, s.start) || server.has(s.id);
          return (
            <button
              key={s.id}
              type="button"
              className={an ? "an" : ""}
              aria-pressed={an}
              onClick={() => !an && window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }))}
            >
              {ligaName(s)}
              {fertig && (
                <span className="liga-fertig" title={t("liga.heute_gefahren")} aria-label={t("liga.heute_gefahren")}>
                  ✓
                </span>
              )}
            </button>
          );
        })}
      </ChipLeiste>
    </div>
  );
}
