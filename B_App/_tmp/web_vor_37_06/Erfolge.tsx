"use client";
// Sprint 20 – Bahnpunkte i Erfolge (odluke Kresimira 23. 11. 2026, A_Doku/AC_Sprint/20_Sprint_Bodovi_Postignuca.md 5a):
// - Bahnpunkte motiviraju i pokazuju znanje i upornost; razine s nazivima vozila vide i drugi igrači; ništa se ne kupuje
// - svaka liga (Bundesliga, svaka Regio liga) ima svoj popis postignuća; „Duell & Freunde“ je zajednički; ukupan zbroj za sve
// - tajna postignuća su „❓“ dok se ne postignu; do 3 značke uz ime (tipka na postignuti Erfolg)
// - mjesečna tablica Bahnpunkte u Freundeslizi
// Sve računa baza (fortschritt_berechnen); ovdje je samo prikaz.
import { SpielerName } from "./SpielerKarte";
import { Tipp } from "./Tipp";
import { useCallback, useEffect, useMemo, useState } from "react";
import { klang } from "@/lib/klang";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { Fuss, Kopf } from "./Teile";
import { PfadZeile } from "./Pfad";
import { ligaInfo, ligaName } from "@/lib/liga";
import {
  FORTSCHRITT_EVENT,
  SERVER_AKTIV,
  abzeichenSetzen,
  fahrtPunkte,
  ligaMonat,
  meinFortschritt,
  spielerInfo,
  type BahnStufe,
  type ErfolgEintrag,
  type FahrtPunkte as FahrtPunkteT,
  type LigaMonat as LigaMonatT,
  type MeinFortschritt,
  type SpielerInfo,
} from "@/lib/server";

import { t, tx, fmtDatum, fmtZahl, tId, type TextKey } from "@/lib/texte";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
// Sprint 37: ključ skupine Erfolga (naziv iz erfolge.yaml → erfolg_gruppe.<ključ> u texte/)
const gruppeKey = (g: string) => g.toLowerCase().replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss").replace(/&/g, "und").replace(/ /g, "_");
const zahl = (n: number) => fmtZahl(Math.round(n));
const spielName = (s: string) => (s === "global" ? t("erfolge.global") : ligaName(ligaInfo(s)) || s);
const datumKurz = (iso: string) => fmtDatum(iso, { day: "numeric", month: "numeric", year: "2-digit", timeZone: undefined });
const QUELLE: Record<string, TextKey> = {
  fahrt: "bp.quelle_fahrt",
  ziel: "bp.quelle_ziel",
  serie: "bp.quelle_serie",
  rakete: "bp.quelle_rakete",
  antwort: "bp.quelle_antwort",
  duell: "bp.quelle_duell",
  liga: "bp.quelle_liga",
  erfolg: "bp.quelle_erfolg",
};

// razina uz ime (emoji + naziv za čitač zaslona)
export function StufeMarke({ stufe, abzeichen }: { stufe?: BahnStufe | null; abzeichen?: { emoji: string; name: string }[] }) {
  if (!stufe && !abzeichen?.length) return null;
  return (
    <span className="stufe-marke">
      {stufe && (
        <span title={t("bp.stufe_titel", { name: tId("stufe.", stufe.id, stufe.name) })} aria-label={t("bp.stufe_aria", { name: tId("stufe.", stufe.id, stufe.name) })}>
          {stufe.emoji}
        </span>
      )}
      {abzeichen?.map((a, i) => (
        <span key={i} className="abzeichen" title={a.name} aria-label={t("bp.abzeichen_aria", { name: a.name })}>
          {a.emoji}
        </span>
      ))}
    </span>
  );
}

// razina i značke drugih igrača (Freundesliga, Mitspieler) – jedan upit za cijeli popis
export function useSpielerInfo(users: string[]): SpielerInfo {
  const [info, setInfo] = useState<SpielerInfo>({});
  const kljuc = [...new Set(users)].sort().join(",");
  useEffect(() => {
    if (!SERVER_AKTIV || !kljuc) return;
    let weg = false;
    const laden = () =>
      spielerInfo(kljuc.split(","))
        .then((x) => !weg && setInfo(x ?? {}))
        .catch(() => !weg && setInfo({})); // bez migracije 20: bez oznaka
    laden();
    window.addEventListener(FORTSCHRITT_EVENT, laden);
    return () => {
      weg = true;
      window.removeEventListener(FORTSCHRITT_EVENT, laden);
    };
  }, [kljuc]);
  return info;
}

