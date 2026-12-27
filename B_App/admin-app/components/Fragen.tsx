"use client";
// Sprint 62-01 (odluke Kresimira 4. 12. 2026): Inhalte › Fragen – sadržaj po JEZIKU i po grupama (pitanja su vezana uz jezik:
// njemački = master, ostali jezici = prijevodi). Gore izbor jezika (s brojem pitanja), ispod tri pregleda:
//   Duell-Fragen po temi (grupa Kataloga 01–24) · Katalog po grupi · Lernen po liniji.
// Podaci: admin_inhalt_sprachen, admin_fragen_uebersicht (samo čitanje). Uređivanje sadržaja: editor (Sprint 46).
// 107-01: brojke iz snimke (admin_stanje, vrsta pitanja); „Prebroji“ broji izabrani jezik dio po dio (izvor × vožnja / duel, Lernen).
// 63-07a: Katalog i s odgovorima po grupi; „Šifra“ – jedna šifra na svim jezicima (admin_code_info; KI = strojni prijevod).
import { useEffect, useMemo, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, sprachName, t, textDa } from "@web/lib/texte";

type Sprache = { sprache: string; naziv: string | null }; // 16. 12.: naziv iz tablice jezici
type DuellZeile = { gruppe: string; name: string; bereich: string | null; aktiv: number; nie: number; leicht: number; mittel: number; schwer: number };
type KatalogZeile = { gruppe: string; name: string; bereich: string | null; fragen: number; bereit: number; text: number; antworten: number; antworten_text: number };
type CodeZeile = { code: string; teil: string; sprache: string; text: string; zusatz: string | null; qa: string; edition?: string };
type CodeInfo = { code: string; art: string; zeilen: CodeZeile[] };
type LernZeile = { linie: string; begriffe: number; woerter: number; saetze: number; beschreibungen: number };
type Dio = { dio: "voznja" | "duel" | "lernen"; izvor: string };
// snimljeno = najstariji dio (null: nije prebrojano), fali = dijelovi bez snimke
type Uebersicht = { sprache: string; snimljeno: string | null; fali: number; dijelovi: Dio[]; duell: DuellZeile[]; katalog: KatalogZeile[]; lernen: LernZeile[] };

const MASTER = "de"; // zadani jezik pregleda
const SPEICHER = "wieweit-admin:inhalt-sprache";
const bereichName = (b: string | null) => (b && textDa(`duell.bereich_${b}`) ? t(`duell.bereich_${b}` as Parameters<typeof t>[0]) : (b ?? "–"));
const linieName = (l: string) => (textDa(`lernen.linie_${l}`) ? t(`lernen.linie_${l}` as Parameters<typeof t>[0]) : l);
// 72-11: jezik sučelja admina (prije lang dokumenta = jezik builda, pa „Englisch“ i u hrvatskom sučelju)
// 16. 12. 2026: naš kod varijante (chi, cls, cos, pes, at, us …) Intl ne zna ili ga čita kao drugi jezik (chi = kineski) – naziv iz tablice jezici ima prednost
function spracheName(code: string, naziv?: string | null): string {
  if (naziv) return `${naziv} (${code})`;
  const n = sprachName(code); // 107-12: jezik na svom jeziku
  return n.charAt(0).toUpperCase() + n.slice(1);
}
const summe = <T,>(xs: T[], f: (x: T) => number) => xs.reduce((s, x) => s + f(x), 0);
const dioName = (d: Dio) => (d.dio === "lernen" ? t("admin.app_fr_lernen_titel") : `${t(d.dio === "duel" ? "admin.app_fr_duell_titel" : "admin.app_fr_katalog_titel")} · ${d.izvor}`);

