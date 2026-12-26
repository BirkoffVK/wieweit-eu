"use client";
// Sprint 45-02a: Betrieb › System – mjerenje na jednom mjestu (admin_system, samo čitanje): veličina baze i najvećih tablica, zakazani poslovi
// sa zadnjim izvođenjem i trajanjem, noćni prolazi, red za preračun, greške brojanja, poslužiteljski ključevi (samo naziv).
// Učitava se pri otvaranju i na „Neu laden“ – bez intervala.
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { Erstattungen } from "./Erstattungen";
import { Vertraege } from "./Vertraege"; // 105-10
import { Loeschfristen } from "./Loeschfristen"; // 105-05
import { Familien } from "./Familien";
import { Protokoll } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t } from "@web/lib/texte";

type Job = { job: string; plan: string; aktiv: boolean; status: string | null; start: string | null; ende: string | null; meldung: string | null };
type SystemDaten = {
  heute: string;
  stand: string;
  db_bytes: number;
  tabellen: { name: string; bytes: number; zeilen: number }[];
  cron: Job[] | null;
  naechte: { fortschritt: string | null; wissen: string | null; statistik: string | null; details: string | null; details_offen: number };
  warteschlange: { wartend: number; aelteste: string | null; fehlgeschlagen: number };
  fehler: { gesamt: number; tag: number; letzte: { id: number; am: string; text: string }[] };
  schluessel: { name: string; seit: string }[];
};

