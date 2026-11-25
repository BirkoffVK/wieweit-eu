"use client";
// Sprint 06b – Wie weit? Abo i proba (odluke Kresimira 20. 11. 2026, A_Doku/AC_Sprint/06_Sprint…, odjeljak 06b):
// - Abo 3,99 €/mj ili 29,99 €/god preko Paddlea; prije kupnje prijava e-poštom; otkaz jednim klikom
// - proba 14 dana bez kartice, jednom po računu: 1 Regio liga po izboru, ali ne domaća (Heimat)
// - bez lažne hitnosti; kupnja usred probe: igra iskreno kaže da proba završava
// Ovdje je samo prikaz – prava provjeravaju baza (mein_status, recht) i Edge funkcije.
import { useCallback, useEffect, useState } from "react";
import { ABO_EVENT, ABO_PREISE, KAUF_BEREIT, kaufen } from "@/lib/abo";
import { D, SPIELE, SPIEL_ID, ST } from "@/lib/spieldaten";
import { fahrgastOeffnen } from "./Konto";
import { LIGA_EVENT, ligaInfo, regioWiederOffen } from "@/lib/liga";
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
const regioName = (id: string | null | undefined) => {
  const s = SPIELE.find((x) => x.id === id);
  return s ? t("liga.regio_name", { kurz: s.kurz || s.name }) : id ?? "";
};
const REGIO_SPIELE = SPIELE.filter((s) => s.art === "regio");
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

  async function abschliessen(plan: "monat" | "jahr") {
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

  async function probe(regio: string) {
    setMeldung(null);
    setLaeuft(true);
    try {
      const s = await probeStarten(regio);
      setSt(s);
      setProbeWahl(false);
      setOk(t("abo.probe_laeuft", { bis: datum(s.probe?.bis), liga: regioName(regio) }));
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
    </>
  );

  const gekuendigt = aboAktiv && !!abo?.gekuendigt_zum;
  const eigenes = aboAktiv && abo?.quelle === "abo";
  const plan = abo?.quelle === "abo" ? (abo.plan === "jahr" ? t("abo.plan_jahr", { preis: ABO_PREISE.jahr }) : abo.plan === "monat" ? t("abo.plan_monat", { preis: ABO_PREISE.monat }) : "") : t("abo.plan_test");
  return (
    <div className="konto-box abo" id="fg-abo">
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
      ) : aboAktiv ? null : (
        <button className="knopf gruen" aria-expanded={kauf} onClick={() => setKauf(!kauf)}>
          {t("abo.abo")}
        </button>
      )}
      {!aboAktiv && kauf && (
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
      {ok && <p className="ok">{ok}</p>}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}

// eslint-disable-next-line @typescript-eslint/no-unused-vars
function ProbeWahl({
  st,
  laeuft,
  waehlen,
  abbrechen,
}: {
  st: AboStatus;
  laeuft: boolean;
  waehlen: (regio: string) => void;
  abbrechen: () => void;
}) {
  if (!st.heimat)
    return (
      <p className="leise klein">
        {t("abo.probe_heimat_zuerst")}{" "}
        <button className="link-knopf" onClick={() => fahrgastOeffnen("heimat")}>
          {t("abo.heimat_eintragen")}
        </button>{" "}
        <button className="knopf klein" onClick={abbrechen}>
          {t("allgemein.zurueck")}
        </button>
      </p>
    );
  return (
    <div className="probe-wahl">
      <p className="leise klein">
        {t("abo.probe_waehle")}
        {st.heimat_regio ? t("abo.probe_heimat_mit_abo", { liga: regioName(st.heimat_regio) }) : ""}:
      </p>
      <ul className="spiele-liste">
        {REGIO_SPIELE.map((s) => (
          <li key={s.id}>
            {s.id === st.heimat_regio ? (
              <span className="leise">
                {t("abo.regio_heimat_mit_abo", { kurz: s.kurz })}
              </span>
            ) : (
              <button className="knopf klein" disabled={laeuft} onClick={() => waehlen(s.id)}>
                {t("liga.regio_name", { kurz: s.kurz })}
              </button>
            )}
          </li>
        ))}
      </ul>
      <button className="knopf klein" onClick={abbrechen}>
        {t("allgemein.abbrechen")}
      </button>
    </div>
  );
}

// Regio igra bez prava: umjesto igre kratka stranica (server ionako odbija vožnju – 403)
// Odluka Kresimira 23. 11. 2026: Regio lige su BESPLATNE uz prijavu (e-pošta) – „ako smo besplatni, onda smo besplatni“.
// Gost vidi poziv na prijavu; prijavljeni ovdje ne dolazi (recht 'spiel' = prijavljen). Abo/proba ostaju za fazu pretplate.
export function RegioSperre({ status, nav, geschlossen = false }: { status: AboStatus | null; nav: React.ReactNode; geschlossen?: boolean }) {
  const name = regioName(SPIEL_ID);
  // Test 24. 11. 2026 (odluka Kresimira): liga je otvorena samo na dan kad trokut Bundeslige prolazi kroz regiju
  const wieder = geschlossen ? regioWiederOffen(ligaInfo(SPIEL_ID)) : null;
  const angemeldet = !!status?.angemeldet;
  // Sprint 31 (F4, odluka Kresimira 24. 11. 2026): gost vidi današnji trokut i kartu regije kao mamac
  const tag = D.tage[heutigerTag() - 1];
  return (
    <main className="seite">
      <Kopf nav={nav} />
      {tag && (
        <div className="karte-rahmen">
          <Karte netz={D.netz} felder={D.felder} zustand={{}} pfad={null} kamera="ganz" vonIds={tag.stationen} />
        </div>
      )}
      <section className="karte-text">
        <h1 className="ansicht-titel">{name}</h1>
        {tag && !geschlossen && (
          <p>
            {tx("regio.heute", { stationen: <b key="s">{tag.stationen.map((id) => ST[id]?.name ?? id).join(" · ")}</b> })}
          </p>
        )}
        {geschlossen ? (
          <p>
            {t("regio.geschlossen")}
            {wieder ? (wieder === "morgen" ? t("regio.wieder_morgen") : t("regio.wieder_am", { datum: wieder })) : "."}
          </p>
        ) : (
          <p>{t("regio.kostenlos", { n: D.regeln.fragen_pro_tag ?? 6 })}</p>
        )}
        {angemeldet && !geschlossen && <p className="leise">{t("regio.neu_laden_hinweis")}</p>}
        <div className="zeile">
          {geschlossen ? null : !angemeldet ? (
            <button className="knopf haupt" onClick={() => fahrgastOeffnen("konto")}>
              {t("regio.anmelden_mitspielen")}
            </button>
          ) : (
            <button className="knopf haupt" onClick={() => window.location.reload()}>
              {t("fehler.neu_laden")}
            </button>
          )}
          <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: "de" }))}>
            {t("spiel.zur_bundesliga")}
          </button>
        </div>
      </section>
      <Fuss />
    </main>
  );
}
