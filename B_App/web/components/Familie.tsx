"use client";
// Sprint 104 (odluke Kresimira 28. 11. i 23. 12. 2026): Family Abo – do 4 računa, 2 × Solo, bez probe. Svatko svoje (Fahrscheini, napredak,
// lige, karte) – obitelj je samo popust. Jedan plaća i poziva ostale (kod / poveznica ?familie=KOD); igrač u najviše jednoj obitelji.
// Platitelj otkaže → svim članovima obavijest, bilo koji član može preuzeti plaćanje (Paddle s custom_data.familie_id); nitko ne preuzme →
// nakon plaćenog razdoblja svi na besplatno. Prava daje baza (rechte_aktiv: pretplata platitelja vrijedi i za članove) – ovdje samo prikaz.
import { useCallback, useEffect, useState } from "react";
import { ABO_EVENT, FAMILIE_BEREIT, kaufen } from "@/lib/abo";
import {
  SERVER_AKTIV,
  familieBeitreten,
  familieEinladungInfo,
  familieEntfernen,
  familieKodNeu,
  familieLink,
  familieMoja,
  familieVerlassen,
  kaeufer,
  type AboStatus,
  type Familie,
  type FamilieEinladung,
} from "@/lib/server";
import { mitSprache, teilenMeldung, teilenOderKopieren } from "@/lib/teilen";
import { fmtDatum, t } from "@/lib/texte";
import { Ab16 } from "./Bedingungen";
import { fahrgastOeffnen } from "./Konto";
import { AboRecht } from "./Teile";
import { usePreise } from "./usePreise";

export const FAMILIE_KOD = "wieweit:familie_kod"; // pozivni kod iz poveznice dok igrač ne pristupi (sessionStorage)
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
const datum = (iso: string | null | undefined) => (iso ? fmtDatum(iso, { day: "numeric", month: "long", year: "numeric" }) : "");
const nbsp = (s: string) => s.replace(/ /g, " ");

/** Pozivni kod iz poveznice (…/?familie=KOD) – Spiel.tsx ga spremi i otvara Fahrgast. */
export function familieKodMerken(kod: string) {
  try {
    sessionStorage.setItem(FAMILIE_KOD, kod);
  } catch {}
}
function kodLesen(): string | null {
  try {
    return sessionStorage.getItem(FAMILIE_KOD);
  } catch {
    return null;
  }
}
function kodVergessen() {
  try {
    sessionStorage.removeItem(FAMILIE_KOD);
  } catch {}
}

