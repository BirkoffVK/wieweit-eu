"use client";
// Fahrgast – podaci o putniku (Sprint 02e, odluke Kresimira 18. 11. 2026). Otvara ga ikona 👤 u zaglavlju.
// - javno ime: Spitzname ili „Fahrgast-“ + 8 znamenki; skriveni ID (UUID) se nikad ne prikazuje; pravo ime ne pitamo nikad
// - Heimat: zadano „Zuhause“ (bez podataka); po želji Heimatbahnhof (samo naše stanice) i/ili Ort (GeoNames);
//   PLZ služi samo za pretragu – sprema se mjesto i pokrajina
// - bilanca iz službenih vožnji na serveru; izvoz podataka i brisanje računa (DSGVO)
// - od 04e (odluka Kresimira 19. 11. 2026) ovdje je i statistika (prije kartica Statistik): Ø, najbolji dan, popis vožnji;
//   u lokalnom prototipu (bez servera) statistika iz preglednika; gumb „So funktioniert's“
import { Tipp } from "./Tipp";
import { PfadZeile } from "./Pfad";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { KONTO_DIALOG_EVENT, KontoBox, hinweisMerken, kontoAbmelden, kontoDialogWunschHolen } from "./Konto";
import { MehrTeil, RegelnKnopf, StatistikTeil } from "./Ansichten";
import { type FahrtbuchZeile } from "./Fahrtenbuch";
import { AboTeil, paddlePortal } from "./Abo";
import { KASSE_EVENT } from "@/lib/abo";
import { erfolgeOeffnen } from "./Erfolge";
import { FahrgastFahrscheine } from "./Fahrscheine";
import { statistikOeffnen } from "./Statistik";
import { AboKarte } from "./FahrgastKarten";
import { anteilDeutschland } from "@/lib/felder";
import { zonenDatum } from "@/lib/fahrt";
import { D, landProzText } from "@/lib/spieldaten";
import { L, irIzbor, ligaName, meineSpiele, meineSpieleSetzen, type Liga } from "@/lib/liga";
import { heimatLaden, laender, laenderLaden, landNameIzvorno, regionName, type OrtEintrag } from "@/lib/regionen";
import {
  KONTO_EVENT,
  SERVER_AKTIV,
  anzeigeName,
  datenExport,
  kontoLaden,
  kontoLoeschen,
  meineFahrten,
  profilLaden,
  profilSpeichern,
  onlineEinstellen,
  statistikPrivatEinstellen,
  sprachenEinstellen,
  zadanoIme,
  meinStatus,
  meineLigen,
  meinFortschritt,
  type MeinFortschritt,
  type Konto,
  type MeineFahrt,
  type Profil,
} from "@/lib/server";

import { t, tn, tx, aktuelleSprache, aktuelleZone, fmtDatum, fmtZahl, uiSpracheSetzen } from "@/lib/texte";
import ThemeSchalter from "./ThemeSchalter";
import KlangSchalter from "./KlangSchalter";
import SprachKnopf from "./SprachKnopf";
import { useVersionSperre } from "@/lib/version";
import { bahnhofPfad } from "./BahnhofLink";
import { animacijaSetzen, useAnimacijaGesetzt } from "@/lib/pozadina";
import { SpielZnak } from "./SpielZnak";
import { vodicNeu } from "./Vodic";
import { ANSICHT_EVENT } from "./Konto";
import { reisenUrl } from "./Navi";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
// Test 24. 11. 2026: traka skokova (SPRUENGE) maknuta – stranica je kraća; id-ovi fg-… ostaju za bereichZeigen
type ProfilTeil = Partial<Omit<Profil, "fahrgast_nr">>;

