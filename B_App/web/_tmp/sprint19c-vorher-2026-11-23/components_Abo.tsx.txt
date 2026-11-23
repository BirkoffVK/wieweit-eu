"use client";
// Sprint 06b – Wie weit? Abo i proba (odluke Kresimira 20. 11. 2026, A_Doku/AC_Sprint/06_Sprint…, odjeljak 06b):
// - Abo 3,99 €/mj ili 29,99 €/god preko Paddlea; prije kupnje prijava e-poštom; otkaz jednim klikom
// - proba 14 dana bez kartice, jednom po računu: 1 Regio liga po izboru, ali ne domaća (Heimat)
// - bez lažne hitnosti; kupnja usred probe: igra iskreno kaže da proba završava
// Ovdje je samo prikaz – prava provjeravaju baza (mein_status, recht) i Edge funkcije.
import { useCallback, useEffect, useState } from "react";
import { ABO_EVENT, ABO_PREISE, KAUF_BEREIT, kaufen } from "@/lib/abo";
import { D, SPIELE, SPIEL_ID } from "@/lib/spieldaten";
import { fahrgastOeffnen } from "./Konto";
import { LIGA_EVENT } from "@/lib/liga";
import { Fuss, Kopf } from "./Teile";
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

export function AboTeil({ anonym }: { anonym: boolean }) {
  const [st, setSt] = useState<AboStatus | null | undefined>(undefined);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [probeWahl, setProbeWahl] = useState(false);

  const laden = useCallback(() => meinStatus().then(setSt).catch(() => setSt(null)), []);
  useEffect(() => {
    laden();
  }, [laden, anonym]);

  if (st === undefined) return <p className="leise">Lädt …</p>;
  if (st === null) return <p className="leise">Das Abo kommt bald.</p>;

  const abo = st.abo;
  const aboAktiv = !!abo?.aktiv;
  const probeAktiv = !!st.probe?.aktiv && !aboAktiv;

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
  async function portal(was: "kuendigen" | "verwalten") {
    setMeldung(null);
    setLaeuft(true);
    try {
      const l = await aboVerwalten();
      window.location.href = (was === "kuendigen" ? l.kuendigen : l.zahlungsart) ?? l.uebersicht;
    } catch (e) {
      setMeldung(text(e));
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

  return (
    <div className="abo">
      {aboAktiv && abo ? (
        <>
          <p>
            <b>✅ Abo aktiv</b>
            {abo.quelle === "abo" ? (abo.plan === "jahr" ? ` · Jahresabo ${ABO_PREISE.jahr}` : abo.plan === "monat" ? ` · Monatsabo ${ABO_PREISE.monat}` : "") : " · Test"}
          </p>
          {abo.status === "grace" && <p className="leise klein">Zahlung wird geprüft – dein Abo bleibt solange offen.</p>}
          {abo.gekuendigt_zum ? (
            <p className="leise klein">Gekündigt zum {datum(abo.gekuendigt_zum)} – bis dahin bleibt alles offen. Deine Daten bleiben gespeichert.</p>
          ) : (
            abo.quelle === "abo" && <p className="leise klein">Alle Regio-Ligen und dein ganzes Fahrtenbuch sind offen.</p>
          )}
          {abo.quelle === "abo" && (
            <div className="zeile">
              {!abo.gekuendigt_zum && (
                <button className="knopf" disabled={laeuft} onClick={() => portal("kuendigen")}>
                  Abo kündigen
                </button>
              )}
              <button className="knopf" disabled={laeuft} onClick={() => portal("verwalten")}>
                Zahlung &amp; Rechnungen
              </button>
            </div>
          )}
        </>
      ) : (
        <>
          {probeAktiv && st.probe ? (
            <p>
              <b>🎟️ Probe bis {datum(st.probe.bis)}</b> · {regioName(st.probe.regio)}
              <br />
              <span className="leise klein">Dein Fahrtenbuch ist in der Probe ganz offen. Danach spielst du die Bundesliga wie bisher kostenlos weiter – es wird nichts abgebucht.</span>
            </p>
          ) : abo && !abo.aktiv ? (
            <p className="leise">Dein Abo ist am {datum(abo.bis)} abgelaufen. Deine Fahrten sind weiter gespeichert.</p>
          ) : (
            <p className="leise">
              Mit dem Abo: alle Regio-Ligen, dein ganzes Fahrtenbuch mit allen Details, mehr Freundesligen und ihre ganze Geschichte. Die Bundesliga
              bleibt kostenlos.
            </p>
          )}

          {anonym || !st.angemeldet ? (
            <p className="leise klein">
              Für Probe und Abo brauchst du ein Konto mit E-Mail.{" "}
              <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
                Jetzt anmelden
              </button>
            </p>
          ) : (
            <>
              {st.probe_moeglich && !probeWahl && (
                <button className="knopf" disabled={laeuft} onClick={() => setProbeWahl(true)}>
                  🎟️ 14 Tage gratis testen
                </button>
              )}
              {st.probe_moeglich && probeWahl && (
                <ProbeWahl st={st} laeuft={laeuft} waehlen={probe} abbrechen={() => setProbeWahl(false)} />
              )}
              {probeAktiv && (
                <p className="leise klein">
                  Du hast noch {tageBis(st.probe?.bis)} Probetage – du kannst auch später abschließen. Wenn du jetzt abschließt, endet die Probe und das Abo
                  beginnt sofort.
                </p>
              )}
              {kaufKnoepfe}
            </>
          )}
        </>
      )}
      {ok && <p className="ok">{ok}</p>}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}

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
// Sprint 15 (F, 20. 11. 2026): cijena (lib/abo.ts), proba za gosta i glavni gumb prema stanju:
// gost → Anmelden (Fahrgast · Konto); prijavljen s mogućom probom → 14 Tage gratis testen; inače → Zum Abo (Fahrgast · Abo)
export function RegioSperre({ status, nav }: { status: AboStatus | null; nav: React.ReactNode }) {
  const name = regioName(SPIEL_ID);
  const angemeldet = !!status?.angemeldet;
  const probe = angemeldet && !!status?.probe_moeglich && status?.heimat_regio !== SPIEL_ID;
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
    <section className="karte-text">
      <h2 className="ansicht-titel">{name}</h2>
      <p>
        Die Regio-Ligen gibt es mit dem Abo: {nbsp(ABO_PREISE.monat)} im Monat oder {nbsp(ABO_PREISE.jahr)} im Jahr, jederzeit mit einem Klick kündbar. Jeden
        Tag {D.regeln.fragen_pro_tag ?? 6} Fragen aus der Region, eigene Bahnhöfe und Karte.
      </p>
      {!angemeldet && <p className="leise">Du kannst eine Regio-Liga 14 Tage gratis testen – dafür brauchst du ein Konto mit E-Mail.</p>}
      {probe && <p className="leise">Du kannst {name} auch 14 Tage gratis testen – ohne Zahlungsdaten.</p>}
      {status?.heimat_regio === SPIEL_ID && <p className="leise">Das ist deine Heimat-Liga – sie gehört zum Abo.</p>}
      {status?.probe?.aktiv && status.probe.regio !== SPIEL_ID && (
        <p className="leise">Deine Probe gilt für {regioName(status.probe.regio)}.</p>
      )}
      <div className="zeile">
        {!angemeldet ? (
          <button className="knopf haupt" onClick={() => fahrgastOeffnen("konto")}>
            Anmelden
          </button>
        ) : probe ? (
          <button className="knopf haupt" onClick={() => fahrgastOeffnen("abo")}>
            🎟️ 14 Tage gratis testen
          </button>
        ) : (
          <button className="knopf haupt" onClick={() => fahrgastOeffnen("abo")}>
            Zum Abo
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
