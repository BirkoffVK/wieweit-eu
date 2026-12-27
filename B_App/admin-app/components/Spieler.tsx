"use client";
// Sprint 45-02b: Spieler › Suche – traženje (Spitzname, Gast-broj, e-pošta, ID) i kartica igrača. Samo čitanje (admin_spieler_suche,
// admin_spieler). Traži se tek na Enter / gumb (ne pri svakom slovu), nikad dva poziva istodobno.
// 45-02c1: radnje na kartici (dodjela Fahrscheina, uklanjanje Spitznamea) s potvrdom i dnevnikom; adresa ?id=<igrač> otvara karticu izravno.
// 45-02c2a: blokada (tiha / tvrda, razlog, rok) i izvoz podataka (JSON). Pravila: A_Doku/AC_Sprint/Done/45-02c2_Blokada_Brisanje_Pravila.md.
// 45-02c2d: brisanje računa (potvrda imenom, kod aktivne pretplate otkaz u Paddleu + iznos i oznaka povrata) – nepovratno.
import { useEffect, useRef, useState } from "react";
import type { ReactNode } from "react";
import { useOrtNamen } from "@/lib/orte";
import { regionName } from "@web/lib/regionen";
import { rpc, useAdmin } from "@/lib/admin";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import { alsEingabe, cent, inCent, ZahlungsAlter } from "./Erstattungen";
import { Protokoll, aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn, textDa } from "@web/lib/texte";
import { ligaAnzeige } from "@/lib/antworten";

type Treffer = { id: string; name: string; spitzname: string | null; fahrgast_nr: string | null; email: string | null; angemeldet: boolean; seit: string; zuletzt: string | null };
type Karte = {
  id: string;
  name: string;
  spitzname: string | null;
  fahrgast_nr: string | null;
  email: string | null;
  angemeldet: boolean;
  tester: boolean;
  seit: string;
  zuletzt_aktiv: string | null;
  aktive_tage: number;
  heimat: { station: string | null; ort: string | null; region: string | null };
  ui_sprache: string | null;
  spiele: string[] | null;
  zeitzone: string | null;
  bahnpunkte: number;
  guthaben: number;
  stufe: { nr?: number; ab?: number } | null;
  premium: boolean;
  rechte: { key: string; status: string; quelle: string; von: string; bis: string | null }[];
  fahrscheine: { frei: number; abo: number; paket: number; gruppe: number } | null;
  fahrten: { fahrten: number | null; km: number | null; ziele: number | null; raketen: number | null; geblitzt: number | null } | null;
  antworten: { gesamt: number; richtig: number } | null;
  letzte_fahrten: { datum: string; spiel: string; von: string; nach: string; km: number | null; proz: number | null; radar: boolean; ende: string | null }[];
  duell: { rating: number; duelle: number; siege: number; remis: number; niederlagen: number } | null;
  ligen: { id: string; name: string; spiel: string; besitzer: boolean; mitglieder: number; seit: string }[];
  blockiert: { von_ihm: number; von_anderen: number };
  geladen: number; // trenutak učitavanja kartice (preglednik) – ključ za ponovno učitavanje dnevnika
};

