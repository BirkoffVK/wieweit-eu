"use client";
// Fahrgast – podaci o putniku (Sprint 02e, odluke Kresimira 18. 11. 2026). Otvara ga ikona 👤 u zaglavlju.
// - javno ime: Spitzname ili „Fahrgast-“ + 8 znamenki; skriveni ID (UUID) se nikad ne prikazuje; pravo ime ne pitamo nikad
// - Heimat: zadano „Zuhause“ (bez podataka); po želji Heimatbahnhof (samo naše stanice) i/ili Ort (GeoNames);
//   PLZ služi samo za pretragu – sprema se mjesto i pokrajina
// - bilanca iz službenih vožnji na serveru; izvoz podataka i brisanje računa (DSGVO)
import { useEffect, useMemo, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { KontoBox, hinweisMerken } from "./Konto";
import { anteilDeutschland } from "@/lib/felder";
import { zonenDatum } from "@/lib/fahrt";
import { D, DE_KM2, FM, ST, prozText } from "@/lib/spieldaten";
import { LAENDER, REGIONEN, regionName } from "@/lib/regionen";
import {
  SERVER_AKTIV,
  anzeigeName,
  datenExport,
  kontoLaden,
  kontoLoeschen,
  meineFahrten,
  profilLaden,
  profilSpeichern,
  type Konto,
  type MeineFahrt,
  type Profil,
} from "@/lib/server";

const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
type ProfilTeil = Partial<Omit<Profil, "fahrgast_nr">>;

export function FahrgastAnsicht({ nav }: { nav: React.ReactNode }) {
  const [profil, setProfil] = useState<Profil | null>(null);
  const [konto, setKonto] = useState<Konto | null>(null);
  const [fahrten, setFahrten] = useState<MeineFahrt[] | null>(null);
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
  }, []);

  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h2 className="ansicht-titel">Fahrgast</h2>
        {!SERVER_AKTIV ? (
          <p className="leise">Im lokalen Prototyp (ohne Server) gibt es keine Fahrgast-Daten.</p>
        ) : (
          <>
            {fehler && <p className="meldung">{fehler}</p>}
            {!profil && !fehler && <p className="leise">Lädt …</p>}
            {profil && (
              <>
                <NameTeil profil={profil} setProfil={setProfil} />
                <HeimatTeil profil={profil} setProfil={setProfil} />
              </>
            )}
            <BilanzTeil fahrten={fahrten} anonym={konto?.anonym ?? true} />
            <h3 className="abstand">Konto</h3>
            <KontoBox />
            <DatenTeil anonym={konto?.anonym ?? true} />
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
      <h3 className="abstand">Dein Name im Spiel</h3>
      <div className="konto-box">
        <p className="fg-name">{anzeigeName(profil)}</p>
        <p className="leise klein">
          So sehen dich später andere Fahrgäste (Reisen, Stammtisch). Deinen echten Namen fragen wir nie. Ohne Spitzname heißt du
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
      </div>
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
      <h3 className="abstand">Heimat</h3>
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
                  🚉 <b>{ST[profil.heimat_station]?.name ?? profil.heimat_station}</b>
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
    meister: off.filter((f) => f.rueck_result?.meister).length,
    geblitzt: off.filter((f) => f.hin_result?.radar || f.rueck_result?.radar).length,
    nichtOffiziell: alle.length - off.length,
    proz: g.proz,
    aktuell,
    best,
  };
}

function BilanzTeil({ fahrten, anonym }: { fahrten: MeineFahrt[] | null; anonym: boolean }) {
  if (!fahrten)
    return (
      <>
        <h3 className="abstand">Deine Bilanz</h3>
        <p className="leise">Lädt …</p>
      </>
    );
  const b = bilanz(fahrten);
  return (
    <>
      <h3 className="abstand">Deine Bilanz</h3>
      <div className="stat-kacheln">
        <div>
          <b>{b.fahrten}</b>
          <span>Offizielle Fahrten</span>
        </div>
        <div>
          <b>{b.meister}</b>
          <span>🏅 Streckenmeister</span>
        </div>
        <div>
          <b>{prozText(b.proz)}</b>
          <span>Deutschland erobert</span>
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
      <h3 className="abstand">Deine Daten</h3>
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
