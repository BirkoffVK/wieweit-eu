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
import { ChipLeiste } from "./DuellProfil";
import { SpielerName, spielerOeffnen } from "./SpielerKarte";
import { Tipp } from "./Tipp";
import { LigaAntwortenListe, LigaKarte, LigaKopf, LigaStatistikTab, useLigaTag } from "./LigaExtras";
import { GruppenTab } from "./Gruppe";
import { PfadZeile, type PfadSchritt } from "./Pfad";
import { Fragment, useCallback, useEffect, useState } from "react";
import { ABO_EVENT } from "@/lib/abo";
import { Fuss, Kopf } from "./Teile";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { DuellAnsicht, DuellTeil, useMeineDuelle } from "./Duell";
import { LigaMonatTabelle, StufeMarke, useSpielerInfo } from "./Erfolge";
import { HAUPT, LIGA_EVENT, SPIEL_ID, ligaInfo, ligaLaden, ligaName, type Liga } from "@/lib/liga";
import { mitSprache, teilenMeldung, teilenOderKopieren } from "@/lib/teilen";
import { kmText, prozText } from "@/lib/spieldaten";
import {
  SERVER_AKTIV,
  SPIELER_GEAENDERT,
  einladungInfo,
  ligaEinladungAntworten,
  meineLigaEinladungen,
  type LigaDirektEinladung,
  einladungsLink,
  ligaBeitreten,
  ligaErstellen,
  ligaTabelle,
  meineLigenHeute,
  type LigaHeute,
  ligaVerlassen,
  ligaEntfernte,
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
import { useVersionSperre } from "@/lib/version";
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
  const [freundeTab, setFreundeTab] = useState<"ligen" | "mitspieler">("ligen"); // Sprint 37-02: kartice umjesto naslova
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
          <div data-vodic="freunde-tabs" className="duell-tabs zwei" role="tablist" aria-label={t("ligen.freundesligen")}>
            {(["ligen", "mitspieler"] as const).map((k) => (
              <button key={k} role="tab" aria-selected={freundeTab === k} className={freundeTab === k ? "an" : ""} onClick={() => setFreundeTab(k)}>
                {t(k === "ligen" ? "ligen.tab_ligen" : "ligen.tab_mitspieler")}
              </button>
            ))}
          </div>
          {freundeTab === "ligen" ? (
            <LigenListe daten={daten} oeffnen={setOffen} geaendert={laden} />
          ) : (
            <MitspielerTeil daten={daten} ohneTitel />
          )}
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
  useVersionSperre(true); // Sprint 40: pozivnica čeka odgovor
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
      <div className="kasten betont einladung fehler">
        <p>{info.fehler}</p>
        <button className="knopf klein" onClick={() => fertig(null)}>
          {t("allgemein.ok")}
        </button>
      </div>
    );
  if (info.art !== "liga") return null; // dvoboj: sljedeći sprint
  if (info.schon_dabei)
    return (
      <div className="kasten betont einladung">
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
    <div className="kasten betont einladung">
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
        <div key={e.id} className="kasten betont einladung">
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
  const [codeOffen, setCodeOffen] = useState(false); // Sprint 37-02: polje za kod tek na dodir
  useVersionSperre(neuName !== "" || code !== ""); // Sprint 40: započet unos (nova liga, kod)
  const [heuteStand, setHeuteStand] = useState<LigaHeute | null>(null); // Sprint 37-02: stanje dana po ligi
  useEffect(() => {
    meineLigenHeute()
      .then(setHeuteStand)
      .catch(() => setHeuteStand(null)); // bez migracije 37-02: kao prije (broj članova)
  }, [daten]);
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
          {daten.ligen.map((l) => {
            // dopuna 4 (odluka Kresimira 25. 11. 2026): više informacija u istoj visini retka
            const h = heuteStand?.[l.id];
            const pfeil = h?.ich_platz && h.platz_gestern ? (h.ich_platz < h.platz_gestern ? "hoch" : h.ich_platz > h.platz_gestern ? "runter" : null) : null;
            const teile: React.ReactNode[] = [];
            if (h) {
              teile.push(t("ligen.gefahren_kurz", { n: h.gefahren, von: h.mitglieder }));
              if (h.ich_gefahren && h.ich_platz)
                teile.push(
                  <span key="p">
                    {t("ligen.du_platz_kurz", { n: h.ich_platz })}
                    {pfeil && (
                      <span className={`lz-pfeil ${pfeil}`} aria-label={t(pfeil === "hoch" ? "ligen.besser_gestern" : "ligen.schlechter_gestern")}>
                        {pfeil === "hoch" ? " ▲" : " ▼"}
                      </span>
                    )}
                  </span>
                );
              if (h.monat_platz) teile.push(t("ligen.monat_platz", { n: h.monat_platz }));
              if (h.vorne && !h.vorne.ich) teile.push(t("ligen.vorne", { name: h.vorne.name, proz: prozText(h.vorne.proz) }));
              // 106-17 j: ime organizatora uz vlastiti postotak čitalo se kao njegov rezultat – maknuto (vidi se u ligi, 👑)
            } else {
              teile.push(tn("ligen.mitglieder", l.mitglieder));
              if (l.rolle !== "besitzer" && l.besitzer) teile.push(t("ligen.von", { name: l.besitzer }).replace(/^ · /, ""));
            }
            return (
              <li key={l.id} className="lz">
                <button onClick={() => oeffnen(l.id)}>
                  <b>{l.name}</b>
                  <span className="leise klein lz-info">
                    {teile.map((x, i) => (
                      <Fragment key={i}>
                        {i > 0 && " · "}
                        {x}
                      </Fragment>
                    ))}
                  </span>
                  <span className="lz-wert">{h?.ich_gefahren ? prozText(h.ich_proz ?? 0) : ""}</span>
                  <span aria-hidden>›</span>
                </button>
                {h && !h.ich_gefahren && (
                  <button
                    className="lz-fahren"
                    onClick={() =>
                      SPIEL_ID === HAUPT.id
                        ? window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }))
                        : window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: HAUPT.id }))
                    }
                  >
                    {t("ligen.fahren")}
                  </button>
                )}
              </li>
            );
          })}
        </ul>
      ) : (
        <p className="leise">{t("ligen.leer")}</p>
      )}

      {/* Sprint 37-02: jedan red s dva gumba umjesto naslova „Neue Freundesliga“ i „Einladungscode“ */}
      {daten.angemeldet && neuOffen ? (
        <form className="eingabe abstand" onSubmit={erstellen}>
          <input value={neuName} onChange={(e) => setNeuName(e.target.value)} maxLength={40} placeholder={t("ligen.name_platzhalter")} autoFocus />
          <button className="knopf haupt" disabled={laeuft || neuName.trim().length < 3}>
            {t("ligen.gruenden")}
          </button>
        </form>
      ) : (
        <div data-vodic="freunde-gruenden" className="zeile abstand">
          <button
            className="knopf"
            onClick={() => (daten.angemeldet ? setNeuOffen(true) : fahrgastOeffnen("konto"))}
            disabled={daten.angemeldet && daten.erstellt >= g.erstellen}
          >
            {t("ligen.gruenden_knopf")}
          </button>
          <button className={codeOffen ? "knopf an" : "knopf"} aria-expanded={codeOffen} onClick={() => setCodeOffen(!codeOffen)}>
            {t("ligen.code_eingeben")}
          </button>
        </div>
      )}
      {/* Sprint 25 (F2, pravilo 1.7): granica tek kad je dosegnuta, bez spominjanja Aboa */}
      {daten.angemeldet && daten.erstellt >= g.erstellen && <p className="leise klein">{t(g.premium ? "ligen.max_erstellt" : "db.liga_erstellen_ohne_abo", { n: g.erstellen })}</p>}
      {codeOffen && (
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
            autoFocus
          />
          <button className="knopf" disabled={code.length !== 6}>
            {t("ligen.beitreten")}
          </button>
        </form>
      )}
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