// ───────────────────────── Fahrgast: odjeljak „Erfolge & Bahnpunkte“ ─────────────────────────
// Test 24. 11. 2026 (odluka Kresimira): Erfolge & Bahnpunkte kao vlastita stranica (‹ Fahrgast › Erfolge);
// na Fahrgastu ostaje samo kartica bodova, dodir je otvara
export function ErfolgeAnsicht({ nav }: { nav: React.ReactNode }) {
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <PfadZeile titel={t("pfad.erfolge")} />
        <ErfolgeTeil />
      </section>
      <Fuss />
    </main>
  );
}

export function ErfolgeTeil({ karte = false }: { karte?: boolean }) {
  const [f, setF] = useState<MeinFortschritt | null | undefined>(undefined);
  const [fehler, setFehler] = useState<string | null>(null);
  const [spiel, setSpiel] = useState<string>("de");
  const [meldung, setMeldung] = useState<string | null>(null);
  const laden = useCallback(
    () =>
      meinFortschritt()
        .then((x) => {
          setF(x);
          setFehler(null);
        })
        .catch((e) => {
          setF(null);
          setFehler(text(e));
        }),
    []
  );
  useEffect(() => {
    laden();
  }, [laden]);

  const namen = useMemo(() => Object.fromEntries((f?.erfolge ?? []).map((e) => [e.id, e])), [f]);
  // Sprint 29 („nema nigdje prikaza Erfolge“, Kresimir 24. 11.): odjeljak nikad ne nestaje bez riječi
  if (fehler && /mein_fortschritt/.test(fehler)) return <p className="leise">{t("erfolge.nicht_eingerichtet")}</p>;
  if (fehler) return <p className="meldung">{fehler}</p>;
  if (f === undefined) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (!f) return <p className="leise">{t("erfolge.noch_keine")}</p>;
  if (karte) {
    const n0 = f.stufe.naechste;
    const a0 = n0 ? Math.min(100, ((f.summe - f.stufe.ab) / Math.max(1, n0.ab - f.stufe.ab)) * 100) : 100;
    return (
      <button type="button" className="bp-kopf bp-knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "erfolge" }))}>
        <BpInhalt f={f} anteil={a0} />
        <span className="bp-pfeil" aria-hidden>
          ›
        </span>
      </button>
    );
  }

  const tabs = [...f.spiele, "global"];
  const liste = f.erfolge.filter((e) => e.spiel === spiel);
  const gruppen = [...new Set(liste.map((e) => e.gruppe))];
  const erreicht = liste.filter((e) => e.erreicht).length;
  const n = f.stufe.naechste;
  const anteil = n ? Math.min(100, ((f.summe - f.stufe.ab) / Math.max(1, n.ab - f.stufe.ab)) * 100) : 100;

  async function abzeichen(e: ErfolgEintrag) {
    if (!f || !e.erreicht) return;
    const key = `${e.id}@${e.spiel}`;
    const neu = f.abzeichen.includes(key) ? f.abzeichen.filter((x) => x !== key) : [...f.abzeichen, key];
    if (neu.length > 3) {
      setMeldung(t("erfolge.max_abzeichen"));
      return;
    }
    setMeldung(null);
    try {
      const r = await abzeichenSetzen(neu);
      setF({ ...f, abzeichen: r });
    } catch (err) {
      setMeldung(text(err));
    }
  }

  return (
    <div className="erfolge">
      <div className="bp-kopf">
        <BpInhalt f={f} anteil={anteil} />
        <Tipp text={t("tipp.bahnpunkte")} label={t("tipp.bahnpunkte_label")} />
      </div>
      {Object.keys(f.pro_spiel).length > 0 && (
        <p className="leise klein">
          {Object.entries(f.pro_spiel)
            .sort(([a], [b]) => (a === "de" ? -1 : b === "de" ? 1 : a === "global" ? 1 : b === "global" ? -1 : a.localeCompare(b)))
            .map(([s, p]) => `${spielName(s)} ${zahl(p)}`)
            .join(" · ")}
        </p>
      )}

      {/* Test 24. 11. 2026: lige kao gumbi u redovima po 3 (kao na Fahrgastu) */}
      <div className="mehr-raster" role="tablist" aria-label={t("erfolge.nach_liga_aria")}>
        {tabs.map((s) => (
          <button key={s} role="tab" aria-selected={s === spiel} className={s === spiel ? "knopf haupt" : "knopf"} onClick={() => setSpiel(s)}>
            <span className="name-lang">{spielName(s)}</span>
            <span className="name-kurz">{ligaInfo(s)?.art === "regio" ? ligaInfo(s)?.kurz || spielName(s) : spielName(s)}</span>
          </button>
        ))}
      </div>
      {/* Sprint 25 (tekst): broj; uputa o značkama tek kad postoji prvi Erfolg. Test 24. 11.: bez „0 / 0“ kad popis nije učitan */}
      {liste.length > 0 && (
        <p className="leise klein">
          {t("erfolge.erreicht_von", { n: erreicht, von: liste.length })}
          {erreicht > 0 ? t("erfolge.tippe_abzeichen") : ""}
          {erreicht > 0 && <Tipp text={t("tipp.abzeichen")} label={t("tipp.abzeichen_label")} />}
        </p>
      )}
      {gruppen.map((g) => (
        <div key={g} className="erfolg-gruppe">
          <h4>{tId("erfolg_gruppe.", gruppeKey(g), g)}</h4>
          <ul className="erfolg-gitter">
            {liste
              .filter((e) => e.gruppe === g)
              .map((e) => {
                const gewaehlt = f.abzeichen.includes(`${e.id}@${e.spiel}`);
                const fortschritt = !e.erreicht && e.wert != null && e.ab > 1 ? Math.min(100, (e.wert / e.ab) * 100) : null;
                return (
                  <li key={e.id}>
                    <button
                      className={`erfolg ${e.erreicht ? "ja" : "nein"} ${e.stufe}${gewaehlt ? " gewaehlt" : ""}`}
                      disabled={!e.erreicht}
                      onClick={() => abzeichen(e)}
                      aria-pressed={e.erreicht ? gewaehlt : undefined}
                    >
                      <span className="erfolg-emoji" aria-hidden>
                        {e.emoji}
                      </span>
                      <span className="erfolg-name">
                        {tId("erfolg.", `${e.id}.name`, e.name)}
                        {gewaehlt && <span className="erfolg-stern" aria-label={t("erfolge.als_abzeichen")}> ★</span>}
                      </span>
                      <span className="erfolg-text">{tId("erfolg.", `${e.id}.text`, e.text)}</span>
                      {e.erreicht ? (
                        <span className="erfolg-info">
                          ✓ {datumKurz(e.erreicht)}
                          {e.punkte > 0 ? ` · +${e.punkte}` : ""}
                        </span>
                      ) : fortschritt != null ? (
                        <span className="erfolg-info">
                          <span className="bp-balken klein">
                            <span style={{ width: `${fortschritt}%` }} />
                          </span>
                          {zahl(e.wert ?? 0)} / {zahl(e.ab)}
                        </span>
                      ) : (
                        <span className="erfolg-info leise">{e.geheim ? t("erfolge.geheim") : t("erfolge.noch_nicht")}</span>
                      )}
                    </button>
                  </li>
                );
              })}
          </ul>
        </div>
      ))}
      {meldung && <p className="meldung klein">{meldung}</p>}
      {f.letzte.length > 0 && (
        <details className="bp-letzte">
          <summary>{t("bp.letzte")}</summary>
          <ul>
            {f.letzte.map((b, i) => (
              <li key={i} className="klein">
                <span>
                  {b.quelle === "erfolg" && b.erfolg ? `${namen[b.erfolg]?.emoji ?? "🏅"} ${tId("erfolg.", `${b.erfolg}.name`, namen[b.erfolg]?.name ?? t("bp.quelle_erfolg"))}` : QUELLE[b.quelle] ? t(QUELLE[b.quelle]) : b.quelle}
                  <span className="leise"> · {spielName(b.spiel)} · {datumKurz(b.am)}</span>
                </span>
                <b>+{zahl(b.punkte)}</b>
              </li>
            ))}
          </ul>
        </details>
      )}
    </div>
  );
}

