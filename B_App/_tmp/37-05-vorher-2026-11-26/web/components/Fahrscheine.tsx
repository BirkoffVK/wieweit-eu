"use client";
// Sprint 37-04 (odluke Kresimira 24./25. 11. 2026, A_Doku/AC_Sprint/37-04_Sprint_Fahrscheine.md): Fahrscheine za izazove na duel.
// Dodjelu, trošenje i povrat računa baza (fahrscheine_stand, okidači na duelima); ovdje samo prikaz:
// koliko ih ima, kad ističu, današnji +1 i – samo pretplatniku bez besplatnih – poveznica na paket.
// Bez migracije 37-04 stanje je null i ništa se ne blokira (igra radi kao prije).
import { useCallback, useEffect, useState } from "react";
import { DUELL_EVENT, fahrscheineStand, kaeufer, type FahrscheineStand, type FahrscheinPosten } from "@/lib/server";
import { ABO_EVENT, PAKET_BEREIT, kaufen } from "@/lib/abo";
import { HEUTE_EVENT } from "./spiel/allgemein";
import { fahrgastOeffnen } from "./Konto";
import { Tipp } from "./Tipp";

import { fmtDatum, fmtZahl, t, tn } from "@/lib/texte";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));

export function useFahrscheine(aktiv: boolean) {
  const [st, setSt] = useState<FahrscheineStand | null>(null);
  const laden = useCallback(
    () =>
      fahrscheineStand()
        .then(setSt)
        .catch(() => setSt(null)),
    []
  );
  useEffect(() => {
    if (!aktiv) return;
    laden();
    const iv = window.setInterval(() => document.visibilityState === "visible" && laden(), 60000);
    const evs = [DUELL_EVENT, HEUTE_EVENT, ABO_EVENT];
    evs.forEach((e) => window.addEventListener(e, laden));
    return () => {
      window.clearInterval(iv);
      evs.forEach((e) => window.removeEventListener(e, laden));
    };
  }, [aktiv, laden]);
  return { st, laden };
}

/** Slanje izazova nije moguće: gost ili nema Fahrscheina (null = nepoznato → ne blokirati). */
export const fsGesperrt = (st: FahrscheineStand | null) => !!st && (!st.angemeldet || st.gesamt < 1);

// kako do sljedećeg: prvo vožnje, zatim duel, inače sutra
function naechster(st: Extract<FahrscheineStand, { angemeldet: true }>) {
  if (st.frei >= st.frei_max) return t("fahrscheine.voll", { n: st.frei_max });
  if (!st.heute.fahrten) return t("fahrscheine.naechster_fahrten", { n: st.heute.plus });
  if (!st.heute.duell) return t("fahrscheine.naechster_duell", { n: st.heute.plus });
  return t("fahrscheine.naechster_morgen");
}

const bisText = (p: FahrscheinPosten) =>
  p.bis ? t("fahrscheine.bis", { datum: fmtDatum(p.bis, { weekday: "short", day: "numeric", month: "numeric" }) }) : t("fahrscheine.ohne_ablauf");

/** Kratko za traku C1 (unutar gumba – bez ⓘ). */
export function FahrscheinKurz({ st }: { st: FahrscheineStand | null }) {
  if (!st || !st.angemeldet) return null;
  return <span className="fs-kurz">{t("fahrscheine.kurz", { n: fmtZahl(st.gesamt) })}</span>;
}

/** Jedan redak ispod gumba „Duell starten“ (C2, Tagesbilanz). */
export function FahrscheinHinweis({ st }: { st: FahrscheineStand | null }) {
  if (!st) return null;
  if (!st.angemeldet)
    return (
      <p className="fs-hinweis leise klein">
        {t("fahrscheine.gast")}{" "}
        <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
          {t("konto.anmelden")}
        </button>
      </p>
    );
  return (
    <p className={st.gesamt < 1 ? "fs-hinweis klein leer" : "fs-hinweis leise klein"}>
      {st.gesamt < 1 ? t("fahrscheine.keine") : tn("fahrscheine.anzahl", st.gesamt, { n: fmtZahl(st.gesamt) })} · {naechster(st)}
    </p>
  );
}

/** Stranica Duell: broj, ⓘ, današnji +1, „Details“ s rokovima i (rijetko) paket. */
export function FahrscheinZeile({ st, laden }: { st: FahrscheineStand | null; laden: () => void }) {
  const [offen, setOffen] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  if (!st) return null;
  if (!st.angemeldet) return <FahrscheinHinweis st={st} />;

  async function paketKaufen() {
    setMeldung(null);
    setLaeuft(true);
    try {
      const k = await kaeufer();
      if (!k) throw new Error(t("abo.konto_noetig"));
      // webhook stiže s malim zakašnjenjem: stanje se osvježi nekoliko puta
      await kaufen("paket", k, () => {
        setMeldung(t("fahrscheine.paket_danke"));
        [3000, 8000, 15000].forEach((ms) => window.setTimeout(laden, ms));
      });
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <div className="fs-zeile">
      <div className="fs-oben">
        <span className="fs-zahl">
          <span aria-hidden>{t("fahrscheine.symbol")}</span> <b>{fmtZahl(st.gesamt)}</b>{" "}
          <small className="leise">{tn("fahrscheine.wort", st.gesamt)}</small>
          <Tipp text={t("tipp.fahrscheine", { start: st.start, max: st.frei_max, tage: st.frei_tage })} label={t("tipp.was_ist", { name: t("fahrscheine.titel") })} />
        </span>
        <span className="fs-heute leise klein" title={t("fahrscheine.heute_title")}>
          <span className={st.heute.fahrten ? "an" : ""}>{t(st.heute.fahrten ? "fahrscheine.heute_fahrten_ja" : "fahrscheine.heute_fahrten_nein")}</span>
          <span className={st.heute.duell ? "an" : ""}>{t(st.heute.duell ? "fahrscheine.heute_duell_ja" : "fahrscheine.heute_duell_nein")}</span>
        </span>
        {st.posten.length > 0 && (
          <button className="link-knopf klein" aria-expanded={offen} onClick={() => setOffen(!offen)}>
            {t(offen ? "fahrscheine.details_zu" : "fahrscheine.details")}
          </button>
        )}
      </div>
      {st.gesamt < 1 && <p className="fs-hinweis klein leer">{t("fahrscheine.keine")} · {naechster(st)}</p>}
      {offen && (
        <ul className="fs-posten">
          {st.posten.map((p, i) => (
            <li key={i}>
              <b>{fmtZahl(p.anzahl)}</b>
              {p.art !== "frei" && <span className="fs-art">{t(p.art === "abo" ? "fahrscheine.art_abo" : "fahrscheine.art_paket")}</span>}
              <span className="leise">{bisText(p)}</span>
            </li>
          ))}
        </ul>
      )}
      {st.paket_kaufbar && PAKET_BEREIT && (
        <p className="fs-paket klein">
          <button className="link-knopf" disabled={laeuft} onClick={paketKaufen}>
            {t("fahrscheine.paket_kaufen", { n: fmtZahl(st.paket_menge) })}
          </button>
          <Tipp text={t("tipp.fahrscheine_paket", { n: fmtZahl(st.paket_menge) })} label={t("tipp.was_ist", { name: t("fahrscheine.paket") })} />
        </p>
      )}
      {meldung && <p className="meldung klein">{meldung}</p>}
    </div>
  );
}
