"use client";
// Sprint 87-08 (Kresimir 12. 12. 2026): Raspored › zajednička Vožnja – jedan dnevni plan šifri za sve zajedničke igre (isti kodovi isti dan).
// Stanje (admin_zajednicki_plan: zaliha, do kada je složeno, zajedničke igre i njihov raspored, idućih 14 dana) i „Složi plan“
// (admin_zajednicki_plan_erzeugen: od + broj dana + broj pitanja; postojeći dani ostaju). Dane zajedničke igre slaže Raspored igre ispod (paket iz plana).
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { igraNaziv } from "@/lib/igre";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t } from "@web/lib/texte";

type Stand = {
  zaliha: number; od: string | null; do: string | null; dana: number;
  igre: { kod: string; naziv: string; do: string | null }[]; dani: { datum: string; fragen: string[] }[];
};
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * 86_400_000).toISOString().slice(0, 10);

function fehlerText(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  return /zajednicko:zaliha/.test(m) ? t("admin.zp_fehler_zaliha") : aktionFehler(e);
}

// 93-02: onPromjena – čarobnjak KO osvježava stanje koraka nakon „Složi plan“
export default function ZajednickiPlan(p: { onPromjena?: () => void } = {}) {
  const [st, setSt] = useState<Stand | null>(null);
  const [ab, setAb] = useState("");
  const [tage, setTage] = useState("30");
  const [broj, setBroj] = useState("8"); // 14. 12. (Kresimir): zajednička (kontinentalna) vožnja 8 pitanja
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const laden = useCallback(() => {
    rpc<Stand>("admin_zajednicki_plan")
      .then((x) => {
        setSt(x);
        setAb((alt) => alt || (x.do ? plus(x.do, 1) : new Date().toISOString().slice(0, 10)));
      })
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);
  useEffect(() => laden(), [laden]);

  async function slozi() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const n = await rpc<number>("admin_zajednicki_plan_erzeugen", { p_ab: ab, p_tage: Number(tage), p_broj: Number(broj) });
      setMeldung({ text: t("admin.zp_ok", { n: fmtZahl(n) }) });
      setAb("");
      laden();
      p.onPromjena?.();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.zp_titel")}</h2>
        <Tipp text={t("admin.zp_tipp")} label={t("tipp.was_ist", { name: t("admin.zp_titel") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {!st ? (
        <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <ul className="a-klein a-stapel">
            <li>{t("admin.zp_stand", { dana: fmtZahl(st.dana), do: datum(st.do), zaliha: fmtZahl(st.zaliha) })}</li>
            <li>
              {st.igre.length
                ? t("admin.zp_igre", { liste: st.igre.map((i) => `${igraNaziv(i.kod, i.naziv)} (${datum(i.do)})`).join(", ") })
                : t("admin.zp_keine_igre")}
            </li>
          </ul>
          <div className="a-filter">
            <label>
              <span>{t("admin.zp_f_ab")}</span>
              <input type="date" value={ab} onChange={(e) => setAb(e.target.value)} />
            </label>
            <label>
              <span>{t("admin.zp_f_tage")}</span>
              <input className="a-schmal" inputMode="numeric" value={tage} onChange={(e) => setTage(e.target.value.replace(/\D/g, ""))} />
            </label>
            <label>
              <span>{t("admin.zp_f_broj")}</span>
              <input className="a-schmal" inputMode="numeric" value={broj} onChange={(e) => setBroj(e.target.value.replace(/\D/g, ""))} />
            </label>
            <div className="a-zeile-rechts">
              <button
                type="button"
                className="a-knopf haupt"
                disabled={laeuft || !ab || !(Number(tage) >= 1 && Number(tage) <= 400) || !(Number(broj) >= 4 && Number(broj) <= 12)}
                onClick={slozi}
              >
                {t("admin.zp_knopf")}
              </button>
            </div>
          </div>
          {st.dani.length > 0 && (
            <div className="a-tab-scroll">
              <table className="a-tab a-links">
                <tbody>
                  {st.dani.map((d) => (
                    <tr key={d.datum}>
                      <td>{datum(d.datum)}</td>
                      <td className="a-klein">{d.fragen.join(", ")}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </>
      )}
    </section>
  );
}
