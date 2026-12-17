"use client";
// Sprint 74-09 (Kresimir 9. 12. 2026: „svaka grupa i podgrupa mora imati prijevod za ciljani jezik; nikada se ne uzima master“):
// Editor › Grupe – nazivi 24 grupe i 144 podgrupe po CILJNOJ SKUPINI (gruppen_namen). Šifre su zajedničke (Vožnja i Duel, sva izdanja);
// naziv je lokaliziran po skupini (npr. hr-HR 01 = „Hrvatski gradovi i regije“). Bez naziva = rupa, označena crveno.
// Podaci: admin_gruppen_namen(skupina), spremanje admin_gruppe_name_setzen (dnevnik).
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { KategorienIkonen } from "./KategorienIkonen";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa } from "@web/lib/texte";
import { abc } from "@/lib/abc";

// 81-12: jezik = dodatni jezik izvora (de-CH: chf, chi) – prijevodi naziva u gruppen_namen_text; basis = naziv na osnovnom jeziku
type Zeile = { kod: string; ober: string | null; bereich: string | null; name: string | null; qa: string | null; basis?: string | null };
type Zg = { id: string; name: string };
type Meldung = { text: string; fehler?: boolean };

function fehlerText(e: unknown): string {
  const kod = /gruppe:(\w+)/.exec(e instanceof Error ? e.message : String(e))?.[1];
  return kod && textDa(`admin.gr_fehler_${kod}`) ? t(`admin.gr_fehler_${kod}` as Parameters<typeof t>[0]) : aktionFehler(e);
}

export default function Gruppen() {
  const [zgs, setZgs] = useState<Zg[]>([]);
  const [zg, setZg] = useState("de-DE");
  const [zeilen, setZeilen] = useState<Zeile[] | null>(null);
  const [entwurf, setEntwurf] = useState<Record<string, string>>({});
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [jezici, setJezici] = useState<string[]>([]); // 81-12: dodatni jezici izvora
  const [jezik, setJezik] = useState(""); // "" = osnovni jezik

  useEffect(() => {
    rpc<{ zielgruppen: Zg[] }>("admin_ed_optionen")
      .then((o) => setZgs(o.zielgruppen))
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);
  useEffect(() => {
    setJezik("");
    setJezici([]);
    // 16. 12. 2026: jezici iz admin_stanje (bez brojanja; admin_izvor_jezici broji prijevode i pucao je na statement_timeout)
    rpc<{ jezici: Record<string, string[]> }>("admin_stanje")
      .then((x) => setJezici((x.jezici[zg] ?? []).slice(1)))
      .catch(() => setJezici([]));
  }, [zg]);
  const laden = useCallback(() => {
    setZeilen(null);
    setEntwurf({});
    rpc<Zeile[]>("admin_gruppen_namen", { p_zielgruppe: zg, p_sprache: jezik || null })
      .then(setZeilen)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, [zg, jezik]);
  useEffect(() => laden(), [laden]);

  const geaendert = Object.entries(entwurf).filter(([k, v]) => v.trim() && v.trim() !== (zeilen?.find((z) => z.kod === k)?.name ?? ""));
  async function speichern() {
    setLaeuft(true);
    setMeldung(null);
    try {
      for (const [kod, name] of geaendert)
        await rpc("admin_gruppe_name_setzen", { p_zielgruppe: zg, p_kod: kod, p_name: name.trim(), p_sprache: jezik || null });
      setMeldung({ text: t("admin.gr_gespeichert", { n: fmtZahl(geaendert.length) }) });
      laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  const fehlen = zeilen?.filter((z) => !z.name).length ?? 0;

  return (
    <Gruppe bereich="editor">
      <section className="a-karte a-stapel">
        <div className="a-werkzeuge">
          <h2 className="a-zwischentitel">{t("admin.gr_titel")}</h2>
          <Tipp text={t("admin.gr_hinweis")} label={t("tipp.was_ist", { name: t("admin.gr_titel") })} />
        </div>
        <div className="a-filter">
          <label>
            <span>{t("admin.app_gen_pk_skupina")}</span>
            <select value={zg} onChange={(e) => setZg(e.target.value)}>
              {abc(zgs, (z) => z.id).map((z) => (
                <option key={z.id} value={z.id}>
                  {z.id} · {z.name}
                </option>
              ))}
            </select>
          </label>
          {jezici.length > 0 && (
            <label>
              <span>{t("admin.gr_jezik")}</span>
              <select value={jezik} onChange={(e) => setJezik(e.target.value)}>
                <option value="">{t("admin.gr_basis")}</option>
                {abc(jezici, (j) => j).map((j) => (
                  <option key={j} value={j}>
                    {j}
                  </option>
                ))}
              </select>
            </label>
          )}
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={laeuft || !geaendert.length} onClick={speichern}>
              {t("admin.gr_speichern", { n: fmtZahl(geaendert.length) })}
            </button>
          </div>
        </div>
        {zeilen && <p className={fehlen ? "a-meldung" : "a-hinweisbox gruen"}>{fehlen ? t("admin.gr_fehlen_n", { n: fmtZahl(fehlen) }) : t("admin.gr_alle_da")}</p>}
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
        {!zeilen && !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>}
        {zeilen && (
          <table className="a-tab a-links a-izd-tab">
            <thead>
              <tr>
                <th>{t("admin.gr_kod")}</th>
                <th>{t("admin.gr_name")}</th>
              </tr>
            </thead>
            <tbody>
              {zeilen.map((z) => (
                <tr key={z.kod} className={z.ober ? undefined : "a-gr-haupt"}>
                  <td>{z.ober ? <span className="a-leise">{z.kod}</span> : <b>{z.kod}</b>}</td>
                  <td>
                    <input
                      className={z.name ? "a-gr-name" : "a-gr-name fehlt"}
                      value={entwurf[z.kod] ?? z.name ?? ""}
                      placeholder={z.basis ?? t("admin.gr_fehlt")}
                      title={z.basis ?? undefined}
                      onChange={(e) => setEntwurf((x) => ({ ...x, [z.kod]: e.target.value }))}
                    />
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
      {/* 82-04: ikone kategorija – iste za sve skupine, zato izvan izbora skupine */}
      <KategorienIkonen />
    </Gruppe>
  );
}
