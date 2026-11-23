"use client";
// Sprint 13 – privatne lige i pozivnice (odluke Kresimira 20. 11. 2026, A_Doku/AC_Sprint/13_Pozivnice_i_lige.md):
// - ligu kreira, organizira i poziva svaki prijavljeni član; gost ulazi preko pozivnice i igra
// - liga = tablica nad Bundesligom; bez Aboa danas i jučer, s Aboom i stariji dani
// - pozivnica: kod od 6 znakova, poveznica …/?einladung=KOD; članovi vide samo nadimke
// Prava provjerava baza (funkcije liga_*, einladung_*); ovdje je samo prikaz.
// Sprint 19c (odluke Kresimira 22. 11. 2026): Duell živi ovdje – oznaka „Du bist dran“ na vrhu, odjeljak „Duelle“ između
// liga i „Deine Mitspieler“, izazov iz kartice Mitspielera; otvoren duel zamjenjuje popis (components/Duell.tsx).
// Sprint 15 (odluka Kresimira 20. 11. 2026): igrač ih vidi kao „Freundesliga“ / „Freundesligen“ (Bundesliga = glavna igra,
// Regio-Liga = regionalna igra); u kodu, bazi i URL-u imena ostaju (ligen, liga_*, ?ansicht=ligen, ?einladung=).
import { Fragment, useCallback, useEffect, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { fahrgastOeffnen } from "./Konto";
import { DuellAnsicht, DuellDranHinweis, DuellTeil, useMeineDuelle } from "./Duell";
import { LigaMonatTabelle, StufeMarke, useSpielerInfo } from "./Erfolge";
import { HAUPT } from "@/lib/liga";
import { km2Text, kmText, prozText } from "@/lib/spieldaten";
import {
  SERVER_AKTIV,
  duellHerausfordern,
  einladungInfo,
  ligaEinladungAntworten,
  meineLigaEinladungen,
  type LigaDirektEinladung,
  einladungsLink,
  ligaBeitreten,
  ligaErstellen,
  ligaTabelle,
  ligaVerlassen,
  ligaVerwalten,
  meineLigen,
  meineMitspieler,
  profilLaden,
  spielerBlockieren,
  spielerEntblocken,
  profilSpeichern,
  type EinladungInfo,
  type LigaTabelle,
  type MeineLiga,
  type MeineLigen,
  type MeineMitspieler,
  type Mitspieler,
} from "@/lib/server";

const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
const tagText = (iso: string) => new Date(`${iso}T12:00:00Z`).toLocaleDateString("de-DE", { weekday: "short", day: "numeric", month: "numeric" });
const tagPlus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * 86400000).toISOString().slice(0, 10);
// stanice Bundeslige (liga je uvijek nad glavnom igrom)
const station = (id: string | null) => (id ? HAUPT.ST[id]?.name ?? id : "");

