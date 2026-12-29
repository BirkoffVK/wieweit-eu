"use client";
// Sprint 108-04 (Kresimir 27. 12. 2026): brojke pitanja po jeziku stoje ondje gdje se taj sadržaj uređuje – Duel (Sadržaj › Duel, Fragen.tsx),
// Vožnja po grupi (Sadržaj › Vožnja) i Učenje po liniji (Učenje). Prije su sve tri bile na kartici „Pitanja“.
// Podaci kao i prije: admin_inhalt_sprachen, admin_fragen_uebersicht (snimka admin_stanje, 107-01); „Prebroji“ broji samo dijelove tog mjesta
// (admin_pitanja_snimi: izvor × vožnja / duel, Lernen).
import { useEffect, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, sprachName, t, textDa } from "@web/lib/texte";

export type Sprache = { sprache: string; naziv: string | null }; // 16. 12.: naziv iz tablice jezici
export type DuellZeile = { gruppe: string; name: string; bereich: string | null; aktiv: number; nie: number; leicht: number; mittel: number; schwer: number };
export type KatalogZeile = { gruppe: string; name: string; bereich: string | null; fragen: number; bereit: number; text: number; antworten: number; antworten_text: number };
export type LernZeile = { linie: string; begriffe: number; woerter: number; saetze: number; beschreibungen: number };
export type DioArt = "voznja" | "duel" | "lernen";
type Dio = { dio: DioArt; izvor: string };
// snimljeno = najstariji dio (null: nije prebrojano), fali = dijelovi bez snimke
export type Uebersicht = { sprache: string; snimljeno: string | null; fali: number; dijelovi: Dio[]; duell: DuellZeile[]; katalog: KatalogZeile[]; lernen: LernZeile[] };

const MASTER = "de"; // zadani jezik pregleda
const SPEICHER = "wieweit-admin:inhalt-sprache";
export const bereichName = (b: string | null) => (b && textDa(`duell.bereich_${b}`) ? t(`duell.bereich_${b}` as Parameters<typeof t>[0]) : (b ?? "–"));
const linieName = (l: string) => (textDa(`lernen.linie_${l}`) ? t(`lernen.linie_${l}` as Parameters<typeof t>[0]) : l);
// 72-11: jezik sučelja admina (prije lang dokumenta = jezik builda, pa „Englisch“ i u hrvatskom sučelju)
// 16. 12. 2026: naš kod varijante (chi, cls, cos, pes, at, us …) Intl ne zna ili ga čita kao drugi jezik (chi = kineski) – naziv iz tablice jezici ima prednost
export function spracheName(code: string, naziv?: string | null): string {
  if (naziv) return `${naziv} (${code})`;
  const n = sprachName(code); // 107-12: jezik na svom jeziku
  return n.charAt(0).toUpperCase() + n.slice(1);
}
export const summe = <T,>(xs: T[], f: (x: T) => number) => xs.reduce((s, x) => s + f(x), 0);
const dioName = (d: Dio) => (d.dio === "lernen" ? t("admin.app_fr_lernen_titel") : `${t(d.dio === "duel" ? "admin.app_fr_duell_titel" : "admin.app_fr_katalog_titel")} · ${d.izvor}`);

/** brojke izabranog jezika; „Prebroji“ broji samo dijelove vrste `dio` */
export function usePitanja(dio: DioArt) {
  const [sprachen, setSprachen] = useState<Sprache[] | null>(null);
  const [sprache, setSprache] = useState<string>(() => {
    try {
      return localStorage.getItem(SPEICHER) || MASTER;
    } catch {
      return MASTER;
    }
  });
  const [d, setD] = useState<Uebersicht | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [zaehlt, setZaehlt] = useState<string | null>(null); // napredak brojanja
  const aktuell = useRef(sprache); // brojanje staje kad se izabere drugi jezik ili napusti stranica

  useEffect(() => {
    rpc<Sprache[]>("admin_inhalt_sprachen")
      .then(setSprachen)
      .catch((e) => setFehler(aktionFehler(e)));
  }, []);
  useEffect(() => {
    let weg = false;
    aktuell.current = sprache;
    setD(null);
    setFehler(null);
    rpc<Uebersicht>("admin_fragen_uebersicht", { p_sprache: sprache })
      .then((x) => !weg && setD(x))
      .catch((e) => !weg && setFehler(aktionFehler(e)));
    try {
      localStorage.setItem(SPEICHER, sprache);
    } catch {}
    return () => {
      weg = true;
      aktuell.current = "";
    };
  }, [sprache]);

  const dijelovi = (d?.dijelovi ?? []).filter((x) => x.dio === dio);
  async function zaehlen() {
    if (!d) return;
    const s = d.sprache;
    setFehler(null);
    try {
      for (const [i, x] of dijelovi.entries()) {
        if (aktuell.current !== s) return;
        setZaehlt(t("admin.st_laeuft", { i: fmtZahl(i + 1), n: fmtZahl(dijelovi.length), was: dioName(x) }));
        await rpc("admin_pitanja_snimi", { p_sprache: s, p_dio: x.dio, p_izvor: x.izvor });
      }
      const neu = await rpc<Uebersicht>("admin_fragen_uebersicht", { p_sprache: s });
      if (aktuell.current === s) setD(neu);
    } catch (e) {
      if (aktuell.current === s) setFehler(aktionFehler(e));
    } finally {
      setZaehlt(null);
    }
  }
  return { sprachen, sprache, setSprache, d, fehler, zaehlt, zaehlen, dijelovi };
}
export type Pitanja = ReturnType<typeof usePitanja>;

