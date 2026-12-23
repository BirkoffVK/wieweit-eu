"use client";
// Sprint 06b – Wie weit? Abo i proba (odluke Kresimira 20. 11. 2026, A_Doku/AC_Sprint/06_Sprint…, odjeljak 06b):
// - Abo 3,99 €/mj ili 29,99 €/god preko Paddlea; prije kupnje prijava e-poštom; otkaz jednim klikom
// - proba bez kartice, jednom po računu – Sprint 37-05 (odluka Kresimira 26. 11. 2026): 7 dana, bez Paddlea;
//   pokazuje preglede kao Abo, inače obični Konto (granice liga i karte bez Aboa)
// - bez lažne hitnosti; kupnja usred probe: igra iskreno kaže da proba završava
// Ovdje je samo prikaz – prava provjeravaju baza (mein_status, recht) i Edge funkcije.
import { useCallback, useEffect, useState } from "react";
import { ABO_EVENT, ABO_PREISE, FAMILIE_BEREIT, FAMILIE_PREISE, KAUF_BEREIT, kaufen, type KaufPlan } from "@/lib/abo";
import { FamilieTeil } from "./Familie";
import { D, SPIELE, SPIEL_ID, ST } from "@/lib/spieldaten";
import { fahrgastOeffnen } from "./Konto";
import { LIGA_EVENT, ligaInfo } from "@/lib/liga";
import { Fuss, Kopf } from "./Teile";
import Karte from "./Karte";
import { heutigerTag } from "./spiel/allgemein";
import { aboVerwalten, kaeufer, meinStatus, probeStarten, type AboStatus } from "@/lib/server";

import { t, tx, fmtDatum, aktuelleZone } from "@/lib/texte";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
const datum = (iso: string | null | undefined) => // Sprint 37: format jezika i zona igre
  iso ? fmtDatum(iso, { day: "numeric", month: "long", year: "numeric" }) : "";
// preostali dani po kalendaru (Europe/Berlin), ne po satima – inače sat koji malo kasni daje „15“ umjesto 14
const berlinTag = (ms: number) => {
  const d = new Intl.DateTimeFormat("en-CA", { timeZone: aktuelleZone() }).format(new Date(ms)); // JJJJ-MM-DD (zona igre)
  return Date.parse(`${d}T12:00:00Z`) / 86400000;
};
const tageBis = (iso: string | null | undefined) => (iso ? Math.max(0, Math.round(berlinTag(Date.parse(iso)) - berlinTag(Date.now()))) : 0);
const nbsp = (s: string) => s.replace(/ /g, " "); // „3,99 €“ ne lomi se između broja i valute

export function aboGeaendert() {
  window.dispatchEvent(new CustomEvent(ABO_EVENT));
}

