"use client";
// Sprint 45-02c2d: povrati pretplate (admin_erstattungen) – u Rad › Pretplate i povrati (107-14). Povrat se radi u Paddleu (prodavatelj); ovdje se vidi što treba
// vratiti (račun obrisan dok je plaćeno razdoblje još trajalo) i potvrđuje da je vraćeno (iznos + oznaka povrata iz Paddlea).
// Popis nema imena ni e-pošte – samo Paddle oznake kupca i pretplate, po kojima se kupac nađe u Paddleu.
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc, useAdmin } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { OHNE_CENT } from "@web/lib/preis";
import { aktuelleSprache, fmtDatum, t, tn } from "@web/lib/texte";

type Erstattung = {
  id: number;
  am: string;
  quelle: "spieler" | "admin" | "sperre" | "kuendigung"; // 105-11: kuendigung = godišnja otkazana uz mjesec dana
  plan: string | null;
  periode_bis: string | null;
  tage_rest: number | null;
  tage_periode: number | null;
  preis_cent: number | null;
  vorschlag_cent: number | null;
  // 105-02: valuta naplate (null = nepoznata), već vraćeno za to razdoblje, što je Paddle javio otad, teče li pretplata još
  waehrung: string | null;
  familie: boolean;
  bereits_cent: number;
  paddle_erstattet: number | null;
  abo_laeuft: boolean;
  // 105-09: 'tage' = povrat za dane blokade (pretplata teče dalje), 'rest' = ostatak razdoblja
  art: "rest" | "tage";
  sperre_bis: string | null;
  zahlung_am: string | null;
  zahlart: string | null;
  paddle_kunde: string | null;
  paddle_abo: string | null;
  status: "offen" | "erledigt";
  betrag_cent: number | null;
  ref: string | null;
  notiz: string | null;
  erledigt_am: string | null;
};
const tag = (iso: string | null) => (iso ? fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric" }) : "–");
// iznosi su u najmanjoj jedinici valute (cent; JPY, KRW … bez decimala)
const teiler = (w: string | null | undefined) => (w && OHNE_CENT.includes(w) ? 1 : 100);
export const cent = (c: number | null | undefined, w?: string | null) => {
  if (c === null || c === undefined) return "–";
  const n = Number(c) / teiler(w);
  const stellen = teiler(w) === 1 ? 0 : 2;
  const x = { minimumFractionDigits: stellen, maximumFractionDigits: stellen };
  return w ? n.toLocaleString(aktuelleSprache(), { style: "currency", currency: w, ...x }) : n.toLocaleString(aktuelleSprache(), x);
};
// „1,60“ ili „1.60“ → 160; prazno nije 0
export const inCent = (s: string, w?: string | null) => (s.trim() ? Math.round(Number(s.replace(",", ".")) * teiler(w)) : NaN);
export const alsEingabe = (c: number | null | undefined, w?: string | null) =>
  c === null || c === undefined ? "" : (Number(c) / teiler(w)).toFixed(teiler(w) === 1 ? 0 : 2);

// 105-11: Paddle vraća na karticu do 120 dana od uplate, na PayPal do 179; poslije ide doznaka
export function ZahlungsAlter({ am, art }: { am: string | null | undefined; art: string | null | undefined }) {
  const [jetzt] = useState(() => Date.now());
  if (!am) return null;
  const tage = Math.max(0, Math.floor((jetzt - Date.parse(am)) / 86400e3));
  const grenze = art === "paypal" ? 179 : 120;
  const weg =
    tage <= grenze
      ? t("admin.app_er_weg_paddle", { tage: grenze - tage })
      : t(!art && tage <= 179 ? "admin.app_er_weg_unklar" : "admin.app_er_weg_ueberweisung");
  return (
    <>
      <div className="a-leise a-klein">
        {t("admin.app_er_zahlung", { datum: tag(am), tage })}
        {art ? ` · ${art}` : ""}
      </div>
      <div className={tage <= grenze ? "a-leise a-klein" : "a-meldung a-klein"}>{weg}</div>
    </>
  );
}

export function Erstattungen() {
  const { offenNeu } = useAdmin(); // 107-14: broj uz karticu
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
    const x = eingabe[r.id] ?? { betrag: alsEingabe(r.vorschlag_cent, r.waehrung), ref: "" };
    const betrag = inCent(x.betrag, r.waehrung);
    if (!Number.isFinite(betrag)) return setMeldung({ text: t("admin.app_fehler_erstattung"), fehler: true });
    try {
      await rpc("admin_erstattung_erledigen", { p_id: r.id, p_betrag_cent: betrag, p_ref: x.ref || null, p_notiz: null });
      setMeldung({ text: t("admin.app_er_ok", { betrag: cent(betrag, r.waehrung) }) });
      offenNeu();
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
                  const x = eingabe[r.id] ?? { betrag: alsEingabe(r.vorschlag_cent, r.waehrung), ref: "" };
                  return (
                    <tr key={r.id}>
                      <td>{[tag(r.am), t(r.quelle === "sperre" ? "admin.app_er_q_sperre" : r.quelle === "kuendigung" ? "admin.app_er_q_kuendigung" : "admin.app_er_q_geloescht")].join(" · ")}</td>
                      <td>{[r.familie ? "Family" : "Solo", t(r.plan === "jahr" ? "admin.app_er_jahr" : "admin.app_er_monat"), cent(r.preis_cent, r.waehrung)].join(" · ")}</td>
                      <td>
                        {r.art === "tage"
                          ? t("admin.app_er_tage_sperre", { tage: r.tage_rest ?? 0, periode: r.tage_periode ?? 0, bis: tag(r.sperre_bis) })
                          : t("admin.app_er_tage", { rest: r.tage_rest ?? 0, periode: r.tage_periode ?? 0, bis: tag(r.periode_bis) })}
                      </td>
                      <td>
                        {r.vorschlag_cent === null ? t("admin.app_er_unbekannt") : cent(r.vorschlag_cent, r.waehrung)}
                        {Number(r.bereits_cent) > 0 && <div className="a-leise a-klein">{t("admin.app_er_bereits", { betrag: cent(r.bereits_cent, r.waehrung) })}</div>}
                        {r.paddle_erstattet !== null && <div className="a-leise a-klein">{t("admin.app_er_paddle_ok", { betrag: cent(r.paddle_erstattet, r.waehrung) })}</div>}
                        {r.status === "offen" && <ZahlungsAlter am={r.zahlung_am} art={r.zahlart} />}
                      </td>
                      <td>
                        {[r.paddle_kunde, r.paddle_abo].filter(Boolean).join(" · ") || "–"}
                        {r.abo_laeuft && r.art === "rest" && <div className="a-meldung a-klein">{t("admin.app_er_abo_laeuft")}</div>}
                      </td>
                      <td>
                        {r.status === "erledigt" ? (
                          [cent(r.betrag_cent, r.waehrung), r.ref, tag(r.erledigt_am)].filter(Boolean).join(" · ")
                        ) : (
                          <span className="a-zeile">
                            <input
                              className="a-schmal"
                              inputMode="decimal"
                              aria-label={t("admin.app_er_betrag_w", { waehrung: r.waehrung ?? "–" })}
                              value={x.betrag}
                              onChange={(e) => setEingabe({ ...eingabe, [r.id]: { ...x, betrag: e.target.value } })}
                            />
                            <input
                              aria-label={t("admin.app_er_ref_w")}
                              placeholder={t("admin.app_er_ref_w")}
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
