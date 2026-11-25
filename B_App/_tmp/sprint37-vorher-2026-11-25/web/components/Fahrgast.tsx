"use client";
// Fahrgast – podaci o putniku (Sprint 02e, odluke Kresimira 18. 11. 2026). Otvara ga ikona 👤 u zaglavlju.
// - javno ime: Spitzname ili „Fahrgast-“ + 8 znamenki; skriveni ID (UUID) se nikad ne prikazuje; pravo ime ne pitamo nikad
// - Heimat: zadano „Zuhause“ (bez podataka); po želji Heimatbahnhof (samo naše stanice) i/ili Ort (GeoNames);
//   PLZ služi samo za pretragu – sprema se mjesto i pokrajina
// - bilanca iz službenih vožnji na serveru; izvoz podataka i brisanje računa (DSGVO)
// - od 04e (odluka Kresimira 19. 11. 2026) ovdje je i statistika (prije kartica Statistik): Ø, najbolji dan, popis vožnji;
//   u lokalnom prototipu (bez servera) statistika iz preglednika; gumb „So funktioniert's“
import { PfadZeile } from "./Pfad";
import { useEffect, useMemo, useRef, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { ANSICHT_EVENT, KONTO_DIALOG_EVENT, KontoBox, hinweisMerken, kontoDialogWunschHolen } from "./Konto";
import { RegelnKnopf, StatistikTeil, type FahrtZeile } from "./Ansichten";
import Fahrtenbuch, { type FahrtbuchZeile } from "./Fahrtenbuch";
import { AboTeil } from "./Abo";
import { ErfolgeTeil } from "./Erfolge";
import { ABO_EVENT } from "@/lib/abo";
import { anteilDeutschland } from "@/lib/felder";
import { zonenDatum } from "@/lib/fahrt";
import { D, SPIEL_ID, prozText } from "@/lib/spieldaten";
import { L, LIGEN, ligaLaden, ligaName, type Liga } from "@/lib/liga";
import { LAENDER, REGIONEN, regionName } from "@/lib/regionen";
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
  zadanoIme,
  meinStatus,
  meineLigen,
  type Konto,
  type MeineFahrt,
  type Profil,
} from "@/lib/server";

const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
// Test 24. 11. 2026: traka skokova (SPRUENGE) maknuta – stranica je kraća; id-ovi fg-… ostaju za bereichZeigen
type ProfilTeil = Partial<Omit<Profil, "fahrgast_nr">>;

export function FahrgastAnsicht({ nav }: { nav: React.ReactNode }) {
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
      .then((p) => (p ? setProfil(p) : setFehler("Dein Fahrgast-Profil wurde nicht gefunden.")))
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
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        {/* Test 24. 11. 2026 (Kresimir): Spitzname desno u retku naslova; „✓ angemeldet“ maknut (kvačica je u zaglavlju) */}
        <PfadZeile
          titel="Fahrgast"
          rechts={
            SERVER_AKTIV && profil ? (
              <>
                <b>{anzeigeName(profil)}</b>
                {/* Test 24. 11. 2026 (odluka Kresimira): Konto, Abo, Zahlung & Rechnungen i podaci u dijalogu */}
                {/* Test 24. 11. 2026 (Kresimir): „Konto & Abo“ zeleno, isti zeleni kao gumb stanja Aboa u dijalogu */}
                <button className="knopf klein gruen" onClick={() => setKontoOffen(true)} aria-haspopup="dialog">
                  Konto &amp; Abo
                </button>
              </>
            ) : null
          }
        />
        {!SERVER_AKTIV ? (
          <>
            <p className="leise">Im lokalen Prototyp (ohne Server) gibt es keine Fahrgast-Daten – hier deine Fahrten auf diesem Gerät.</p>
            <StatistikTeil />
            <h3 className="abstand">Hilfe</h3>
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
            {fahrten ? <FahrtenTeil fahrten={fahrten} archiv={archiv} /> : <p className="leise">Lädt …</p>}
            {!profil && !fehler && <p className="leise">Lädt …</p>}
            {profil && (
              <>
                <NameTeil profil={profil} setProfil={setProfil} />
                <HeimatTeil profil={profil} setProfil={setProfil} />
              </>
            )}
            {/* Test 24. 11. 2026: Konto, Abo i podaci više nisu na dnu – u dijalogu „Konto“ (gumb gore); „Hilfe“ maknuta */}
            {kontoOffen && <KontoDialog anonym={konto?.anonym ?? true} zu={() => setKontoOffen(false)} />}
          </>
        )}
      </section>
      <Fuss />
    </main>
  );
}

