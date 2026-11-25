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
import { Tipp } from "./Tipp";
import { PfadZeile, type PfadSchritt } from "./Pfad";
import { Fragment, useCallback, useEffect, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { DuellAnsicht, DuellTeil, useMeineDuelle } from "./Duell";
import { LigaMonatTabelle, StufeMarke, useSpielerInfo } from "./Erfolge";
import { HAUPT } from "@/lib/liga";
import { teilenMeldung, teilenOderKopieren } from "@/lib/teilen";
import { kmText, prozText } from "@/lib/spieldaten";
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

import { t, tn, tx, fmtDatum } from "@/lib/texte";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
const tagText = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { weekday: "short", day: "numeric", month: "numeric", timeZone: undefined });
const tagPlus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * 86400000).toISOString().slice(0, 10);
// stanice Bundeslige (liga je uvijek nad glavnom igrom)
const station = (id: string | null) => (id ? HAUPT.ST[id]?.name ?? id : "");

export function LigenAnsicht({
  nav,
  einladung,
  einladungFertig,
  duellStart,
  duellLinkFehler,
  duellSuchen,
  modus = "freunde",
}: {
  modus?: "freunde" | "duell"; // Sprint 29 (D1): „duell“ = vlastiti prikaz u navigaciji
  nav: React.ReactNode;
  einladung?: string | null;
  einladungFertig?: () => void;
  duellStart?: string | null; // Sprint 28 (E3): duel otvoren poveznicom
  duellLinkFehler?: string | null;
  duellSuchen?: boolean; // varijanta C: „Duell starten“ s početne – odmah traženje protivnika
}) {
  const [daten, setDaten] = useState<MeineLigen | null | undefined>(undefined);
  const [fehler, setFehler] = useState<string | null>(null);
  const [offen, setOffen] = useState<string | null>(null); // otvorena liga
  const [duellTitel, setDuellTitel] = useState<string | null>(null); // „gegen Anna“ za put iznad otvorenog duela
  const [duellOffen, setDuellOffenRoh] = useState<string | null>(duellStart ?? null); // otvoren duel (Sprint 19c)
  useEffect(() => {
    if (duellStart) setDuellOffenRoh(duellStart);
  }, [duellStart]);
  const setDuellOffen = (id: string | null) => {
    setDuellOffenRoh(id);
    setDuellTitel(null);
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
        <p className="leise">{t("ligen.nur_mit_server")}</p>
      </Rahmen>
    );

  const liga = offen ? daten?.ligen.find((l) => l.id === offen) : undefined;
  // Test 24. 11. 2026 (pravilo 1.1): otvoren duel ili liga – put „‹ Duell › gegen Anna“ / „‹ Freundesligen › Liga XY“
  const duellZu = () => {
    setDuellOffen(null);
    duelle.laden();
  };
  const schritte = duellOffen
    ? [{ text: modus === "duell" ? t("navi.duell") : t("ligen.freundesligen"), gehe: duellZu }]
    : liga
      ? [{ text: t("ligen.freundesligen"), gehe: () => setOffen(null) }]
      : undefined;
  const titel = duellOffen ? (duellTitel ?? t("navi.duell")) : liga ? liga.name : modus === "duell" ? t("bilanz.duell") : undefined;
  return (
    <Rahmen
      nav={nav}
      titel={titel}
      schritte={schritte}
      rechts={modus === "freunde" && !liga && !duellOffen ? <Tipp text={t("tipp.freundesliga")} label={t("tipp.freundesliga_label")} /> : undefined}
    >
      {duellLinkFehler && !duellOffen && <p className="meldung">{duellLinkFehler}</p>}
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
          zurueck={duellZu}
          meldeTitel={setDuellTitel}
        />
      )}
      {modus === "freunde" && !duellOffen && daten && !liga && <DirektEinladungen fertig={(ligaId) => laden().then(() => ligaId && setOffen(ligaId))} />}
      {/* Test 24. 11. 2026 (odluka Kresimira): traka „Du bist dran – Duell gegen …“ maknuta – isti duel je prvi na popisu i
          istaknut žutim okvirom (komponenta DuellDranHinweis ostaje u Duell.tsx) */}
      {daten === undefined && <p className="leise">{t("allgemein.laedt")}</p>}
      {fehler && <p className="meldung">{fehler.includes("meine_ligen") ? t("ligen.kommen_bald") : fehler}</p>}
      {duellOffen ? null : modus === "duell" ? (
        daten ? <DuellTeil d={duelle.d} fehler={duelle.fehler} oeffnen={setDuellOffen} startSuche={duellSuchen} /> : null
      ) : daten && liga ? (
        <LigaDetail liga={liga} angemeldet={daten.angemeldet} zurueck={() => setOffen(null)} geaendert={laden} />
      ) : daten ? (
        <>
          <LigenListe daten={daten} oeffnen={setOffen} geaendert={laden} />
          <MitspielerTeil daten={daten} oeffnen={setOffen} duellOeffnen={setDuellOffen} />
        </>
      ) : null}
    </Rahmen>
  );
}

