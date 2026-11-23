"use client";
// Fahrgast – podaci o putniku (Sprint 02e, odluke Kresimira 18. 11. 2026). Otvara ga ikona 👤 u zaglavlju.
// - javno ime: Spitzname ili „Fahrgast-“ + 8 znamenki; skriveni ID (UUID) se nikad ne prikazuje; pravo ime ne pitamo nikad
// - Heimat: zadano „Zuhause“ (bez podataka); po želji Heimatbahnhof (samo naše stanice) i/ili Ort (GeoNames);
//   PLZ služi samo za pretragu – sprema se mjesto i pokrajina
// - bilanca iz službenih vožnji na serveru; izvoz podataka i brisanje računa (DSGVO)
// - od 04e (odluka Kresimira 19. 11. 2026) ovdje je i statistika (prije kartica Statistik): Ø, najbolji dan, popis vožnji;
//   u lokalnom prototipu (bez servera) statistika iz preglednika; gumb „So funktioniert's“
import { useEffect, useMemo, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { KontoBox, bereichZeigen, hinweisMerken, type FahrgastBereich } from "./Konto";
import { RegelnKnopf, StatistikTeil, type FahrtZeile } from "./Ansichten";
import Fahrtenbuch, { type FahrtbuchZeile } from "./Fahrtenbuch";
import { AboTeil } from "./Abo";
import { ErfolgeTeil } from "./Erfolge";
import { ABO_EVENT } from "@/lib/abo";
import { anteilDeutschland } from "@/lib/felder";
import { zonenDatum } from "@/lib/fahrt";
import { D, DE_KM2, FM, REGIO, SPIEL_ID, ST, prozText } from "@/lib/spieldaten";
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
  type Konto,
  type MeineFahrt,
  type Profil,
} from "@/lib/server";

const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
// Sprint 15 (B2, prijedlog Claude, potvrdio Kresimir 20. 11. 2026): brzi skokovi ispod naslova
const SPRUENGE: [FahrgastBereich, string][] = [
  ["konto", "Konto"],
  ["abo", "Abo"],
  ["fahrtenbuch", "Fahrtenbuch"],
  ["erfolge", "Erfolge"], // Sprint 20
  ["bilanz", "Bilanz"],
  ["name", "Profil"],
  ["daten", "Daten"],
];
type ProfilTeil = Partial<Omit<Profil, "fahrgast_nr">>;

