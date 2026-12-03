"use client";
// Sprint 04d (odluke Kresimira 19. 11. 2026, A_Doku/AC_Sprint/04_…, toč. 14 i 16): usporedba s ostalima nakon vožnje.
// Rezultat, „weiter als X % der Fahrgäste“, histogram svih službenih vožnji dana (koraci po 5 %) s oznakom „Du“,
// brojevi ispod (hinter dir · vor dir · offizielle Fahrten heute · Ø · Bestwert). Posebno Hin i Rück (kartice).
// Histogram i usporedba tek od 20 službenih vožnji (prag provodi baza); broj vožnji uživo (akcija tagesstand),
// osvježavanje kad se igra vrati u prvi plan i svakih 5 min.
import { Tipp } from "./Tipp";
import { useEffect, useState } from "react";
import { SERVER_AKTIV, serverTagesstand, type Histogramm, type Tagesstand } from "@/lib/server";
import type { Ende } from "@/lib/fahrt";
import { prozText } from "@/lib/spieldaten";
import { ergebnisseLaden } from "@/lib/speicher";

import { t, tn, tx } from "@/lib/texte";
type Richtung = "hin" | "rueck";
const istHisto = (h: Tagesstand["rueck"]): h is Histogramm => !!h && Array.isArray((h as Histogramm).bins);

