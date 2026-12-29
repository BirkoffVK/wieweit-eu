"use client";
// Sprint 87-08 (Kresimir 12. 12. 2026): Raspored › zajednička Vožnja – isti kodovi isti dan u svim zajedničkim igrama.
// 108-02 (Kresimir 27. 12. 2026): plan se više NE slaže po datumu. Dani se slažu bez datuma u Sadržaj › Paketi (pakete_plan, razina ko);
// datum dobiva sljedeći slobodni dan plana tek kad raspored složi dan igre. Ovdje je samo stanje (admin_zajednicki_plan): dokle dani imaju datum,
// koliko je dana plana složeno i slobodno, zajedničke igre i njihov raspored, idućih 14 dana.
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { igraNaziv } from "@/lib/igre";
import { GlavnoMjesto } from "./GlavnoMjesto";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t } from "@web/lib/texte";

type Stand = {
  zaliha: number; od: string | null; do: string | null; dana: number;
  izdanje: string | null; slozeno: number; slobodno: number;
  igre: { kod: string; naziv: string; do: string | null }[]; dani: { datum: string; fragen: string[]; izdanje: string | null; nr: number | null }[];
};
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");

export default function ZajednickiPlan() {
  const [st, setSt] = useState<Stand | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);

  const laden = useCallback(() => {
    rpc<Stand>("admin_zajednicki_plan")
      .then(setSt)
      .catch((e) => setFehler(aktionFehler(e)));
  }, []);
  useEffect(() => laden(), [laden]);

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.zp_titel")}</h2>
        <Tipp text={t("admin.zp_tipp")} label={t("tipp.was_ist", { name: t("admin.zp_titel") })} />
      </div>
      {fehler && <p className="a-meldung">{fehler}</p>}
      {!st ? (
        !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <ul className="a-klein a-stapel">
            <li>{t("admin.zp_stand", { dana: fmtZahl(st.dana), do: datum(st.do), zaliha: fmtZahl(st.zaliha) })}</li>
            <li>
              {t("admin.zp_plan", { izdanje: st.izdanje ? `ed_${st.izdanje}` : "–", slozeno: fmtZahl(st.slozeno), slobodno: fmtZahl(st.slobodno) })}
            </li>
            <li>
              {st.igre.length
                ? t("admin.zp_igre", { liste: st.igre.map((i) => `${igraNaziv(i.kod, i.naziv)} (${datum(i.do)})`).join(", ") })
                : t("admin.zp_keine_igre")}
            </li>
          </ul>
          <div className="a-zeile">
            <GlavnoMjesto href="/inhalte/pakete/" put={["admin.nv_sadrzaj", "admin.pkt_tab"]} />
          </div>
          {st.dani.length > 0 && (
            <div className="a-tab-scroll">
              <table className="a-tab a-links">
                <tbody>
                  {st.dani.map((d) => (
                    <tr key={d.datum}>
                      <td className="a-nw">{datum(d.datum)}</td>
                      <td className="a-nw a-leise">{d.nr ? t("admin.zp_dan", { izdanje: d.izdanje ?? "", nr: fmtZahl(d.nr) }) : "–"}</td>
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
