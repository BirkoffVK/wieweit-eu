"use client";
// Sprint 45-02c2d: povrati pretplate (admin_erstattungen) – u Betrieb › System. Povrat se radi u Paddleu (prodavatelj); ovdje se vidi što treba
// vratiti (račun obrisan dok je plaćeno razdoblje još trajalo) i potvrđuje da je vraćeno (iznos + oznaka povrata iz Paddlea).
// Popis nema imena ni e-pošte – samo Paddle oznake kupca i pretplate, po kojima se kupac nađe u Paddleu.
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { euro } from "@/lib/partner";
import { aktionFehler } from "./Protokoll";
import { fmtDatum, t, tn } from "@web/lib/texte";

type Erstattung = {
  id: number;
  am: string;
  quelle: "spieler" | "admin";
  plan: string | null;
  periode_bis: string | null;
  tage_rest: number | null;
  tage_periode: number | null;
  preis_cent: number | null;
  vorschlag_cent: number | null;
  paddle_kunde: string | null;
  paddle_abo: string | null;
  status: "offen" | "erledigt";
  betrag_cent: number | null;
  ref: string | null;
  notiz: string | null;
  erledigt_am: string | null;
};
const tag = (iso: string | null) => (iso ? fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric" }) : "–");
export const cent = (c: number | null | undefined) => (c === null || c === undefined ? "–" : euro(Number(c) / 100));
// „1,60“ ili „1.60“ → 160
export const inCent = (s: string) => Math.round(Number(s.replace(",", ".")) * 100);

export function Erstattungen() {
  const [liste, setListe] = useState<Erstattung[] | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [eingabe, setEingabe] = useState<Record<number, { betrag: string; ref: string }>>({});
  const laeuft = useRef(false);

  const laden = useCallback(async () => {
    if (laeuft.current) return;
    laeuft.current = true;
    try {
      setListe(await rpc<Erstattung[]>("admin_erstattungen", { p_alle: false }));
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      laeuft.current = false;
    }
  }, []);
  useEffect(() => {
    laden();
  }, [laden]);

  async function erledigen(r: Erstattung) {
    const x = eingabe[r.id] ?? { betrag: ((r.vorschlag_cent ?? 0) / 100).toFixed(2), ref: "" };
    const betrag = inCent(x.betrag);
    if (!Number.isFinite(betrag)) return setMeldung({ text: t("admin.app_fehler_erstattung"), fehler: true });
    try {
      await rpc("admin_erstattung_erledigen", { p_id: r.id, p_betrag_cent: betrag, p_ref: x.ref || null, p_notiz: null });
      setMeldung({ text: t("admin.app_er_ok", { betrag: cent(betrag) }) });
      await laden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
  }
  const offen = liste?.filter((r) => r.status === "offen").length ?? 0;

  return (
    <section className="a-karte">
      <h3 className="a-zwischentitel">{t("admin.app_er_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.app_er_hinweis")}</p>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise"}>{meldung.text}</p>}
      {!liste ? (
        !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : liste.length === 0 ? (
        <p className="a-leise">{t("admin.app_er_keine")}</p>
      ) : (
        <>
          <p className={offen ? "a-meldung" : "a-leise"}>{tn("admin.app_er_offen", offen)}</p>
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <thead>
                <tr>
                  <th>{t("admin.app_er_am")}</th>
                  <th>{t("admin.app_er_abo")}</th>
                  <th>{t("admin.app_er_rest")}</th>
                  <th>{t("admin.app_er_vorschlag")}</th>
                  <th>{t("admin.app_er_paddle")}</th>
                  <th>{t("admin.app_er_erstattet")}</th>
                </tr>
              </thead>
              <tbody>
                {liste.map((r) => {
                  const x = eingabe[r.id] ?? { betrag: ((r.vorschlag_cent ?? 0) / 100).toFixed(2), ref: "" };
                  return (
                    <tr key={r.id}>
                      <td>{tag(r.am)}</td>
                      <td>{[t(r.plan === "jahr" ? "admin.app_er_jahr" : "admin.app_er_monat"), cent(r.preis_cent)].join(" · ")}</td>
                      <td>{t("admin.app_er_tage", { rest: r.tage_rest ?? 0, periode: r.tage_periode ?? 0, bis: tag(r.periode_bis) })}</td>
                      <td>{cent(r.vorschlag_cent)}</td>
                      <td>{[r.paddle_kunde, r.paddle_abo].filter(Boolean).join(" · ") || "–"}</td>
                      <td>
                        {r.status === "erledigt" ? (
                          [cent(r.betrag_cent), r.ref, tag(r.erledigt_am)].filter(Boolean).join(" · ")
                        ) : (
                          <span className="a-zeile">
                            <input
                              className="a-schmal"
                              inputMode="decimal"
                              aria-label={t("admin.app_er_betrag")}
                              value={x.betrag}
                              onChange={(e) => setEingabe({ ...eingabe, [r.id]: { ...x, betrag: e.target.value } })}
                            />
                            <input
                              aria-label={t("admin.app_er_ref")}
                              placeholder={t("admin.app_er_ref")}
                              value={x.ref}
                              onChange={(e) => setEingabe({ ...eingabe, [r.id]: { ...x, ref: e.target.value } })}
                            />
                            <button type="button" className="a-knopf klein" onClick={() => erledigen(r)}>
                              {t("admin.app_er_knopf")}
                            </button>
                          </span>
                        )}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </>
      )}
    </section>
  );
}