function Rahmen({ nav, children, titel, schritte, rechts }: { nav: React.ReactNode; children: React.ReactNode; titel?: string; schritte?: PfadSchritt[]; rechts?: React.ReactNode }) {
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <PfadZeile titel={titel ?? t("ligen.freundesligen")} schritte={schritte ?? []} rechts={rechts} />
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
  if (!info) return <p className="leise">{t("einladung.wird_geprueft")}</p>;
  if ("fehler" in info)
    return (
      <div className="einladung fehler">
        <p>{info.fehler}</p>
        <button className="knopf klein" onClick={() => fertig(null)}>
          {t("allgemein.ok")}
        </button>
      </div>
    );
  if (info.art !== "liga") return null; // dvoboj: sljedeći sprint
  if (info.schon_dabei)
    return (
      <div className="einladung">
        <p>
          {tx("einladung.schon_dabei", { name: <b key="n">{info.name}</b> })}
        </p>
        <button className="knopf klein" onClick={() => fertig(info.liga_id)}>
          {t("einladung.zur_liga")}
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
        {/* Sprint 25 (L6, tekst): kratko; „Kostenlos, ohne Anmeldung“ ostaje – uklanja strah pred prvim dodirom */}
        {tx("einladung.laedt_dich", { von: <b key="v">{info.von}</b>, liga: <b key="l">{t("antwort.zitat", { text: info.name })}</b> })}
      </p>
      <p className="leise klein">{t("einladung.kostenlos")}</p>
      {info.voll ? (
        <p className="meldung">{t("einladung.voll")}</p>
      ) : (
        <>
          {!hatName && (
            <label className="einladung-name">
              <span className="leise klein">{t("fahrgast.spitzname")}</span>
              <input value={name} onChange={(e) => setName(e.target.value)} maxLength={20} placeholder={t("einladung.name_platzhalter")} autoComplete="off" />
            </label>
          )}
          <div className="zeile">
            <button className="knopf haupt" disabled={laeuft} onClick={mitspielen}>
              {laeuft ? "…" : t("einladung.mitspielen")}
            </button>
            <button className="knopf" disabled={laeuft} onClick={() => fertig(null)}>
              {t("einladung.nein_danke")}
            </button>
          </div>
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
            {tx(e.aus_duell ? "einladung.direkt_duell" : "einladung.direkt", { von: <b key="v">{e.von}</b>, liga: <b key="l">{t("antwort.zitat", { text: e.liga })}</b>, n: e.mitglieder })}
          </p>
          <div className="zeile">
            <button className="knopf haupt" disabled={laeuft} onClick={() => antworten(e, true)}>
              {t("einladung.mitspielen")}
            </button>
            <button className="knopf" disabled={laeuft} onClick={() => antworten(e, false)}>
              {t("einladung.nein_danke")}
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
                  {tn("ligen.mitglieder", l.mitglieder)}
                  {l.rolle === "besitzer" ? t("ligen.du_organisierst") : l.besitzer ? t("ligen.von", { name: l.besitzer }) : ""}
                </span>
                <span aria-hidden>›</span>
              </button>
            </li>
          ))}
        </ul>
      ) : (
        <p className="leise">{t("ligen.leer")}</p>
      )}

      <h3 className="abstand">{t("ligen.neue")}</h3>
      {!daten.angemeldet ? (
        // Sprint 25 (tekst): gost – gumb, prijava se traži nakon dodira
        <button className="knopf" onClick={() => fahrgastOeffnen("konto")}>
          {t("ligen.gruenden_knopf")}
        </button>
      ) : !neuOffen ? (
        <>
          <button className="knopf" onClick={() => setNeuOffen(true)} disabled={daten.erstellt >= g.erstellen}>
            {t("ligen.gruenden_knopf")}
          </button>
          {/* Sprint 25 (F2, pravilo 1.7): granica tek kad je dosegnuta, bez spominjanja Aboa */}
          {daten.erstellt >= g.erstellen && <p className="leise klein">{t("ligen.max_erstellt", { n: g.erstellen })}</p>}
        </>
      ) : (
        <form className="eingabe" onSubmit={erstellen}>
          <input value={neuName} onChange={(e) => setNeuName(e.target.value)} maxLength={40} placeholder={t("ligen.name_platzhalter")} autoFocus />
          <button className="knopf haupt" disabled={laeuft || neuName.trim().length < 3}>
            {t("ligen.gruenden")}
          </button>
        </form>
      )}

      <h3 className="abstand">{t("ligen.einladungscode")}</h3>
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
          placeholder={t("ligen.code")}
          aria-label={t("ligen.code_aria")}
          autoComplete="off"
          autoCapitalize="characters"
        />
        <button className="knopf" disabled={code.length !== 6}>
          {t("ligen.beitreten")}
        </button>
      </form>
      {/* Sprint 25 (F2): gost ne vidi granice; prijavljeni tek kad je granica dosegnuta */}
      {daten.angemeldet && daten.ligen.length >= g.mitglied && <p className="leise klein">{t("ligen.max_mitglied", { n: g.mitglied })}</p>}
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
      <h3 className="abstand">{t("mitspieler.titel")}</h3>
      {aktiv.length ? (
        <ul className="mitspieler-liste">
          {aktiv.map((m) => (
            <li key={m.user}>
              <button className="mitspieler-kopf" onClick={() => setOffen(offen === m.user ? null : m.user)} aria-expanded={offen === m.user}>
                <span>
                  {m.online && <span className="online-punkt" title={t("mitspieler.online")} aria-label={t("mitspieler.online")} />}
                  <b>{m.name}</b> <StufeMarke stufe={infoM[m.user]?.stufe} abzeichen={infoM[m.user]?.abzeichen} />
                  {m.gast && <span className="leise klein">{t("mitspieler.gast_marke")}</span>}
                  {m.blockiert && <span className="leise klein">{t("mitspieler.blockiert_marke")}</span>}
                </span>
                <span className="leise klein">{m.ligen.length === 1 ? m.ligen[0].name : t("mitspieler.gemeinsame_ligen", { n: m.ligen.length })}</span>
              </button>
              {offen === m.user && (
                <div className="mitspieler-karte">
                  {heimatText(m) && <p className="klein">{t("mitspieler.heimat", { ort: heimatText(m) })}</p>}
                  <p className="klein">
                    {t("mitspieler.gemeinsam_in")}{" "}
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
                      {t("mitspieler.herausfordern")}
                    </button>
                  )}
                  {duellMeldung?.user === m.user && <p className="meldung klein">{duellMeldung.text}</p>}
                  {m.blockiert ? (
                    <button className="knopf klein" onClick={() => blockieren(m, false)}>
                      {t("mitspieler.blockierung_aufheben")}
                    </button>
                  ) : frage === m.user ? (
                    <div className="mitspieler-frage">
                      <p className="klein">
                        {tx("mitspieler.blockieren_frage", { name: <b key="n">{m.name}</b>, name2: m.name })}
                        
                      </p>
                      <div className="zeile">
                        <button className="knopf klein" onClick={() => blockieren(m, true)}>
                          {t("mitspieler.blockieren")}
                        </button>
                        <button className="knopf klein" onClick={() => setFrage(null)}>
                          {t("allgemein.abbrechen")}
                        </button>
                      </div>
                    </div>
                  ) : (
                    <button className="knopf klein" onClick={() => setFrage(m.user)}>
                      {t("mitspieler.blockieren")}
                    </button>
                  )}
                </div>
              )}
            </li>
          ))}
        </ul>
      ) : (
        <p className="leise klein">{t("mitspieler.noch_keine")}</p>
      )}
      {nurBlockiert.length > 0 && (
        <>
          <p className="leise klein abstand">{t("mitspieler.blockiert")}</p>
          <ul className="mitspieler-liste">
            {nurBlockiert.map((m) => (
              <li key={m.user} className="mitspieler-blockiert">
                <span>{m.name}</span>
                <button className="knopf klein" onClick={() => blockieren(m, false)}>
                  {t("mitspieler.aufheben")}
                </button>
              </li>
            ))}
          </ul>
        </>
      )}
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

  // Sprint 29 (J8/L1): prije prve pozivnice nadimak – pozivnica nosi ime, ne broj
  const [namePruefen, setNamePruefen] = useState<boolean | null>(null);
  const [nameNeu, setNameNeu] = useState("");
  const [nameFehler, setNameFehler] = useState<string | null>(null);
  const [hatSpitzname, setHatSpitzname] = useState(true);
  useEffect(() => {
    profilLaden()
      .then((p) => setHatSpitzname(!p || !!p.spitzname))
      .catch(() => {});
  }, []);
  // bez čekanja prije dijeljenja (preglednik dopušta dijeljenje samo odmah nakon dodira)
  function einladenKlick() {
    if (!hatSpitzname && namePruefen === null) return setNamePruefen(true);
    void einladen();
  }
  async function nameSpeichernUndEinladen(ueberspringen: boolean) {
    setNameFehler(null);
    try {
      if (!ueberspringen && nameNeu.trim()) await profilSpeichern({ spitzname: nameNeu.trim() });
      setNamePruefen(false);
      await einladen();
    } catch (e) {
      setNameFehler(text(e));
    }
  }
  async function einladen() {
    if (!liga.code) return;
    const url = einladungsLink(liga.code);
    const txt = t("einladung.teilen_text", { liga: liga.name, url });
    // odustao – ništa; dijeljenje nije moguće (http, nema geste …) – kopirati (lib/teilen)
    const r = await teilenOderKopieren({ title: t("einladung.teilen_titel"), text: txt, url });
    const m = teilenMeldung(r, t("einladung.kopiert"));
    if (r === "kopiert" && m) setOk(m);
    else if (m) setMeldung(m);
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
      {/* Test 24. 11. 2026: ime lige i „‹ Freundesligen“ su u putu iznad (naslov stranice); ovdje samo broj članova */}
      {/* Sprint 25 (L4): broj članova iz iste tablice kao „x von y gefahren“ (ne iz zastarjelog popisa liga) */}
      <p className="leise klein">
        {tn("ligen.mitglieder", tab?.zeilen.length ?? liga.mitglieder)}
      </p>

      <div className="liga-tage">
        <button className={istHeute && !monatAnsicht ? "an" : ""} onClick={() => (setMonatAnsicht(false), heute && laden(heute))}>
          {t("navi.heute")}
        </button>
        <button className={istGestern && !monatAnsicht ? "an" : ""} onClick={() => (setMonatAnsicht(false), heute && laden(tagPlus(heute, -1)))}>
          {t("ligen.gestern")}
        </button>
        <button className={monatAnsicht ? "an" : ""} onClick={() => setMonatAnsicht(true)}>
          {t("ligen.monat")}
        </button>
      </div>
      {/* Sprint 26 (J6): listanje dana u jednom zasebnom redu „‹ datum ›“; datum se ne ponavlja ispod */}
      {!monatAnsicht && tab?.premium && datum && (
        <div className="liga-tag-nav">
          <button onClick={() => laden(tagPlus(datum, -1))} aria-label={t("ligen.frueherer_tag")}>
            ‹
          </button>
          <b>{tagText(datum)}</b>
          <button disabled={!heute || datum >= heute} onClick={() => laden(tagPlus(datum, 1))} aria-label={t("ligen.spaeterer_tag")}>
            ›
          </button>
        </div>
      )}
      {monatAnsicht && <LigaMonatTabelle liga={liga.id} />}

      {tab && !monatAnsicht && (
        <>
          <p className="leise klein">
            {tab.premium ? "" : `${tagText(tab.datum)} · `}
            {t("ligen.gefahren_von", { n: gefahren, von: tab.zeilen.length })}
          </p>
          <ol className="liga-tabelle">
            {tab.zeilen.map((z, k) => (
              <li key={z.user} className={z.ich ? "ich" : ""}>
                <span className="lt-platz">{z.gefahren ? k + 1 : "–"}</span>
                <span className="lt-name">
                  <span>
                    {z.name}
                    {z.besitzer ? " 👑" : ""} <StufeMarke stufe={infoL[z.user]?.stufe} abzeichen={infoL[z.user]?.abzeichen} />
                    {z.gast ? <span className="lt-gast">{t("mitspieler.gast")}</span> : null}
                  </span>
                  {z.gefahren && z.von && z.nach && !z.radar ? (
                    <span className="leise klein lt-strecke">
                      {t("ligen.strecke_bis", { von: station(z.von), nach: station(z.nach), bis: station(z.station) })}
                    </span>
                  ) : null}
                </span>
                <span className="lt-wert">
                  {!z.gefahren && z.ich && istHeute ? (
                    // Sprint 28 (L3): sljedeći korak u vlastitom retku
                    <button className="knopf klein haupt" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }))}>
                      {t("ligen.heute_fahren")}
                    </button>
                  ) : !z.gefahren ? (
                    <span className="leise">{t("erfolge.noch_nicht")}</span>
                  ) : z.radar ? (
                    t("fahrtenbuch.geblitzt")
                  ) : (
                    <>
                      <b>{prozText(z.proz ?? 0)}</b>
                      <span className="leise klein">
                        {kmText(z.km ?? 0)}
                      </span>
                    </>
                  )}
                </span>
                {/* Sprint 26 (L5, odluka Kresimira 24. 11. 2026): pitanje u retku člana; „Abbrechen“ glavni, „Entfernen“ crven */}
                {besitzer && !z.ich && frage && typeof frage === "object" && frage.entfernen === z.user && (
                  <div className="liga-frage lt-frage">
                    <p>{t("ligen.entfernen_frage", { name: z.name })}</p>
                    <div className="zeile">
                      <button className="knopf haupt" onClick={() => setFrage(null)}>
                        {t("allgemein.abbrechen")}
                      </button>
                      <button className="knopf fg-rot" onClick={() => aktion(() => ligaVerwalten(liga.id, "entfernen", z.user))}>
                        {t("fahrgast.entfernen")}
                      </button>
                    </div>
                  </div>
                )}
                {besitzer && !z.ich && (
                  <button className="lt-weg" title={t("ligen.entfernen_titel")} onClick={() => setFrage({ entfernen: z.user, name: z.name })}>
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
          {namePruefen ? (
            <div className="liga-frage">
              <p>{t("ligen.name_frage")}</p>
              <div className="eingabe">
                <input value={nameNeu} onChange={(e) => setNameNeu(e.target.value)} maxLength={20} placeholder={t("fahrgast.spitzname")} aria-label={t("fahrgast.spitzname_aria")} autoFocus />
                <button className="knopf haupt" disabled={nameNeu.trim().length < 3} onClick={() => nameSpeichernUndEinladen(false)}>
                  {t("allgemein.weiter")}
                </button>
              </div>
              <button className="link-knopf klein" onClick={() => nameSpeichernUndEinladen(true)}>
                {t("allgemein.spaeter")}
              </button>
              {nameFehler && <p className="meldung klein">{nameFehler}</p>}
            </div>
          ) : (
            <button className="knopf haupt" onClick={einladenKlick}>
              {t("bilanz.freunde_einladen")}
            </button>
          )}
          <p className="leise klein">
            {tx("ligen.code_zeile", { code: <b key="c" className="liga-code">{liga.code}</b> })}
          </p>
        </div>
      ) : !angemeldet ? (
        <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
          {t("ligen.zum_einladen_anmelden")}
        </button>
      ) : null}

      {(frage === "verlassen" || frage === "link") && (
        <div className="liga-frage">
          {frage === "verlassen" ? (
            <p>
              {t("ligen.verlassen_frage", { name: liga.name })}{besitzer ? t("ligen.organisation_geht") : ""}
            </p>
          ) : (
            <p>{t("ligen.link_neu_frage")}</p>
          )}
          <div className="zeile">
            <button
              className="knopf haupt"
              onClick={() =>
                frage === "verlassen"
                  ? aktion(() => ligaVerlassen(liga.id)).then(zurueck)
                  : aktion(() => ligaVerwalten(liga.id, "link_neu"), t("ligen.link_neu_ok"))
              }
            >
              {t("allgemein.ja")}
            </button>
            <button className="knopf" onClick={() => setFrage(null)}>
              {t("allgemein.abbrechen")}
            </button>
          </div>
        </div>
      )}

      <h3 className="abstand">{t("fahrgast.liga_aria")}</h3>
      {besitzer && (
        <>
          {umbenennen === null ? (
            <div className="zeile">
              <button className="knopf klein" onClick={() => setUmbenennen(liga.name)}>
                {t("ligen.umbenennen")}
              </button>
              {angemeldet && (
                <button className="knopf klein" onClick={() => setFrage("link")}>
                  {t("ligen.link_neu")}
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
              <button className="knopf haupt">{t("allgemein.speichern")}</button>
            </form>
          )}
        </>
      )}
      <button className="knopf klein" onClick={() => setFrage("verlassen")}>
        {t("ligen.verlassen")}
      </button>
      {ok && <p className="ok">{ok}</p>}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}