export function LigenAnsicht({ nav, einladung, einladungFertig }: { nav: React.ReactNode; einladung?: string | null; einladungFertig?: () => void }) {
  const [daten, setDaten] = useState<MeineLigen | null | undefined>(undefined);
  const [fehler, setFehler] = useState<string | null>(null);
  const [offen, setOffen] = useState<string | null>(null); // otvorena liga
  const [duellOffen, setDuellOffenRoh] = useState<string | null>(null); // otvoren duel (Sprint 19c)
  const setDuellOffen = (id: string | null) => {
    setDuellOffenRoh(id);
    window.scrollTo(0, 0);
  };

  const laden = useCallback(
    () =>
      meineLigen()
        .then((d) => {
          setDaten(d);
          setFehler(null);
        })
        .catch((e) => {
          setDaten(null);
          setFehler(text(e));
        }),
    []
  );
  useEffect(() => {
    if (SERVER_AKTIV) laden();
  }, [laden]);
  const duelle = useMeineDuelle(SERVER_AKTIV && !!daten); // 19c: i gosti (odluka Kresimira 23. 11. 2026)

  if (!SERVER_AKTIV)
    return (
      <Rahmen nav={nav}>
        <p className="leise">Freundesligen gibt es nur mit Server – im lokalen Prototyp nicht.</p>
      </Rahmen>
    );

  const liga = offen ? daten?.ligen.find((l) => l.id === offen) : undefined;
  return (
    <Rahmen nav={nav} titel={duellOffen ? "⚔️ Duell" : undefined}>
      {einladung && (
        <EinladungKarte
          code={einladung}
          fertig={(ligaId) => {
            einladungFertig?.();
            laden().then(() => ligaId && setOffen(ligaId));
          }}
        />
      )}
      {duellOffen && (
        <DuellAnsicht
          key={duellOffen}
          id={duellOffen}
          oeffnen={setDuellOffen}
          zurueck={() => {
            setDuellOffen(null);
            duelle.laden();
          }}
        />
      )}
      {!duellOffen && daten && !liga && <DirektEinladungen fertig={(ligaId) => laden().then(() => ligaId && setOffen(ligaId))} />}
      {!duellOffen && daten && !liga && <DuellDranHinweis d={duelle.d} oeffnen={setDuellOffen} />}
      {daten === undefined && <p className="leise">Lädt …</p>}
      {fehler && <p className="meldung">{fehler.includes("meine_ligen") ? "Freundesligen kommen bald." : fehler}</p>}
      {duellOffen ? null : daten && liga ? (
        <LigaDetail liga={liga} angemeldet={daten.angemeldet} zurueck={() => setOffen(null)} geaendert={laden} />
      ) : daten ? (
        <>
          <LigenListe daten={daten} oeffnen={setOffen} geaendert={laden} />
          <DuellTeil d={duelle.d} fehler={duelle.fehler} oeffnen={setDuellOffen} />
          <MitspielerTeil daten={daten} oeffnen={setOffen} duellOeffnen={setDuellOffen} />
        </>
      ) : null}
    </Rahmen>
  );
}

function Rahmen({ nav, children, titel = "Freundesligen" }: { nav: React.ReactNode; children: React.ReactNode; titel?: string }) {
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h2 className="ansicht-titel">{titel}</h2>
        {children}
      </section>
      <Fuss />
    </main>
  );
}