// ---------- ime ----------
function NameTeil({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [wert, setWert] = useState(profil.spitzname ?? "");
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
      setOk(p.spitzname ? "Gespeichert ✓" : `Du heißt wieder ${zadanoIme(p.fahrgast_nr)}.`);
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
      <div className="konto-box abstand" id="fg-name">
        <form className="fg-name-form" onSubmit={(e) => speichern(wert.trim() || null, e)}>
          <div className="fg-name-reihe">
          <input
            value={wert}
            onChange={(e) => {
              setWert(e.target.value);
              setMeldung(null);
              setOk(null);
            }}
            placeholder="Spitzname"
            aria-label="Spitzname (3–20 Zeichen)"
            maxLength={20}
            autoComplete="nickname"
          />
          <OnlineSchalter profil={profil} setProfil={setProfil} />
          </div>
          <div className="zeile">
            <button className="knopf haupt" disabled={laeuft || wert.trim() === (profil.spitzname ?? "")}>
              {laeuft ? "…" : "Speichern"}
            </button>
            <button className="knopf" type="button" disabled={laeuft || !profil.spitzname} onClick={() => speichern(null)}>
              Entfernen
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
        <span>Online zeigen</span>
      </label>
      {meldung && <p className="meldung">{meldung}</p>}
    </>
  );
}

// ---------- Heimat ----------
function HeimatTeil({ profil, setProfil }: { profil: Profil; setProfil: (p: Profil) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const stationen = useMemo(() => [...D.netz.orte].sort((a, b) => a.name.localeCompare(b.name, "de")), []);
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
      <div className="konto-box abstand" id="fg-heimat">
        <label className="fg-feld">
          <span>
            Heimatbahnhof
            {profil.heimat_station && (
              <>
                {" · "}
                {/* 05d: poveznica na stranicu stanice (Worker, /de/bahnhof/…) – odluka Kresimira 19. 11. 2026 */}
                <a className="klein" href={`/de/bahnhof/${profil.heimat_station.replace(/_/g, "-")}/`}>
                  Bahnhofsseite
                </a>
              </>
            )}
          </span>
          <select value={profil.heimat_station ?? ""} disabled={laeuft} onChange={(e) => speichern({ heimat_station: e.target.value || null })}>
            <option value="">– keiner –</option>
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
              Ort entfernen
            </button>
          )}
          {!zuhause && (
            <button
              className="knopf"
              type="button"
              disabled={laeuft}
              onClick={() => speichern({ heimat_station: null, heimat_ort: null, heimat_region: null })}
            >
              Heimat löschen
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
      <span>Ort (freiwillig)</span>
      <div className="fg-ort">
        <select value={land} disabled={disabled} onChange={(e) => setLand(e.target.value)} aria-label="Land">
          {Object.entries(LAENDER).map(([k, v]) => (
            <option key={k} value={k}>
              {v}
            </option>
          ))}
        </select>
        <input value={q} disabled={disabled} onChange={(e) => setQ(e.target.value)} placeholder="Ort oder PLZ" inputMode="search" autoComplete="off" />
      </div>
      {laden && <p className="leise klein">Ortsliste wird geladen …</p>}
      {fehler && <p className="meldung">Die Ortsliste konnte nicht geladen werden.</p>}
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
                  {REGIONEN[land]?.[r]} · {plz.split(" ")[0]}
                  {plz.includes(" ") ? " …" : ""}
                </span>
              </button>
            </li>
          ))}
        </ul>
      )}
      {q.trim().length >= 2 && !laden && !fehler && ORT_CACHE[land] && treffer.length === 0 && (
        <p className="leise klein">Kein Ort gefunden.</p>
      )}
      <p className="leise klein">Ortsliste: GeoNames (CC BY 4.0)</p>
    </div>
  );
}

