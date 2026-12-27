"use client";
// Sprint 107-05 (Kresimir 27. 12. 2026): Raspored i Paketi uz „Sve igre“ – jedna sažeta tablica iz jednog upita (admin_vorrat: raspored do,
// slobodni paketi, rute); klik na igru otvara njezine pojedinosti ispod tablice, tek tada se učitavaju njezini podaci.
import { useCallback, useEffect, useRef, useState, type ReactNode } from "react";
import { rpc } from "@/lib/admin";
import { igraNaziv, igreRedom } from "@/lib/igre";
import { aktionFehler } from "./Protokoll";
import { fmtDatum, fmtZahl, t, tn } from "@web/lib/texte";

export type ZalihaIgra = { id: string; name: string; aktiv: boolean; plan_bis: string | null; rute?: number; katalog: { pakete_frei: number } };
export type Zaliha = { heute: string; spiele: ZalihaIgra[] };
const PRAG = 14; // dana – ispod toga upozorenje (kao na „Danas“)
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const dana = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / 86_400_000);

/** zaliha svih igara, jednom po stranici (an = false: ne treba, izabrana je jedna igra) */
export function useZaliha(an: boolean) {
  const [zaliha, setZaliha] = useState<Zaliha | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const laden = useCallback(
    () =>
      rpc<Zaliha>("admin_vorrat")
        .then((x) => (setZaliha(x), setFehler(null)))
        .catch((e) => setFehler(aktionFehler(e))),
    [],
  );
  useEffect(() => {
    if (an) void laden();
  }, [an, laden]);
  return { zaliha, fehler, laden };
}

export function IgreSazetak(p: { titel: string; zaliha: Zaliha | null; fehler: string | null; detalj: (igra: string) => ReactNode }) {
  const [offen, setOffen] = useState<string | null>(null);
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (offen) ref.current?.scrollIntoView({ block: "start", behavior: "smooth" });
  }, [offen]);
  const z = p.zaliha;
  return (
    <>
      <section className="a-karte a-stapel">
        <h2 className="a-zwischentitel">{p.titel}</h2>
        <p className="a-leise a-klein">{t("admin.sz_h")}</p>
        {p.fehler && <p className="a-meldung">{p.fehler}</p>}
        {!z && !p.fehler && <p className="a-leise">{t("allgemein.laedt")}</p>}
        {z && (
          <div className="a-tab-scroll">
            <table className="a-tab">
              <thead>
                <tr>
                  <th style={{ textAlign: "left" }}>{t("admin.vr_igra")}</th>
                  <th>{t("admin.sz_do")}</th>
                  <th>{t("admin.vr_plan")}</th>
                  <th>{t("admin.vr_pakete")}</th>
                  <th>{t("admin.sz_rute")}</th>
                </tr>
              </thead>
              <tbody>
                {igreRedom(z.spiele, (x) => x.id, (x) => x.name).map((x) => {
                  const d = x.plan_bis ? Math.max(0, dana(z.heute, x.plan_bis)) : 0;
                  return (
                    <tr key={x.id} className={offen === x.id ? "a-sz-an" : undefined}>
                      <td style={{ textAlign: "left" }}>
                        <button type="button" className="a-link-knopf" aria-expanded={offen === x.id} onClick={() => setOffen(offen === x.id ? null : x.id)}>
                          {igraNaziv(x.id, x.name)}
                        </button>{" "}
                        <span className="a-leise a-klein a-nw">
                          {x.id}
                          {x.aktiv ? "" : ` · ${t("admin.start_inaktiv")}`}
                        </span>
                      </td>
                      <td className="a-nw">{datum(x.plan_bis)}</td>
                      <td className={x.aktiv && d < PRAG ? "a-warn" : undefined}>{tn("admin.app_bs_tage", d)}</td>
                      <td className={x.aktiv && x.katalog.pakete_frei < PRAG ? "a-warn" : undefined}>{fmtZahl(x.katalog.pakete_frei)}</td>
                      <td>{x.rute === undefined ? "–" : fmtZahl(x.rute)}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </section>
      {offen && (
        <div ref={ref} className="a-stapel">
          <div className="a-werkzeuge">
            <h2 className="a-zwischentitel">
              {igraNaziv(offen, z?.spiele.find((x) => x.id === offen)?.name)} <span className="a-leise a-klein">{offen}</span>
            </h2>
            <span className="a-luecke" />
            <button type="button" className="a-knopf klein" onClick={() => setOffen(null)}>
              {t("allgemein.schliessen")}
            </button>
          </div>
          <div key={offen} className="a-stapel">
            {p.detalj(offen)}
          </div>
        </div>
      )}
    </>
  );
}
