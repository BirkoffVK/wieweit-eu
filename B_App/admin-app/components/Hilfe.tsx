"use client";
// Sprint 45 (Kresimir 28. 11.: „i ja to zaboravim“): Hilfe u aplikaciji – kratko o svakoj grupi; dopunjuje se u svakom podsprintu.
// Ista uputa kao dokument: admin-app/ANLEITUNG.md.
import Link from "next/link";
import { GRUPPEN } from "./Shell";
import { t, type TextKey } from "@web/lib/texte";

const OPIS: Record<string, TextKey> = {
  heute: "admin.app_hilfe_heute",
  inhalte: "admin.app_hilfe_inhalte",
  editor: "admin.app_hilfe_editor", // 71-02
  spieler: "admin.app_hilfe_spieler",
  uebersetzung: "admin.app_hilfe_uebersetzung", // 63-06c
  betrieb: "admin.app_hilfe_betrieb",
};

export default function Hilfe() {
  return (
    <div className="a-seite">
      <div className="a-titel">
        <h1>{t("admin.app_hilfe")}</h1>
      </div>
      <p className="a-leise">{t("admin.app_hilfe_intro")}</p>
      {GRUPPEN.map((g) => (
        <section key={g.key} className="a-karte a-hilfe" aria-labelledby={`a-h-${g.key}`}>
          <h2 id={`a-h-${g.key}`}>
            <Link href={g.href}>{t(g.text)}</Link>
          </h2>
          <p>{t(OPIS[g.key])}</p>
        </section>
      ))}
    </div>
  );
}