// ---------- pozivnica (otvorena poveznica ili upisan kod) ----------
function EinladungKarte({ code, fertig }: { code: string; fertig: (ligaId: string | null) => void }) {
  const [info, setInfo] = useState<EinladungInfo | null>(null);
  const [name, setName] = useState("");
  const [hatName, setHatName] = useState(true);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  useEffect(() => {
    einladungInfo(code)
      .then(setInfo)
      .catch((e) => setInfo({ fehler: text(e) }));
    profilLaden()
      .then((p) => setHatName(!!p?.spitzname))
      .catch(() => {});
  }, [code]);
  if (!info) return <p className="leise">Einladung wird geprüft …</p>;
  if ("fehler" in info)
    return (
      <div className="einladung fehler">
        <p>{info.fehler}</p>
        <button className="knopf klein" onClick={() => fertig(null)}>
          OK
        </button>
      </div>
    );
  if (info.art !== "liga") return null; // dvoboj: sljedeći sprint
  if (info.schon_dabei)
    return (
      <div className="einladung">
        <p>
          Du bist schon in der Freundesliga <b>{info.name}</b>.
        </p>
        <button className="knopf klein" onClick={() => fertig(info.liga_id)}>
          Zur Liga
        </button>
      </div>
    );
  async function mitspielen() {
    if (!info || "fehler" in info || info.art !== "liga") return;
    setLaeuft(true);
    setMeldung(null);
    try {
      if (!hatName && name.trim()) await profilSpeichern({ spitzname: name.trim() });
      const r = await ligaBeitreten(info.code);
      fertig(r.liga_id);
    } catch (e) {
      setMeldung(text(e));
      setLaeuft(false);
    }
  }
  return (
    <div className="einladung">
      <p>
        <b>{info.von}</b> lädt dich in die Freundesliga <b>„{info.name}“</b> ein · {info.mitglieder} Mitspieler
      </p>
      <p className="leise klein">
        Jeden Tag dieselbe Fahrt wie alle in der Bundesliga – in eurer Freundesliga seht ihr, wer am weitesten gekommen ist. Kostenlos, ohne
        Anmeldung.
      </p>
      {info.voll ? (
        <p className="meldung">Diese Liga ist leider voll.</p>
      ) : (
        <>
          {!hatName && (
            <label className="einladung-name">
              <span className="leise klein">Dein Name in der Tabelle (Spitzname – nicht dein echter Name):</span>
              <input value={name} onChange={(e) => setName(e.target.value)} maxLength={20} placeholder="z. B. Zugvogel" autoComplete="off" />
            </label>
          )}
          <div className="zeile">
            <button className="knopf haupt" disabled={laeuft} onClick={mitspielen}>
              {laeuft ? "…" : "Mitspielen"}
            </button>
            <button className="knopf" disabled={laeuft} onClick={() => fertig(null)}>
              Nein danke
            </button>
          </div>
          {!hatName && <p className="leise klein">Ohne Namen erscheinst du als „Fahrgast-…“.</p>}
        </>
      )}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}

// ---------- Sprint 19c: pozivnica u Freundesligu iz duela (u igri – s nasumičnim protivnikom nema drugog kontakta) ----------
function DirektEinladungen({ fertig }: { fertig: (ligaId: string | null) => void }) {
  const [liste, setListe] = useState<LigaDirektEinladung[]>([]);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const laden = useCallback(
    () =>
      meineLigaEinladungen()
        .then((x) => setListe(x ?? []))
        .catch(() => setListe([])),
    []
  );
  useEffect(() => {
    laden();
  }, [laden]);
  async function antworten(e: LigaDirektEinladung, ja: boolean) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await ligaEinladungAntworten(e.id, ja);
      await laden();
      if (ja) fertig(r.liga_id);
    } catch (err) {
      setMeldung(text(err));
    } finally {
      setLaeuft(false);
    }
  }
  if (!liste.length && !meldung) return null;
  return (
    <>
      {liste.map((e) => (
        <div key={e.id} className="einladung">
          <p>
            <b>{e.von}</b> lädt dich{e.aus_duell ? " nach eurem Duell" : ""} in die Freundesliga <b>„{e.liga}“</b> ein · {e.mitglieder} Mitspieler
          </p>
          <div className="zeile">
            <button className="knopf haupt" disabled={laeuft} onClick={() => antworten(e, true)}>
              Mitspielen
            </button>
            <button className="knopf" disabled={laeuft} onClick={() => antworten(e, false)}>
              Nein danke
            </button>
          </div>
        </div>
      ))}
      {meldung && <p className="meldung">{meldung}</p>}
    </>
  );
}