export function FahrgastAnsicht({ nav }: { nav: React.ReactNode }) {
  const [profil, setProfil] = useState<Profil | null>(null);
  const [konto, setKonto] = useState<Konto | null>(null);
  const [fahrten, setFahrten] = useState<MeineFahrt[] | null>(null);
  const [archiv, setArchiv] = useState(false); // 06a: pravo na detalje starijih vožnji
  const [fehler, setFehler] = useState<string | null>(null);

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
        <h2 className="ansicht-titel">Fahrgast</h2>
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
            <nav className="fg-spruenge" aria-label="Bereiche">
              {SPRUENGE.map(([b, name]) => (
                <button key={b} type="button" onClick={() => bereichZeigen(b)}>
                  {name}
                </button>
              ))}
            </nav>
            {fehler && <p className="meldung">{fehler}</p>}
            <KontoBox titel />
            <h3 className="abstand" id="fg-abo">
              Abo
            </h3>
            <AboTeil anonym={konto?.anonym ?? true} />
            {fahrten && (
              <>
                <h3 className="abstand" id="fg-fahrtenbuch">
                  Fahrtenbuch
                </h3>
                <Fahrtenbuch liste={fahrtZeilen(fahrten)} archiv={archiv} />
              </>
            )}
            {/* Sprint 20 (odluke Kresimira 23. 11. 2026): Bahnpunkte, razina, Erfolge po ligi, značke */}
            <h3 className="abstand" id="fg-erfolge">
              Erfolge &amp; Bahnpunkte
            </h3>
            <ErfolgeTeil />
            {/* Sprint 12: bilanca aktivne lige, Fahrtenbuch svih liga */}
            <BilanzTeil fahrten={fahrten && fahrten.filter((f) => f.spiel === SPIEL_ID)} anonym={konto?.anonym ?? true} />
            {!profil && !fehler && <p className="leise">Lädt …</p>}
            {profil && (
              <>
                <NameTeil profil={profil} setProfil={setProfil} />
                <HeimatTeil profil={profil} setProfil={setProfil} />
              </>
            )}
            <DatenTeil anonym={konto?.anonym ?? true} />
            <h3 className="abstand">Hilfe</h3>
            <RegelnKnopf />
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
      setOk(p.spitzname ? "Gespeichert ✓" : `Du heißt wieder Fahrgast-${p.fahrgast_nr}.`);
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <>
      <h3 className="abstand" id="fg-name">
        Dein Name im Spiel
      </h3>
      <div className="konto-box">
        <p className="fg-name">{anzeigeName(profil)}</p>
        <p className="leise klein">
          So sehen dich andere in deinen Freundesligen. Deinen echten Namen fragen wir nie. Ohne Spitzname heißt du
          Fahrgast-{profil.fahrgast_nr}.
        </p>
        <form className="eingabe" onSubmit={(e) => speichern(wert.trim() || null, e)}>
          <input
            value={wert}
            onChange={(e) => {
              setWert(e.target.value);
              setMeldung(null);
              setOk(null);
            }}
            placeholder="Spitzname (3–20 Zeichen)"
            maxLength={20}
            autoComplete="nickname"
          />
          <button className="knopf haupt" disabled={laeuft || wert.trim() === (profil.spitzname ?? "")}>
            {laeuft ? "…" : "Speichern"}
          </button>
        </form>
        {profil.spitzname && (
          <button className="knopf" type="button" disabled={laeuft} onClick={() => speichern(null)}>
            Spitzname entfernen
          </button>
        )}
        {ok && <p className="konto-ok">{ok}</p>}
        {meldung && <p className="meldung">{meldung}</p>}
        <OnlineSchalter profil={profil} setProfil={setProfil} />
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
        <span>Online-Status zeigen</span>
      </label>
      <p className="leise klein">Mitspieler aus deinen Freundesligen sehen dann 🟢, wenn du gerade spielst. Standard: aus.</p>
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
      <h3 className="abstand" id="fg-heimat">
        Heimat
      </h3>
      <div className="konto-box">
        <p>
          {zuhause ? (
            <>
              🏠 <b>Zuhause</b> – keine Angaben.
            </>
          ) : (
            <>
              {profil.heimat_station && (
                <>
                  🚉 <b>{ST[profil.heimat_station]?.name ?? profil.heimat_station}</b>{" "}
                  {/* 05d: poveznica na stranicu stanice (Worker, /de/bahnhof/…) – odluka Kresimira 19. 11. 2026 */}
                  <a className="klein" href={`/de/bahnhof/${profil.heimat_station.replace(/_/g, "-")}/`}>
                    Bahnhofsseite
                  </a>
                </>
              )}
              {profil.heimat_station && profil.heimat_ort && " · "}
              {profil.heimat_ort && (
                <>
                  📍 <b>{profil.heimat_ort}</b> <span className="leise">({regionName(profil.heimat_region)})</span>
                </>
              )}
            </>
          )}
        </p>
        <p className="leise klein">
          Freiwillig. Wir speichern nur den Bahnhof und/oder den Ort mit Bundesland bzw. Kanton – keine Adresse, keine Postleitzahl.
        </p>
        <label className="fg-feld">
          <span>Heimatbahnhof</span>
          <select value={profil.heimat_station ?? ""} disabled={laeuft} onChange={(e) => speichern({ heimat_station: e.target.value || null })}>
            <option value="">– keiner –</option>
            {stationen.map((s) => (
              <option key={s.id} value={s.id}>
                {s.name}
              </option>
            ))}
          </select>
        </label>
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
              Zurück zu „Zuhause“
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

function bilanz(alle: MeineFahrt[]) {
  const off = alle.filter((f) => !f.superseded_at);
  const ids = off.flatMap((f) => [...(f.hin_result?.ids ?? []), ...(f.rueck_result?.ids ?? [])]);
  const g = anteilDeutschland(ids, FM, DE_KM2);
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

function BilanzTeil({ fahrten, anonym }: { fahrten: MeineFahrt[] | null; anonym: boolean }) {
  if (!fahrten)
    return (
      <>
        <h3 className="abstand" id="fg-bilanz">
          Deine Bilanz
        </h3>
        <p className="leise">Lädt …</p>
      </>
    );
  const b = bilanz(fahrten);
  return (
    <>
      <h3 className="abstand" id="fg-bilanz">
        Deine Bilanz
      </h3>
      <div className="stat-kacheln">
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
          <span>{REGIO ? `${D.spiel?.kurz ?? "Region"} erobert` : "Deutschland erobert"}</span>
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
        <div>
          <b>{Math.round(b.km2 / 1000).toLocaleString("de-DE")}k</b>
          <span>km² gesamt</span>
        </div>
      </div>
      {b.nichtOffiziell > 0 && (
        <p className="leise klein">
          Dazu {b.nichtOffiziell} {b.nichtOffiziell === 1 ? "Fahrt" : "Fahrten"} „nicht offiziell“ (am selben Tag schon früher gefahren) – zählen nicht.
        </p>
      )}
      <p className="leise klein">
        Gezählt werden deine offiziellen Fahrten auf dem Server
        {anonym ? " – bisher nur von diesem Gerät. Mit deiner E-Mail siehst du sie auf allen Geräten." : "."}
      </p>
    </>
  );
}

// ---------- podaci: izvoz i brisanje (DSGVO) ----------
function DatenTeil({ anonym }: { anonym: boolean }) {
  const [frage, setFrage] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);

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
      hinweisMerken("Gelöscht ✓ Dein Konto und alle deine Fahrten sind entfernt. Du spielst jetzt als neuer Fahrgast.");
      window.location.href = "/";
    } catch (e) {
      setMeldung(text(e));
      setLaeuft(false);
    }
  }

  const was = anonym ? "Meine Daten löschen" : "Konto löschen";
  return (
    <>
      <h3 className="abstand" id="fg-daten">
        Deine Daten
      </h3>
      <div className="konto-box">
        <p className="leise klein">
          Alles, was der Server über dich speichert: Fahrgast-Name, Heimat, deine offiziellen Fahrten und Antworten
          {anonym ? "" : " und deine E-Mail-Adresse"}.
        </p>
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
