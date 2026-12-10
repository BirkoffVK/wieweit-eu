"use client";
// Sprint 67-02 (Kresimir 6. 12. 2026): Inhalte › Odgovori dana – za izabrani dan i svako pitanje svi odgovori s popisa s brojem
// službenih vožnji i udjelom, priznati odgovori izvan popisa i nepriznati upisi igrača (koliko je popis potpun). Baza: admin_antworten_tag.
import { useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { aktuelleZone, fmtZahl, t, tn } from "@web/lib/texte";

type Antwort = { n: string; k: string | null; s: number; j: boolean; anzahl: number; anteil: number | null };
type Frage = {
  pos: number;
  id: string;
  frage: string;
  bereich: string | null;
  n_total: number;
  antworten: Antwort[];
  extra: { n: string; anzahl: number; anteil: number | null }[];
  falsch: { text: string; anzahl: number }[];
  leer: number;
};
// 75-03: + ciljna skupina (pitanja i vožnje samo te skupine; zadano glavna skupina igre) i popis skupina dana
type Daten = { datum: string; fahrten: number; sprache: string | null; sprachen: { sprache: string; fahrten: number }[]; zielgruppe: string | null; gruppen: { zielgruppe: string; fahrten: number }[]; fragen: Frage[] };

const heute = () => new Intl.DateTimeFormat("sv-SE", { timeZone: aktuelleZone() }).format(Date.now());
const proz = (x: number | null) => (x == null ? "–" : `${fmtZahl(x * 100, { maximumFractionDigits: x < 0.1 ? 1 : 0 })} %`);

export default function TagesAntworten() {
  const [datum, setDatum] = useState(heute);
  const [sprache, setSprache] = useState(""); // 68-01: jezik sadržaja igrača; "" = svi jezici zajedno
  const [gruppe, setGruppe] = useState(""); // 75-03: ciljna skupina; "" = glavna skupina igre
  const [daten, setDaten] = useState<Daten | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);

  useEffect(() => {
    let aus = false;
    setDaten(null);
    setFehler(null);
    rpc<Daten>("admin_antworten_tag", { p_datum: datum, ...(sprache ? { p_sprache: sprache } : {}), ...(gruppe ? { p_zielgruppe: gruppe } : {}) })
      .then((d) => !aus && setDaten(d))
      .catch((e) => !aus && setFehler(aktionFehler(e)));
    return () => {
      aus = true;
    };
  }, [datum, sprache, gruppe]);

  return (
    <Gruppe bereich="inhalte">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.ta_titel")}</h2>
        <Tipp text={t("admin.ta_tipp")} label={t("tipp.was_ist", { name: t("admin.ta_titel") })} />
      </div>
      {/* 73-10: filtri kao drugdje – natpis iznad polja (prije zbijeno uz naslov) */}
      <div className="a-karte a-filter">
        <label>
          <span>{t("admin.ta_datum")}</span>
          <input type="date" value={datum} onChange={(e) => e.target.value && setDatum(e.target.value)} />
        </label>
        <label>
          <span>{t("admin.app_gen_pk_skupina")}</span>
          <select value={gruppe || daten?.zielgruppe || ""} onChange={(e) => setGruppe(e.target.value)}>
            {(daten?.gruppen ?? []).map((g) => (
              <option key={g.zielgruppe} value={g.zielgruppe}>
                {g.zielgruppe} ({fmtZahl(g.fahrten)})
              </option>
            ))}
          </select>
        </label>
        <label>
          <span>{t("admin.ta_sprache")}</span>
          <select value={sprache} onChange={(e) => setSprache(e.target.value)}>
            <option value="">{t("admin.ta_alle_sprachen")}</option>
            {[...new Set([...(daten?.sprachen ?? []).map((x) => x.sprache), ...(sprache ? [sprache] : [])])].map((l) => (
              <option key={l} value={l}>
                {l} ({fmtZahl(daten?.sprachen.find((x) => x.sprache === l)?.fahrten ?? 0)})
              </option>
            ))}
          </select>
        </label>
        {daten && <span className="a-leise a-klein">{tn("admin.ta_fahrten", daten.fahrten, { n: fmtZahl(daten.fahrten) }) /* 73-09: oblici po broju */}</span>}
      </div>
      {fehler && (
        <div className="a-meldung" role="status">
          <span>{fehler}</span>
        </div>
      )}
      {daten && !daten.fragen.length && <p className="a-leise">{t("admin.ta_kein_tag")}</p>}
      {daten?.fragen.map((f) => (
        <section key={f.id} className="a-karte a-stapel">
          <details>
            <summary>
              <b>
                {f.pos}. {f.frage}
              </b>{" "}
              <span className="a-leise a-klein">
                {f.id} · {tn("admin.ta_kopf", f.n_total, { n: fmtZahl(f.n_total), liste: fmtZahl(f.antworten.length), falsch: fmtZahl(f.falsch.length), leer: fmtZahl(f.leer) })}
              </span>
            </summary>
            <div className="a-tab-scroll a-ta-liste">
              <table className="a-tab">
                <thead>
                  <tr>
                    <th>{t("admin.ta_antwort")}</th>
                    <th>{t("admin.ta_anzahl")}</th>
                    <th>{t("admin.ta_anteil")}</th>
                    <th>{t("admin.ta_seltenheit")}</th>
                  </tr>
                </thead>
                <tbody>
                  {f.antworten.map((a, i) => (
                    <tr key={a.k ?? `${a.n}|${i}`} className={a.anzahl ? undefined : "a-leise"}>
                      <td>
                        {a.n}
                        {a.j ? " 🚀" : ""}
                      </td>
                      <td>{fmtZahl(a.anzahl)}</td>
                      <td>{proz(a.anteil)}</td>
                      <td>{fmtZahl(a.s, { maximumFractionDigits: 2 })}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            {f.extra.length > 0 && (
              <>
                <h3 className="a-zwischentitel">{t("admin.ta_extra")}</h3>
                <table className="a-tab">
                  <tbody>
                    {f.extra.map((x) => (
                      <tr key={x.n}>
                        <td>{x.n}</td>
                        <td>{fmtZahl(x.anzahl)}</td>
                        <td>{proz(x.anteil)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </>
            )}
            <h3 className="a-zwischentitel">{t("admin.ta_falsch")}</h3>
            {f.falsch.length ? (
              <div className="a-tab-scroll a-ta-liste">
                <table className="a-tab">
                  <tbody>
                    {f.falsch.map((x) => (
                      <tr key={x.text}>
                        <td>{x.text}</td>
                        <td>{fmtZahl(x.anzahl)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p className="a-leise a-klein">{t("admin.keine_eintraege")}</p>
            )}
          </details>
        </section>
      ))}
    </Gruppe>
  );
}
