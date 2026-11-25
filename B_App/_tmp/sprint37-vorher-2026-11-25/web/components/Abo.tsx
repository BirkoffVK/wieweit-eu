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

const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
const datum = (iso: string | null | undefined) =>
  iso ? new Intl.DateTimeFormat("de-DE", { timeZone: "Europe/Berlin", day: "numeric", month: "long", year: "numeric" }).format(new Date(iso)) : "";
// preostali dani po kalendaru (Europe/Berlin), ne po satima – inače sat koji malo kasni daje „15“ umjesto 14
const berlinTag = (ms: number) => {
  const d = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Berlin" }).format(new Date(ms)); // JJJJ-MM-DD
  return Date.parse(`${d}T12:00:00Z`) / 86400000;
};
const tageBis = (iso: string | null | undefined) => (iso ? Math.max(0, Math.round(berlinTag(Date.parse(iso)) - berlinTag(Date.now()))) : 0);
const regioName = (id: string | null | undefined) => {
  const s = SPIELE.find((x) => x.id === id);
  return s ? `Regio ${s.kurz || s.name}` : id ?? "";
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
    setOk("Danke! Die Zahlung ist angekommen – dein Abo wird freigeschaltet …");
    for (let i = 0; i < 20; i++) {
      await new Promise((r) => setTimeout(r, 2000));
      const s = await meinStatus().catch(() => null);
      if (s?.abo?.aktiv) {
        setSt(s);
        setOk("Dein Abo ist aktiv. Gute Fahrt!");
        aboGeaendert();
        return;
      }
    }
    setOk("Die Zahlung ist angekommen. Die Freischaltung dauert gerade etwas länger – schau in ein paar Minuten noch einmal hier vorbei.");
  }

  async function abschliessen(plan: "monat" | "jahr") {
    setMeldung(null);
    setOk(null);
    setLaeuft(true);
    try {
      const k = await kaeufer();
      if (!k) throw new Error("Für das Abo brauchst du ein Konto mit E-Mail – melde dich oben unter „Anmelden“ an.");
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
      setOk(`Deine Probe läuft bis ${datum(s.probe?.bis)}. Viel Spaß mit ${regioName(regio)}!`);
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
          {ABO_PREISE.monat} / Monat
        </button>
        <button className="knopf haupt" disabled={laeuft || !KAUF_BEREIT} onClick={() => abschliessen("jahr")}>
          {ABO_PREISE.jahr} / Jahr
        </button>
      </div>
      <p className="leise klein">
        Verlängert sich automatisch, jederzeit mit einem Klick kündbar. Bezahlung über Paddle (Karte, PayPal, Apple Pay, Google Pay); in der
        Schweiz in CHF. {!KAUF_BEREIT && "Der Kauf wird gerade eingerichtet."}
      </p>
    </>
  );

  const gekuendigt = aboAktiv && !!abo?.gekuendigt_zum;
  const eigenes = aboAktiv && abo?.quelle === "abo";
  const plan = abo?.quelle === "abo" ? (abo.plan === "jahr" ? ` · Jahresabo ${ABO_PREISE.jahr}` : abo.plan === "monat" ? ` · Monatsabo ${ABO_PREISE.monat}` : "") : " · Test";
  return (
    <div className="konto-box abo" id="fg-abo">
      {mitTitel ? null : null}
      <p className="abo-status">
        {aboAktiv && abo ? (
          gekuendigt ? (
            <>
              <b>Abo bis {datum(abo.gekuendigt_zum)}</b> · gekündigt
            </>
          ) : (
            <>
              <b>✅ Abo aktiv</b>
              {plan}
            </>
          )
        ) : probeAktiv && st.probe ? (
          <>
            <b>🎟️ Probe</b> bis {datum(st.probe.bis)}
          </>
        ) : abo && !abo.aktiv ? (
          <>
            <b>Kein Abo</b> · abgelaufen am {datum(abo.bis)}
          </>
        ) : (
          <b>Kein Abo</b>
        )}
      </p>
      {aboAktiv && abo?.status === "grace" && <p className="leise klein">Zahlung wird geprüft – dein Abo bleibt solange offen.</p>}
      {eigenes ? (
        gekuendigt ? (
          // Sprint 32 (N2): otkaz se može poništiti u Paddle portalu
          <button className="knopf gruen" disabled={laeuft} onClick={() => portal("uebersicht")}>
            Doch behalten
          </button>
        ) : (
          <button className="knopf gruen" disabled={laeuft} onClick={() => portal("kuendigen")}>
            Abo kündigen
          </button>
        )
      ) : aboAktiv ? null : (
        <button className="knopf gruen" aria-expanded={kauf} onClick={() => setKauf(!kauf)}>
          Abo
        </button>
      )}
      {!aboAktiv && kauf && (
        <>
          <p className="leise klein">Mit dem Abo: dein ganzes Fahrtenbuch mit allen Details und mehr Freundesligen.</p>
          {anonym || !st.angemeldet ? (
            <p className="leise klein">
              Dafür brauchst du ein Konto mit E-Mail – oben anmelden.
            </p>
          ) : (
            kaufKnoepfe
          )}
        </>
      )}
      {abo?.quelle === "abo" && (
        <button className="knopf" disabled={laeuft} onClick={() => portal("verwalten")}>
          Zahlung &amp; Rechnungen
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
        Trage zuerst deine Heimat ein – deine Heimat-Liga gibt es mit dem Abo, für die Probe wählst du eine andere Regio-Liga.{" "}
        <button className="link-knopf" onClick={() => fahrgastOeffnen("heimat")}>
          Heimat eintragen
        </button>{" "}
        <button className="knopf klein" onClick={abbrechen}>
          Zurück
        </button>
      </p>
    );
  return (
    <div className="probe-wahl">
      <p className="leise klein">
        14 Tage, ohne Zahlungsdaten, einmal pro Konto. Wähle eine Regio-Liga
        {st.heimat_regio ? ` – ${regioName(st.heimat_regio)} (deine Heimat) gibt es mit dem Abo` : ""}:
      </p>
      <ul className="spiele-liste">
        {REGIO_SPIELE.map((s) => (
          <li key={s.id}>
            {s.id === st.heimat_regio ? (
              <span className="leise">
                Regio {s.kurz} · 🏠 mit Abo
              </span>
            ) : (
              <button className="knopf klein" disabled={laeuft} onClick={() => waehlen(s.id)}>
                Regio {s.kurz}
              </button>
            )}
          </li>
        ))}
      </ul>
      <button className="knopf klein" onClick={abbrechen}>
        Abbrechen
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
            Heute: <b>{tag.stationen.map((id) => ST[id]?.name ?? id).join(" · ")}</b>
          </p>
        )}
        {geschlossen ? (
          <p>
            Heute geschlossen. Offen ist die Liga an Tagen, an denen das Bundesliga-Dreieck durch die Region führt
            {wieder ? ` – wieder ${wieder === "morgen" ? "morgen" : `am ${wieder}`}.` : "."}
          </p>
        ) : (
          <p>Kostenlos mit Konto · {D.regeln.fragen_pro_tag ?? 6} Fragen aus der Region.</p>
        )}
        {angemeldet && !geschlossen && <p className="leise">Lade die Seite neu, falls die Liga noch gesperrt ist.</p>}
        <div className="zeile">
          {geschlossen ? null : !angemeldet ? (
            <button className="knopf haupt" onClick={() => fahrgastOeffnen("konto")}>
              Anmelden und mitspielen
            </button>
          ) : (
            <button className="knopf haupt" onClick={() => window.location.reload()}>
              Neu laden
            </button>
          )}
          <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: "de" }))}>
            Zur Bundesliga
          </button>
        </div>
      </section>
      <Fuss />
    </main>
  );
}
