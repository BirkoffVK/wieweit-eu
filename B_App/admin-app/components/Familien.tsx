"use client";
// Sprint 104-05 (23. 12. 2026): Family Abo – popis obitelji (Rad › Pretplate i povrati). Samo pregled: platitelj i članovi po nadimku (bez e-pošte i
// UUID-a), stanje obiteljske pretplate. Plaćanje i otkaz su u Paddleu; članstvo uređuju igrači sami (poziv, izlazak, uklanjanje).
import { useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { fmtDatum, t } from "@web/lib/texte";

type Familie = {
  kod: string;
  angelegt: string;
  platitelj: string | null;
  clanova: number;
  clanovi: string[] | null;
  aktiv: boolean;
  plan: string | null;
  bis: string | null;
  gekuendigt_zum: string | null;
  status: string | null;
};
const tag = (iso: string | null) => (iso ? fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric" }) : "–");

export function Familien() {
  const [liste, setListe] = useState<Familie[] | null>(null);
  const [meldung, setMeldung] = useState<string | null>(null);
  useEffect(() => {
    rpc<Familie[]>("admin_familien")
      .then(setListe)
      .catch((e) => setMeldung(aktionFehler(e)));
  }, []);
  return (
    <section className="a-karte">
      <h3 className="a-zwischentitel">{t("admin.fam_titel")}</h3>
      {meldung && <div className="a-meldung">{meldung}</div>}
      {!liste ? (
        !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : !liste.length ? (
        <p className="a-leise a-klein">{t("admin.fam_leer")}</p>
      ) : (
        <div className="a-tab-scroll">
          <table className="a-tab a-links">
            <thead>
              <tr>
                <th>{t("admin.fam_kod")}</th>
                <th>{t("admin.fam_platitelj")}</th>
                <th>{t("admin.fam_clanovi")}</th>
                <th>{t("admin.fam_stanje")}</th>
                <th>{t("admin.fam_bis")}</th>
              </tr>
            </thead>
            <tbody>
              {liste.map((f) => (
                <tr key={f.kod} className={f.aktiv ? undefined : "storniert"}>
                  <td>{f.kod}</td>
                  <td>{f.platitelj ?? "–"}</td>
                  <td>
                    {f.clanova} / 4 <span className="a-leise a-klein">{(f.clanovi ?? []).join(", ")}</span>
                  </td>
                  <td>
                    {f.aktiv ? t("admin.fam_aktiv") : t("admin.fam_neaktiv")}
                    {f.plan ? ` · ${f.plan}` : ""}
                    {f.gekuendigt_zum ? ` · ${t("admin.fam_otkazano", { datum: tag(f.gekuendigt_zum) })}` : ""}
                  </td>
                  <td>{tag(f.bis)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
