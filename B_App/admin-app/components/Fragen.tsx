"use client";
// Sprint 108-04 (Kresimir 27. 12. 2026): Sadržaj › Duel (prije „Pitanja“) – samo duel: aktivna duel-pitanja po jeziku i po grupi.
// Brojke Vožnje po grupi su na Sadržaj › Vožnja, Učenja po liniji na Učenje (components/PitanjaBrojke.tsx: zajednički izbor jezika i „Prebroji“).
// Podaci: admin_inhalt_sprachen, admin_fragen_uebersicht (samo čitanje, snimka 107-01). Uređivanje sadržaja: editor (Sprint 46).
// 63-07a: „Šifra“ – jedna šifra na svim jezicima (admin_code_info; KI = strojni prijevod).
import { useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { PitanjaKopf, bereichName, spracheName, summe, usePitanja } from "./PitanjaBrojke";
import { aktionFehler } from "./Protokoll";
import { fmtZahl, t } from "@web/lib/texte";

type CodeZeile = { code: string; teil: string; sprache: string; text: string; zusatz: string | null; qa: string; edition?: string };
type CodeInfo = { code: string; art: string; zeilen: CodeZeile[] };

export default function Fragen() {
  const p = usePitanja("duel");
  const { d, sprachen } = p;
  const [code, setCode] = useState("");
  const [info, setInfo] = useState<CodeInfo | null>(null);
  const [codeFehler, setCodeFehler] = useState<string | null>(null);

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
      <PitanjaKopf p={p} titel={t("admin.app_fragen")} tipp={t("admin.app_fr_tipp")} />

      {d && (
        <>
          <div className="a-kacheln a-kacheln-3">
            <div className="a-kachel">
              <span className="a-leise">{t("admin.app_fr_duell")}</span>
              <b>{fmtZahl(summe(d.duell, (x) => x.aktiv))}</b>
              <span className="a-leise">
                {t("admin.app_fr_duell_u", { nie: fmtZahl(summe(d.duell, (x) => x.nie)) })}
              </span>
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