// ---------- popis mojih liga, nova liga, kod ----------
function LigenListe({ daten, oeffnen, geaendert }: { daten: MeineLigen; oeffnen: (id: string) => void; geaendert: () => Promise<void> }) {
  const [neuName, setNeuName] = useState("");
  const [neuOffen, setNeuOffen] = useState(false);
  const [code, setCode] = useState("");
  const [codeAktiv, setCodeAktiv] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const g = daten.grenzen;

  async function erstellen(ev: React.FormEvent) {
    ev.preventDefault();
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await ligaErstellen(neuName);
      setNeuName("");
      setNeuOffen(false);
      await geaendert();
      oeffnen(r.id);
    } catch (e) {
      setMeldung(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <>
      {codeAktiv && <EinladungKarte code={codeAktiv} fertig={(id) => (setCodeAktiv(null), geaendert().then(() => id && oeffnen(id)))} />}
      {daten.ligen.length ? (
        <ul className="ligen-liste">
          {daten.ligen.map((l) => (
            <li key={l.id}>
              <button onClick={() => oeffnen(l.id)}>
                <b>{l.name}</b>
                <span className="leise klein">
                  {l.mitglieder} {l.mitglieder === 1 ? "Mitglied" : "Mitglieder"}
                  {l.rolle === "besitzer" ? " · du organisierst" : l.besitzer ? ` · von ${l.besitzer}` : ""}
                </span>
                <span aria-hidden>›</span>
              </button>
            </li>
          ))}
        </ul>
      ) : (
        <p className="leise">
          Spiel jeden Tag mit Freunden, Familie oder Kollegen: alle fahren dieselbe Fahrt, eure Freundesliga zeigt, wer am weitesten gekommen ist.
        </p>
      )}

      <h3 className="abstand">Neue Freundesliga</h3>
      {!daten.angemeldet ? (
        <p className="leise klein">
          Freundesligen gründen und Freunde einladen kannst du mit einem Konto (E-Mail).{" "}
          <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
            Jetzt anmelden
          </button>
        </p>
      ) : !neuOffen ? (
        <>
          <button className="knopf" onClick={() => setNeuOffen(true)} disabled={daten.erstellt >= g.erstellen}>
            ➕ Freundesliga gründen
          </button>
          <p className="leise klein">
            {daten.erstellt} von {g.erstellen} eigenen Freundesligen{!g.premium ? " – mit dem Abo mehr" : ""}. Bis {g.mitglieder_pro_liga} Mitglieder pro Liga.
          </p>
        </>
      ) : (
        <form className="eingabe" onSubmit={erstellen}>
          <input value={neuName} onChange={(e) => setNeuName(e.target.value)} maxLength={40} placeholder="Name, z. B. Büro Freiburg" autoFocus />
          <button className="knopf haupt" disabled={laeuft || neuName.trim().length < 3}>
            Gründen
          </button>
        </form>
      )}

      <h3 className="abstand">Einladungscode</h3>
      <form
        className="eingabe"
        onSubmit={(ev) => {
          ev.preventDefault();
          if (code.trim().length === 6) setCodeAktiv(code.trim().toUpperCase());
        }}
      >
        <input
          value={code}
          onChange={(e) => setCode(e.target.value.toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 6))}
          placeholder="6 Zeichen, z. B. K7M2QX"
          autoComplete="off"
          autoCapitalize="characters"
        />
        <button className="knopf" disabled={code.length !== 6}>
          Beitreten
        </button>
      </form>
      <p className="leise klein">
        Du bist in {daten.ligen.length} von {g.mitglied} möglichen Freundesligen{!g.premium ? " – mit dem Abo mehr" : ""}.
      </p>
      {meldung && <p className="meldung">{meldung}</p>}
    </>
  );
}

// ---------- Sprint 18 (L2–L5, odluke Kresimira 22. 11. 2026): „Deine Mitspieler“ ----------
// svi iz mojih Freundesliga bez duplikata (prijatelji = privatne lige); kartica: ime, Heimat, zajedničke lige,
// blokiranje (L3: blokirani ostaje vidljiv u tablici zajedničke lige; duel – Sprint 19); 🟢 samo uz dozvolu (L4); nikad e-pošta
const heimatText = (m: Mitspieler) => m.heimat_ort || (m.heimat_station ? station(m.heimat_station) : "");