export default function Vergleich({ datum, hin, rueck }: { datum: string; hin: Ende | null; rueck: Ende | null }) {
  const [stand, setStand] = useState<Tagesstand | null>(null);
  // Sprint 28 (C5): vlastiti prosjek ranijih dana (spremljeni rezultati u pregledniku, bez današnjeg)
  const [eigenSchnitt, setEigenSchnitt] = useState<number | null>(null);
  useEffect(() => {
    const frueher = Object.values(ergebnisseLaden()).filter((e) => e.datum !== datum && !e.hin?.radar);
    setEigenSchnitt(frueher.length ? frueher.reduce((s, e) => s + e.proz, 0) / frueher.length : null);
  }, [datum]);
  const [tab, setTab] = useState<Richtung>(rueck ? "rueck" : "hin");
  const mitRueck = !!rueck;
  useEffect(() => {
    if (mitRueck) setTab("rueck");
  }, [mitRueck]);

  const schluessel = `${datum}|${hin?.proz}|${hin?.radar}|${rueck?.proz}|${rueck?.radar}`;
  useEffect(() => {
    if (!SERVER_AKTIV || !hin) return;
    let aus = false;
    const laden = async () => {
      if (document.visibilityState !== "visible") return;
      try {
        const s = await serverTagesstand({
          datum,
          hin: hin.proz,
          hin_radar: !!hin.radar,
          ...(rueck ? { rueck: rueck.proz, rueck_radar: !!rueck.radar } : {}),
        });
        if (!aus) setStand(s);
      } catch {
        // bez veze: ostaje zadnje stanje (ili ništa)
      }
    };
    void laden();
    const t = setInterval(laden, 5 * 60000);
    document.addEventListener("visibilitychange", laden);
    return () => {
      aus = true;
      clearInterval(t);
      document.removeEventListener("visibilitychange", laden);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [schluessel]);

  if (!SERVER_AKTIV || !hin || !stand) return null;

  const h = tab === "rueck" ? stand.rueck : stand.hin;
  const mein = tab === "rueck" ? rueck : hin;

  let inhalt: React.ReactNode;
  if (stand.fahrten < stand.min) {
    inhalt = (
      <p className="vergleich-titel">
        {/* 20. 11. 2026: broj može kasniti za vlastitom vožnjom (0) – tada „erster Fahrgast“ */}
        {/* Sprint 25 (tekst): natpis umjesto rečenice. Sprint 28 (C5, odluka Kresimira 24. 11.): ispod praga (10) usporedba s vlastitim prosjekom */}
        {tx("vergleich.fahrgast_nr", { n: <span key="n" className="vergleich-zahl">{Math.max(1, stand.fahrten)}</span> })}
        <Tipp text={t("tipp.vergleich", { n: stand.min })} label={t("tipp.vergleich_label")} />
        {eigenSchnitt != null && hin && !hin.radar && (
          <span className="leise klein block">
            {hin.proz >= eigenSchnitt ? t("vergleich.besser_schnitt") : t("vergleich.unter_schnitt")} {t("vergleich.schnitt_klammer", { wert: prozText(eigenSchnitt) })}
          </span>
        )}
      </p>
    );
  } else if (!istHisto(h)) {
    inhalt = (
      <p className="vergleich-titel">
        {tn("vergleich.erst_rueckfahrten", h?.n ?? 0)}
        <span className="leise klein block">{t("vergleich.rueck_ab", { n: stand.min })}</span>
      </p>
    );
  } else {
    const andere = Math.max(1, h.n - (stand.offiziell ? 1 : 0));
    const weiter = Math.round((100 * (h.hinter ?? 0)) / andere);
    const meinBin = mein && !mein.radar ? Math.min(19, Math.max(0, Math.floor(mein.proz / 5))) : -1;
    const maxBin = Math.max(1, ...h.bins);
    inhalt = (
      <>
        {mein?.radar ? (
          <p className="vergleich-titel">{t("vergleich.geblitzt")}</p>
        ) : (
          <p className="vergleich-titel">
            {tx("vergleich.weiter_als", { proz: <span key="p" className="vergleich-zahl">{t("allgemein.prozent", { n: weiter })}</span> })}
          </p>
        )}
        <div className="histo" role="img" aria-label={t("vergleich.verteilung_aria", { n: h.n })}>
          {h.bins.map((n, i) => (
            <div
              key={i}
              className={i === meinBin ? "du" : meinBin >= 0 && i < meinBin ? "hinter" : ""}
              style={{ height: `${(100 * n) / maxBin}%` }}
              title={t("vergleich.bin_titel", { von: i * 5, bis: i * 5 + 5, n })}
            />
          ))}
        </div>
        <div className="histo-achse">
          <span>{t("allgemein.prozent", { n: 0 })}</span>
          <span>{t("allgemein.prozent", { n: 25 })}</span>
          <span>{t("allgemein.prozent", { n: 50 })}</span>
          <span>{t("allgemein.prozent", { n: 75 })}</span>
          <span>{t("allgemein.prozent", { n: 100 })}</span>
        </div>
        {/* Test 24. 11. 2026 (Kresimir): legenda, prosjek, najbolji i broj vožnji u jednom retku */}
        <p className="vergleich-legende">
          {meinBin >= 0 && (
            <>
              <span>
                <i className="hinter" />
                {tx("vergleich.hinter_dir", { n: <b key="n">{h.hinter ?? 0}</b> })}
              </span>
              <span>
                <i className="vor" />
                {tx("vergleich.vor_dir", { n: <b key="n">{h.vor ?? 0}</b> })}
              </span>
            </>
          )}
          {h.avg != null && <span className="leise">{t("vergleich.schnitt", { wert: prozText(h.avg) })}</span>}
          {h.max != null && <span className="leise">{t("vergleich.bestwert", { wert: prozText(h.max) })}</span>}
          {h.radar >= 5 && <span className="leise">{t("vergleich.n_geblitzt", { n: h.radar })}</span>}
          <span className="leise">
            {t("vergleich.fahrten_heute", { n: stand.fahrten })}{!stand.offiziell ? t("vergleich.nur_zum_spass") : ""}
          </span>
        </p>
      </>
    );
  }

  return (
    <section className="kasten vergleich">
      {/* Test 24. 11. 2026 (Kresimir): bez naslova „Im Vergleich“ – rečenica „Weiter als …“ sama kaže što je */}
      <h3 className="sr">{t("vergleich.im_vergleich")}</h3>
      <div className="vergleich-kopf">
        {rueck ? (
          <div className="chips vergleich-tabs">
            <button className={tab === "hin" ? "an" : ""} onClick={() => setTab("hin")}>
              {t("vergleich.tab_hin")}
            </button>
            <button className={tab === "rueck" ? "an" : ""} onClick={() => setTab("rueck")}>
              {t("vergleich.tab_rueck")}
            </button>
          </div>
        ) : null}
      </div>
      {inhalt}
      {/* Sprint 25: broj vožnji samo uz histogram (ispod praga ga već kaže natpis); od 24. 11. u retku legende */}
    </section>
  );
}
