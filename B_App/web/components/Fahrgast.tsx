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
import { useEffect, useMemo, useRef, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { ANSICHT_EVENT, KONTO_DIALOG_EVENT, KontoBox, hinweisMerken, kontoDialogWunschHolen } from "./Konto";
import { MehrTeil, RegelnKnopf, StatistikTeil, type FahrtZeile } from "./Ansichten";
import Fahrtenbuch, { type FahrtbuchZeile } from "./Fahrtenbuch";
import { AboTeil } from "./Abo";
import { ErfolgeTeil } from "./Erfolge";
import { FahrgastFahrscheine } from "./Fahrscheine";
import { statistikOeffnen } from "./Statistik";
import { AboKarte, MeldungenKarte } from "./FahrgastKarten";
import { ABO_EVENT } from "@/lib/abo";
import { anteilDeutschland } from "@/lib/felder";
import { zonenDatum } from "@/lib/fahrt";
import { D, SPIEL_ID, landProzText, prozText } from "@/lib/spieldaten";
import { L, LIGEN, flagge, ligaLaden, ligaName, meineSpieleSetzen, type Liga } from "@/lib/liga";
import { LAENDER, landName, regionName } from "@/lib/regionen";
import {
  SERVER_AKTIV,
  anzeigeName,
  datenExport,
  kontoLaden,
  kontoLoeschen,
  meineFahrten,
  meinArchiv,
  profilLaden,
  profilSpeichern,
  onlineEinstellen,
  statistikPrivatEinstellen,
  sprachenEinstellen,
  inhaltSpracheSpeichern,
  inhaltGruppe,
  zielgruppenLaden,
  type Zielgruppe,
  zadanoIme,
  meinStatus,
  meineLigen,
  type Konto,
  type MeineFahrt,
  type Profil,
} from "@/lib/server";

import { t, tn, tx, aktuelleSprache, aktuelleZone, fmtZahl, inhaltGewaehlt, inhaltMerken, intlSprache, spielSprache, sprachGruppen, sprachName, uiSprache, uiSpracheSetzen, PSEUDO } from "@/lib/texte";
import ThemeSchalter from "./ThemeSchalter";
import KlangSchalter from "./KlangSchalter";
import { spracheWaehlen, useSprachListe } from "./SprachKnopf";
import { mutterspracheGesetzt, mutterspracheSetzen } from "@/lib/lernen";
import { useVersionSperre } from "@/lib/version";
import { bahnhofPfad } from "./BahnhofLink";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
// Test 24. 11. 2026: traka skokova (SPRUENGE) maknuta – stranica je kraća; id-ovi fg-… ostaju za bereichZeigen
type ProfilTeil = Partial<Omit<Profil, "fahrgast_nr">>;

export function FahrgastAnsicht({ nav, tagNr, wechsleTag }: { nav: React.ReactNode; tagNr: number; wechsleTag: (n: number) => void }) {
  const [profil, setProfil] = useState<Profil | null>(null);
  const [konto, setKonto] = useState<Konto | null>(null);
  const [fahrten, setFahrten] = useState<MeineFahrt[] | null>(null);
  const [archiv, setArchiv] = useState(false); // 06a: pravo na detalje starijih vožnji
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
    kontoLaden()
      .then(setKonto)
      .catch(() => setKonto(null));
    meineFahrten()
      .then(setFahrten)
      .catch(() => setFahrten([]));
    const archivLaden = () =>
      meinArchiv()
        .then(setArchiv)
        .catch(() => setArchiv(false));
    archivLaden();
    window.addEventListener(ABO_EVENT, archivLaden); // 06b: nakon probe/kupnje Fahrtenbuch se otvara bez osvježavanja
    return () => window.removeEventListener(ABO_EVENT, archivLaden);
  }, []);

  return (
    <main className="seite ohne-karte fahrgast-seite">
      <Kopf nav={nav} />
      <section className="karte-text">
        {/* Test 24. 11. 2026 (Kresimir): Spitzname desno u retku naslova; „✓ angemeldet“ maknut (kvačica je u zaglavlju) */}
        <PfadZeile
          titel={t("pfad.fahrgast")}
          rechts={
            SERVER_AKTIV && profil ? (
              <>
                <b>{anzeigeName(profil)}</b>
                {/* Test 24. 11. 2026 (odluka Kresimira): Konto, Abo, Zahlung & Rechnungen i podaci u dijalogu */}
                {/* Test 24. 11. 2026 (Kresimir): „Konto & Abo“ zeleno, isti zeleni kao gumb stanja Aboa u dijalogu */}
                <button className="knopf klein gruen" onClick={() => setKontoOffen(true)} aria-haspopup="dialog">
                  {t("fahrgast.konto_abo")}
                </button>
              </>
            ) : null
          }
        />
        <EinstellungenZeile />
        {!SERVER_AKTIV ? (
          <>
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
            <div id="fg-erfolge">
              <ErfolgeTeil karte />
            </div>
            {/* 37-12 (odluka Kresimira 27. 11. 2026): kartica Aboa – Abo / proba: sadržaj i Verwalten; Konto: mirna ponuda */}
            <AboKarte onAbo={() => setKontoOffen(true)} />
            {/* Sprint 37-05 (odluka Kresimira 26. 11. 2026: „pregledi svugdje“): Fahrscheine i Gruppenfahrscheine */}
            <div id="fg-fahrscheine">
              <FahrgastFahrscheine />
            </div>
            {fahrten ? <FahrtenTeil fahrten={fahrten} archiv={archiv} /> : <p className="leise">{t("allgemein.laedt")}</p>}
            {/* 37-12: moje prijave odgovora (samo kad ih ima) */}
            <MeldungenKarte />
            {!profil && !fehler && <p className="leise">{t("allgemein.laedt")}</p>}
            {profil && (
              <>
                <NameTeil profil={profil} setProfil={setProfil} />
                <HeimatTeil profil={profil} setProfil={setProfil} />
                <SpracheTeil profil={profil} setProfil={setProfil} />
              </>
            )}
            {/* Test 24. 11. 2026: Konto, Abo i podaci više nisu na dnu – u dijalogu „Konto“ (gumb gore); „Hilfe“ maknuta */}
            {kontoOffen && <KontoDialog anonym={konto?.anonym ?? true} zu={() => setKontoOffen(false)} />}
          </>
        )}
        {/* 26. 11. 2026 (odluka Kresimira): iz bivše stranice „Mehr“ – razvojni alati (Testmodus) i „Sponsor werden“ */}
        <MehrTeil tagNr={tagNr} wechsleTag={wechsleTag} />
      </section>
      <Fuss />
    </main>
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
      <div className="kasten konto-box abstand" id="fg-name">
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

// ---------- 45-03: jezik sučelja i tema na vrhu Fahrgasta (odluka Kresimira 1. 12. 2026: pristupačno; u zaglavlju je samo jezik) ----------
// Sprint 52 (odluka Kresimira 2. 12. 2026): tri jezika igrača – materinji (s kojeg uči u Lernenu; zadano = sučelje, uvijek promjenjiv),
// sučelje (gumbi, tekstovi) i jezik pitanja (igra: pitanja + karta – „Meine Spiele“ ispod)
function EinstellungenZeile() {
  const liste = useSprachListe();
  const [laeuft, setLaeuft] = useState(false);
  const [mutter, setMutter] = useState(() => mutterspracheGesetzt());
  const [inhalt, setInhalt] = useState(() => inhaltGewaehlt()); // 68-05: "" = kao sučelje; 75-01: "" = automatski (uređaj)
  // 75-01 (Kresimir 9. 12. 2026): jezik pitanja = ciljna skupina (hr-HR, hr-DACH, de-DE …) – isti izbornik, popis = aktivne skupine
  const [gruppen, setGruppen] = useState<Zielgruppe[]>([]);
  useEffect(() => {
    zielgruppenLaden()
      .then(setGruppen)
      .catch(() => {});
  }, []);
  const gruppeName = (id: string) => gruppen.find((g) => g.id === id)?.name ?? id;
  const flaggeZg = (id: string) => (/^[a-z]{2}-[A-Z]{2}$/.test(id) ? flagge(id) : "🌍"); // texte:ignore (znak) – dijaspora (DACH) bez jedne zastave
  const ui = uiSprache() === PSEUDO ? "" : uiSprache();
  // 72-05: zadane opcije kažu koji je to jezik („Wie die Oberfläche (Hrvatski)“) – bez kruga „kao sučelje / kao igra“
  const wieUi = `${t("fahrgast.mutter_wie_ui")} (${sprachName(aktuelleSprache())})`;
  const wieUiFragen = `${t("fahrgast.fragen_wie_ui")} (${inhaltGruppe() ? gruppeName(inhaltGruppe()) : sprachName(aktuelleSprache())})`;
  const wieSpiel = `${t("fahrgast.ui_wie_spiel")} · ${sprachName(spielSprache())}`; // 73-03: bez dvostrukih zagrada („Wie das Spiel (Deutsch (Deutschland))“)
  const uiFeld = liste.length > 1 && (
    <label className="fg-feld">
      <span>
        {t("fahrgast.ui_sprache")}
        <Tipp text={t("tipp.ui_sprache")} label={t("tipp.was_ist", { name: t("fahrgast.ui_sprache") })} />
      </span>
      <select
        value={ui}
        disabled={laeuft}
        onChange={(e) => {
          setLaeuft(true);
          spracheWaehlen(e.target.value);
        }}
      >
        <option value="">{wieSpiel}</option>
        {sprachGruppen(liste).map((g) => (
          <optgroup key={g.titel} label={g.titel}>
            {g.sprachen.map((s) => (
              <option key={s} value={s}>
                {flagge(s)} {sprachName(s)}
              </option>
            ))}
          </optgroup>
        ))}
      </select>
    </label>
  );
  return (
    <div className="kasten konto-box fg-einstellungen" id="fg-einstellungen">
      {/* 72-05: jedan izbornik jezika na vidiku; materinji jezik (Lernen) i jezik pitanja pod „Weitere Spracheinstellungen“ */}
      {uiFeld}
      <ThemeSchalter text />
      {/* 72-07: na mobitelu (< 400 px) 🔊 nije u zaglavlju – ovdje je uvijek */}
      <KlangSchalter text />
      {liste.length > 1 && (
        <details className="fg-sprache-mehr">
          <summary>{t("fahrgast.sprache_mehr")}</summary>
      {liste.length > 1 && (
        <label className="fg-feld">
          <span>
            {t("fahrgast.muttersprache")}
            <Tipp text={t("tipp.muttersprache")} label={t("tipp.was_ist", { name: t("fahrgast.muttersprache") })} />
          </span>
          <select
            value={mutter}
            onChange={(e) => {
              mutterspracheSetzen(e.target.value);
              setMutter(e.target.value);
            }}
          >
            <option value="">{wieUi}</option>
            {sprachGruppen(liste).map((g) => (
              <optgroup key={g.titel} label={g.titel}>
                {g.sprachen.map((sp) => (
                  <option key={sp} value={sp}>
                    {flagge(sp)} {sprachName(sp)}
                  </option>
                ))}
              </optgroup>
            ))}
          </select>
        </label>
      )}
      {/* 68-05 (Kresimir 6. 12. 2026): jezik pitanja za cijelu igru (vožnja, duel, grupe) – kao ostala dva izbornika; smije se mijenjati
          bilo kada (službena vožnja ostaje na jeziku na kojem je odvožena); profil + preglednik, zatim igra iznova */}
      {liste.length > 1 && (
        <label className="fg-feld">
          <span>
            {t("fahrgast.fragen_sprache")}
            <Tipp text={t("tipp.fragen_sprache_wahl")} label={t("tipp.was_ist", { name: t("fahrgast.fragen_sprache") })} />
          </span>
          <select
            value={inhalt}
            disabled={laeuft}
            onChange={async (e) => {
              const neu = e.target.value;
              setLaeuft(true);
              setInhalt(neu);
              await inhaltSpracheSpeichern(neu || null).catch(() => {});
              inhaltMerken(neu);
              window.location.reload();
            }}
          >
            <option value="">{wieUiFragen}</option>
            {gruppen.map((g) => (
              <option key={g.id} value={g.id}>
                {flaggeZg(g.id)} {g.name}
              </option>
            ))}
            {inhalt && !gruppen.some((g) => g.id === inhalt) && <option value={inhalt}>{inhalt}</option>}
          </select>
        </label>
      )}
        </details>
      )}
    </div>
  );
}

// ---------- Heimat ----------
// ---------- 44-05: jezik sučelja i igre igrača (odluke Kresimira 28. 11. 2026, O2: zadano = jezik igre) ----------
// Jezik sučelja (gumbi, natpisi) ≠ igra (karta, pitanja, tablica). Do 3 igre; „+ Sprache“ samo kad postoji igra koju igrač još nema
// (pravilo dodirljivosti), uklanjanje samo kad ima više od jedne. Nazivi jezika na samom tom jeziku (sprachName).
// 45-03 (odluka Kresimira 1. 12. 2026): jezik sučelja je u redu ispod naslova (EinstellungenZeile), ovdje ostaju igre.
function SpracheTeil({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const haupt = LIGEN.filter((s) => s.art === "haupt");
  const gewaehlt = (profil.spiele ?? []).map((id) => haupt.find((s) => s.id === id)).filter((s): s is (typeof haupt)[number] => !!s);
  const meine = gewaehlt.length ? gewaehlt : haupt.slice(0, 1);
  const weitere = haupt.filter((s) => !meine.includes(s));
  // 72-06 (odluka Kresimira 8. 12. 2026): izvorni naziv (44-05) + naziv na jeziku sučelja, kad se razlikuje – „Deutsch (Deutschland) · njemački“
  const name = (s: { sprache?: string }) => {
    const code = s.sprache ?? "de-DE";
    const izvorni = sprachName(code);
    let lokal = "";
    try {
      lokal = new Intl.DisplayNames([intlSprache()], { type: "language" }).of(code.slice(0, 2)) ?? "";
    } catch {}
    return lokal && !izvorni.toLowerCase().startsWith(lokal.toLowerCase()) ? `${izvorni} · ${lokal}` : izvorni;
  };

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
    <div className="kasten konto-box abstand" id="fg-sprache">
      <div className="fg-feld">
        <span>
          {t("fahrgast.meine_spiele")}
          <Tipp text={t("tipp.meine_spiele")} label={t("tipp.was_ist", { name: t("fahrgast.meine_spiele") })} />
        </span>
        <ul className="fg-spiele">
          {meine.map((s) => (
            <li key={s.id}>
              <span aria-hidden="true">{flagge(s.sprache)}</span> {name(s)}
              {meine.length > 1 && (
                <button
                  className="link-knopf"
                  type="button"
                  disabled={laeuft}
                  aria-label={t("fahrgast.spiel_entfernen", { name: name(s) })}
                  onClick={() => speichern(profil.ui_sprache ?? null, meine.filter((x) => x !== s).map((x) => x.id))}
                >
                  ✕
                </button>
              )}
            </li>
          ))}
        </ul>
        {weitere.length > 0 && meine.length < 3 && (
          <select
            value=""
            disabled={laeuft}
            aria-label={t("fahrgast.spiel_dazu")}
            onChange={(e) => e.target.value && speichern(profil.ui_sprache ?? null, [...meine.map((x) => x.id), e.target.value])}
          >
            <option value="">{t("fahrgast.spiel_dazu")}</option>
            {weitere.map((s) => (
              <option key={s.id} value={s.id}>
                {flagge(s.sprache)} {name(s)}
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
      <div className="kasten konto-box abstand" id="fg-heimat">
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

// popis mjesta (GeoNames, public/orte/*.json) učitava se tek kad igrač počne tražiti; ključevi za pretragu unaprijed
type OrtEintrag = [string, string, string]; // [Ort, Region, „PLZ PLZ …“]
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

  useEffect(() => {
    if (!q.trim() || ORT_CACHE[land]) return;
    let aktiv = true;
    setLaden(true);
    setFehler(false);
    fetch(`/orte/${land.toLowerCase()}.json`)
      .then((r) => r.json())
      .then((d: { orte: OrtEintrag[] }) => {
        ORT_CACHE[land] = d.orte.map((e) => ({ e, a: schluessel(e[0], false), b: schluessel(e[0], true), plz: e[2].split(" ") }));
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
          {Object.keys(LAENDER).map((k) => (
            <option key={k} value={k}>
              {landName(k)}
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
function fahrtZeilen(alle: MeineFahrt[]): FahrtbuchZeile[] {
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

// Test 24. 11. 2026 (odluke Kresimira): 6 liga u dva reda po tri; odabrana liga mijenja Fahrtenbuch i Bilanz
// 37-12b (odluka Kresimira 27. 11. 2026): iz Statistik („Beste Fahrten“) otvori taj dan u Fahrtenbuchu (liga + dan)
let fahrtWunsch: { spiel: string; d: string } | null = null;
export function fahrtenbuchOeffnen(d: string, spiel: string) {
  fahrtWunsch = { spiel, d };
  const q = new URLSearchParams(window.location.search);
  q.set("fahrt", d); // Fahrtenbuch otvara dan iz adrese (?fahrt=JJJJ-MM-DD)
  window.history.replaceState(window.history.state, "", `${window.location.pathname}?${q.toString()}`);
  window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "fahrgast" }));
}

function FahrtenTeil({ fahrten, archiv }: { fahrten: MeineFahrt[]; archiv: boolean }) {
  const [spiel, setSpiel] = useState(() => fahrtWunsch?.spiel ?? SPIEL_ID);
  useEffect(() => {
    if (!fahrtWunsch) return;
    fahrtWunsch = null;
    // nakon prikaza stranice skok na Fahrtenbuch (stranica se otvara na vrhu)
    const id = window.setTimeout(() => document.querySelector(".fb-kal-kopf")?.scrollIntoView({ block: "start" }), 250);
    return () => window.clearTimeout(id);
  }, []);
  const [liga, setLiga] = useState<Liga | null>(L);
  useEffect(() => {
    if (spiel === L.id) return setLiga(L);
    setLiga(null);
    let weg = false;
    ligaLaden(spiel)
      .then((x) => !weg && setLiga(x))
      .catch(() => !weg && setLiga(null));
    return () => {
      weg = true;
    };
  }, [spiel]);
  const meine = fahrten.filter((f) => f.spiel === spiel);
  return (
    <>
      {LIGEN.length > 1 && (
        <div className="mehr-raster" id="fg-fahrtenbuch" role="tablist" aria-label={t("fahrgast.liga_aria")}>
          {LIGEN.map((s) => (
            <button key={s.id} role="tab" aria-selected={s.id === spiel} className="knopf" onClick={() => setSpiel(s.id)}>
              {ligaName(s)}
            </button>
          ))}
        </div>
      )}
      <Fahrtenbuch key={spiel} liste={fahrtZeilen(meine)} archiv={archiv} spiel={spiel} />
      {liga && liga.id === spiel ? <BilanzTeil fahrten={meine} liga={liga} /> : <p className="leise">{t("allgemein.laedt")}</p>}
    </>
  );
}

function BilanzTeil({ fahrten, liga }: { fahrten: MeineFahrt[]; liga: Liga }) {
  const b = bilanz(fahrten, liga);
  return (
    <>
      {/* Test 24. 11. 2026: bez naslova „Deine Bilanz · …“ – liga je odabrana gumbom iznad; 9. polje = Deine Karte */}
      {/* Sprint 37-10 (odluka Kresimira 27. 11. 2026): svaka pločica otvara stranicu Statistik na svom odjeljku */}
      <div className="kacheln breit" id="fg-bilanz">
        <button type="button" className="kachel" onClick={() => statistikOeffnen("fahrten", liga.id)}>
          <b>{b.fahrten}</b>
          <span>{t("stat.offizielle_fahrten")}</span>
        </button>
        <button type="button" className="kachel" onClick={() => statistikOeffnen("beste", liga.id)}>
          <b>{t("einheit.km", { n: fmtZahl(Math.round(b.weiteste)) })}</b>
          <span>{t("stat.weiteste_fahrt")}</span>
        </button>
        <button type="button" className="kachel" onClick={() => statistikOeffnen("karte", liga.id)}>
          <b>{landProzText(b.proz)}</b>
          <span>{t("stat.land_erobert")}</span>
        </button>
        <button type="button" className="kachel" onClick={() => statistikOeffnen("serien", liga.id)}>
          <b>{b.aktuell}</b>
          <span>{t("stat.serie")}</span>
        </button>
        <button type="button" className="kachel" onClick={() => statistikOeffnen("serien", liga.id)}>
          <b>{b.best}</b>
          <span>{t("stat.laengste_serie")}</span>
        </button>
        <button type="button" className="kachel" onClick={() => statistikOeffnen("blitz", liga.id)}>
          <b>{b.geblitzt}</b>
          <span>{t("stat.geblitzt")}</span>
        </button>
        <button type="button" className="kachel" onClick={() => statistikOeffnen("verlauf", liga.id)}>
          <b>{prozText(b.schnitt)}</b>
          <span>{t("stat.schnitt_tag")}</span>
        </button>
        <button type="button" className="kachel" onClick={() => statistikOeffnen("beste", liga.id)}>
          <b>{prozText(b.besterTag)}</b>
          <span>{t("stat.bester_tag")}</span>
        </button>
        {/* Sprint 29 (D1): Karte više nije u navigaciji – ovdje (prikazuje kartu lige iz zaglavlja) */}
        <button type="button" className="kachel" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "karte" }))}>
          <b aria-hidden>🗺️</b>
          <span>{t("pfad.deine_karte")}</span>
        </button>
      </div>
      {b.nichtOffiziell > 0 && (
        <p className="leise klein">
          {/* Sprint 25 (J7): gramatika + kraće */}
          {tn("stat.nicht_offiziell", b.nichtOffiziell)}
        </p>
      )}
    </>
  );
}

// ---------- podaci: izvoz i brisanje (DSGVO) ----------
function DatenTeil({ anonym }: { anonym: boolean }) {
  const [frage, setFrage] = useState(false);
  useVersionSperre(frage); // Sprint 40: otvorena potvrda brisanja
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  // Sprint 32 (N3): prije brisanja reći što biva s Aboom i s ligama koje igrač organizira – kako poslužitelj stvarno radi
  // (laufendes Abo: brisanje se odbija dok se ne otkaže; vlastite Freundesligen: organizacija ide sljedećem članu)
  const [folgen, setFolgen] = useState<{ abo: boolean; ligen: number } | null>(null);
  useEffect(() => {
    if (!frage) return;
    Promise.all([meinStatus().catch(() => null), meineLigen().catch(() => null)]).then(([st, l]) =>
      setFolgen({
        abo: !!st?.abo?.aktiv && st.abo.quelle === "abo" && !st.abo.gekuendigt_zum,
        ligen: l?.ligen.filter((x) => x.rolle === "besitzer").length ?? 0,
      })
    );
  }, [frage]);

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
        ) : (
          <div className="fg-loeschen fg-daten-gefahr">
            <p>
              {tx(anonym ? "daten.wirklich_profil" : "daten.wirklich_konto", { frage: <b key="f">{t("daten.wirklich_loeschen")}</b> })}
              
            </p>
            {folgen?.abo && <p className="meldung klein">{t("daten.abo_zuerst")}</p>}
            {folgen && folgen.ligen > 0 && (
              <p className="leise klein">
                {tn("daten.ligen_gehen", folgen.ligen)}
              </p>
            )}
            <div className="zeile">
              <button className="knopf" type="button" disabled={laeuft} onClick={() => setFrage(false)}>
                {t("allgemein.abbrechen")}
              </button>
              <button className="knopf gefahr" type="button" disabled={laeuft} onClick={loeschen}>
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
  useEffect(() => {
    const d = ref.current;
    if (d && !d.open) d.showModal();
  }, []);
  return (
    <dialog
      ref={ref}
      className="konto-dialog"
      aria-labelledby="konto-dialog-titel"
      onClose={zu}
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