// ───────────────────────── Tagesbilanz: „+57 Bahnpunkte“ i novi Erfolge ─────────────────────────
export function FahrtPunkte({ spiel, datum }: { spiel: string; datum: string }) {
  const [p, setP] = useState<FahrtPunkteT | null>(null);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    let weg = false;
    fahrtPunkte(spiel, datum)
      .then((x) => {
        if (weg) return;
        setP(x);
        // Sprint 24: fanfara za novi Erfolg – samo prvi put za taj dan
        const k = `wieweit:klang:erfolg:${spiel}:${datum}`;
        try {
          if (x?.neue_erfolge?.length && !localStorage.getItem(k)) {
            localStorage.setItem(k, "1");
            window.setTimeout(() => klang("erfolg"), 1800); // nakon gonga cilja
          }
        } catch {}
      })
      .catch(() => !weg && setP(null));
    return () => {
      weg = true;
    };
  }, [spiel, datum]);
  if (!p || (!p.punkte && !p.neue_erfolge.length)) return null;
  return (
    <div className="bp-heute">
      <button className="bp-heute-kopf" onClick={() => fahrgastOeffnen("erfolge")}>
        <span aria-hidden>{p.stufe.emoji}</span>
        <span>
          <b>{t("bp.plus_bahnpunkte", { n: zahl(p.punkte) })}</b>
          <span className="leise klein">
            {" "}
            {t("bp.gesamt_stufe", { n: zahl(p.summe), stufe: tId("stufe.", p.stufe.id, p.stufe.name) })}
          </span>
        </span>
        <span aria-hidden>›</span>
      </button>
      {p.neue_erfolge.length > 0 && (
        <ul className="bp-neu">
          {p.neue_erfolge.map((e) => (
            <li key={e.id}>
              <span aria-hidden>{e.emoji}</span> {tx("bp.neuer_erfolg", { name: <b key="n">{tId("erfolg.", `${e.id}.name`, e.name)}</b> })}
              {e.punkte > 0 ? <span className="leise"> +{e.punkte}</span> : null}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

// ───────────────────────── Freundesliga: mjesečna tablica Bahnpunkte ─────────────────────────
// Sprint 37: mjesec iz Intl (jezik igre)
const monatPlus = (iso: string, n: number) => {
  const d = new Date(Date.UTC(Number(iso.slice(0, 4)), Number(iso.slice(5, 7)) - 1 + n, 1));
  return d.toISOString().slice(0, 10);
};
export function LigaMonatTabelle({ liga }: { liga: string }) {
  const [monat, setMonat] = useState<string | undefined>(undefined);
  const [mt, setT] = useState<LigaMonatT | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    ligaMonat(liga, monat)
      .then((x) => {
        setT(x);
        setFehler(null);
      })
      .catch((e) => setFehler(text(e)));
  }, [liga, monat]);
  const info = useSpielerInfo(mt?.zeilen.map((z) => z.user) ?? []);
  if (fehler) return <p className="meldung">{/liga_monat/.test(fehler) ? t("erfolge.monatstabelle_bald") : fehler}</p>;
  if (!mt) return <p className="leise">{t("allgemein.laedt")}</p>;
  const jetzt = new Date().toISOString().slice(0, 7);
  return (
    <>
      <div className="liga-tage">
        <button onClick={() => setMonat(monatPlus(mt.monat, -1))} aria-label={t("erfolge.frueherer_monat")}>
          ‹
        </button>
        <span className="leise klein">
          {fmtDatum(Date.UTC(Number(mt.monat.slice(0, 4)), Number(mt.monat.slice(5, 7)) - 1, 15), { month: "long", year: "numeric", timeZone: "UTC" })}
        </span>
        <button disabled={mt.monat.slice(0, 7) >= jetzt} onClick={() => setMonat(monatPlus(mt.monat, 1))} aria-label={t("erfolge.spaeterer_monat")}>
          ›
        </button>
      </div>
      <ol className="liga-tabelle">
        {mt.zeilen.map((z, k) => (
          <li key={z.user} className={z.ich ? "ich" : ""}>
            <span className="lt-platz">{z.punkte > 0 ? k + 1 : "–"}</span>
            <span className="lt-name">
              <span>
                <SpielerName user={z.user} name={z.name} /> <StufeMarke stufe={z.stufe} abzeichen={info[z.user]?.abzeichen} />
              </span>
            </span>
            <span className="lt-wert">
              <b>{zahl(z.punkte)}</b>
              <span className="leise klein">{t("bp.bahnpunkte")}</span>
            </span>
          </li>
        ))}
      </ol>
    </>
  );
}

// Test 24. 11. 2026 (Kresimir): „451 Bahnpunkte · Stufe Bus“ u jednom retku, traka i „noch … bis …“ ispod
function BpInhalt({ f, anteil }: { f: MeinFortschritt; anteil: number }) {
  const n = f.stufe.naechste;
  return (
    <>
      <span className="bp-stufe" aria-hidden>
        {f.stufe.emoji}
      </span>
      <span className="bp-text">
        <span>
          {tx("bp.kopf", { punkte: <b key="p">{t("bp.n_bahnpunkte", { n: zahl(f.summe) })}</b>, stufe: <b key="s">{tId("stufe.", f.stufe.id, f.stufe.name)}</b> })}
        </span>
        <span className="bp-balken" role="progressbar" aria-valuenow={Math.round(anteil)} aria-valuemin={0} aria-valuemax={100}>
          <span style={{ width: `${anteil}%` }} />
        </span>
        <span className="leise klein">
          {n ? t("bp.noch_bis", { n: zahl(n.ab - f.summe), emoji: n.emoji, name: tId("stufe.", n.id, n.name) }) : t("bp.hoechste_stufe")} {t("bp.diesen_monat", { n: zahl(f.monat) })}
        </span>
      </span>
    </>
  );
}
