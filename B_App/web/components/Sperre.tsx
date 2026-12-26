"use client";
// Sprint 45-02c2c (pravila: A_Doku/AC_Sprint/Done/45-02c2_Blokada_Brisanje_Pravila.md, odluke Kresimira 29. 11. 2026): igrač vidi vlastitu blokadu.
// 105-07 (uvjeti, točka 5): blokadu vidi i gost, a uklonjen nadimak ili naziv lige igra javi jednom, u prozoru (MassnahmenHinweis).
// Poruka kaže što vrijedi, do kada, zašto i kamo se obratiti. Tvrda blokada zaključava „Abfahrt“ (službena vožnja) i novi duel –
// baza ih ionako odbija, ovdje se to vidi PRIJE početka. Stanje se čita najviše jednom u 5 minuta (bez intervala).
import { useEffect, useState } from "react";
import { SERVER_AKTIV, massnahmenGelesen, meineMassnahmen, type Massnahme, type Sperre } from "@/lib/server";
import { fmtDatum, t, textDa } from "@/lib/texte";

type Stand = { sperre: Sperre | null; neu: Massnahme[] };
const LEER: Stand = { sperre: null, neu: [] };
let merker: { zeit: number; p: Promise<Stand> } | null = null;
function laden(): Promise<Stand> {
  if (!SERVER_AKTIV) return Promise.resolve(LEER);
  if (!merker || Date.now() - merker.zeit > 5 * 60_000) merker = { zeit: Date.now(), p: meineMassnahmen().catch(() => LEER) };
  return merker.p;
}

/** Vlastita blokada (null = nema ili se ne javlja). */
export function useSperre(): Sperre | null {
  const [s, setS] = useState<Sperre | null>(null);
  useEffect(() => {
    let weg = false;
    laden().then((x) => !weg && setS(x.sperre));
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

/** Uklonjen nadimak ili naziv lige: što, zašto i kamo s prigovorom – ostaje do OK. */
export function MassnahmenHinweis() {
  const [neu, setNeu] = useState<Massnahme[]>([]);
  useEffect(() => {
    let weg = false;
    laden().then((x) => !weg && setNeu(x.neu));
    return () => {
      weg = true;
    };
  }, []);
  if (!neu.length) return null;
  function gelesen() {
    void massnahmenGelesen(neu.map((m) => m.id)).catch(() => {}); // bez veze: javi se opet pri sljedećem otvaranju
    if (merker) merker.p = merker.p.then((x) => ({ ...x, neu: [] }));
    setNeu([]);
  }
  return (
    <div className="konto-hinweis-hg" role="dialog" aria-modal="true" aria-labelledby={`massnahme-${neu[0].id}`}>
      <div className="konto-hinweis">
        {neu.map((m) => (
          <p key={m.id} id={`massnahme-${m.id}`}>
            <b>{t(m.art === "liga" ? "massnahme.liga" : "massnahme.spitzname", { alt: m.alt, neu: m.neu ?? "" })}</b> {t("sperre.grund", { grund: grundText(m.art === "liga" ? "liga" : "name") })}
          </p>
        ))}
        <p className="leise klein">{t("sperre.einspruch")}</p>
        <button className="knopf haupt" onClick={gelesen} autoFocus>
          {t("allgemein.ok")}
        </button>
      </div>
    </div>
  );
}