export function FahrgastAnsicht({ nav, tagNr, wechsleTag }: { nav: React.ReactNode; tagNr: number; wechsleTag: (n: number) => void }) {
  const [profil, setProfil] = useState<Profil | null>(null);
  const [konto, setKonto] = useState<Konto | null>(null);
  const [fahrten, setFahrten] = useState<MeineFahrt[] | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [kontoOffen, setKontoOffen] = useState(false);
  // dijalog „Konto“ otvaraju i poveznice s drugih mjesta (npr. „Jetzt anmelden“) – bereichZeigen("konto" | "abo" | "daten")
  useEffect(() => {
    if (kontoDialogWunschHolen()) setKontoOffen(true);
    const auf = () => {
      kontoDialogWunschHolen();
      setKontoOffen(true);
    };
    window.addEventListener(KONTO_DIALOG_EVENT, auf);
    return () => window.removeEventListener(KONTO_DIALOG_EVENT, auf);
  }, []);

  useEffect(() => {
    if (!SERVER_AKTIV) return;
    profilLaden()
      .then((p) => (p ? setProfil(p) : setFehler(t("fahrgast.profil_nicht_gefunden"))))
      .catch((e) => setFehler(text(e)));
    const kontoNeu = () =>
      void kontoLaden()
        .then(setKonto)
        .catch(() => setKonto(null));
    kontoNeu();
    meineFahrten()
      .then(setFahrten)
      .catch(() => setFahrten([]));
    // 90-05: pravo na arhivu (putni dnevnik) čita stranica Statistika
    window.addEventListener(KONTO_EVENT, kontoNeu); // 106-08: prijava kodom u otvorenom prozoru
    return () => window.removeEventListener(KONTO_EVENT, kontoNeu);
  }, []);

  return (
    <main className="seite ohne-karte fahrgast-seite">
      <Kopf nav={nav} />
      <section className="karte-text">
        {/* Test 24. 11. 2026 (Kresimir): Spitzname desno u retku naslova; „✓ angemeldet“ maknut (kvačica je u zaglavlju) */}
        {/* 90-01: u retku naslova samo ime igrača; „Konto & Abo“ je blok 6 */}
        <PfadZeile titel={t("pfad.fahrgast")} rechts={SERVER_AKTIV && profil ? <b>{anzeigeName(profil)}</b> : null} />
        {!SERVER_AKTIV ? (
          <>
            <EinstellungenZeile />
            <p className="leise">{t("fahrgast.lokal")}</p>
            <StatistikTeil />
            <h2 className="abschnitt-titel">{t("fahrgast.hilfe")}</h2>
            <RegelnKnopf />
          </>
        ) : (
          <>
            {/* Sprint 15 (B1, prijedlog Claude, potvrdio Kresimir 20. 11. 2026): Konto · Abo · Fahrtenbuch · Bilanz ·
                Name · Heimat · Daten · Hilfe; svaki odjeljak ima id fg-… (skokovi, Konto.tsx bereichZeigen) */}
            {/* Test 24. 11. 2026 (odluke Kresimira): bez trake skokova i bez naslova s objašnjenjima – stranica je kraća.
                Redoslijed: kartica bodova (→ stranica Erfolge) · 6 liga (2 × 3) · Fahrtenbuch i Bilanz odabrane lige · Profil … */}
            {fehler && <p className="meldung">{fehler}</p>}
            {/* 90-01 (Kresimir 12. 12. 2026: „Putnik je nepregledan“): 6 blokova – 1 Profil · 2 Moje igre · 3 Moj napredak · 4 Vozne karte ·
                5 Postavke · 6 Račun i pretplata. Statistika (gumbi igara, putni dnevnik, pločice, prijave odgovora) privremeno ispod – seli u 90-04 … 90-05. */}
            {!profil && !fehler && <p className="leise">{t("allgemein.laedt")}</p>}
            {/* Krešimir 29. 12. 2026: Profil (nadimak, odjava / prijava) je prvi, iznad „Moje igre“ */}
            {profil && (
              <FgBlock titel={t("fahrgast.profil")}>
                <ProfilBlock profil={profil} setProfil={setProfil} anonym={konto ? konto.anonym : null} onAnmelden={() => setKontoOffen(true)} />
              </FgBlock>
            )}
            {profil && (
              <FgBlock titel={t("fahrgast.moje_igre")} tipp={t("tipp.moje_igre")}>
                <SpracheTeil profil={profil} setProfil={setProfil} />
              </FgBlock>
            )}
            <FgBlock titel={t("fahrgast.napredak")} id="fg-erfolge">
              <NapredakBlock fahrten={fahrten} />
            </FgBlock>
            {/* Sprint 37-05 (odluka Kresimira 26. 11. 2026: „pregledi svugdje“): Fahrscheine i Gruppenfahrscheine */}
            <FahrgastFahrscheine
              blok={(inhalt) => (
                <FgBlock titel={t("fahrscheine.titel")} id="fg-fahrscheine">
                  {inhalt}
                </FgBlock>
              )}
            />
            <FgBlock titel={t("fahrgast.postavke")}>
              <EinstellungenZeile />
            </FgBlock>
            {/* 37-12: kartica Aboa (stanje) + „Konto & Abo“ (dijalog: prijava, Abo, Zahlung & Rechnungen, podaci) */}
            <FgBlock titel={t("fahrgast.konto_abo")}>
              <AboKarte onAbo={() => setKontoOffen(true)} ohneLinks />
              <div className="zeile">
                <button className="knopf gruen" onClick={() => setKontoOffen(true)} aria-haspopup="dialog">
                  {t("fahrgast.konto_abo")}
                </button>
              </div>
            </FgBlock>
            {kontoOffen && <KontoDialog anonym={konto?.anonym ?? true} zu={() => setKontoOffen(false)} />}
            {/* 90-05: putni dnevnik, pločice, karta i prijave odgovora su na stranici Statistika */}
          </>
        )}
        {/* 26. 11. 2026 (odluka Kresimira): iz bivše stranice „Mehr“ – razvojni alati (Testmodus) i „Sponsor werden“ */}
        <MehrTeil tagNr={tagNr} wechsleTag={wechsleTag} />
      </section>
      <Fuss />
    </main>
  );
}

// 90-01: blok Putnika – kratak naslov (h2.abschnitt-titel) i sadržaj; isti razmak za svih 6 blokova
function FgBlock({ titel, tipp, id, children }: { titel: string; tipp?: string; id?: string; children: React.ReactNode }) {
  return (
    <section className="fg-block" id={id}>
      <h2 className="abschnitt-titel">
        {titel}
        {tipp && <Tipp text={tipp} label={t("tipp.was_ist", { name: titel })} />}
      </h2>
      {children}
    </section>
  );
}

