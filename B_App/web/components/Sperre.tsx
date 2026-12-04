"use client";
// Sprint 45-02c2c (pravila: A_Doku/AC_Sprint/Done/45-02c2_Blokada_Brisanje_Pravila.md, odluke Kresimira 29. 11. 2026): igrač vidi vlastitu blokadu.
// Baza (meine_sperre) vraća blokadu samo kad je treba javiti: tvrdu uvijek, tihu samo prijavljenom igraču (gostu se ne javlja).
// Poruka kaže što vrijedi, do kada, zašto i kamo se obratiti. Tvrda blokada zaključava „Abfahrt“ (službena vožnja) i novi duel –
// baza ih ionako odbija, ovdje se to vidi PRIJE početka. Stanje se čita najviše jednom u 5 minuta (bez intervala).
import { useEffect, useState } from "react";
import { SERVER_AKTIV, meineSperre, type Sperre } from "@/lib/server";
import { fmtDatum, t, textDa } from "@/lib/texte";

let merker: { zeit: number; p: Promise<Sperre | null> } | null = null;
function laden(): Promise<Sperre | null> {
  if (!SERVER_AKTIV) return Promise.resolve(null);
  if (!merker || Date.now() - merker.zeit > 5 * 60_000) merker = { zeit: Date.now(), p: meineSperre().catch(() => null) };
  return merker.p;
}

/** Vlastita blokada (null = nema ili se ne javlja). */
export function useSperre(): Sperre | null {
  const [s, setS] = useState<Sperre | null>(null);
  useEffect(() => {
    let weg = false;
    laden().then((x) => !weg && setS(x));
    return () => {
      weg = true;
    };
  }, []);
  return s;
}

const grundText = (g: string) => (textDa(`sperre.grund_${g}`) ? t(`sperre.grund_${g}` as Parameters<typeof t>[0]) : t("sperre.grund_sonstiges"));

export function SperreHinweis({ sperre }: { sperre: Sperre | null }) {
  if (!sperre) return null;
  const dauer = sperre.bis ? t("sperre.bis", { datum: fmtDatum(Date.parse(sperre.bis), { day: "numeric", month: "long", year: "numeric" }) }) : t("sperre.dauerhaft");
  return (
    <div className={sperre.stufe === "hart" ? "speicher-hinweis fehler sperre-hinweis" : "speicher-hinweis sperre-hinweis"} role="status">
      <span>
        <b>{t(sperre.stufe === "hart" ? "sperre.hart" : "sperre.still", { dauer })}</b> {t("sperre.grund", { grund: grundText(sperre.grund) })}
        <br />
        <span className="leise klein">{t("sperre.einspruch")}</span>
      </span>
    </div>
  );
}