/** Dio stranice Abo (Fahrgast): pozivnica, članovi, poziv, izlazak, preuzimanje plaćanja. */
export function FamilieTeil({ st, angemeldet, neu }: { st: AboStatus; angemeldet: boolean; neu: () => void }) {
  const fam = st.familie ?? null;
  const [kod, setKod] = useState<string | null>(null);
  const [einladung, setEinladung] = useState<FamilieEinladung | null>(null);
  const [frage, setFrage] = useState<{ was: "verlassen" } | { was: "entfernen"; nr: number; name: string } | null>(null);
  const [ab16, setAb16] = useState(false); // 105-06: i pri pozivu u obitelj
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);

  // ponuda za preuzimanje plaćanja: platitelj je otkazao ili je pretplata istekla
  const preise = usePreise(!!fam && (!fam.aktiv || (!!fam.gekuendigt_zum && !fam.ja_platitelj)));

  useEffect(() => {
    const k = kodLesen();
    if (!k) return;
    setKod(k);
    familieEinladungInfo(k)
      .then(setEinladung)
      .catch((e) => setMeldung(text(e)));
  }, []);

  async function tun(f: () => Promise<unknown>, gotovo?: string) {
    setLaeuft(true);
    setMeldung(null);
    setOk(null);
    try {
      await f();
      if (gotovo) setOk(gotovo);
      neu();
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
      setFrage(null);
    }
  }

  async function uebernehmen(plan: "familie_monat" | "familie_jahr") {
    if (!fam) return;
    await tun(async () => {
      const k = await kaeufer();
      if (!k) throw new Error(t("abo.konto_noetig"));
      await kaufen(plan, k, neu, fam.id);
    });
  }

  async function einladen() {
    if (!fam?.kod) return;
    const r = await teilenOderKopieren({ title: t("familie.teilen_titel"), text: t("familie.teilen_text"), url: mitSprache(familieLink(fam.kod)) });
    setOk(teilenMeldung(r));
  }

  // pozivnica iz poveznice (igrač još nije u toj obitelji)
  const poziv =
    kod && einladung && !("fehler" in einladung) && !einladung.vec_clan ? (
      <div className="familie-poziv">
        <p>
          {einladung.platitelj
            ? t("familie.einladung", { name: einladung.platitelj, n: einladung.clanova, max: einladung.max })
            : t("familie.einladung_ohne", { n: einladung.clanova, max: einladung.max })}
        </p>
        {einladung.druga ? (
          <p className="leise klein">{t("familie.andere")}</p>
        ) : !einladung.aktiv ? (
          <p className="leise klein">{t("familie.nicht_aktiv_einladung")}</p>
        ) : einladung.clanova >= einladung.max ? (
          <p className="leise klein">{t("familie.voll")}</p>
        ) : !angemeldet ? (
          <p className="leise klein">{t("familie.beitreten_konto")}</p>
        ) : (
          <>
          <Ab16 an={ab16} setzen={setAb16} />
          <button
            className="knopf haupt"
            disabled={laeuft || !ab16}
            onClick={() =>
              tun(async () => {
                await familieBeitreten(kod, ab16);
                kodVergessen();
                setKod(null);
              }, t("familie.beigetreten"))
            }
          >
            {t("familie.beitreten")}
          </button>
          </>
        )}
      </div>
    ) : kod && einladung && "fehler" in einladung ? (
      <p className="meldung">{einladung.fehler}</p>
    ) : null;

  if (!fam)
    return poziv || meldung || ok ? (
      <div className="familie">
        {poziv}
        {ok && <p className="ok">{ok}</p>}
        {meldung && <p className="meldung">{meldung}</p>}
      </div>
    ) : null;

  const endet = fam.aktiv && !!fam.gekuendigt_zum;
  const ime = (c: Familie["clanovi"][number]) => c.ime || t("familie.ohne_name");
  return (
    <div className="familie">
      <h3 className="familie-titel">{t("familie.titel")}</h3>
      {!fam.ja_platitelj && fam.aktiv && <p>{t("familie.ueber", { name: fam.platitelj || t("familie.ohne_name") })}</p>}
      {st.abo?.aktiv && !fam.ja_platitelj && fam.aktiv && <p className="leise klein">{t("familie.eigenes_abo")}</p>}
      {endet && <p className="meldung">{t("familie.endet", { datum: datum(fam.gekuendigt_zum) })}</p>}
      {!fam.aktiv && <p className="meldung">{t("familie.abgelaufen")}</p>}
      {(endet && !fam.ja_platitelj) || !fam.aktiv ? (
        <>
          <p className="leise klein">{t("familie.uebernehmen_hinweis")}</p>
          <div className="zeile abo-preise">
            <button className="knopf haupt" disabled={laeuft || !preise.bereit("familie_monat")} onClick={() => uebernehmen("familie_monat")}>
              {nbsp(t("familie.pro_monat", { preis: preise.preis("familie_monat") }))}
            </button>
            <button className="knopf haupt" disabled={laeuft || !preise.bereit("familie_jahr")} onClick={() => uebernehmen("familie_jahr")}>
              {nbsp(t("familie.pro_jahr", { preis: preise.preis("familie_jahr") }))}
            </button>
          </div>
          {!FAMILIE_BEREIT && <p className="leise klein">{t("abo.kauf_eingerichtet")}</p>}
          {preise.fehler && <p className="meldung">{preise.fehler}</p>}
          <p className="leise klein">
            {t("abo.bezahlung_hinweis")} {t("abo.vierzehn")}
          </p>
          <AboRecht />
        </>
      ) : null}
      <p className="leise klein">{t("familie.mitglieder", { n: fam.clanovi.length, max: fam.max })}</p>
      <ul className="familie-clanovi">
        {fam.clanovi.map((c) => (
          <li key={c.nr}>
            <span>
              {ime(c)}
              {c.ja && <span className="leise"> · {t("familie.du")}</span>}
              {c.platitelj && <span className="etikett hell">{t("familie.zahlt")}</span>}
            </span>
            {fam.ja_platitelj && !c.ja && (
              <button className="link-knopf" disabled={laeuft} onClick={() => setFrage({ was: "entfernen", nr: c.nr, name: ime(c) })}>
                {t("familie.entfernen")}
              </button>
            )}
          </li>
        ))}
      </ul>
      {fam.ja_platitelj && fam.kod && fam.aktiv && !endet && fam.clanovi.length < fam.max && (
        <div className="zeile">
          <button className="knopf haupt" disabled={laeuft} onClick={einladen}>
            {t("familie.einladen")}
          </button>
          <span className="leise klein">{t("familie.kod", { kod: fam.kod })}</span>
          <button className="link-knopf" disabled={laeuft} onClick={() => tun(familieKodNeu)}>
            {t("familie.kod_neu")}
          </button>
        </div>
      )}
      {(!fam.ja_platitelj || endet || !fam.aktiv) && (
        <button className="link-knopf" disabled={laeuft} onClick={() => setFrage({ was: "verlassen" })}>
          {t("familie.verlassen")}
        </button>
      )}
      {frage && (
        <div className="familie-frage">
          <p>{frage.was === "verlassen" ? t("familie.verlassen_frage") : t("familie.entfernen_frage", { name: frage.name })}</p>
          <div className="zeile">
            <button
              className="knopf"
              disabled={laeuft}
              onClick={() => (frage.was === "verlassen" ? tun(familieVerlassen) : tun(() => familieEntfernen(frage.nr)))}
            >
              {t("familie.ja")}
            </button>
            <button className="knopf" disabled={laeuft} onClick={() => setFrage(null)}>
              {t("familie.nein")}
            </button>
          </div>
        </div>
      )}
      {poziv}
      {ok && <p className="ok">{ok}</p>}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}

/** Traka na „Danas“ za članove: platitelj je otkazao – bilo koji član može preuzeti plaćanje (odluka 28. 11.). */
export function FamilieHinweis() {
  const [fam, setFam] = useState<Familie | null>(null);
  const laden = useCallback(() => {
    if (!SERVER_AKTIV) return;
    familieMoja()
      .then(setFam)
      .catch(() => setFam(null));
  }, []);
  useEffect(() => {
    laden();
    window.addEventListener(ABO_EVENT, laden);
    return () => window.removeEventListener(ABO_EVENT, laden);
  }, [laden]);
  if (!fam || fam.ja_platitelj || !fam.aktiv || !fam.gekuendigt_zum) return null;
  return (
    <div className="familie-hinweis" role="status">
      <span>{t("familie.hinweis_heute", { datum: datum(fam.gekuendigt_zum) })}</span>
      <button className="link-knopf" onClick={() => fahrgastOeffnen("abo")}>
        {t("familie.hinweis_knopf")}
      </button>
    </div>
  );
}