function MitspielerTeil({ daten, oeffnen, duellOeffnen }: { daten: MeineLigen; oeffnen: (id: string) => void; duellOeffnen: (id: string) => void }) {
  const [d, setD] = useState<MeineMitspieler | null>(null);
  const [duellMeldung, setDuellMeldung] = useState<{ user: string; text: string } | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [offen, setOffen] = useState<string | null>(null);
  const [frage, setFrage] = useState<string | null>(null);
  const laden = useCallback(
    () =>
      meineMitspieler()
        .then((x) => {
          setD(x);
          setFehler(null);
        })
        .catch((e) => setFehler(text(e))),
    []
  );
  useEffect(() => {
    laden();
  }, [laden, daten]);
  const infoM = useSpielerInfo(d?.mitspieler.map((m) => m.user) ?? []); // Sprint 20: razina i značke
  if (fehler) return fehler.includes("meine_mitspieler") ? null : <p className="meldung">{fehler}</p>;
  if (!d) return null;
  const aktiv = d.mitspieler.filter((m) => m.ligen.length);
  const nurBlockiert = d.mitspieler.filter((m) => !m.ligen.length);
  // Sprint 19c: izazov na duel (baza provjerava zajedničku ligu, račun, blokadu i granicu 5)
  async function herausfordern(m: Mitspieler) {
    setDuellMeldung(null);
    try {
      duellOeffnen(await duellHerausfordern(m.user));
    } catch (e) {
      setDuellMeldung({ user: m.user, text: text(e) });
    }
  }
  async function blockieren(m: Mitspieler, an: boolean) {
    try {
      if (an) await spielerBlockieren(m.user);
      else await spielerEntblocken(m.user);
      setFrage(null);
      await laden();
    } catch (e) {
      setFehler(text(e));
    }
  }
  return (
    <>
      <h3 className="abstand">Deine Mitspieler</h3>
      {aktiv.length ? (
        <ul className="mitspieler-liste">
          {aktiv.map((m) => (
            <li key={m.user}>
              <button className="mitspieler-kopf" onClick={() => setOffen(offen === m.user ? null : m.user)} aria-expanded={offen === m.user}>
                <span>
                  {m.online && <span className="online-punkt" title="gerade online" aria-label="gerade online" />}
                  <b>{m.name}</b> <StufeMarke stufe={infoM[m.user]?.stufe} abzeichen={infoM[m.user]?.abzeichen} />
                  {m.gast && <span className="leise klein"> · Gast</span>}
                  {m.blockiert && <span className="leise klein"> · blockiert</span>}
                </span>
                <span className="leise klein">{m.ligen.length === 1 ? m.ligen[0].name : `${m.ligen.length} gemeinsame Freundesligen`}</span>
              </button>
              {offen === m.user && (
                <div className="mitspieler-karte">
                  {heimatText(m) && <p className="klein">Heimat: {heimatText(m)}</p>}
                  <p className="klein">
                    Gemeinsam in:{" "}
                    {m.ligen.map((l, i) => (
                      <Fragment key={l.id}>
                        {i > 0 && ", "}
                        <button className="link-knopf" onClick={() => oeffnen(l.id)}>
                          {l.name}
                        </button>
                      </Fragment>
                    ))}
                  </p>
                  {/* 19c (odluka Kresimira 23. 11. 2026): i gosti; ako je baza opet „samo s računom“, poruka dolazi s poslužitelja */}
                  {!m.blockiert && (
                    <button className="knopf klein haupt duell-knopf" onClick={() => herausfordern(m)}>
                      ⚔️ Zum Duell herausfordern
                    </button>
                  )}
                  {duellMeldung?.user === m.user && <p className="meldung klein">{duellMeldung.text}</p>}
                  {m.blockiert ? (
                    <button className="knopf klein" onClick={() => blockieren(m, false)}>
                      Blockierung aufheben
                    </button>
                  ) : frage === m.user ? (
                    <div className="mitspieler-frage">
                      <p className="klein">
                        <b>{m.name}</b> blockieren? {m.name} kann dich dann nicht zum Duell herausfordern und wird dir nie zufällig zugelost. In
                        gemeinsamen Freundesligen bleibt {m.name} in der Tabelle. {m.name} erfährt davon nichts.
                      </p>
                      <div className="zeile">
                        <button className="knopf klein" onClick={() => blockieren(m, true)}>
                          Blockieren
                        </button>
                        <button className="knopf klein" onClick={() => setFrage(null)}>
                          Abbrechen
                        </button>
                      </div>
                    </div>
                  ) : (
                    <button className="knopf klein" onClick={() => setFrage(m.user)}>
                      Blockieren
                    </button>
                  )}
                </div>
              )}
            </li>
          ))}
        </ul>
      ) : (
        <p className="leise klein">Sobald jemand deiner Freundesliga beitritt, erscheint er hier – das sind deine Freunde im Spiel.</p>
      )}
      {nurBlockiert.length > 0 && (
        <>
          <p className="leise klein abstand">Blockiert (nicht mehr in deinen Freundesligen):</p>
          <ul className="mitspieler-liste">
            {nurBlockiert.map((m) => (
              <li key={m.user} className="mitspieler-blockiert">
                <span>{m.name}</span>
                <button className="knopf klein" onClick={() => blockieren(m, false)}>
                  Aufheben
                </button>
              </li>
            ))}
          </ul>
        </>
      )}
      <p className="leise klein">
        {d.online_zeigen ? "Deine Mitspieler sehen 🟢, wenn du gerade spielst." : "Dein Online-Status ist aus."}{" "}
        <button className="link-knopf" onClick={() => fahrgastOeffnen("name")}>
          Ändern
        </button>
      </p>
    </>
  );
}