export function AboTeil({ anonym, mitTitel }: { anonym: boolean; mitTitel?: boolean }) {
  const [st, setSt] = useState<AboStatus | null | undefined>(undefined);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [probeWahl, setProbeWahl] = useState(false);
  const [kauf, setKauf] = useState(false); // Test 24. 11. 2026: „Abo“ otvara cijene

  const laden = useCallback(() => meinStatus().then(setSt).catch(() => setSt(null)), []);
  useEffect(() => {
    laden();
  }, [laden, anonym]);

  if (!st) return null;

  const abo = st.abo;
  const aboAktiv = !!abo?.aktiv;
  const probeAktiv = !!st.probe?.aktiv && !aboAktiv;
  // Sprint 25 (N1) je skrivao blok igraču bez Aboa. Test 24. 11. 2026 (odluka Kresimira): uvijek jedno od tri stanja,
  // isto složeno – bez Aboa „Abo“, s Aboom „Abo kündigen“, nakon otkaza „Doch behalten“; taj gumb je uvijek zelen.
  void probeWahl;
  void setProbeWahl;
  void probe;

  // nakon checkouta: Paddle šalje webhook – čekamo do ~40 s da baza upiše Abo
  async function nachKauf() {
    setOk(t("abo.danke"));
    for (let i = 0; i < 20; i++) {
      await new Promise((r) => setTimeout(r, 2000));
      const s = await meinStatus().catch(() => null);
      if (s?.abo?.aktiv) {
        setSt(s);
        setOk(t("abo.aktiv_gute_fahrt"));
        aboGeaendert();
        return;
      }
    }
    setOk(t("abo.dauert_laenger"));
  }

  async function abschliessen(plan: KaufPlan) {
    setMeldung(null);
    setOk(null);
    setLaeuft(true);
    try {
      const k = await kaeufer();
      if (!k) throw new Error(t("abo.konto_noetig"));
      await kaufen(plan, k, nachKauf);
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  // Kündigungsbutton: izravno na Paddleov obrazac otkaza (bez traženja po portalu)
  // Sprint 32 (N4, odluka Kresimira 24. 11. 2026): Paddle u novoj kartici – igra ostaje otvorena; prozor se otvara odmah
  // (prije čekanja na poveznicu, inače ga preglednik blokira), a Abo se osvježi kad se igrač vrati
  async function portal(was: "kuendigen" | "verwalten" | "uebersicht") {
    setMeldung(null);
    setLaeuft(true);
    const w = window.open("about:blank", "_blank");
    try {
      const l = await aboVerwalten();
      const url = (was === "kuendigen" ? l.kuendigen : was === "verwalten" ? l.zahlungsart : null) ?? l.uebersicht;
      if (w) w.location.href = url;
      else window.location.href = url;
      const zurueck = () => {
        if (document.visibilityState !== "visible") return;
        document.removeEventListener("visibilitychange", zurueck);
        laden();
      };
      document.addEventListener("visibilitychange", zurueck);
    } catch (e) {
      w?.close();
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  async function probe() {
    setMeldung(null);
    setLaeuft(true);
    try {
      const s = await probeStarten();
      setSt(s);
      setProbeWahl(false);
      setOk(t("abo.probe_laeuft", { bis: datum(s.probe?.bis) }));
      aboGeaendert();
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  const kaufKnoepfe = (
    <>
      <div className="zeile abo-preise">
        <button className="knopf haupt" disabled={laeuft || !KAUF_BEREIT} onClick={() => abschliessen("monat")}>
          {t("abo.pro_monat", { preis: ABO_PREISE.monat })}
        </button>
        <button className="knopf haupt" disabled={laeuft || !KAUF_BEREIT} onClick={() => abschliessen("jahr")}>
          {t("abo.pro_jahr", { preis: ABO_PREISE.jahr })}
        </button>
      </div>
      <p className="leise klein">
        {t("abo.bezahlung_hinweis")}
        {" "}{!KAUF_BEREIT && t("abo.kauf_eingerichtet")}
      </p>
      {/* Sprint 104: Family – 4 računa, 2 × Solo, bez probe */}
      <p className="familie-angebot">
        <b>{t("familie.angebot")}</b> {t("familie.angebot_text")}
      </p>
      <div className="zeile abo-preise">
        <button className="knopf haupt" disabled={laeuft || !FAMILIE_BEREIT} onClick={() => abschliessen("familie_monat")}>
          {nbsp(t("familie.pro_monat", { preis: FAMILIE_PREISE.monat }))}
        </button>
        <button className="knopf haupt" disabled={laeuft || !FAMILIE_BEREIT} onClick={() => abschliessen("familie_jahr")}>
          {nbsp(t("familie.pro_jahr", { preis: FAMILIE_PREISE.jahr }))}
        </button>
      </div>
      {!FAMILIE_BEREIT && <p className="leise klein">{t("abo.kauf_eingerichtet")}</p>}
    </>
  );

  const gekuendigt = aboAktiv && !!abo?.gekuendigt_zum;
  const eigenes = aboAktiv && abo?.quelle === "abo";
  // Sprint 104: platitelj obitelji plaća Family (2 × Solo); član obitelji ima Abo preko obitelji (st.abo je samo vlastita pretplata)
  const preise = st.familie?.ja_platitelj ? FAMILIE_PREISE : ABO_PREISE;
  const plan = abo?.quelle === "abo" ? (abo.plan === "jahr" ? t("abo.plan_jahr", { preis: preise.jahr }) : abo.plan === "monat" ? t("abo.plan_monat", { preis: preise.monat }) : "") : t("abo.plan_test");
  const ueberFamilie = !aboAktiv && !!st.familie?.aktiv;
  return (
    <div className="kasten konto-box abo" id="fg-abo">
      {mitTitel ? null : null}
      <p className="abo-status">
        {aboAktiv && abo ? (
          gekuendigt ? (
            <>
              {tx("abo.gekuendigt", { bis: <b key="b">{t("abo.abo_bis", { datum: datum(abo.gekuendigt_zum) })}</b> })}
            </>
          ) : (
            <>
              <b>{t("abo.aktiv")}</b>
              {plan}
            </>
          )
        ) : ueberFamilie ? (
          <b>{t("abo.aktiv")}</b>
        ) : probeAktiv && st.probe ? (
          <>
            {tx("abo.probe_bis", { probe: <b key="p">{t("abo.probe")}</b>, datum: datum(st.probe.bis) })}
          </>
        ) : abo && !abo.aktiv ? (
          <>
            {tx("abo.abgelaufen", { kein: <b key="k">{t("abo.kein_abo")}</b>, datum: datum(abo.bis) })}
          </>
        ) : (
          <b>{t("abo.kein_abo")}</b>
        )}
      </p>
      {aboAktiv && abo?.status === "grace" && <p className="leise klein">{t("abo.grace")}</p>}
      {eigenes ? (
        gekuendigt ? (
          // Sprint 32 (N2): otkaz se može poništiti u Paddle portalu
          <button className="knopf gruen" disabled={laeuft} onClick={() => portal("uebersicht")}>
            {t("abo.doch_behalten")}
          </button>
        ) : (
          <button className="knopf gruen" disabled={laeuft} onClick={() => portal("kuendigen")}>
            {t("abo.kuendigen")}
          </button>
        )
      ) : aboAktiv || ueberFamilie ? null : (
        // 73-07: gostu je prvo prijava (gore) – „Abo“ samo kao sporedna poveznica, ne velik zeleni gumb
        <button className={anonym || !st.angemeldet ? "link-knopf abo-link" : "knopf gruen"} aria-expanded={kauf} onClick={() => setKauf(!kauf)}>
          {t("abo.abo")}
        </button>
      )}
      {!aboAktiv && !ueberFamilie && kauf && (
        <>
          <p className="leise klein">{t("abo.mit_dem_abo")}</p>
          {anonym || !st.angemeldet ? (
            <p className="leise klein">
              {t("abo.konto_oben")}
            </p>
          ) : (
            kaufKnoepfe
          )}
        </>
      )}
      {abo?.quelle === "abo" && (
        <button className="knopf" disabled={laeuft} onClick={() => portal("verwalten")}>
          {t("abo.zahlung_rechnungen")}
        </button>
      )}
      <FamilieTeil
        st={st}
        angemeldet={!anonym && st.angemeldet}
        neu={() => {
          laden();
          aboGeaendert();
        }}
      />
      {ok && <p className="ok">{ok}</p>}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}

