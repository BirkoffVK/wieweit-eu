"use client";
// 25. 12. 2026 (Kresimir): igrač bez pretplate odmah vidi što je u Učenju besplatno; gumb i lokot vode na ponudu.
import { t } from "@/lib/texte";
import { fahrgastOeffnen } from "../Konto";

export function AboHinweis() {
  return (
    <div className="lernen-abo">
      <p className="klein">{t("lernen.frei_hinweis")}</p>
      <button type="button" className="knopf" onClick={() => fahrgastOeffnen("abo")}>
        {t("abo.abo")}
      </button>
    </div>
  );
}

export function Schloss() {
  return (
    <button type="button" className="lernen-punkt lernen-schloss" aria-label={t("abo.abo")} onClick={() => fahrgastOeffnen("abo")}>
      🔒
    </button>
  );
}
