"use client";
// Sprint 45 (Kresimir 28. 11.: „i ja to zaboravim“): Hilfe u aplikaciji – kratko o svakoj grupi; dopunjuje se u svakom podsprintu.
// Ista uputa kao dokument: admin-app/ANLEITUNG.md.
import Link from "next/link";
import { GRUPPEN } from "./Shell";
import { t } from "@web/lib/texte";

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
          <p>{t(g.hilfe)}</p>
        </section>
      ))}
    </div>
  );
}