// ---------- jedna liga: tablica, pozivnica, uprava ----------
function LigaDetail({ liga, angemeldet, zurueck, geaendert }: { liga: MeineLiga; angemeldet: boolean; zurueck: () => void; geaendert: () => Promise<void> }) {
  const [tab, setTab] = useState<LigaTabelle | null>(null);
  const [datum, setDatum] = useState<string | undefined>(undefined);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);
  const [frage, setFrage] = useState<null | "verlassen" | "link" | { entfernen: string; name: string }>(null);
  const [umbenennen, setUmbenennen] = useState<string | null>(null);
  const [monatAnsicht, setMonatAnsicht] = useState(false); // Sprint 20: mjesečna tablica Bahnpunkte

  const laden = useCallback(
    (d?: string) =>
      ligaTabelle(liga.id, d)
        .then((t) => {
          setTab(t);
          setDatum(t.datum);
          setMeldung(null);
        })
        .catch((e) => setMeldung(text(e))),
    [liga.id]
  );
  useEffect(() => {
    laden();
  }, [laden]);

  async function einladen() {
    if (!liga.code) return;
    const url = einladungsLink(liga.code);
    const t = `Spiel mit mir „Wie weit?“ in der Freundesliga „${liga.name}“ – jeden Tag eine Fahrt, wer kommt am weitesten? ${url}`;
    try {
      if (navigator.share) await navigator.share({ title: "Wie weit? – Einladung", text: t, url });
      else {
        await navigator.clipboard.writeText(t);
        setOk("Einladung kopiert – füge sie in WhatsApp, Signal oder eine E-Mail ein.");
      }
    } catch {
      // abgebrochen
    }
  }
  async function aktion(f: () => Promise<unknown>, danach?: string) {
    setMeldung(null);
    try {
      await f();
      setFrage(null);
      if (danach) setOk(danach);
      await geaendert();
      await laden(datum);
    } catch (e) {
      setMeldung(text(e));
    }
  }

  const heute = tab?.heute;
  const istHeute = tab && tab.datum === tab.heute;
  const istGestern = tab && heute && tab.datum === tagPlus(heute, -1);
  const besitzer = liga.rolle === "besitzer";
  const gefahren = tab?.zeilen.filter((z) => z.gefahren).length ?? 0;
  const infoL = useSpielerInfo(tab?.zeilen.map((z) => z.user) ?? []); // Sprint 20: razina i značke uz ime

  return (
    <div className="liga-detail">
      <button className="link-knopf" onClick={zurueck}>
        ‹ Alle Freundesligen
      </button>
      <h3>
        {liga.name} <span className="leise klein">· {liga.mitglieder} {liga.mitglieder === 1 ? "Mitglied" : "Mitglieder"}</span>
      </h3>

      <div className="liga-tage">
        <button className={istHeute && !monatAnsicht ? "an" : ""} onClick={() => (setMonatAnsicht(false), heute && laden(heute))}>
          Heute
        </button>
        <button className={istGestern && !monatAnsicht ? "an" : ""} onClick={() => (setMonatAnsicht(false), heute && laden(tagPlus(heute, -1)))}>
          Gestern
        </button>
        <button className={monatAnsicht ? "an" : ""} onClick={() => setMonatAnsicht(true)}>
          Monat
        </button>
        {!monatAnsicht && tab?.premium && datum && (
          <>
            <button onClick={() => laden(tagPlus(datum, -1))} aria-label="Früherer Tag">
              ‹
            </button>
            <span className="leise klein">{tagText(datum)}</span>
            <button disabled={!heute || datum >= heute} onClick={() => laden(tagPlus(datum, 1))} aria-label="Späterer Tag">
              ›
            </button>
          </>
        )}
      </div>
      {monatAnsicht && <LigaMonatTabelle liga={liga.id} />}
      {!monatAnsicht && !tab?.premium && (
        <p className="leise klein">
          Ältere Tage und die ganze Liga-Geschichte gibt es mit dem Abo.{" "}
          <button className="link-knopf" onClick={() => fahrgastOeffnen("abo")}>
            Zum Abo
          </button>
        </p>
      )}

      {tab && !monatAnsicht && (
        <>
          <p className="leise klein">
            {tagText(tab.datum)} · {gefahren} von {tab.zeilen.length} gefahren
          </p>
          <ol className="liga-tabelle">
            {tab.zeilen.map((z, k) => (
              <li key={z.user} className={z.ich ? "ich" : ""}>
                <span className="lt-platz">{z.gefahren ? k + 1 : "–"}</span>
                <span className="lt-name">
                  <span>
                    {z.name}
                    {z.besitzer ? " 👑" : ""} <StufeMarke stufe={infoL[z.user]?.stufe} abzeichen={infoL[z.user]?.abzeichen} />
                    {z.gast ? <span className="lt-gast">Gast</span> : null}
                  </span>
                  {z.gefahren && z.von && z.nach && !z.radar ? (
                    <span className="leise klein lt-strecke">
                      {station(z.von)} → {station(z.nach)} · bis {station(z.station)}
                    </span>
                  ) : null}
                </span>
                <span className="lt-wert">
                  {!z.gefahren ? (
                    <span className="leise">noch nicht</span>
                  ) : z.radar ? (
                    "📸 geblitzt"
                  ) : (
                    <>
                      <b>{prozText(z.proz ?? 0)}</b>
                      <span className="leise klein">
                        {kmText(z.km ?? 0)} · {km2Text(z.km2 ?? 0)}
                      </span>
                    </>
                  )}
                </span>
                {besitzer && !z.ich && (
                  <button className="lt-weg" title="Aus der Liga entfernen" onClick={() => setFrage({ entfernen: z.user, name: z.name })}>
                    ✕
                  </button>
                )}
              </li>
            ))}
          </ol>
        </>
      )}

      {angemeldet && liga.code ? (
        <div className="liga-einladen">
          <button className="knopf haupt" onClick={einladen}>
            👥 Freunde einladen
          </button>
          <p className="leise klein">
            Code <b className="liga-code">{liga.code}</b> · Gäste können ohne Anmeldung mitspielen.
          </p>
        </div>
      ) : !angemeldet ? (
        <p className="leise klein">
          Einladen kannst du mit einem Konto (E-Mail). Als Gast spielst du mit.{" "}
          <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
            Jetzt anmelden
          </button>
        </p>
      ) : null}

      {frage && (
        <div className="liga-frage">
          {frage === "verlassen" ? (
            <p>
              Liga „{liga.name}“ verlassen?{besitzer ? " Die Organisation geht an das nächste Mitglied." : ""}
            </p>
          ) : frage === "link" ? (
            <p>Neuen Einladungslink erstellen? Der alte Link und Code gelten dann nicht mehr.</p>
          ) : (
            <p>{frage.name} aus der Liga entfernen?</p>
          )}
          <div className="zeile">
            <button
              className="knopf haupt"
              onClick={() =>
                frage === "verlassen"
                  ? aktion(() => ligaVerlassen(liga.id)).then(zurueck)
                  : frage === "link"
                    ? aktion(() => ligaVerwalten(liga.id, "link_neu"), "Neuer Einladungslink erstellt.")
                    : aktion(() => ligaVerwalten(liga.id, "entfernen", frage.entfernen))
              }
            >
              Ja
            </button>
            <button className="knopf" onClick={() => setFrage(null)}>
              Abbrechen
            </button>
          </div>
        </div>
      )}

      <h3 className="abstand">Liga</h3>
      {besitzer && (
        <>
          {umbenennen === null ? (
            <div className="zeile">
              <button className="knopf klein" onClick={() => setUmbenennen(liga.name)}>
                Umbenennen
              </button>
              {angemeldet && (
                <button className="knopf klein" onClick={() => setFrage("link")}>
                  Neuer Einladungslink
                </button>
              )}
            </div>
          ) : (
            <form
              className="eingabe"
              onSubmit={(ev) => {
                ev.preventDefault();
                aktion(() => ligaVerwalten(liga.id, "umbenennen", umbenennen)).then(() => setUmbenennen(null));
              }}
            >
              <input value={umbenennen} onChange={(e) => setUmbenennen(e.target.value)} maxLength={40} autoFocus />
              <button className="knopf haupt">Speichern</button>
            </form>
          )}
        </>
      )}
      <button className="knopf klein" onClick={() => setFrage("verlassen")}>
        Liga verlassen
      </button>
      {ok && <p className="ok">{ok}</p>}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}