export default function Fragen() {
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
  const [code, setCode] = useState("");
  const [info, setInfo] = useState<CodeInfo | null>(null);
  const [codeFehler, setCodeFehler] = useState<string | null>(null);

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

  async function zaehlen() {
    if (!d) return;
    const s = d.sprache;
    setFehler(null);
    try {
      for (const [i, x] of d.dijelovi.entries()) {
        if (aktuell.current !== s) return;
        setZaehlt(t("admin.st_laeuft", { i: fmtZahl(i + 1), n: fmtZahl(d.dijelovi.length), was: dioName(x) }));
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

  async function codeZeigen() {
    setCodeFehler(null);
    setInfo(null);
    try {
      setInfo(await rpc<CodeInfo>("admin_code_info", { p_code: code.trim() }));
    } catch (e) {
      setCodeFehler(aktionFehler(e));
    }
  }
  // šifra × jezik (de, hr, en, zatim ostali)
  const tabelle = useMemo(() => {
    if (!info) return null;
    const reihen = new Map<string, { code: string; teil: string; edition?: string; zellen: Record<string, CodeZeile> }>();
    const sp = new Set<string>();
    for (const z of info.zeilen) {
      const k = `${z.edition ?? ""}|${z.code}`;
      const r = reihen.get(k) ?? { code: z.code, teil: z.teil, edition: z.edition, zellen: {} };
      r.zellen[z.sprache] = z;
      reihen.set(k, r);
      sp.add(z.sprache);
    }
    const rang = (s: string) => ["de", "hr", "en"].indexOf(s) + 1 || 9;
    const editionen = new Set(info.zeilen.map((z) => z.edition).filter(Boolean)).size > 1;
    return { reihen: [...reihen.values()], sprachen: [...sp].sort((a, b) => rang(a) - rang(b) || a.localeCompare(b)), editionen };
  }, [info]);

  return (
    <Gruppe bereich="inhalte">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_fragen")}</h2>
        <Tipp text={t("admin.app_fr_tipp")} label={t("tipp.was_ist", { name: t("admin.app_fragen") })} />
        <div className="a-zeile-rechts">
          {d && <span className="a-leise a-klein">{d.snimljeno ? t("admin.st_vom", { datum: fmtDatum(d.snimljeno, { dateStyle: "short", timeStyle: "short" }) }) : t("admin.st_nema")}</span>}
          <Tipp text={t("admin.app_fr_zaehlen_tipp")} label={t("tipp.was_ist", { name: t("admin.app_fr_zaehlen") })} />
          <button type="button" className="a-knopf" disabled={!d || !d.dijelovi.length || !!zaehlt} onClick={() => void zaehlen()}>
            {zaehlt ? t("allgemein.laedt") : t("admin.app_fr_zaehlen")}
          </button>
        </div>
      </div>

      {/* izbor jezika sadržaja */}
      {sprachen && (
        <div className="a-reiter a-sprachen" role="tablist" aria-label={t("admin.app_fr_sprache")}>
          {sprachen.map((s) => (
            <button key={s.sprache} type="button" role="tab" aria-selected={s.sprache === sprache} className={s.sprache === sprache ? "a-reiter-punkt an" : "a-reiter-punkt"} onClick={() => setSprache(s.sprache)}>
              {spracheName(s.sprache, s.naziv)}
            </button>
          ))}
        </div>
      )}
      {fehler && <p className="a-meldung">{fehler}</p>}
      {zaehlt && <p className="a-hinweisbox">{zaehlt}</p>}
      {!zaehlt && !!d?.fali && <p className="a-hinweisbox">{t("admin.app_fr_fehlt", { n: fmtZahl(d.fali), alle: fmtZahl(d.dijelovi.length) })}</p>}

      {!d ? (
        !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <div className="a-kacheln a-kacheln-3">
            <div className="a-kachel">
              <span className="a-leise">{t("admin.app_fr_duell")}</span>
              <b>{fmtZahl(summe(d.duell, (x) => x.aktiv))}</b>
              <span className="a-leise">
                {t("admin.app_fr_duell_u", { nie: fmtZahl(summe(d.duell, (x) => x.nie)) })}
              </span>
            </div>
            <div className="a-kachel">
              <span className="a-leise">{t("admin.app_fr_katalog")}</span>
              <b>{fmtZahl(summe(d.katalog, (x) => x.text))}</b>
              <span className="a-leise">
                {t("admin.app_fr_katalog_u", { bereit: fmtZahl(summe(d.katalog, (x) => x.bereit)) })}
              </span>
            </div>
            <div className="a-kachel">
              <span className="a-leise">{t("admin.app_fr_lernen")}</span>
              <b>{fmtZahl(summe(d.lernen, (x) => x.woerter))}</b>
              <span className="a-leise">{t("admin.app_fr_lernen_u", { begriffe: fmtZahl(summe(d.lernen, (x) => x.begriffe)) })}</span>
            </div>
          </div>

          <section className="a-karte a-stapel">
            <h3 className="a-zwischentitel">{t("admin.app_fr_duell_titel")}</h3>
            <div className="a-tab-scroll">
              <table className="a-tab">
                <thead>
                  <tr>
                    <th>{t("admin.app_fr_gruppe")}</th>
                    <th>{t("admin.app_bs_bereich")}</th>
                    <th>{t("admin.app_bs_d_aktiv")}</th>
                    <th>{t("admin.app_bs_d_nie")}</th>
                    <th>{t("admin.app_fr_stufen")}</th>
                  </tr>
                </thead>
                <tbody>
                  {d.duell.map((x) => (
                    <tr key={x.gruppe}>
                      <td>
                        <b>{x.gruppe}</b> {x.name}
                      </td>
                      <td>{bereichName(x.bereich)}</td>
                      <td>{fmtZahl(x.aktiv)}</td>
                      <td>{fmtZahl(x.nie)}</td>
                      <td>{t("admin.app_bs_katalog_stufen", { l: fmtZahl(x.leicht), m: fmtZahl(x.mittel), s: fmtZahl(x.schwer) })}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <section className="a-karte a-stapel">
            <h3 className="a-zwischentitel">{t("admin.app_fr_katalog_titel")}</h3>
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
          </section>

          <section className="a-karte a-stapel">
            <h3 className="a-zwischentitel">{t("admin.app_fr_lernen_titel")}</h3>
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
          </section>
          <section className="a-karte a-stapel">
            <h3 className="a-zwischentitel">{t("admin.app_fr_code_titel")}</h3>
            <form className="a-filter" onSubmit={(e) => (e.preventDefault(), code.trim() && codeZeigen())}>
              <label>
                <span>{t("admin.app_fr_code")}</span>
                <input value={code} onChange={(e) => setCode(e.target.value)} placeholder="05.02.01 · 05.02.01_003 · D-05-02-01-001 · W-01-0001" />
              </label>
              <div className="a-zeile-rechts">
                <button type="submit" className="a-knopf" disabled={!code.trim()}>
                  {t("admin.app_fr_code_zeigen")}
                </button>
              </div>
            </form>
            {codeFehler && <p className="a-meldung">{codeFehler}</p>}
            {info && tabelle && (
              <>
                <p className="a-leise a-klein">{t("admin.app_fr_code_info", { art: t(`admin.app_fr_art_${info.art}` as Parameters<typeof t>[0]), n: fmtZahl(tabelle.reihen.length) })}</p>
                <div className="a-tab-scroll">
                  <table className="a-tab a-code-tab">
                    <thead>
                      <tr>
                        <th>{t("admin.app_fr_code")}</th>
                        {tabelle.sprachen.map((s) => (
                          <th key={s}>{spracheName(s, sprachen?.find((x) => x.sprache === s)?.naziv)}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {tabelle.reihen.map((r) => (
                        <tr key={`${r.edition ?? ""}|${r.code}`}>
                          <td>
                            <b>{r.code}</b>
                            <br />
                            <span className="a-leise a-klein">
                              {t(`admin.app_fr_teil_${r.teil}` as Parameters<typeof t>[0])}
                              {tabelle.editionen && r.edition ? ` · ed ${r.edition}` : ""}
                            </span>
                          </td>
                          {tabelle.sprachen.map((s) => {
                            const z = r.zellen[s];
                            return (
                              <td key={s} className={z ? undefined : "a-leise"}>
                                {z ? (
                                  <>
                                    {z.text}
                                    {z.qa === "ki" && <span className="a-ki-marke">{t("admin.ki_marke")}</span>}
                                    {z.zusatz && (
                                      <>
                                        <br />
                                        <span className="a-leise a-klein">{z.zusatz}</span>
                                      </>
                                    )}
                                  </>
                                ) : (
                                  t("admin.app_fr_code_fehlt")
                                )}
                              </td>
                            );
                          })}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </>
            )}
          </section>
          <p className="a-leise a-klein">{t("admin.app_fr_hinweis")}</p>
        </>
      )}
    </Gruppe>
  );
}