// ---------- bilanca ----------
const tagNr = (iso: string) => Math.round(Date.parse(`${iso}T12:00:00Z`) / 86400000);

// službene vožnje kao redci popisa (najnovije prve); rezultat dana = (Hin + Rück km²) / (Hin + Rück moguće)
// (Rück samo u starim vožnjama do 20. 11. 2026)
function fahrtZeilen(alle: MeineFahrt[]): FahrtbuchZeile[] {
  return alle
    .filter((f) => !f.superseded_at && f.hin_result)
    .map((f) => {
      const h = f.hin_result;
      const r = f.rueck_result;
      const km2 = (h.km2 ?? 0) + (r?.km2 ?? 0);
      const moeglich = (h.moeglich ?? 0) + (r?.moeglich ?? 0);
      return {
        spiel: f.spiel,
        datum: f.datum,
        von: f.origin,
        nach: f.destination,
        proz: moeglich ? (100 * km2) / moeglich : 0,
        km2,
        km: (h.km ?? 0) + (r?.km ?? 0),
        hin: { proz: h.proz ?? 0, radar: !!h.radar },
        rueck: r ? { proz: r.proz ?? 0, radar: !!r.radar, meister: !!r.meister } : null,
      };
    })
    .sort((a, b) => b.datum.localeCompare(a.datum));
}

function bilanz(alle: MeineFahrt[], liga: Liga) {
  const off = alle.filter((f) => !f.superseded_at);
  const ids = off.flatMap((f) => [...(f.hin_result?.ids ?? []), ...(f.rueck_result?.ids ?? [])]);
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
  const aktuell = vorher !== null && tagNr(zonenDatum(Date.now())) - vorher <= 1 ? lauf : 0;
  return {
    fahrten: off.length,
    weiteste: Math.max(0, ...off.map((f) => (f.hin_result?.radar ? 0 : (f.hin_result?.km ?? 0) + (f.rueck_result?.km ?? 0)))),
    geblitzt: off.filter((f) => f.hin_result?.radar || f.rueck_result?.radar).length,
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
function FahrtenTeil({ fahrten, archiv }: { fahrten: MeineFahrt[]; archiv: boolean }) {
  const [spiel, setSpiel] = useState(SPIEL_ID);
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
        <div className="mehr-raster" id="fg-fahrtenbuch" role="tablist" aria-label="Liga">
          {LIGEN.map((s) => (
            <button key={s.id} role="tab" aria-selected={s.id === spiel} className={s.id === spiel ? "knopf haupt" : "knopf"} onClick={() => setSpiel(s.id)}>
              {/* Test 24. 11. 2026 (odluka Kresimira): na uskom ekranu kratko („Nord“), „Regio“ se podrazumijeva */}
              <span className="name-lang">{ligaName(s)}</span>
              <span className="name-kurz">{s.art === "regio" ? s.kurz || ligaName(s) : ligaName(s)}</span>
            </button>
          ))}
        </div>
      )}
      <Fahrtenbuch key={spiel} liste={fahrtZeilen(meine)} archiv={archiv} />
      {liga && liga.id === spiel ? <BilanzTeil fahrten={meine} liga={liga} /> : <p className="leise">Lädt …</p>}
    </>
  );
}