function MitspielerTeil({ daten, ohneTitel }: { daten: MeineLigen; ohneTitel?: boolean }) {
  const [d, setD] = useState<MeineMitspieler | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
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
  // Sprint 37-03: blokada iz kartice igrača – popis se osvježi
  useEffect(() => {
    window.addEventListener(SPIELER_GEAENDERT, laden);
    return () => window.removeEventListener(SPIELER_GEAENDERT, laden);
  }, [laden]);
  const infoM = useSpielerInfo(d?.mitspieler.map((m) => m.user) ?? []); // Sprint 20: razina i značke
  if (fehler) return fehler.includes("meine_mitspieler") ? null : <p className="meldung">{fehler}</p>;
  if (!d) return null;
  const aktiv = d.mitspieler.filter((m) => m.ligen.length);
  const nurBlockiert = d.mitspieler.filter((m) => !m.ligen.length);
  // Sprint 37-03: izazov i blokiranje su u kartici igrača; ovdje samo „Aufheben“ u popisu blokiranih
  async function blockieren(m: Mitspieler, an: boolean) {
    try {
      if (an) await spielerBlockieren(m.user);
      else await spielerEntblocken(m.user);
      await laden();
    } catch (e) {
      setFehler(text(e));
    }
  }
  return (
    <>
      {!ohneTitel && <h2 className="abschnitt-titel">{t("mitspieler.titel")}</h2>}
      {aktiv.length ? (
        <ul className="mitspieler-liste">
          {aktiv.map((m) => (
            <li key={m.user}>
              {/* Sprint 37-03: kartica igrača (svuda ista) umjesto rasklapanja */}
              <button className="mitspieler-kopf" onClick={() => spielerOeffnen(m.user, m.name)} aria-haspopup="dialog">
                <span>
                  {m.online && <span className="online-punkt" title={t("mitspieler.online")} aria-label={t("mitspieler.online")} />}
                  <b>{m.name}</b> <StufeMarke stufe={infoM[m.user]?.stufe} abzeichen={infoM[m.user]?.abzeichen} />
                  {m.gast && <span className="leise klein">{t("mitspieler.gast_marke")}</span>}
                  {m.blockiert && <span className="leise klein">{t("mitspieler.blockiert_marke")}</span>}
                </span>
                <span className="leise klein">{m.ligen.length === 1 ? m.ligen[0].name : t("mitspieler.gemeinsame_ligen", { n: m.ligen.length })}</span>
              </button>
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
// 87-09b: ključevi zbirnih pogleda tablice (liga_tabelle) – zajednička, Interrail, ukupno
const zbirSpiel = (id: string) => id.startsWith("razina:") || id === "ukupno";
function spielAuswahlName(id: string): string {
  if (id === "razina:ko") return t("razina.zajednicko");
  if (id === "razina:ir") return t("razina.ir");
  if (id === "ukupno") return t("ligen.ukupno");
  return ligaName(ligaInfo(id)) || id;
}

function LigaDetail({ liga, angemeldet, zurueck, geaendert }: { liga: MeineLiga; angemeldet: boolean; zurueck: () => void; geaendert: () => Promise<void> }) {
  const [tab, setTab] = useState<LigaTabelle | null>(null);
  const [datum, setDatum] = useState<string | undefined>(undefined);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [ok, setOk] = useState<string | null>(null);
  const [kopiert, setKopiert] = useState<string | null>(null);
  const [frage, setFrage] = useState<null | "verlassen" | "link" | { entfernen: string; name: string }>(null);
  const [umbenennen, setUmbenennen] = useState<string | null>(null);
  const [entfernte, setEntfernte] = useState<{ user: string; name: string }[]>([]); // 25. 12. 2026: samo organizator
  // Sprint 37-02: kartice Heute | Monat | Statistik (Monat = mjesečna tablica Bahnpunkte iz Sprinta 20)
  const [ansicht, setAnsicht] = useState<"heute" | "monat" | "statistik" | "gruppe">("heute"); // Sprint 37-05: + Gruppe
  const [antwortenOffen, setAntwortenOffen] = useState<string | null>(null); // dopuna 5: čiji su odgovori rasklopljeni
  const monatAnsicht = ansicht === "monat";

  // Sprint 37-02 (dopuna): igra prikazanog dana – glavna igra lige (null) ili druga igra koju su članovi vozili
  const [spiel, setSpiel] = useState<string | null>(null);
  const laden = useCallback(
    (d?: string, s: string | null = null) =>
      ligaTabelle(liga.id, d, s)
        .then((t) => {
          setTab(t);
          setDatum(t.datum);
          setSpiel(s);
          setMeldung(null);
        })
        .catch((e) => setMeldung(text(e))),
    [liga.id]
  );
  const entfernteLaden = useCallback(() => {
    if (liga.rolle !== "besitzer") return Promise.resolve();
    return ligaEntfernte(liga.id)
      .then((x) => setEntfernte(x ?? []))
      .catch(() => {});
  }, [liga.id, liga.rolle]);
  useEffect(() => void entfernteLaden(), [entfernteLaden]);
  useEffect(() => {
    laden();
    const neu = () => void laden(); // 105-11: Abo promijenjen – stariji dani otključani / zaključani
    window.addEventListener(ABO_EVENT, neu);
    return () => window.removeEventListener(ABO_EVENT, neu);
  }, [laden]);

  // Sprint 29 (J8/L1): prije prve pozivnice nadimak – pozivnica nosi ime, ne broj
  const [namePruefen, setNamePruefen] = useState<boolean | null>(null);
  const [nameNeu, setNameNeu] = useState("");
  const [nameFehler, setNameFehler] = useState<string | null>(null);
  const [hatSpitzname, setHatSpitzname] = useState(true);
  useVersionSperre(umbenennen != null || frage != null || nameNeu !== ""); // Sprint 40: preimenovanje, potvrda, nadimak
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
      if (!ueberspringen && nameNeu.trim()) {
        await profilSpeichern({ spitzname: nameNeu.trim() });
        setHatSpitzname(true);
        setNameNeu("");
        void laden(datum, spiel); // 106-10: novi nadimak odmah u tablici
      }
      setNamePruefen(false);
      await einladen();
    } catch (e) {
      setNameFehler(text(e));
    }
  }
  async function einladen() {
    if (!liga.code) return;
    const url = mitSprache(einladungsLink(liga.code)); // 23. 12. 2026: pregled poveznice na jeziku pošiljatelja
    const txt = t("einladung.teilen_text", { liga: liga.name, url });
    // odustao – ništa; dijeljenje nije moguće (http, nema geste …) – kopirati (lib/teilen)
    const r = await teilenOderKopieren({ title: t("einladung.teilen_titel"), text: txt, url });
    const m = teilenMeldung(r, t("einladung.kopiert"));
    if (r === "kopiert" && m) setKopiert(m); // 106-10: potvrda uz gumb
    else if (m) setMeldung(m);
  }
  async function aktion(f: () => Promise<unknown>, danach?: string) {
    setMeldung(null);
    try {
      await f();
      setFrage(null);
      if (danach) setOk(danach);
      await geaendert();
      await laden(datum, spiel);
      await entfernteLaden();
    } catch (e) {
      setMeldung(text(e));
    }
  }

  const heute = tab?.heute;
  const istHeute = tab && tab.datum === tab.heute;
  const besitzer = liga.rolle === "besitzer";
  const gefahren = tab?.zeilen.filter((z) => z.gefahren).length ?? 0;
  const infoL = useSpielerInfo(tab?.zeilen.map((z) => z.user) ?? []); // Sprint 20: razina i značke uz ime
  // Sprint 37-02: trase i polja dana (karta, „Zusammen erobert“); druga igra – njezina karta i kolodvori (učitaju se jednom)
  const [spielLiga, setSpielLiga] = useState<Liga>(HAUPT);
  const tabSpiel = tab?.spiel ?? HAUPT.id;
  useEffect(() => {
    if (tabSpiel === HAUPT.id) return setSpielLiga(HAUPT);
    ligaLaden(tabSpiel)
      .then(setSpielLiga)
      .catch(() => setSpielLiga(HAUPT));
  }, [tabSpiel]);
  const lt = useLigaTag(tab, spielLiga);
  const stationName = (id: string | null) => (id ? (spielLiga.ST[id]?.name ?? HAUPT.ST[id]?.name ?? id) : "");
  const frueherErlaubt = !!datum && !!heute && (!!tab?.premium || datum > tagPlus(heute, -1));

  return (
    <div className="liga-detail">
      {/* Sprint 37-02: kartica lige (mjesto danas i u mjesecu, zajedno osvojeno), zatim kartice */}
      <LigaKopf ligaId={liga.id} tab={tab} lt={lt} />
      <div className="duell-tabs vier" role="tablist" aria-label={liga.name}>
        {(["heute", "monat", "statistik", "gruppe"] as const).map((k) => (
          <button key={k} role="tab" aria-selected={ansicht === k} className={ansicht === k ? "an" : ""} onClick={() => setAnsicht(k)}>
            {t(k === "heute" ? "ligen.tab_tag" : k === "monat" ? "ligen.monat" : k === "statistik" ? "ligen.tab_statistik" : "gruppe.tab")}
          </button>
        ))}
      </div>
      {/* Sprint 26 (J6): listanje dana „‹ datum ›“; Sprint 37-02: za sve (bez Aboa danas i jučer) */}
      {ansicht === "heute" && datum && (
        <div className="liga-tag-nav">
          <button disabled={!frueherErlaubt} onClick={() => laden(tagPlus(datum, -1), null)} aria-label={t("ligen.frueherer_tag")}>
            ‹
          </button>
          <b>{tagText(datum)}</b>
          <button disabled={!heute || datum >= heute} onClick={() => laden(tagPlus(datum, 1), null)} aria-label={t("ligen.spaeterer_tag")}>
            ›
          </button>
        </div>
      )}
      {/* Sprint 37-02 (dopuna, odluka Kresimira 25. 11. 2026): za svaki dan prvo glavna igra, zatim ostale igre toga dana */}
      {ansicht === "heute" && tab?.spiele && tab.spiele.length > 1 && (
        <ChipLeiste label={t("ligen.spiel_auswahl")} anzahl={tab.spiele.length}>
          {tab.spiele.map((id) => (
            <button key={id} className={tabSpiel === id ? "an" : ""} aria-pressed={tabSpiel === id} onClick={() => laden(datum, id === HAUPT.id ? null : id)}>
              {spielAuswahlName(id)}
            </button>
          ))}
        </ChipLeiste>
      )}
      {monatAnsicht && <LigaMonatTabelle liga={liga.id} />}
      {ansicht === "statistik" && <LigaStatistikTab ligaId={liga.id} />}
      {ansicht === "gruppe" && <GruppenTab ligaId={liga.id} angemeldet={angemeldet} />}
      {/* 87-09b: karta samo za jednu igru – zbirni pogled ima vožnje na raznim kartama */}
      {ansicht === "heute" && !zbirSpiel(tabSpiel) && <LigaKarte key={`${datum}|${tabSpiel}`} lt={lt} />}

      {tab && ansicht === "heute" && (
        <>
          <p className="leise klein">{t("ligen.gefahren_von", { n: gefahren, von: tab.zeilen.length })}</p>
          <ol className="liga-tabelle">
            {tab.zeilen.map((z, k) => (
              <li key={z.user} className={z.ich ? "ich" : ""}>
                <span className="lt-platz">{z.gefahren ? k + 1 : "–"}</span>
                <span className="lt-name">
                  <span>
                    <SpielerName user={z.user} name={z.name} />
                    {z.besitzer ? " 👑" : ""} <StufeMarke stufe={infoL[z.user]?.stufe} abzeichen={infoL[z.user]?.abzeichen} />
                    {z.gast ? <span className="lt-gast">{t("mitspieler.gast")}</span> : null}
                  </span>
                  {z.gefahren && z.von && z.nach && !z.radar ? (
                    <span className="leise klein lt-strecke">
                      {t("ligen.strecke_bis", { von: stationName(z.von), nach: stationName(z.nach), bis: stationName(z.station) })}
                    </span>
                  ) : null}
                  {/* dopuna 5: odgovori – samo Konto; Konto samo danas, Abo svi dani; danas tek nakon vlastite vožnje (server) */}
                  {z.gefahren && angemeldet && (istHeute || tab.premium) && (
                    <button
                      className="link-knopf klein lt-auf"
                      aria-expanded={antwortenOffen === z.user}
                      onClick={() => setAntwortenOffen(antwortenOffen === z.user ? null : z.user)}
                    >
                      {t("ligen.antworten")} {antwortenOffen === z.user ? "▴" : "▾"}
                    </button>
                  )}
                </span>
                <span className="lt-wert">
                  {!z.gefahren && z.ich && istHeute && tabSpiel === HAUPT.id ? (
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
                        {/* 87-09b: zbirni pogled (zajednička / Interrail / ukupno) – broj vožnji umjesto km */}
                        {z.fahrten != null ? t("ligen.fahrten_n", { n: z.fahrten }) : kmText(z.km ?? 0)}
                      </span>
                    </>
                  )}
                </span>
                {/* 106-10: ✕ prije okvira potvrde – ostaje u retku */}
                {besitzer && !z.ich && (
                  <button className="lt-weg" title={t("ligen.entfernen_titel")} onClick={() => setFrage({ entfernen: z.user, name: z.name })}>
                    ✕
                  </button>
                )}
                {antwortenOffen === z.user && datum && (
                  <div className="lt-frage">
                    <LigaAntwortenListe ligaId={liga.id} user={z.user} datum={datum} heute={tab.heute} spiel={spiel} L={spielLiga} />
                  </div>
                )}
                {/* Sprint 26 (L5, odluka Kresimira 24. 11. 2026): pitanje u retku člana; „Abbrechen“ glavni, „Entfernen“ crven */}
                {besitzer && !z.ich && frage && typeof frage === "object" && frage.entfernen === z.user && (
                  <div className="liga-frage lt-frage">
                    <p>{t("ligen.entfernen_frage", { name: z.name })}</p>
                    <div className="zeile">
                      <button className="knopf haupt" onClick={() => setFrage(null)}>
                        {t("allgemein.abbrechen")}
                      </button>
                      <button className="knopf gefahr" onClick={() => aktion(() => ligaVerwalten(liga.id, "entfernen", z.user))}>
                        {t("fahrgast.entfernen")}
                      </button>
                    </div>
                  </div>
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
          {kopiert && (
            <p className="ok" role="status">
              {kopiert}
            </p>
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

      <h2 className="abschnitt-titel">{t("fahrgast.liga_aria")}</h2>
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
              className="eingabe umbenennen"
              onSubmit={(ev) => {
                ev.preventDefault();
                aktion(() => ligaVerwalten(liga.id, "umbenennen", umbenennen)).then(() => setUmbenennen(null));
              }}
            >
              <input value={umbenennen} onChange={(e) => setUmbenennen(e.target.value)} maxLength={40} autoFocus />
              <button className="knopf haupt">{t("allgemein.speichern")}</button>
              <button type="button" className="knopf" onClick={() => setUmbenennen(null)}>
                {t("allgemein.abbrechen")}
              </button>
            </form>
          )}
        </>
      )}
      {besitzer && entfernte.length > 0 && (
        <>
          <h3 className="abschnitt-titel">{t("ligen.entfernte")}</h3>
          <ul className="liga-entfernte">
            {entfernte.map((x) => (
              <li key={x.user}>
                <span>{x.name}</span>
                <button className="knopf klein" onClick={() => aktion(() => ligaVerwalten(liga.id, "zulassen", x.user))}>
                  {t("ligen.wieder_zulassen")}
                </button>
              </li>
            ))}
          </ul>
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