// 90-02: Moj napredak – 5 redaka (naziv lijevo, jedna brojka desno, ›): Erfolgi i bodovi · Statistika · putni dnevnik · moja karta · putovanja.
// Brojke iz podataka koje Putnik već ima (vožnje) + mein_fortschritt; bez podatka redak bez brojke. Putni dnevnik i karta do 90-05 vode na dosadašnja mjesta.
function NapredakBlock({ fahrten }: { fahrten: MeineFahrt[] | null }) {
  const [f, setF] = useState<MeinFortschritt | null>(null);
  useEffect(() => {
    meinFortschritt()
      .then(setF)
      .catch(() => setF(null));
  }, []);
  const offiziell = (fahrten ?? []).filter((x) => !x.superseded_at && x.hin_result);
  const zadnja = offiziell.map((x) => x.datum).filter(Boolean).sort().pop();
  const meine = (fahrten ?? []).filter((x) => x.spiel === L.id);
  const karta = meine.length ? landProzText(bilanz(meine, L).proz) : null;
  const zeile = (naziv: string, wert: string | null, onClick: () => void) => (
    <button type="button" className="fg-np-zeile" onClick={onClick}>
      <span>{naziv}</span>
      {wert && <b>{wert}</b>}
      <span className="fg-np-pfeil" aria-hidden>
        ›
      </span>
    </button>
  );
  return (
    <div data-vodic="napredak" className="kasten fg-napredak">
      {zeile(
        t("fahrgast.np_erfolge"),
        f ? t("bp.kopf", { punkte: t("bp.n_bahnpunkte", { n: fmtZahl(f.summe) }), stufe: String(f.stufe.nr) }) : null,
        () => erfolgeOeffnen("erfolge")
      )}
      {zeile(t("pfad.statistik"), fahrten ? fmtZahl(offiziell.length) : null, () => statistikOeffnen())}
      {zeile(t("fahrgast.np_dnevnik"), zadnja ? fmtDatum(`${zadnja}T12:00:00Z`, { day: "numeric", month: "numeric", year: "numeric", timeZone: "UTC" }) : null, () => statistikOeffnen("kalender"))}
      {zeile(t("pfad.deine_karte"), karta, () => statistikOeffnen("karte", L.id))}
      <a className="fg-np-zeile" href={reisenUrl(L.id)}>
        <span>{t("navi.reisen")}</span>
        <span className="fg-np-pfeil" aria-hidden>
          ›
        </span>
      </a>
    </div>
  );
}

// 90-01: Profil – sklopljeno pokazuje nadimak i zavičaj; „Ändern“ otvara ime, prekidače i zavičaj (gumb sa stanjem, ne <details> – iPhone)
// Krešimir 29. 12. 2026: odjava / prijava pokraj nadimka (prije samo u dijalogu „Račun i pretplata“); anonym = null dok se račun učitava
function ProfilBlock({ profil, setProfil, anonym, onAnmelden }: { profil: Profil; setProfil: (p: Profil) => void; anonym: boolean | null; onAnmelden: () => void }) {
  const [offen, setOffen] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  async function abmeldenJetzt() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await kontoAbmelden();
    } catch (e) {
      setMeldung(text(e));
      setLaeuft(false);
    }
  }
  const station = profil.heimat_station ? D.netz.orte.find((o) => o.id === profil.heimat_station)?.name : null;
  const heimat = [station, profil.heimat_ort].filter(Boolean).join(" · ");
  return (
    <div className="kasten konto-box" id={offen ? undefined : "fg-name"}>
      <div className="fg-profil-kopf">
        <span className="fg-profil-werte">
          <b>{anzeigeName(profil)}</b>
          {heimat && (
            <span className="leise klein" id={offen ? undefined : "fg-heimat"}>
              📍 {heimat}
            </span>
          )}
        </span>
        <span className="fg-profil-knoepfe">
          <button className="knopf klein" type="button" aria-expanded={offen} onClick={() => setOffen(!offen)}>
            {offen ? t("allgemein.schliessen") : t("fahrgast.profil_aendern")}
          </button>
          {anonym === true && (
            <button className="knopf klein gruen" type="button" aria-haspopup="dialog" onClick={onAnmelden}>
              {t("konto.anmelden")}
            </button>
          )}
          {anonym === false && (
            <button className="knopf klein" type="button" disabled={laeuft} onClick={abmeldenJetzt}>
              {t("konto.abmelden")}
            </button>
          )}
        </span>
      </div>
      {meldung && <p className="meldung">{meldung}</p>}
      {offen && (
        <>
          <NameTeil profil={profil} setProfil={setProfil} />
          <HeimatTeil profil={profil} setProfil={setProfil} />
        </>
      )}
    </div>
  );
}