function BilanzTeil({ fahrten, liga }: { fahrten: MeineFahrt[]; liga: Liga }) {
  const b = bilanz(fahrten, liga);
  const regio = liga.info.art === "regio";
  return (
    <>
      {/* Test 24. 11. 2026: bez naslova „Deine Bilanz · …“ – liga je odabrana gumbom iznad; 9. polje = Deine Karte */}
      <div className="stat-kacheln" id="fg-bilanz">
        <div>
          <b>{b.fahrten}</b>
          <span>Offizielle Fahrten</span>
        </div>
        <div>
          <b>{Math.round(b.weiteste).toLocaleString("de-DE")} km</b>
          <span>Weiteste Fahrt</span>
        </div>
        <div>
          <b>{prozText(b.proz)}</b>
          <span>{regio ? `${liga.info.kurz || "Region"} erobert` : "Deutschland erobert"}</span>
        </div>
        <div>
          <b>{b.aktuell}</b>
          <span>Serie (Tage)</span>
        </div>
        <div>
          <b>{b.best}</b>
          <span>Längste Serie</span>
        </div>
        <div>
          <b>{b.geblitzt}</b>
          <span>📸 Geblitzt</span>
        </div>
        <div>
          <b>{prozText(b.schnitt)}</b>
          <span>Ø pro Tag</span>
        </div>
        <div>
          <b>{prozText(b.besterTag)}</b>
          <span>Bester Tag</span>
        </div>
        {/* Sprint 29 (D1): Karte više nije u navigaciji – ovdje (prikazuje kartu lige iz zaglavlja) */}
        <button type="button" className="stat-karte" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "karte" }))}>
          <b aria-hidden>🗺️</b>
          <span>Deine Karte</span>
        </button>
      </div>
      {b.nichtOffiziell > 0 && (
        <p className="leise klein">
          {/* Sprint 25 (J7): gramatika + kraće */}
          Dazu {b.nichtOffiziell} {b.nichtOffiziell === 1 ? "Fahrt" : "Fahrten"} „nicht offiziell“ – {b.nichtOffiziell === 1 ? "zählt" : "zählen"} nicht.
        </p>
      )}
    </>
  );
}

// ---------- podaci: izvoz i brisanje (DSGVO) ----------
function DatenTeil({ anonym }: { anonym: boolean }) {
  const [frage, setFrage] = useState(false);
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
      a.download = `wieweit-meine-daten-${zonenDatum(Date.now())}.json`;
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
      hinweisMerken(anonym ? "Gelöscht ✓ Dein Profil und alle deine Fahrten sind gelöscht." : "Gelöscht ✓ Dein Konto und alle deine Fahrten sind gelöscht.");
      window.location.href = "/";
    } catch (e) {
      setMeldung(text(e));
      setLaeuft(false);
    }
  }

  const was = anonym ? "Meine Daten löschen" : "Konto löschen";
  return (
    <>
      <div className="konto-box" id="fg-daten">
        <button className="knopf" type="button" disabled={laeuft} onClick={herunterladen}>
          Meine Daten herunterladen
        </button>
        {!frage ? (
          <button className="knopf" type="button" disabled={laeuft} onClick={() => setFrage(true)}>
            {was} …
          </button>
        ) : (
          <div className="fg-loeschen">
            <p>
              <b>Wirklich löschen?</b> {anonym ? "Dein Fahrgast-Profil" : "Dein Konto, dein Fahrgast-Name"} und alle deine Fahrten werden
              endgültig gelöscht – auf dem Server und auf diesem Gerät. Das lässt sich nicht rückgängig machen.
            </p>
            {folgen?.abo && <p className="meldung klein">Du hast ein laufendes Abo – kündige es zuerst (Konto → Abo).</p>}
            {folgen && folgen.ligen > 0 && (
              <p className="leise klein">
                {folgen.ligen === 1 ? "Deine Freundesliga geht" : `Deine ${folgen.ligen} Freundesligen gehen`} an das nächste Mitglied.
              </p>
            )}
            <div className="zeile">
              <button className="knopf" type="button" disabled={laeuft} onClick={() => setFrage(false)}>
                Abbrechen
              </button>
              <button className="knopf fg-rot" type="button" disabled={laeuft} onClick={loeschen}>
                {laeuft ? "…" : "Endgültig löschen"}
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
        <h2 id="konto-dialog-titel">Konto &amp; Abo</h2>
        <button className="pfad-zurueck" onClick={() => ref.current?.close()} aria-label="Schließen">
          ✕
        </button>
      </div>
      <KontoBox />
      <AboTeil anonym={anonym} />
      <DatenTeil anonym={anonym} />
    </dialog>
  );
}