const tag = (iso: string | null) => (iso ? fmtDatum(`${iso.slice(0, 10)}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const zeit = (iso: string | null) => (iso ? fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" }) : "–");
const zahl = (v: number | null | undefined, nachkomma = 0) => (v === null || v === undefined ? "–" : fmtZahl(Number(v), { maximumFractionDigits: nachkomma }));
const fehlerText = (e: unknown) => (e instanceof Error ? e.message : String(e));

function Zeile({ titel, children }: { titel: string; children: ReactNode }) {
  return (
    <tr>
      <td className="a-leise">{titel}</td>
      <td>{children}</td>
    </tr>
  );
}

export default function Spieler() {
  const [text, setText] = useState("");
  const [treffer, setTreffer] = useState<Treffer[] | null>(null);
  const [karte, setKarte] = useState<Karte | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [hinweis, setHinweis] = useState<string | null>(null); // potvrda (npr. račun obrisan)
  const [laedt, setLaedt] = useState(false);
  const laeuft = useRef(false);

  async function holen<T>(f: () => Promise<T>): Promise<T | null> {
    if (laeuft.current) return null;
    laeuft.current = true;
    setLaedt(true);
    setFehler(null);
    setHinweis(null);
    try {
      return await f();
    } catch (e) {
      setFehler(fehlerText(e));
      return null;
    } finally {
      laeuft.current = false;
      setLaedt(false);
    }
  }

  async function suchen() {
    const q = text.trim();
    if (q.length < 3) return setFehler(t("admin.app_sp_zu_kurz"));
    const r = await holen(() => rpc<Treffer[]>("admin_spieler_suche", { p_text: q }));
    if (!r) return;
    setKarte(null);
    setTreffer(r);
    if (r.length === 1) await oeffnen(r[0].id);
  }
  async function oeffnen(id: string) {
    const k = await holen(() => rpc<Karte | null>("admin_spieler", { p_user: id }));
    if (k) setKarte({ ...k, geladen: Date.now() });
  }
  // izravna poveznica (Namen & Ligen): /spieler/?id=<igrač>
  useEffect(() => {
    const id = new URLSearchParams(window.location.search).get("id");
    if (id && /^[0-9a-f-]{36}$/i.test(id)) oeffnen(id);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return (
    <Gruppe bereich="spieler">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_suche")}</h2>
        <Tipp text={t("admin.app_tipp_spieler")} label={t("tipp.was_ist", { name: t("admin.app_suche") })} />
      </div>

      <form
        className="a-karte a-filter"
        onSubmit={(e) => {
          e.preventDefault();
          suchen();
        }}
      >
        <label className="a-sp-feld">
          <span>{t("admin.app_sp_feld")}</span>
          <input value={text} onChange={(e) => setText(e.target.value)} placeholder={t("admin.app_sp_platzhalter")} autoComplete="off" spellCheck={false} />
        </label>
        <div className="a-zeile-rechts">
          <button type="submit" className="a-knopf klein haupt" disabled={laedt}>
            {t("admin.app_sp_suchen")}
          </button>
        </div>
      </form>

      {fehler && <p className="a-meldung">{fehler}</p>}
      {hinweis && <p className="a-hinweisbox gruen">{hinweis}</p>}
      {laedt && <p className="a-leise">{t("allgemein.laedt")}</p>}

      {treffer && !karte && !laedt && (
        <section className="a-karte">
          <h3 className="a-zwischentitel">{tn("admin.app_sp_treffer", treffer.length)}</h3>
          {treffer.length === 0 ? (
            <p className="a-leise">{t("admin.app_sp_keine")}</p>
          ) : (
            <div className="a-tab-scroll">
              <table className="a-tab a-links">
                <thead>
                  <tr>
                    <th>{t("admin.app_sp_name")}</th>
                    <th>{t("admin.app_sp_konto")}</th>
                    <th>{t("admin.app_sp_seit")}</th>
                    <th>{t("admin.app_sp_zuletzt")}</th>
                    <th />
                  </tr>
                </thead>
                <tbody>
                  {treffer.map((x) => (
                    <tr key={x.id}>
                      <td>{x.name}</td>
                      <td>{x.angemeldet ? (x.email ?? t("admin.app_sp_angemeldet")) : t("admin.app_sp_gast")}</td>
                      <td>{tag(x.seit)}</td>
                      <td>{tag(x.zuletzt)}</td>
                      <td>
                        <button type="button" className="a-knopf klein" onClick={() => oeffnen(x.id)}>
                          {t("admin.app_sp_oeffnen")}
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
          {treffer.length >= 20 && <p className="a-leise a-klein">{t("admin.app_sp_mehr")}</p>}
        </section>
      )}

      {karte && !laedt && (
        <KarteAnsicht
          k={karte}
          zurueck={treffer && treffer.length > 1 ? () => setKarte(null) : null}
          neu={() => oeffnen(karte.id)}
          geloescht={() => {
            setKarte(null);
            setTreffer(null);
            setHinweis(t("admin.app_lo_ok"));
          }}
        />
      )}
    </Gruppe>
  );
}

function KarteAnsicht({ k, zurueck, neu, geloescht }: { k: Karte; zurueck: (() => void) | null; neu: () => void; geloescht: () => void }) {
  const ortName = useOrtNamen(useAdmin().spiel); // 72-11: nazivi iz mreže u bazi, ne šifre
  const fs = k.fahrscheine ?? { frei: 0, abo: 0, paket: 0, gruppe: 0 };
  const heimat = [k.heimat.station ? ortName(k.heimat.station) : null, k.heimat.ort, k.heimat.region ? regionName(k.heimat.region) || k.heimat.region : null].filter(Boolean).join(" · ") || "–";
  return (
    <>
      <section className="a-karte">
        <div className="a-werkzeuge">
          <h3 className="a-zwischentitel">{k.name}</h3>
          <span className="a-leise a-klein">
            {[k.angemeldet ? t("admin.app_sp_angemeldet") : t("admin.app_sp_gast"), k.tester ? t("admin.app_sp_tester") : "", k.premium ? t("admin.app_sp_premium") : ""].filter(Boolean).join(" · ")}
          </span>
          <span className="a-luecke" />
          {zurueck && (
            <button type="button" className="a-knopf klein" onClick={zurueck}>
              {t("admin.app_sp_zurueck")}
            </button>
          )}
          <button type="button" className="a-knopf klein" onClick={neu}>
            {t("admin.app_sys_neu_laden")}
          </button>
        </div>
        <div className="a-kacheln">
          <div className="a-kachel">
            <span className="a-leise">{t("admin.app_sp_stufe")}</span>
            <b>{k.stufe?.nr != null ? zahl(k.stufe.nr) : "–"}</b>
            <span className="a-leise">{t("admin.app_sp_bahnpunkte", { n: zahl(k.bahnpunkte), g: zahl(k.guthaben) })}</span>
          </div>
          <div className="a-kachel">
            <span className="a-leise">{t("admin.app_sp_fahrten")}</span>
            <b>{zahl(k.fahrten?.fahrten ?? 0)}</b>
            <span className="a-leise">{t("admin.app_sp_fahrten_u", { km: zahl(k.fahrten?.km ?? 0), z: zahl(k.fahrten?.ziele ?? 0) })}</span>
          </div>
          <div className="a-kachel">
            <span className="a-leise">{t("admin.app_sp_duell")}</span>
            <b>{k.duell ? zahl(k.duell.rating) : "–"}</b>
            <span className="a-leise">{k.duell ? t("admin.app_sp_duell_u", { n: zahl(k.duell.duelle), s: zahl(k.duell.siege), r: zahl(k.duell.remis), v: zahl(k.duell.niederlagen) }) : t("admin.app_sp_duell_kein")}</span>
          </div>
          <div className="a-kachel">
            <span className="a-leise">{t("admin.app_sp_fahrscheine")}</span>
            <b>{zahl(Number(fs.frei) + Number(fs.abo) + Number(fs.paket))}</b>
            <span className="a-leise">{t("admin.app_sp_fahrscheine_u", { f: zahl(fs.frei), a: zahl(fs.abo), p: zahl(fs.paket), g: zahl(fs.gruppe) })}</span>
          </div>
        </div>
        <table className="a-tab a-links a-umbruch">
          <tbody>
            <Zeile titel={t("admin.app_sp_konto")}>{k.angemeldet ? (k.email ?? "–") : t("admin.app_sp_gast_lang")}</Zeile>
            <Zeile titel={t("admin.app_sp_spitzname")}>{k.spitzname ?? "–"}</Zeile>
            <Zeile titel={t("admin.app_sp_gastnr")}>{k.fahrgast_nr ?? "–"}</Zeile>
            <Zeile titel={t("admin.app_sp_heimat")}>{heimat}</Zeile>
            <Zeile titel={t("admin.app_sp_seit")}>{zeit(k.seit)}</Zeile>
            <Zeile titel={t("admin.app_sp_zuletzt")}>{[tag(k.zuletzt_aktiv), tn("admin.app_sp_aktive_tage", Number(k.aktive_tage))].join(" · ")}</Zeile>
            <Zeile titel={t("admin.app_sp_sprache")}>{[k.ui_sprache, k.spiele?.join(", "), k.zeitzone].filter(Boolean).join(" · ") || "–"}</Zeile>
            <Zeile titel={t("admin.app_sp_antworten")}>{k.antworten ? t("admin.app_sp_antworten_u", { r: zahl(k.antworten.richtig), g: zahl(k.antworten.gesamt) }) : "–"}</Zeile>
            <Zeile titel={t("admin.app_sp_raketen")}>{t("admin.app_sp_raketen_u", { r: zahl(k.fahrten?.raketen ?? 0), b: zahl(k.fahrten?.geblitzt ?? 0) })}</Zeile>
            <Zeile titel={t("admin.app_sp_blockiert")}>{t("admin.app_sp_blockiert_u", { a: zahl(k.blockiert.von_ihm), b: zahl(k.blockiert.von_anderen) })}</Zeile>
            <Zeile titel={t("admin.app_sp_id")}>{k.id}</Zeile>
          </tbody>
        </table>
      </section>

      <section className="a-karte">
        <h3 className="a-zwischentitel">{t("admin.app_sp_rechte")}</h3>
        {k.rechte.length === 0 ? (
          <p className="a-leise">{t("admin.app_sp_rechte_keine")}</p>
        ) : (
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <thead>
                <tr>
                  <th>{t("admin.app_sp_recht")}</th>
                  <th>{t("admin.pa_status")}</th>
                  <th>{t("admin.app_sp_quelle")}</th>
                  <th>{t("admin.von")}</th>
                  <th>{t("admin.bis")}</th>
                </tr>
              </thead>
              <tbody>
                {k.rechte.map((r, i) => (
                  <tr key={i}>
                    <td>{r.key}</td>
                    <td>{r.status}</td>
                    <td>{r.quelle}</td>
                    <td>{tag(r.von)}</td>
                    <td>{r.bis ? tag(r.bis) : t("admin.app_sp_ohne_ende")}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <section className="a-karte">
        <h3 className="a-zwischentitel">{t("admin.app_sp_ligen")}</h3>
        {k.ligen.length === 0 ? (
          <p className="a-leise">{t("admin.app_sp_ligen_keine")}</p>
        ) : (
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <tbody>
                {k.ligen.map((l) => (
                  <tr key={l.id}>
                    <td>{l.name}</td>
                    <td>{l.besitzer ? t("admin.app_sp_besitzer") : t("admin.app_sp_mitglied")}</td>
                    <td>{tn("admin.app_sp_mitglieder", Number(l.mitglieder))}</td>
                    <td>{ligaAnzeige(l.spiel)}</td>
                    <td>{tag(l.seit)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <section className="a-karte">
        <h3 className="a-zwischentitel">{t("admin.app_sp_letzte")}</h3>
        {k.letzte_fahrten.length === 0 ? (
          <p className="a-leise">{t("admin.app_sp_letzte_keine")}</p>
        ) : (
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <thead>
                <tr>
                  <th>{t("admin.sp_tag")}</th>
                  <th>{t("admin.pa_liga")}</th>
                  <th>{t("admin.app_sp_strecke")}</th>
                  <th>{t("admin.app_sp_ergebnis")}</th>
                </tr>
              </thead>
              <tbody>
                {k.letzte_fahrten.map((f, i) => (
                  <tr key={i}>
                    <td>{tag(f.datum)}</td>
                    <td>{ligaAnzeige(f.spiel)}</td>
                    <td>{[ortName(f.von), ortName(f.nach)].join(" → ")}</td>
                    <td>{f.ende === null ? t("admin.app_sp_unterwegs") : f.radar ? t("fahrtenbuch.geblitzt") : t("admin.app_sp_ergebnis_u", { km: zahl(f.km), p: zahl(f.proz, 1) })}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <Aktionen k={k} fertig={neu} />
      <Loeschen k={k} geloescht={geloescht} />
      {/* kartica se nakon svake radnje učitava iznova (novi objekt k) → i dnevnik */}
      <Protokoll user={k.id} stand={k.geladen} limit={20} />

      <p className="a-leise a-klein">{t("admin.app_sp_kommt")}</p>
    </>
  );
}

// ---------- brisanje računa (45-02c2d): nepovratno; obrazac se otvara tek na zahtjev ----------
type LoeschInfo = {
  bestaetigung: string;
  selbst: boolean;
  ist_admin: boolean;
  abo: { plan: string | null; bis: string; gekuendigt: boolean; paddle_kunde: string | null; paddle_abo: string | null; tage_rest: number; tage_periode: number; preis_cent: number | null; vorschlag_cent: number | null; waehrung: string | null; bereits_cent: number; zahlung_am?: string | null; zahlart?: string | null } | null;
  paket_rest: number;
};
function Loeschen({ k, geloescht }: { k: Karte; geloescht: () => void }) {
  const [info, setInfo] = useState<LoeschInfo | null>(null);
  const [offen, setOffen] = useState(false);
  const [grund, setGrund] = useState<"wunsch" | "verstoss">("wunsch");
  const [gekuendigt, setGekuendigt] = useState(false);
  const [betrag, setBetrag] = useState("");
  const [ref, setRef] = useState("");
  const [notiz, setNotiz] = useState("");
  const [name, setName] = useState("");
  const [meldung, setMeldung] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);

  async function oeffnen() {
    setOffen(true);
    setMeldung(null);
    try {
      const x = await rpc<LoeschInfo | null>("admin_loeschen_info", { p_user: k.id });
      setInfo(x);
      if (x?.abo) setBetrag(alsEingabe(x.abo.vorschlag_cent, x.abo.waehrung));
    } catch (e) {
      setMeldung(aktionFehler(e));
    }
  }
  async function loeschen() {
    if (laeuft || !info) return;
    const betragWert = info.abo ? inCent(betrag, info.abo.waehrung) : null;
    if (Number.isNaN(betragWert)) return setMeldung(t("admin.app_fehler_erstattung"));
    setLaeuft(true);
    setMeldung(null);
    try {
      await rpc("admin_spieler_loeschen", {
        p_user: k.id, p_bestaetigung: name, p_grund: grund, p_abo_gekuendigt: gekuendigt,
        p_erstattung_cent: info.abo ? betragWert : null, p_ref: ref || null, p_notiz: notiz || null,
      });
      geloescht();
    } catch (e) {
      setMeldung(aktionFehler(e));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <section className="a-karte a-stapel">
      <h3 className="a-zwischentitel">{t("admin.app_lo_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.app_lo_hinweis")}</p>
      {!offen ? (
        <div className="a-zeile">
          <button type="button" className="a-knopf klein a-gefahr-rand" onClick={oeffnen}>
            {t("admin.app_lo_oeffnen")}
          </button>
        </div>
      ) : !info ? (
        <p className={meldung ? "a-meldung" : "a-leise"}>{meldung ?? t("allgemein.laedt")}</p>
      ) : info.selbst || info.ist_admin ? (
        <p className="a-leise">{t("admin.app_lo_nicht")}</p>
      ) : (
        <>
          {meldung && <p className="a-meldung">{meldung}</p>}
          <p className={info.abo ? "a-meldung" : "a-leise"}>
            {info.abo
              ? t("admin.app_lo_abo", {
                  plan: t(info.abo.plan === "jahr" ? "admin.app_er_jahr" : "admin.app_er_monat"), bis: tag(info.abo.bis),
                  rest: info.abo.tage_rest, periode: info.abo.tage_periode, vorschlag: info.abo.vorschlag_cent === null ? t("admin.app_er_unbekannt") : cent(info.abo.vorschlag_cent, info.abo.waehrung),
                })
              : t("admin.app_lo_abo_kein")}
          </p>
          {info.abo && <p className="a-leise a-klein">{t("admin.app_lo_paddle", { kunde: info.abo.paddle_kunde ?? "–", abo: info.abo.paddle_abo ?? "–" })}</p>}
          {info.abo && Number(info.abo.bereits_cent) > 0 && <p className="a-leise a-klein">{t("admin.app_er_bereits", { betrag: cent(info.abo.bereits_cent, info.abo.waehrung) })}</p>}
          {info.abo && <ZahlungsAlter am={info.abo.zahlung_am} art={info.abo.zahlart} />}
          {Number(info.paket_rest) > 0 && <p className="a-leise a-klein">{t("admin.app_lo_paket", { n: zahl(info.paket_rest) })}</p>}
          <div className="a-filter">
            <label>
              <span>{t("admin.app_lo_grund")}</span>
              <select value={grund} onChange={(e) => setGrund(e.target.value === "verstoss" ? "verstoss" : "wunsch")}>
                <option value="wunsch">{t("admin.app_lo_grund_wunsch")}</option>
                <option value="verstoss">{t("admin.app_lo_grund_verstoss")}</option>
              </select>
            </label>
            {info.abo && (
              <>
                <label>
                  <span>{t("admin.app_er_betrag_w", { waehrung: info.abo.waehrung ?? "–" })}</span>
                  <input className="a-schmal" inputMode="decimal" value={betrag} onChange={(e) => setBetrag(e.target.value)} />
                </label>
                <label>
                  <span>{t("admin.app_lo_ref")}</span>
                  <input value={ref} maxLength={80} onChange={(e) => setRef(e.target.value)} />
                </label>
              </>
            )}
            <label className="a-sp-feld">
              <span>{t("admin.app_ak_notiz")}</span>
              <input value={notiz} maxLength={200} onChange={(e) => setNotiz(e.target.value)} />
            </label>
          </div>
          {info.abo &&
            (info.abo.gekuendigt ? (
              <p className="a-leise a-klein">{t("admin.app_lo_gekuendigt_schon")}</p>
            ) : (
              <label className="a-zeile">
                <input type="checkbox" checked={gekuendigt} onChange={(e) => setGekuendigt(e.target.checked)} /> {t("admin.app_lo_gekuendigt")}
              </label>
            ))}
          <div className="a-filter">
            <label className="a-sp-feld">
              <span>{t("admin.app_lo_bestaetigung", { name: info.bestaetigung })}</span>
              <input value={name} onChange={(e) => setName(e.target.value)} autoComplete="off" spellCheck={false} />
            </label>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => setOffen(false)}>
                {t("admin.pa_abbrechen")}
              </button>
              <button type="button" className="a-knopf klein a-gefahr" disabled={laeuft || name.trim().toLowerCase() !== info.bestaetigung.toLowerCase()} onClick={loeschen}>
                {t("admin.app_lo_knopf")}
              </button>
            </div>
          </div>
        </>
      )}
    </section>
  );
}

// ---------- radnje nad igračem (45-02c1): svaka traži potvrdu ili izričit unos, djeluje odmah i upisuje se u dnevnik ----------
type Sperre = { stufe: "still" | "hart"; grund: string; notiz: string | null; seit: string; bis: string | null; aktiv: boolean };
const GRUENDE = ["name", "liga", "antworten", "betrug", "missbrauch", "sonstiges"] as const;
const grundText = (g: string) => (textDa(`admin.app_sr_grund_${g}`) ? t(`admin.app_sr_grund_${g}` as Parameters<typeof t>[0]) : g);
function Aktionen({ k, fertig }: { k: Karte; fertig: () => void }) {
  const [menge, setMenge] = useState("5");
  const [gruppe, setGruppe] = useState(false);
  const [notiz, setNotiz] = useState("");
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  // 45-02c2a: blokada
  const [sperre, setSperre] = useState<Sperre | null | undefined>(undefined); // undefined = još se učitava
  const [stand, setStand] = useState(0);
  const [stufe, setStufe] = useState<"still" | "hart">("still");
  const [grund, setGrund] = useState<(typeof GRUENDE)[number]>("name");
  const [tage, setTage] = useState("7"); // "" = trajno
  useEffect(() => {
    let weg = false;
    rpc<Sperre | null>("admin_sperre", { p_user: k.id })
      .then((x) => !weg && setSperre(x))
      .catch(() => !weg && setSperre(null));
    return () => {
      weg = true;
    };
  }, [k.id, stand]);

  async function tun<T>(f: () => Promise<T>, ok: string | ((x: T) => string)) {
    if (laeuft) return;
    setLaeuft(true);
    try {
      const x = await f();
      setMeldung({ text: typeof ok === "string" ? ok : ok(x) });
      setNotiz("");
      setStand((n) => n + 1);
      fertig();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const zuteilen = () =>
    tun(
      () => rpc("admin_fahrscheine_geben", { p_user: k.id, p_menge: Number(menge), p_gruppe: gruppe, p_notiz: notiz || null }),
      t("admin.app_ak_fs_ok", { n: t(gruppe ? "admin.app_pk_d_gruppe" : "admin.app_pk_d_fahrscheine", { n: menge }) }),
    );
  async function nameEntfernen() {
    if (!k.spitzname || !(await frage(t("admin.app_ak_name_frage", { name: k.spitzname })))) return;
    tun(() => rpc("admin_spitzname_entfernen", { p_user: k.id, p_notiz: notiz || null }), t("admin.app_ak_name_ok", { name: k.spitzname }));
  }

  const stufeText = (x: string) => t(x === "hart" ? "admin.app_sr_stufe_hart" : "admin.app_sr_stufe_still");
  const dauerText = tage === "" ? t("admin.app_sr_dauerhaft") : tn("admin.app_sr_tage", Number(tage));
  async function sperren() {
    if (!(await frage(t("admin.app_sr_frage", { name: k.name, stufe: stufeText(stufe), dauer: dauerText })))) return;
    // 105-02: blokada dulja od 7 dana uz plaćenu pretplatu → stavka povrata (System › povrati)
    tun(() => rpc<{ erstattung?: "tage" | "rest" | null }>("admin_sperre_setzen", { p_user: k.id, p_stufe: stufe, p_grund: grund, p_tage: tage === "" ? null : Number(tage), p_notiz: notiz || null }), (x) => t(x.erstattung === "tage" ? "admin.app_sr_ok_tage" : x.erstattung ? "admin.app_sr_ok_erstattung" : "admin.app_sr_ok"));
  }
  const aufheben = () => tun(() => rpc("admin_sperre_aufheben", { p_user: k.id, p_notiz: notiz || null }), t("admin.app_sr_aufheben_ok"));
  // izvoz: JSON datoteka u preglednik; baza bilježi da je izvoz napravljen
  const exportieren = () =>
    tun(async () => {
      const daten = await rpc<unknown>("admin_spieler_export", { p_user: k.id });
      const url = URL.createObjectURL(new Blob([JSON.stringify(daten, null, 2)], { type: "application/json" }));
      const a = document.createElement("a");
      a.href = url;
      a.download = ["wieweit-daten", k.fahrgast_nr ?? k.id, new Date().toISOString().slice(0, 10)].join("_") + ".json";
      document.body.append(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 2000);
    }, t("admin.app_ex_ok"));

  return (
    <section className="a-karte a-stapel">
      <h3 className="a-zwischentitel">{t("admin.app_ak_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.app_ak_hinweis")}</p>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise"}>{meldung.text}</p>}
      <h4 className="a-zwischentitel">{t("admin.app_ak_fs_titel")}</h4>
      <div className="a-filter">
        <label>
          <span>{t("admin.app_ak_fs_menge")}</span>
          <input type="number" min={1} max={50} value={menge} onChange={(e) => setMenge(e.target.value)} className="a-schmal" />
        </label>
        <label>
          <span>{t("admin.app_ak_fs_art")}</span>
          <select value={gruppe ? "g" : "n"} onChange={(e) => setGruppe(e.target.value === "g")}>
            <option value="n">{t("admin.app_ak_fs_normal")}</option>
            <option value="g">{t("admin.app_ak_fs_gruppe")}</option>
          </select>
        </label>
        <label className="a-sp-feld">
          <span>{t("admin.app_ak_notiz")}</span>
          <input value={notiz} maxLength={200} onChange={(e) => setNotiz(e.target.value)} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf klein haupt" disabled={laeuft} onClick={zuteilen}>
            {t("admin.app_ak_fs_knopf")}
          </button>
        </div>
      </div>
      <div className="a-zeile a-umbruch-zeile">
        {k.spitzname && (
          <button type="button" className="a-knopf klein" disabled={laeuft} onClick={nameEntfernen}>
            {t("admin.app_ak_name_knopf")}
          </button>
        )}
        <button type="button" className="a-knopf klein" disabled={laeuft} onClick={exportieren}>
          {t("admin.app_ex_knopf")}
        </button>
      </div>

      <h4 className="a-zwischentitel">{t("admin.app_sr_titel")}</h4>
      <p className={sperre?.aktiv ? "a-meldung" : "a-leise"}>
        {sperre === undefined
          ? t("allgemein.laedt")
          : !sperre
            ? t("admin.app_sr_keine")
            : sperre.aktiv
              ? t("admin.app_sr_aktiv", { stufe: stufeText(sperre.stufe), bis: sperre.bis ? zeit(sperre.bis) : t("admin.app_sr_dauerhaft"), grund: grundText(sperre.grund) })
              : t("admin.app_sr_abgelaufen", { stufe: stufeText(sperre.stufe), bis: zeit(sperre.bis) })}
      </p>
      <p className="a-leise a-klein">{t("admin.app_sr_wirkung")}</p>
      <div className="a-filter">
        <label>
          <span>{t("admin.app_sr_stufe")}</span>
          <select value={stufe} onChange={(e) => setStufe(e.target.value === "hart" ? "hart" : "still")}>
            <option value="still">{t("admin.app_sr_stufe_still")}</option>
            <option value="hart">{t("admin.app_sr_stufe_hart")}</option>
          </select>
        </label>
        <label>
          <span>{t("admin.app_sr_grund")}</span>
          <select value={grund} onChange={(e) => setGrund(e.target.value as (typeof GRUENDE)[number])}>
            {GRUENDE.map((g) => (
              <option key={g} value={g}>
                {grundText(g)}
              </option>
            ))}
          </select>
        </label>
        <label>
          <span>{t("admin.app_sr_dauer")}</span>
          <select value={tage} onChange={(e) => setTage(e.target.value)}>
            <option value="7">{tn("admin.app_sr_tage", 7)}</option>
            <option value="30">{tn("admin.app_sr_tage", 30)}</option>
            <option value="">{t("admin.app_sr_dauerhaft")}</option>
          </select>
        </label>
        <div className="a-zeile-rechts">
          {sperre && (
            <button type="button" className="a-knopf klein" disabled={laeuft} onClick={aufheben}>
              {t("admin.app_sr_aufheben")}
            </button>
          )}
          <button type="button" className="a-knopf klein a-gefahr-rand" disabled={laeuft} onClick={sperren}>
            {t("admin.app_sr_knopf")}
          </button>
        </div>
      </div>
    </section>
  );
}
