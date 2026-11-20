"use client";
// Sprint 04d (odluke Kresimira 19. 11. 2026, A_Doku/AC_Sprint/04_…, toč. 14 i 16): usporedba s ostalima nakon vožnje.
// Rezultat, „weiter als X % der Fahrgäste“, histogram svih službenih vožnji dana (koraci po 5 %) s oznakom „Du“,
// brojevi ispod (hinter dir · vor dir · offizielle Fahrten heute · Ø · Bestwert). Posebno Hin i Rück (kartice).
// Histogram i usporedba tek od 20 službenih vožnji (prag provodi baza); broj vožnji uživo (akcija tagesstand),
// osvježavanje kad se igra vrati u prvi plan i svakih 5 min.
import { useEffect, useState } from "react";
import { SERVER_AKTIV, serverTagesstand, type Histogramm, type Tagesstand } from "@/lib/server";
import type { Ende } from "@/lib/fahrt";
import { prozText } from "@/lib/spieldaten";

type Richtung = "hin" | "rueck";
const istHisto = (h: Tagesstand["rueck"]): h is Histogramm => !!h && Array.isArray((h as Histogramm).bins);

export default function Vergleich({ datum, hin, rueck }: { datum: string; hin: Ende | null; rueck: Ende | null }) {
  const [stand, setStand] = useState<Tagesstand | null>(null);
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
  const uhr = new Date(stand.stand).toLocaleTimeString("de-DE", { hour: "2-digit", minute: "2-digit" });

  let inhalt: React.ReactNode;
  if (stand.fahrten < stand.min) {
    inhalt = (
      <p className="vergleich-titel">
        {/* 20. 11. 2026: broj može kasniti za vlastitom vožnjom (0) – tada „erster Fahrgast“ */}
        {stand.fahrten <= 1 ? (
          <>
            Du bist der <span className="vergleich-zahl">erste</span> Fahrgast heute.
          </>
        ) : (
          <>
            Du bist unter den ersten <span className="vergleich-zahl">{stand.fahrten}</span> Fahrgästen heute.
          </>
        )}
        <span className="leise klein block">Ab {stand.min} Fahrten siehst du hier, wie weit die anderen gekommen sind.</span>
      </p>
    );
  } else if (!istHisto(h)) {
    inhalt = (
      <p className="vergleich-titel">
        Erst {h?.n ?? 0} {h?.n === 1 ? "Rückfahrt" : "Rückfahrten"} heute.
        <span className="leise klein block">Den Vergleich der Rückfahrt gibt es ab {stand.min}.</span>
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
          <p className="vergleich-titel">📸 Geblitzt – diese Fahrt zählt nicht im Vergleich.</p>
        ) : (
          <p className="vergleich-titel">
            Weiter als <span className="vergleich-zahl">{weiter} %</span> der Fahrgäste
          </p>
        )}
        <div className="histo" role="img" aria-label={`Verteilung der Ergebnisse, ${h.n} Fahrten`}>
          {h.bins.map((n, i) => (
            <div
              key={i}
              className={i === meinBin ? "du" : meinBin >= 0 && i < meinBin ? "hinter" : ""}
              style={{ height: `${(100 * n) / maxBin}%` }}
              title={`${i * 5}–${i * 5 + 5} %: ${n}`}
            />
          ))}
        </div>
        <div className="histo-achse">
          <span>0 %</span>
          <span>25 %</span>
          <span>50 %</span>
          <span>75 %</span>
          <span>100 %</span>
        </div>
        {meinBin >= 0 && (
          <p className="vergleich-legende">
            <span>
              <i className="hinter" />
              <b>{h.hinter ?? 0}</b> hinter dir
            </span>
            <span>
              <i className="vor" />
              <b>{h.vor ?? 0}</b> vor dir
            </span>
          </p>
        )}
        <p className="leise klein">
          {h.avg != null ? `Ø ${prozText(h.avg)}` : ""}
          {h.max != null ? ` · Bestwert ${prozText(h.max)}` : ""}
          {h.radar >= 5 ? ` · ${h.radar} geblitzt` : ""}
        </p>
      </>
    );
  }

  return (
    <section className="vergleich">
      <div className="vergleich-kopf">
        <h3>Im Vergleich</h3>
        {rueck ? (
          <div className="vergleich-tabs">
            <button className={tab === "hin" ? "an" : ""} onClick={() => setTab("hin")}>
              Hin
            </button>
            <button className={tab === "rueck" ? "an" : ""} onClick={() => setTab("rueck")}>
              Rück
            </button>
          </div>
        ) : null}
      </div>
      {inhalt}
      <p className="leise klein">
        Offizielle Fahrten heute: <b>{stand.fahrten}</b> · Stand {uhr}
        {!stand.offiziell ? " · deine Fahrt nur zum Spaß, nicht in der Statistik" : ""}
      </p>
    </section>
  );
}