// ---------- ime ----------
function NameTeil({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [wert, setWert] = useState(profil.spitzname ?? "");
  useVersionSperre(wert !== (profil.spitzname ?? "")); // Sprint 40: nespremljeno ime
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);

  async function speichern(neu: string | null, ev?: React.FormEvent) {
    ev?.preventDefault();
    setLaeuft(true);
    setMeldung(null);
    setOk(null);
    try {
      const p = await profilSpeichern({ spitzname: neu });
      setProfil(p);
      setWert(p.spitzname ?? "");
      setOk(p.spitzname ? t("allgemein.gespeichert") : t("fahrgast.heisst_wieder", { name: zadanoIme(p.fahrgast_nr) }));
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  // Test 24. 11. 2026 (odluke Kresimira): bez naslova; polje i „Online-Status zeigen“ u retku, ispod „Speichern“ i „Entfernen“
  // (Entfernen = opet zadano ime „Gast-…“)
  return (
    <>
      <div className="konto-box" id="fg-name">
        <form className="fg-name-form" onSubmit={(e) => speichern(wert.trim() || null, e)}>
          <div className="fg-name-reihe">
          <input
            value={wert}
            onChange={(e) => {
              setWert(e.target.value);
              setMeldung(null);
              setOk(null);
            }}
            placeholder={t("fahrgast.spitzname")}
            aria-label={t("fahrgast.spitzname_aria")}
            maxLength={20}
            autoComplete="nickname"
          />
          <OnlineSchalter profil={profil} setProfil={setProfil} />
          <PrivatSchalter profil={profil} setProfil={setProfil} />
          </div>
          <div className="zeile">
            <button className="knopf haupt" disabled={laeuft || wert.trim() === (profil.spitzname ?? "")}>
              {laeuft ? "…" : t("allgemein.speichern")}
            </button>
            <button className="knopf" type="button" disabled={laeuft || !profil.spitzname} onClick={() => speichern(null)}>
              {t("fahrgast.entfernen")}
            </button>
          </div>
        </form>
        {ok && <p className="konto-ok">{ok}</p>}
        {meldung && <p className="meldung">{meldung}</p>}
      </div>
    </>
  );
}

// Sprint 18 (L4, odluka Kresimira 22. 11. 2026): oznaka „online“ samo uz dozvolu igrača, zadano isključeno
function OnlineSchalter({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  async function umschalten(an: boolean) {
    setLaeuft(true);
    setMeldung(null);
    try {
      setProfil({ ...profil, online_zeigen: await onlineEinstellen(an) });
    } catch (e) {
      setMeldung(e instanceof Error ? e.message : String(e));
    } finally {
      setLaeuft(false);
    }
  }
  return (
    <>
      <label className="schalter-zeile">
        <input type="checkbox" checked={!!profil.online_zeigen} disabled={laeuft} onChange={(e) => umschalten(e.target.checked)} />
        <span>{t("fahrgast.online_zeigen")}</span>
      </label>
      {meldung && <p className="meldung">{meldung}</p>}
    </>
  );
}

// Sprint 37-03 (odluka Kresimira 25. 11. 2026): detaljnu statistiku igrač smije sakriti od drugih, osnovnu ne
function PrivatSchalter({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  async function umschalten(an: boolean) {
    setLaeuft(true);
    setMeldung(null);
    try {
      setProfil({ ...profil, statistik_privat: await statistikPrivatEinstellen(an) });
    } catch (e) {
      setMeldung(e instanceof Error ? e.message : String(e));
    } finally {
      setLaeuft(false);
    }
  }
  return (
    <>
      <label className="schalter-zeile">
        <input type="checkbox" checked={!!profil.statistik_privat} disabled={laeuft} onChange={(e) => umschalten(e.target.checked)} />
        <span>
          {t("fahrgast.statistik_privat")}
          <Tipp text={t("tipp.statistik_privat")} label={t("tipp.was_ist", { name: t("fahrgast.statistik_privat") })} />
        </span>
      </label>
      {meldung && <p className="meldung">{meldung}</p>}
    </>
  );
}

// 90-03: isti izgled kao Dunkel / Ton (gumb-prekidač)
function AnimacijaSchalter() {
  const an = useAnimacijaGesetzt();
  return (
    <button className={an ? "knopf schalter an" : "knopf schalter"} onClick={() => animacijaSetzen(!an)} aria-pressed={an}>
      {t("fahrgast.animation")}
    </button>
  );
}

// ---------- 45-03: jezik sučelja i tema na vrhu Fahrgasta (odluka Kresimira 1. 12. 2026: pristupačno; u zaglavlju je samo jezik) ----------
// Sprint 52 (odluka Kresimira 2. 12. 2026): tri jezika igrača – materinji (s kojeg uči u Lernenu; zadano = sučelje, uvijek promjenjiv),
// sučelje (gumbi, tekstovi) i jezik pitanja (igra: pitanja + karta – „Meine Spiele“ ispod)
function EinstellungenZeile() {
  // 84-02 (Kresimir 12. 12. 2026): jezik sučelja slijedi zemlju – izbor samo u zemlji s više jezika (isti izbornik kao u zaglavlju)
  // 90-03: materinji jezik (Lernen) je u Lernenu; ovdje tamno - zvuk - animacija (🔊 više nije u zaglavlju)
  return (
    <div data-vodic="einstellungen" className="kasten konto-box fg-einstellungen" id="fg-einstellungen">
      <SprachKnopf feld />
      <ThemeSchalter text />
      <KlangSchalter text />
      {/* 86-03: animacija pozadine (točkica na karti dana stalno kruži) – igrač je može ugasiti */}
      <AnimacijaSchalter />
      {/* Kresimir 13. 12. 2026: vodič kroz igru ponovno (i u ❓) */}
      <button
        className="knopf"
        onClick={() => {
          vodicNeu();
          window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }));
        }}
      >
        {t("vodic.neu")}
      </button>
    </div>
  );
}

// ---------- Heimat ----------
// ---------- 44-05: jezik sučelja i igre igrača (odluke Kresimira 28. 11. 2026, O2: zadano = jezik igre) ----------
// Jezik sučelja (gumbi, natpisi) ≠ igra (karta, pitanja, tablica). Do 3 igre; „+ Sprache“ samo kad postoji igra koju igrač još nema
// (pravilo dodirljivosti), uklanjanje samo kad ima više od jedne. Nazivi jezika na samom tom jeziku (sprachName).
// 45-03 (odluka Kresimira 1. 12. 2026): jezik sučelja je u redu ispod naslova (EinstellungenZeile), ovdje ostaju igre.
// 87-14e (Kresimir 15. 12. 2026): tri igre = kontinent, Interrail, zemlja – bez dodavanja i uklanjanja; izbor samo Interrail igre kad je zemlja
// igrača u više IR karata (DE: DACH i Simplon).
function SpracheTeil({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const meine = meineSpiele();
  const irSve = irIzbor();
  const ir = meine.find((s) => s.razina === "ir");
  // 77-08: igra = karta + jezik pitanja; 14. 12. 2026: naziv samo zemlja („Hrvatska“), jezik samo za CH, CA, BE (lib/liga.ts ligaName)
  const name = (s: (typeof meine)[number]) => ligaName(s);

  async function speichern(ui: string | null, spiele: string[]) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await sprachenEinstellen(ui, spiele);
      setProfil({ ...profil, ui_sprache: r.ui_sprache, spiele: r.spiele });
      meineSpieleSetzen(r.spiele);
      if ((r.ui_sprache ?? null) !== (profil.ui_sprache ?? null)) uiSpracheSetzen(r.ui_sprache ?? ""); // igra se iznova učita
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <div data-vodic="moje-igre" className="kasten konto-box" id="fg-sprache">
      {/* 90-01: naslov „Moje igre“ (s ⓘ) nosi blok iznad */}
      <div className="fg-feld">
        <ul className="fg-spiele">
          {meine.map((s) => (
            <li key={s.id}>
              <span aria-hidden="true">
                <SpielZnak s={s} />
              </span>{" "}
              {name(s)}
            </li>
          ))}
        </ul>
        {ir && irSve.length > 1 && (
          <select
            value={ir.id}
            disabled={laeuft}
            aria-label={t("razina.ir")}
            onChange={(e) => speichern(profil.ui_sprache ?? null, meine.map((x) => (x === ir ? e.target.value : x.id)))}
          >
            {irSve.map((s) => (
              <option key={s.id} value={s.id}>
                {name(s)}
              </option>
            ))}
          </select>
        )}
      </div>
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}

function HeimatTeil({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const stationen = useMemo(() => [...D.netz.orte].sort((a, b) => a.name.localeCompare(b.name, aktuelleSprache())), []);
  const zuhause = !profil.heimat_station && !profil.heimat_ort;

  async function speichern(p: ProfilTeil) {
    setLaeuft(true);
    setMeldung(null);
    try {
      setProfil(await profilSpeichern(p));
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <>
      {/* Test 24. 11. 2026 (Kresimir): bez naslova „Heimat“ i bez ponovljenog sažetka – izbor sam pokazuje kolodvor;
          poveznica na stranicu kolodvora ostaje uz polje, spremljeno mjesto stoji uz pretragu */}
      <div className="konto-box fg-heimat" id="fg-heimat">
        <label className="fg-feld">
          <span>
            {t("fahrgast.heimatbahnhof")}
            <Tipp text={t("tipp.heimat")} label={t("tipp.was_ist", { name: t("fahrgast.heimatbahnhof") })} />
            {profil.heimat_station && (
              <>
                {" · "}
                {/* 05d: poveznica na stranicu stanice (Worker, /de/bahnhof/…) – odluka Kresimira 19. 11. 2026 */}
                <a className="klein" href={bahnhofPfad(profil.heimat_station)}>
                  {t("fahrgast.bahnhofsseite")}
                </a>
              </>
            )}
          </span>
          <select value={profil.heimat_station ?? ""} disabled={laeuft} onChange={(e) => speichern({ heimat_station: e.target.value || null })}>
            <option value="">{t("fahrgast.keiner")}</option>
            {stationen.map((s) => (
              <option key={s.id} value={s.id}>
                {s.name}
              </option>
            ))}
          </select>
        </label>
        {profil.heimat_ort && (
          <p className="klein">
            📍 <b>{profil.heimat_ort}</b> <span className="leise">({regionName(profil.heimat_region)})</span>
          </p>
        )}
        <OrtSuche disabled={laeuft} onWahl={(ort, region) => speichern({ heimat_ort: ort, heimat_region: region })} />
        <div className="zeile">
          {profil.heimat_ort && (
            <button className="knopf" type="button" disabled={laeuft} onClick={() => speichern({ heimat_ort: null, heimat_region: null })}>
              {t("fahrgast.ort_entfernen")}
            </button>
          )}
          {!zuhause && (
            <button
              className="knopf"
              type="button"
              disabled={laeuft}
              onClick={() => speichern({ heimat_station: null, heimat_ort: null, heimat_region: null })}
            >
              {t("fahrgast.heimat_loeschen")}
            </button>
          )}
        </div>
        {meldung && <p className="meldung">{meldung}</p>}
      </div>
    </>
  );
}

// popis mjesta (GeoNames → baza heimat_orte, Worker /daten/heimat/<LAND>.json – 78-00k) učitava se tek kad igrač počne tražiti; ključevi za pretragu unaprijed
type OrtSuchEintrag = { e: OrtEintrag; a: string; b: string; plz: string[] };
const ORT_CACHE: Record<string, OrtSuchEintrag[]> = {};
const schluessel = (s: string, umlautE: boolean) =>
  s
    .toLowerCase()
    .replace(/ä/g, umlautE ? "ae" : "a")
    .replace(/ö/g, umlautE ? "oe" : "o")
    .replace(/ü/g, umlautE ? "ue" : "u")
    .replace(/ß/g, "ss")
    .normalize("NFD")
    .replace(/\p{M}/gu, "")
    .replace(/[^a-z0-9]/g, "");

function OrtSuche({ disabled, onWahl }: { disabled: boolean; onWahl: (ort: string, region: string) => void }) {
  const [land, setLand] = useState("DE");
  const [q, setQ] = useState("");
  useVersionSperre(q !== ""); // Sprint 40: započeta pretraga mjesta
  const [geladen, setGeladen] = useState(0); // samo za ponovno iscrtavanje nakon učitavanja
  const [laden, setLaden] = useState(false);
  const [fehler, setFehler] = useState(false);

  // 78-00k: popis država iz baze (nova zemlja bez builda)
  useEffect(() => {
    let aktiv = true;
    laenderLaden().then((l) => {
      if (!aktiv) return;
      setGeladen((n) => n + 1);
      setLand((x) => (l.includes(x) ? x : (l[0] ?? x)));
    });
    return () => {
      aktiv = false;
    };
  }, []);

  useEffect(() => {
    if (!q.trim() || ORT_CACHE[land]) return;
    let aktiv = true;
    setLaden(true);
    setFehler(false);
    heimatLaden(land) // 78-00k: iz baze preko Workera
      .then((orte) => {
        ORT_CACHE[land] = orte.map((e) => ({ e, a: schluessel(e[0], false), b: schluessel(e[0], true), plz: e[2].split(" ") }));
        if (aktiv) setGeladen((n) => n + 1);
      })
      .catch(() => aktiv && setFehler(true))
      .finally(() => aktiv && setLaden(false));
    return () => {
      aktiv = false;
    };
  }, [land, q]);

  const treffer = useMemo(() => {
    const liste = ORT_CACHE[land];
    const t = q.trim();
    if (!liste || !t) return [];
    if (/^\d/.test(t)) return liste.filter((x) => x.plz.some((p) => p.startsWith(t))).slice(0, 8);
    const k1 = schluessel(t, false);
    const k2 = schluessel(t, true);
    if (k1.length < 2) return [];
    const passt = (x: OrtSuchEintrag, f: "startsWith" | "includes") =>
      x.a[f](k1) || x.b[f](k2) || x.a[f](k2) || x.b[f](k1);
    const vorne = liste.filter((x) => passt(x, "startsWith"));
    const rest = vorne.length >= 8 ? [] : liste.filter((x) => !passt(x, "startsWith") && passt(x, "includes"));
    return [...vorne, ...rest].slice(0, 8);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [land, q, geladen]);

  return (
    <div className="fg-feld">
      <span>{t("fahrgast.ort_freiwillig")}</span>
      <div className="fg-ort">
        <select value={land} disabled={disabled} onChange={(e) => setLand(e.target.value)} aria-label={t("fahrgast.land")}>
          {[...laender()].sort((a, b) => landNameIzvorno(a).localeCompare(landNameIzvorno(b))).map((k) => (
            <option key={k} value={k}>
              {landNameIzvorno(k)}
            </option>
          ))}
        </select>
        <input value={q} disabled={disabled} onChange={(e) => setQ(e.target.value)} placeholder={t("fahrgast.ort_oder_plz")} inputMode="search" autoComplete="off" />
      </div>
      {laden && <p className="leise klein">{t("fahrgast.ortsliste_laedt")}</p>}
      {fehler && <p className="meldung">{t("fahrgast.ortsliste_fehler")}</p>}
      {treffer.length > 0 && (
        <ul className="fg-treffer">
          {treffer.map(({ e: [ort, r, plz] }) => (
            <li key={`${ort}|${r}`}>
              <button
                type="button"
                disabled={disabled}
                onClick={() => {
                  onWahl(ort, `${land}|${r}`);
                  setQ("");
                }}
              >
                <b>{ort}</b>
                <span className="leise">
                  {regionName(`${land}|${r}`)} · {plz.split(" ")[0]}
                  {plz.includes(" ") ? " …" : ""}
                </span>
              </button>
            </li>
          ))}
        </ul>
      )}
      {q.trim().length >= 2 && !laden && !fehler && ORT_CACHE[land] && treffer.length === 0 && (
        <p className="leise klein">{t("fahrgast.kein_ort")}</p>
      )}
      <p className="leise klein">{t("fahrgast.ortsliste_quelle")}</p>
    </div>
  );
}

// ---------- bilanca ----------
const tagNr = (iso: string) => Math.round(Date.parse(`${iso}T12:00:00Z`) / 86400000);

// službene vožnje kao redci popisa (najnovije prve); rezultat dana = km² / moguće
export function fahrtZeilen(alle: MeineFahrt[]): FahrtbuchZeile[] {
  return alle
    .filter((f) => !f.superseded_at && f.hin_result)
    .map((f) => {
      const h = f.hin_result;
      const km2 = h.km2 ?? 0;
      const moeglich = h.moeglich ?? 0;
      return {
        spiel: f.spiel,
        datum: f.datum,
        von: f.origin,
        nach: f.destination,
        proz: moeglich ? (100 * km2) / moeglich : 0,
        km2,
        km: h.km ?? 0,
        hin: { proz: h.proz ?? 0, radar: !!h.radar },
      };
    })
    .sort((a, b) => b.datum.localeCompare(a.datum));
}

function bilanz(alle: MeineFahrt[], liga: Liga) {
  const off = alle.filter((f) => !f.superseded_at);
  const ids = off.flatMap((f) => f.hin_result?.ids ?? []);
  const g = anteilDeutschland(ids, liga.FM, liga.flaeche);
  const tage = [...new Set(off.map((f) => f.datum).filter(Boolean))].sort();
  let best = 0;
  let lauf = 0;
  let vorher: number | null = null;
  for (const t of tage) {
    const n = tagNr(t);
    lauf = vorher !== null && n === vorher + 1 ? lauf + 1 : 1;
    best = Math.max(best, lauf);
    vorher = n;
  }
  // tekući niz vrijedi ako je zadnja službena vožnja danas ili jučer
  const aktuell = vorher !== null && tagNr(zonenDatum(Date.now(), aktuelleZone())) - vorher <= 1 ? lauf : 0;
  return {
    fahrten: off.length,
    weiteste: Math.max(0, ...off.map((f) => (f.hin_result?.radar ? 0 : (f.hin_result?.km ?? 0)))),
    geblitzt: off.filter((f) => f.hin_result?.radar).length,
    nichtOffiziell: alle.length - off.length,
    proz: g.proz,
    aktuell,
    best,
    ...(() => {
      const z = fahrtZeilen(alle);
      return {
        schnitt: z.length ? z.reduce((s, x) => s + x.proz, 0) / z.length : 0,
        besterTag: z.length ? Math.max(...z.map((x) => x.proz)) : 0,
        km2: z.reduce((s, x) => s + x.km2, 0),
      };
    })(),
  };
}

// 37-12b (odluka Kresimira 27. 11. 2026): iz Statistik („Beste Fahrten“) i nakon vožnje otvori taj dan u putnom dnevniku (igra + dan).
// 90-05: putni dnevnik je na stranici Statistika (kartica Fahrtenbuch); Fahrtenbuch otvara dan iz adrese (?fahrt=JJJJ-MM-DD).
export function fahrtenbuchOeffnen(d: string, spiel: string) {
  const q = new URLSearchParams(window.location.search);
  q.set("fahrt", d);
  window.history.replaceState(window.history.state, "", `${window.location.pathname}?${q.toString()}`);
  statistikOeffnen("kalender", spiel);
}

// ---------- podaci: izvoz i brisanje (DSGVO) ----------
function DatenTeil({ anonym }: { anonym: boolean }) {
  const [frage, setFrage] = useState(false);
  useVersionSperre(frage); // Sprint 40: otvorena potvrda brisanja
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  // Sprint 32 (N3): prije brisanja reći što biva s Aboom i s ligama koje igrač organizira – kako poslužitelj stvarno radi
  // (vlastite Freundesligen: organizacija ide sljedećem članu)
  // 105-09 (uvjeti, točka 7): platitelj ne može izbrisati račun dok plaćeno razdoblje traje – najprije otkaz, ranije samo e-poštom
  const [folgen, setFolgen] = useState<{ abo: boolean; bezahltBis: string | null; ligen: number } | null>(null);
  const folgenLaden = useCallback(() => {
    void Promise.all([meinStatus().catch(() => null), meineLigen().catch(() => null)]).then(([st, l]) =>
      setFolgen({
        abo: !!st?.abo?.aktiv && st.abo.quelle === "abo" && !st.abo.gekuendigt_zum,
        bezahltBis: st?.abo?.bezahlt_bis && Date.parse(st.abo.bezahlt_bis) > Date.now() ? st.abo.bezahlt_bis : null,
        ligen: l?.ligen.filter((x) => x.rolle === "besitzer").length ?? 0,
      })
    );
  }, []);
  useEffect(() => {
    if (frage) folgenLaden();
  }, [frage, folgenLaden]);

  async function kuendigen() {
    setMeldung(null);
    try {
      await paddlePortal("kuendigen", folgenLaden);
    } catch (e) {
      setMeldung(text(e));
    }
  }

  async function herunterladen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const d = await datenExport();
      const url = URL.createObjectURL(new Blob([JSON.stringify(d, null, 2)], { type: "application/json" }));
      const a = document.createElement("a");
      a.href = url;
      a.download = `wieweit-meine-daten-${zonenDatum(Date.now(), aktuelleZone())}.json`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 2000);
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  async function loeschen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await kontoLoeschen();
      // i spremljeni rezultati na ovom uređaju
      try {
        for (const k of Object.keys(localStorage)) if (k.startsWith("wieweit")) localStorage.removeItem(k);
      } catch {}
      // Sprint 25 (N6): gost nije imao račun
      hinweisMerken([{ k: anonym ? "daten.geloescht_profil" : "daten.geloescht_konto" }]);
      window.location.href = "/";
    } catch (e) {
      setMeldung(text(e));
      setLaeuft(false);
    }
  }

  const was = anonym ? t("daten.meine_daten_loeschen") : t("daten.konto_loeschen");
  return (
    <>
      <div className="kasten konto-box" id="fg-daten">
        <button className="knopf" type="button" disabled={laeuft} onClick={herunterladen}>
          {t("daten.herunterladen")}
        </button>
        {/* 72-05: brisanje odvojeno na dnu dijaloga (crta + razmak) i crvenim obrubom – ne izgleda kao ostali gumbi */}
        {!frage ? (
          <div className="fg-daten-gefahr">
            <button className="knopf gefahr-rand" type="button" disabled={laeuft} onClick={() => setFrage(true)}>
              {was} …
            </button>
          </div>
        ) : folgen?.abo || folgen?.bezahltBis ? (
          <div className="fg-loeschen fg-daten-gefahr">
            {folgen.abo && <p>{t("daten.abo_zuerst")}</p>}
            {folgen.bezahltBis && (
              <p>{t("daten.abo_bezahlt", { bis: fmtDatum(folgen.bezahltBis, { day: "numeric", month: "long", year: "numeric" }) })}</p>
            )}
            <div className="zeile">
              <button className="knopf" type="button" onClick={() => setFrage(false)}>
                {t("allgemein.abbrechen")}
              </button>
              {folgen.abo && (
                <button className="knopf gruen" type="button" onClick={kuendigen}>
                  {t("abo.kuendigen")}
                </button>
              )}
            </div>
          </div>
        ) : (
          <div className="fg-loeschen fg-daten-gefahr">
            <p>
              {tx(anonym ? "daten.wirklich_profil" : "daten.wirklich_konto", { frage: <b key="f">{t("daten.wirklich_loeschen")}</b> })}
              
            </p>
            {folgen && folgen.ligen > 0 && (
              <p className="leise klein">
                {tn("daten.ligen_gehen", folgen.ligen)}
              </p>
            )}
            <div className="zeile">
              <button className="knopf" type="button" disabled={laeuft} onClick={() => setFrage(false)}>
                {t("allgemein.abbrechen")}
              </button>
              <button className="knopf gefahr" type="button" disabled={laeuft || !folgen} onClick={loeschen}>
                {laeuft ? "…" : t("daten.endgueltig_loeschen")}
              </button>
            </div>
          </div>
        )}
        {meldung && <p className="meldung">{meldung}</p>}
      </div>
    </>
  );
}

// Test 24. 11. 2026 (odluka Kresimira): dijalog „Konto“ – prijava/odjava, Abo (kündigen; „Doch behalten“ samo nakon otkaza;
// Zahlung & Rechnungen), Meine Daten herunterladen, brisanje. Zatvara se s ✕, Esc ili dodirom izvan okvira.
function KontoDialog({ anonym, zu }: { anonym: boolean; zu: () => void }) {
  const ref = useRef<HTMLDialogElement>(null);
  const kasse = useRef(false);
  useEffect(() => {
    const auf = () => {
      kasse.current = false;
      const d = ref.current;
      if (d && !d.open) d.showModal();
    };
    // Test 24. 12. 2026 (Kresimir): modalni dijalog je iznad svega i blokira Paddle – dok je naplata otvorena sklanja se (ostaje
    // učitan, da ne izgubi čekanje na Abo), a nakon nje se vraća i pokazuje stanje
    const beiKasse = (e: Event) => {
      if (!(e as CustomEvent<boolean>).detail) return void (kasse.current && auf());
      if (!ref.current?.open) return;
      kasse.current = true;
      ref.current.close();
    };
    auf();
    window.addEventListener(KASSE_EVENT, beiKasse);
    window.addEventListener(KONTO_DIALOG_EVENT, auf);
    return () => {
      window.removeEventListener(KASSE_EVENT, beiKasse);
      window.removeEventListener(KONTO_DIALOG_EVENT, auf);
    };
  }, []);
  return (
    <dialog
      ref={ref}
      className="konto-dialog"
      aria-labelledby="konto-dialog-titel"
      onClose={() => {
        if (!kasse.current) zu();
      }}
      onClick={(e) => {
        if (e.target === ref.current) ref.current?.close();
      }}
    >
      <div className="konto-dialog-kopf">
        <h2 id="konto-dialog-titel">{t("fahrgast.konto_abo")}</h2>
        <button className="pfad-zurueck" onClick={() => ref.current?.close()} aria-label={t("allgemein.schliessen")}>
          ✕
        </button>
      </div>
      <KontoBox />
      <AboTeil anonym={anonym} />
      <DatenTeil anonym={anonym} />
    </dialog>
  );
}
