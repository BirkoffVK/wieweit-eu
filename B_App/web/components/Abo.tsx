"use client";
// Sprint 06b – Wie weit? Abo i proba (odluke Kresimira 20. 11. 2026, A_Doku/AC_Sprint/06_Sprint…, odjeljak 06b):
// - Abo mjesečno ili godišnje preko Paddlea (cijena po zemlji, usePreise); prije kupnje prijava e-poštom; otkaz jednim klikom
// - proba bez kartice, jednom po računu – Sprint 37-05 (odluka Kresimira 26. 11. 2026): 7 dana, bez Paddlea;
//   pokazuje preglede kao Abo, inače obični Konto (granice liga i karte bez Aboa)
// - bez lažne hitnosti; kupnja usred probe: igra iskreno kaže da proba završava
// Ovdje je samo prikaz – prava provjeravaju baza (mein_status, recht) i Edge funkcije.
import { useCallback, useEffect, useState } from "react";
import { ABO_EVENT, ABO_WACHE_EVENT, FAMILIE_BEREIT, KAUF_BEREIT, kaufen, type KaufPlan } from "@/lib/abo";
import { FamilieTeil } from "./Familie";
import { usePreise } from "./usePreise";
import { D, SPIELE, SPIEL_ID, ST } from "@/lib/spieldaten";
import { fahrgastOeffnen } from "./Konto";
import { LIGA_EVENT, ligaInfo } from "@/lib/liga";
import { AboRecht, Fuss, Kopf } from "./Teile";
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

// Kündigungsbutton: izravno na Paddleov obrazac otkaza (bez traženja po portalu)
// Sprint 32 (N4, odluka Kresimira 24. 11. 2026): Paddle u novoj kartici – igra ostaje otvorena; prozor se otvara odmah
// (prije čekanja na poveznicu, inače ga preglednik blokira), a Abo se osvježi kad se igrač vrati. 105-09: i kod brisanja računa
export async function paddlePortal(was: "kuendigen" | "verwalten" | "uebersicht", danach: () => void): Promise<void> {
  const w = window.open("about:blank", "_blank");
  try {
    const l = await aboVerwalten();
    const url = (was === "kuendigen" ? l.kuendigen : was === "verwalten" ? l.zahlungsart : null) ?? l.uebersicht;
    if (w) w.location.href = url;
    else window.location.href = url;
    const zurueck = () => {
      if (document.visibilityState !== "visible") return;
      document.removeEventListener("visibilitychange", zurueck);
      danach();
    };
    document.addEventListener("visibilitychange", zurueck);
  } catch (e) {
    w?.close();
    throw e;
  }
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
    // 105-11: promjena izvan ovog ekrana (otkaz obrascem, povrat, istek); bez veze ostaje zadnje stanje
    const neu = () => void meinStatus().then((s) => s && setSt(s)).catch(() => {});
    window.addEventListener(ABO_EVENT, neu);
    return () => window.removeEventListener(ABO_EVENT, neu);
  }, [laden, anonym]);
  // 105-11: samo tko ima pretplatu može je otkazati – tek tada igra neko vrijeme pazi na promjenu
  const hatAbo = !!st?.abo?.aktiv;
  useEffect(() => {
    if (hatAbo) window.dispatchEvent(new CustomEvent(ABO_WACHE_EVENT));
  }, [hatAbo]);
  // Sprint 104-07: Paddle se pita tek kad je ponuda otvorena ili kad igrač već ima Abo preko Paddlea
  const preise = usePreise(kauf || (!!st?.abo?.aktiv && st.abo.quelle === "abo"));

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

  async function portal(was: "kuendigen" | "verwalten" | "uebersicht") {
    setMeldung(null);
    setLaeuft(true);
    try {
      window.dispatchEvent(new CustomEvent(ABO_WACHE_EVENT));
      await paddlePortal(was, laden);
    } catch (e) {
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
        <button className="knopf haupt" disabled={laeuft || !preise.bereit("monat")} onClick={() => abschliessen("monat")}>
          {nbsp(t("abo.pro_monat", { preis: preise.preis("monat") }))}
        </button>
        <button className="knopf haupt" disabled={laeuft || !preise.bereit("jahr")} onClick={() => abschliessen("jahr")}>
          {nbsp(t("abo.pro_jahr", { preis: preise.preis("jahr") }))}
        </button>
      </div>
      <p className="leise klein">
        {t("abo.bezahlung_hinweis")}
        {" "}{t("abo.vierzehn")}
        {" "}{!KAUF_BEREIT && t("abo.kauf_eingerichtet")}
      </p>
      {/* Sprint 104: Family – 4 računa, 2 × Solo, bez probe */}
      <p className="familie-angebot">
        <b>{t("familie.angebot")}</b> {t("familie.angebot_text")}
      </p>
      <div className="zeile abo-preise">
        <button className="knopf haupt" disabled={laeuft || !preise.bereit("familie_monat")} onClick={() => abschliessen("familie_monat")}>
          {nbsp(t("familie.pro_monat", { preis: preise.preis("familie_monat") }))}
        </button>
        <button className="knopf haupt" disabled={laeuft || !preise.bereit("familie_jahr")} onClick={() => abschliessen("familie_jahr")}>
          {nbsp(t("familie.pro_jahr", { preis: preise.preis("familie_jahr") }))}
        </button>
      </div>
      {!FAMILIE_BEREIT && <p className="leise klein">{t("abo.kauf_eingerichtet")}</p>}
      {preise.fehler && <p className="meldung">{preise.fehler}</p>}
      <AboRecht />
    </>
  );

  const gekuendigt = aboAktiv && !!abo?.gekuendigt_zum;
  const eigenes = aboAktiv && abo?.quelle === "abo";
  // Sprint 104: platitelj obitelji plaća Family (2 × Solo); član obitelji ima Abo preko obitelji (st.abo je samo vlastita pretplata)
  // bez odgovora Paddlea samo naziv plana, bez cijene
  const planPreis = (art: "monat" | "jahr") => {
    const a = st.familie?.ja_platitelj ? (`familie_${art}` as const) : art;
    return preise.bereit(a) ? preise.preis(a) : "";
  };
  const plan = abo?.quelle === "abo" ? (abo.plan === "jahr" ? t("abo.plan_jahr", { preis: planPreis("jahr") }) : abo.plan === "monat" ? t("abo.plan_monat", { preis: planPreis("monat") }) : "") : t("abo.plan_test");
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
        ) : abo?.status === "refunded" ? (
          <b>{t("abo.erstattet", { datum: datum(abo.bis) })}</b>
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
          {st.umfang && (
            <p className="leise klein">{t("abo.umfang", { n: st.umfang.fahrscheine, g: st.umfang.gruppe, l: st.umfang.ligen })}</p>
          )}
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
      {/* 105-10: odustanak u prvih 14 dana – naš obrazac bez prijave (nova kartica, igra ostaje otvorena) */}
      {eigenes && !!abo?.widerruf_bis && Date.parse(abo.widerruf_bis) > Date.now() && (
        <>
          <a className="knopf" href="/withdraw/" target="_blank" rel="noopener">
            {t("abo.widerrufen")}
          </a>
          <p className="leise klein">{t("abo.widerrufen_hinweis", { datum: datum(abo.widerruf_bis) })}</p>
        </>
      )}
      {eigenes && <AboRecht />}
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