/** naslov, starost snimke, „Prebroji“, izbor jezika i poruke */
export function PitanjaKopf({ p, titel, tipp }: { p: Pitanja; titel: string; tipp: string }) {
  const { d, sprachen, sprache, zaehlt, fehler } = p;
  return (
    <>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{titel}</h2>
        <Tipp text={tipp} label={t("tipp.was_ist", { name: titel })} />
        <div className="a-zeile-rechts">
          {d && <span className="a-leise a-klein">{d.snimljeno ? t("admin.st_vom", { datum: fmtDatum(d.snimljeno, { dateStyle: "short", timeStyle: "short" }) }) : t("admin.st_nema")}</span>}
          <Tipp text={t("admin.app_fr_zaehlen_tipp")} label={t("tipp.was_ist", { name: t("admin.app_fr_zaehlen") })} />
          <button type="button" className="a-knopf" disabled={!d || !p.dijelovi.length || !!zaehlt} onClick={() => void p.zaehlen()}>
            {zaehlt ? t("allgemein.laedt") : t("admin.app_fr_zaehlen")}
          </button>
        </div>
      </div>

      {/* izbor jezika sadržaja */}
      {sprachen && (
        <div className="a-reiter a-sprachen" role="tablist" aria-label={t("admin.app_fr_sprache")}>
          {sprachen.map((s) => (
            <button key={s.sprache} type="button" role="tab" aria-selected={s.sprache === sprache} className={s.sprache === sprache ? "a-reiter-punkt an" : "a-reiter-punkt"} onClick={() => p.setSprache(s.sprache)}>
              {spracheName(s.sprache, s.naziv)}
            </button>
          ))}
        </div>
      )}
      {fehler && <p className="a-meldung">{fehler}</p>}
      {zaehlt && <p className="a-hinweisbox">{zaehlt}</p>}
      {!zaehlt && !!d?.fali && <p className="a-hinweisbox">{t("admin.app_fr_fehlt", { n: fmtZahl(d.fali), alle: fmtZahl(d.dijelovi.length) })}</p>}
      {!d && !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>}
    </>
  );
}

/** Sadržaj › Vožnja: pitanja za vožnju po grupi */
export function VoznjaBrojke() {
  const p = usePitanja("voznja");
  const d = p.d;
  return (
    <section className="a-karte a-stapel">
      <PitanjaKopf p={p} titel={t("admin.app_fr_katalog_titel")} tipp={t("admin.pb_voznja_tipp")} />
      {d && (
        <>
          <p className="a-leise a-klein">
            {t("admin.app_fr_katalog")}: <b>{fmtZahl(summe(d.katalog, (x) => x.text))}</b> · {t("admin.app_fr_katalog_u", { bereit: fmtZahl(summe(d.katalog, (x) => x.bereit)) })}
          </p>
          <div className="a-tab-scroll">
            <table className="a-tab">
              <thead>
                <tr>
                  <th>{t("admin.app_fr_gruppe")}</th>
                  <th>{t("admin.app_bs_bereich")}</th>
                  <th>{t("admin.app_fr_k_fragen")}</th>
                  <th>{t("admin.app_bs_bereit")}</th>
                  <th>{t("admin.app_fr_k_text")}</th>
                  <th>{t("admin.app_fr_k_antworten")}</th>
                </tr>
              </thead>
              <tbody>
                {d.katalog.map((x) => (
                  <tr key={x.gruppe}>
                    <td>
                      <b>{x.gruppe}</b> {x.name}
                    </td>
                    <td>{bereichName(x.bereich)}</td>
                    <td>{fmtZahl(x.fragen)}</td>
                    <td>{fmtZahl(x.bereit)}</td>
                    <td>{fmtZahl(x.text)}</td>
                    <td>{fmtZahl(x.antworten_text)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="a-leise a-klein">{t("admin.app_fr_hinweis")}</p>
        </>
      )}
    </section>
  );
}

/** Učenje: riječi, rečenice i opisi po liniji */
export function LernenBrojke() {
  const p = usePitanja("lernen");
  const d = p.d;
  return (
    <section className="a-karte a-stapel">
      <PitanjaKopf p={p} titel={t("admin.app_fr_lernen_titel")} tipp={t("admin.pb_lernen_tipp")} />
      {d && (
        <>
          <p className="a-leise a-klein">
            {t("admin.app_fr_lernen")}: <b>{fmtZahl(summe(d.lernen, (x) => x.woerter))}</b> · {t("admin.app_fr_lernen_u", { begriffe: fmtZahl(summe(d.lernen, (x) => x.begriffe)) })}
          </p>
          <div className="a-tab-scroll">
            <table className="a-tab">
              <thead>
                <tr>
                  <th>{t("admin.app_fr_linie")}</th>
                  <th>{t("admin.app_fr_l_begriffe")}</th>
                  <th>{t("admin.app_fr_l_woerter")}</th>
                  <th>{t("admin.app_fr_l_saetze")}</th>
                  <th>{t("admin.app_fr_l_beschreibungen")}</th>
                </tr>
              </thead>
              <tbody>
                {d.lernen.map((x) => (
                  <tr key={x.linie}>
                    <td>
                      <b>{x.linie}</b> {linieName(x.linie)}
                    </td>
                    <td>{fmtZahl(x.begriffe)}</td>
                    <td>{fmtZahl(x.woerter)}</td>
                    <td>{fmtZahl(x.saetze)}</td>
                    <td>{fmtZahl(x.beschreibungen)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      )}
    </section>
  );
}
