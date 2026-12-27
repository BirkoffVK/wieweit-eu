"use client";
// Sprint 105-10: otkazi i odustanci poslani bez prijave (/cancel/, /withdraw/) – u Rad › Pretplate i povrati, otvoreni i zadnjih 30 dana.
// Redovni otkaz uz točno jednu pretplatu provodi se sam (Edge funkcija „vertrag“); ostalo Kresimir obavi u Paddleu i ovdje potvrdi.
import { useCallback, useEffect, useState } from "react";
import { rpc, useAdmin } from "@/lib/admin";
import { frage } from "./Dialog";
import { aktionFehler } from "./Protokoll";
import { fmtDatum, t, tn } from "@web/lib/texte";

type Erklaerung = {
  id: number;
  am: string;
  art: "kuendigung" | "widerruf";
  weise: "ordentlich" | "ausserordentlich" | null;
  grund: string | null;
  name: string;
  email: string;
  plan: string;
  zum: "frueh" | "periode" | "datum" | null;
  zum_datum: string | null;
  sprache: string;
  abos: string[];
  frist_abos?: string[]; // 105-11: godišnje nakon produljenja, izjava nije prošla sama
  ende: string | null;
  ergebnis: "beendet" | "schon_beendet" | "monatsfrist" | "kein_abo" | "mehrere" | "von_hand" | "paddle_fehler" | null;
  mail_am: string | null;
  status: "offen" | "erledigt";
  notiz: string | null;
  erledigt_am: string | null;
};
const tag = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric" });
const zeit = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" });
const plan = (p: string) => (p === "unbekannt" ? "–" : `${p.startsWith("family") ? "Family" : "Solo"} · ${t(p.endsWith("jahr") ? "admin.app_er_jahr" : "admin.app_er_monat")}`);

export function Vertraege() {
  const { offenNeu } = useAdmin(); // 107-14: broj uz karticu
  const [liste, setListe] = useState<Erklaerung[] | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [notiz, setNotiz] = useState<Record<number, string>>({});
  const [laeuft, setLaeuft] = useState(0);

  const laden = useCallback(
    () =>
      rpc<Erklaerung[]>("admin_vertraege")
        .then(setListe)
        .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true })),
    []
  );
  useEffect(() => {
    void laden();
  }, [laden]);

  async function erledigen(id: number) {
    setLaeuft(id);
    try {
      await rpc("admin_vertrag_erledigen", { p_id: id, p_notiz: notiz[id] || null });
      setMeldung({ text: t("admin.vt_ok", { id }) });
      offenNeu();
      await laden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(0);
    }
  }
  async function frist(id: number, abo: string) {
    if (!(await frage(t("admin.vt_frist_frage", { abo })))) return;
    setLaeuft(id);
    try {
      const r = await rpc<{ ende: string }>("admin_vertrag_frist", { p_id: id, p_abo: abo });
      setMeldung({ text: t("admin.vt_frist_ok", { datum: tag(r.ende) }) });
      await laden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(0);
    }
  }
  const offen = liste?.filter((x) => x.status === "offen").length ?? 0;

  return (
    <section className="a-karte" id="vertraege">
      <h3 className="a-zwischentitel">{t("admin.vt_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.vt_hinweis")}</p>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise"}>{meldung.text}</p>}
      {!liste ? (
        !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : liste.length === 0 ? (
        <p className="a-leise">{t("admin.vt_keine")}</p>
      ) : (
        <>
          <p className={offen ? "a-meldung" : "a-leise"}>{tn("admin.vt_offen", offen)}</p>
          <div className="a-tab-scroll">
            <table className="a-tab a-links a-umbruch">
              <thead>
                <tr>
                  <th>{t("admin.vt_eingang")}</th>
                  <th>{t("admin.vt_erklaerung")}</th>
                  <th>{t("admin.vt_wer")}</th>
                  <th>{t("admin.vt_stand")}</th>
                  <th>{t("admin.vt_erledigt")}</th>
                </tr>
              </thead>
              <tbody>
                {liste.map((x) => (
                  <tr key={x.id}>
                    <td>
                      #{x.id} · {zeit(x.am)}
                    </td>
                    <td>
                      <b>{t(x.art === "widerruf" ? "admin.vt_widerruf" : x.weise === "ausserordentlich" ? "admin.vt_ausserordentlich" : "admin.vt_ordentlich")}</b>
                      <div>
                        {plan(x.plan)}
                        {x.zum && ` · ${x.zum === "datum" && x.zum_datum ? tag(x.zum_datum) : t(x.zum === "periode" ? "admin.vt_zum_periode" : "admin.vt_zum_frueh")}`}
                      </div>
                      {x.grund && <div className="a-leise">{x.grund}</div>}
                    </td>
                    <td>
                      {x.name}
                      <div>{x.email}</div>
                      <div className="a-leise a-klein">{x.sprache}</div>
                    </td>
                    <td>
                      {/* 105-03: „von Hand erledigen“ samo dok je izjava otvorena */}
                      {(x.status === "offen" || !(x.ergebnis === null || ["von_hand", "mehrere", "paddle_fehler"].includes(x.ergebnis))) &&
                        t(`admin.vt_e_${x.ergebnis ?? "keins"}`, { datum: x.ende ? tag(x.ende) : "–" })}
                      {x.abos.length > 0 && <div className="a-leise a-klein">{x.abos.join(" · ")}</div>}
                      {x.frist_abos?.map((a) => (
                        <button key={a} type="button" className="a-knopf klein" disabled={laeuft === x.id} onClick={() => void frist(x.id, a)}>
                          {t("admin.vt_frist_knopf", { abo: a })}
                        </button>
                      ))}
                      {!x.mail_am && <div className="a-meldung a-klein">{t("admin.vt_mail_fehlt")}</div>}
                    </td>
                    <td>
                      {x.status === "erledigt" ? (
                        [x.erledigt_am && tag(x.erledigt_am), x.notiz].filter(Boolean).join(" · ")
                      ) : (
                        <span className="a-zeile">
                          <input aria-label={t("admin.vt_notiz")} placeholder={t("admin.vt_notiz")} maxLength={300} value={notiz[x.id] ?? ""} onChange={(e) => setNotiz({ ...notiz, [x.id]: e.target.value })} />
                          <button type="button" className="a-knopf klein" disabled={laeuft === x.id} onClick={() => void erledigen(x.id)}>
                            {t("admin.vt_knopf")}
                          </button>
                        </span>
                      )}
                    </td>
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
