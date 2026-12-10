"use client";
// 44-04 (odluka Kresimira 28. 11. 2026, O1): „/“ nije igra – vodi u igru jezika. Na objavi to radi Worker prije ove stranice
// (zapamćena igra iz kolačića wieweit_start > jezik preglednika > prva glavna igra; worker/src/index.ts → startPfad).
// Ova stranica je rezerva (lokalno `npm run dev`, bez Workera): zapamćena igra, inače prva glavna igra. Upit i # ostaju
// (?duell=, ?einladung=, ?ansicht=, povratak s prijave).
import { useEffect } from "react";
import { LIGEN, igrenLaden } from "@/lib/liga";
import { t } from "@/lib/texte";

function ziel(): string {
  const haupt = LIGEN.filter((s) => s.art === "haupt");
  const m = /(?:^|;\s*)wieweit_start=([a-z-]+)/.exec(document.cookie);
  return haupt.find((s) => m && s.pfad === `/${m[1]}/`)?.pfad ?? haupt[0]?.pfad ?? "/de/";
}

export default function Wurzel() {
  useEffect(() => {
    // 78-00h2: popis igara iz Workera (bez veze: /de/)
    igrenLaden()
      .catch(() => {})
      .then(() => window.location.replace(ziel() + window.location.search + window.location.hash));
  }, []);
  return (
    <main className="seite ohne-karte">
      <p className="leise">{t("allgemein.laedt")}</p>
    </main>
  );
}