const zeit = (iso: string | null) => (iso ? fmtDatum(iso, { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" }) : t("admin.app_sys_nie"));
const tag = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : t("admin.app_sys_nie"));
const MB = 1024 * 1024;
const groesse = (b: number) =>
  b >= 1024 * MB ? t("admin.app_sys_gb", { n: fmtZahl(b / (1024 * MB), { maximumFractionDigits: 2 }) }) : t("admin.app_sys_mb", { n: fmtZahl(b / MB, { maximumFractionDigits: b < 10 * MB ? 1 : 0 }) });
const dauer = (j: Job) => {
  if (!j.start || !j.ende) return "–";
  const s = (Date.parse(j.ende) - Date.parse(j.start)) / 1000;
  return t("admin.app_sys_sekunden", { n: fmtZahl(s, { maximumFractionDigits: s < 10 ? 1 : 0 }) });
};

// 73-09: stanje posla na jeziku admina (pg_cron vraća „succeeded“ / „failed“ / „running“)
const statusText = (s: string | null) =>
  s === "succeeded" ? `✓ ${t("admin.app_sys_status_ok")}` : s === "failed" ? `✗ ${t("admin.app_sys_status_fehler")}` : s === "running" ? t("admin.app_sys_status_laeuft") : (s ?? "–");
// 73-09: raspored riječima za česte oblike (cron sitno uz to); ostalo ostaje cron
function planText(plan: string): string {
  const p = plan.trim().split(/\s+/);
  if (p.length !== 5 || p.slice(2).some((x) => x !== "*")) return plan;
  const [m, h] = p;
  const mm = /^\d+$/.test(m) ? m.padStart(2, "0") : null;
  if (mm && /^\d+$/.test(h)) return t("admin.app_sys_taeglich", { zeit: `${h.padStart(2, "0")}:${mm}` });
  if (mm && h === "*") return t("admin.app_sys_stuendlich", { m: mm });
  const n = /^\*\/(\d+)$/.exec(m);
  if (n && h === "*") return t("admin.app_sys_alle_min", { n: n[1] });
  return plan;
}

export default function System() {
  const [d, setD] = useState<SystemDaten | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const laeuft = useRef(false); // nikad dva poziva istodobno (u razvoju React pokreće efekte dvaput)

  const laden = useCallback(async () => {
    if (laeuft.current) return;
    laeuft.current = true;
    setFehler(null);
    try {
      setD(await rpc<SystemDaten>("admin_system"));
    } catch (e) {
      setFehler(e instanceof Error ? e.message : String(e));
    } finally {
      laeuft.current = false;
    }
  }, []);
  useEffect(() => {
    laden();
  }, [laden]);

  return (
    <Gruppe bereich="betrieb">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_system")}</h2>
        <Tipp text={t("admin.app_tipp_sys")} label={t("tipp.was_ist", { name: t("admin.app_system") })} />
        <span className="a-luecke" />
        {d && <span className="a-leise a-klein">{t("admin.stand", { zeit: zeit(d.stand) })}</span>}
        <button type="button" className="a-knopf klein" onClick={laden}>
          {t("admin.app_sys_neu_laden")}
        </button>
      </div>

      {fehler && <p className="a-meldung">{fehler}</p>}
      {!d ? (
        !fehler && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_sys_db")}</h3>
            <div className="a-kacheln a-kacheln-3">
              <div className="a-kachel">
                <span className="a-leise">{t("admin.app_sys_db_groesse")}</span>
                <b>{groesse(d.db_bytes)}</b>
              </div>
              <div className="a-kachel">
                <span className="a-leise">{t("admin.app_sys_schlange")}</span>
                <b>{fmtZahl(d.warteschlange.wartend)}</b>
                <span className="a-leise">
                  {d.warteschlange.wartend > 0 ? t("admin.app_sys_aelteste", { zeit: zeit(d.warteschlange.aelteste) }) : t("admin.app_sys_schlange_leer")}
                  {d.warteschlange.fehlgeschlagen > 0 ? ` · ${t("admin.app_sys_fehlgeschlagen", { n: fmtZahl(d.warteschlange.fehlgeschlagen) })}` : ""}
                </span>
              </div>
              <div className="a-kachel">
                <span className="a-leise">{t("admin.app_sys_fehler")}</span>
                <b>{fmtZahl(d.fehler.tag)}</b>
                <span className="a-leise">{t("admin.app_sys_fehler_u", { n: fmtZahl(d.fehler.gesamt) })}</span>
              </div>
            </div>
            <h4 className="a-zwischentitel">{t("admin.app_sys_tabellen")}</h4>
            <div className="a-tab-scroll">
              <table className="a-tab">
                <thead>
                  <tr>
                    <th>{t("admin.app_sys_tabelle")}</th>
                    <th>{t("admin.app_sys_groesse")}</th>
                    <th>{t("admin.app_sys_zeilen")}</th>
                  </tr>
                </thead>
                <tbody>
                  {d.tabellen.map((x) => (
                    <tr key={x.name}>
                      <td>{x.name}</td>
                      <td>{groesse(x.bytes)}</td>
                      <td>{fmtZahl(x.zeilen)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_sys_jobs")}</h3>
            {d.cron === null ? (
              <p className="a-leise">{t("admin.app_cron_unbekannt")}</p>
            ) : (
              <div className="a-tab-scroll">
                <table className="a-tab a-links">
                  <thead>
                    <tr>
                      <th>{t("admin.app_sys_job")}</th>
                      <th>{t("admin.app_sys_plan")}</th>
                      <th>{t("admin.app_sys_letzter")}</th>
                      <th>{t("admin.app_sys_dauer")}</th>
                      <th>{t("admin.pa_status")}</th>
                    </tr>
                  </thead>
                  <tbody>
                    {d.cron.map((j) => (
                      <tr key={j.job} className={j.status === "failed" ? "a-zeile-fehler" : undefined}>
                        <td>{j.job}</td>
                        <td>
                          {[planText(j.plan), j.aktiv ? "" : t("admin.app_sys_inaktiv")].filter(Boolean).join(" · ")}
                          {planText(j.plan) !== j.plan && <span className="a-leise a-klein"> ({j.plan})</span>}
                        </td>
                        <td>{zeit(j.start)}</td>
                        <td>{dauer(j)}</td>
                        <td title={j.meldung ?? undefined}>{statusText(j.status)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
            <h4 className="a-zwischentitel">{t("admin.app_sys_naechte")}</h4>
            <table className="a-tab a-links">
              <tbody>
                <tr>
                  <td>{t("admin.app_sys_n_fortschritt")}</td>
                  <td>{zeit(d.naechte.fortschritt)}</td>
                </tr>
                <tr>
                  <td>{t("admin.app_sys_n_statistik")}</td>
                  <td>{tag(d.naechte.statistik)}</td>
                </tr>
                <tr>
                  <td>{t("admin.app_sys_n_wissen")}</td>
                  <td>{zeit(d.naechte.wissen)}</td>
                </tr>
                <tr>
                  <td>{t("admin.app_sys_n_details")}</td>
                  <td>
                    {zeit(d.naechte.details)}
                    {d.naechte.details_offen > 0 ? ` · ${t("admin.app_sys_n_details_offen", { n: fmtZahl(d.naechte.details_offen) })}` : ""}
                  </td>
                </tr>
              </tbody>
            </table>
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_sys_fehler")}</h3>
            <p className="a-leise a-klein">{t("admin.app_sys_fehler_hinweis")}</p>
            {d.fehler.letzte.length === 0 ? (
              <p className="a-leise">{t("admin.app_sys_fehler_keine")}</p>
            ) : (
              <div className="a-tab-scroll">
                <table className="a-tab a-links a-umbruch">
                  <thead>
                    <tr>
                      <th>{t("admin.app_sys_zeit")}</th>
                      <th>{t("admin.app_sys_text")}</th>
                    </tr>
                  </thead>
                  <tbody>
                    {d.fehler.letzte.map((x) => (
                      <tr key={x.id}>
                        <td>{zeit(x.am)}</td>
                        <td>{x.text}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_sys_schluessel")}</h3>
            <p className="a-leise a-klein">{t("admin.app_sys_schluessel_hinweis")}</p>
            {d.schluessel.length === 0 ? (
              <p className="a-leise">{t("admin.app_sys_schluessel_keine")}</p>
            ) : (
              <table className="a-tab a-links">
                <tbody>
                  {d.schluessel.map((s) => (
                    <tr key={s.name}>
                      <td>{s.name}</td>
                      <td>{t("admin.app_sys_seit", { zeit: zeit(s.seit) })}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </section>

          {/* 105-10: otkazi i odustanci bez prijave */}
          <Vertraege />

          {/* 45-02c2d: povrati pretplate (otvoreni i zadnjih 30 dana) */}
          <Erstattungen />

          {/* Sprint 104-05: Family Abo – obitelji */}
          <Familien />

          {/* 105-05: rokovi brisanja iz pravila privatnosti */}
          <Loeschfristen />

          {/* 45-02c1: dnevnik radnji admina (zadnjih 50) */}
          <Protokoll />

          <p className="a-leise a-klein">{t("admin.app_sys_kommt")}</p>
        </>
      )}
    </Gruppe>
  );
}
