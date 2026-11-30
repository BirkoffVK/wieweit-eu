"use client";
// Sprint 45-02b: Spieler › Suche – traženje (Spitzname, Gast-broj, e-pošta, ID) i kartica igrača. Samo čitanje (admin_spieler_suche,
// admin_spieler); radnje nad igračem i dnevnik dolaze u 45-02c. Traži se tek na Enter / gumb (ne pri svakom slovu), nikad dva poziva istodobno.
import { useRef, useState } from "react";
import type { ReactNode } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn, textDa } from "@web/lib/texte";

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
  stufe: { id?: number | string; name?: string } | null;
  premium: boolean;
  rechte: { key: string; status: string; quelle: string; von: string; bis: string | null }[];
  fahrscheine: { frei: number; abo: number; paket: number; gruppe: number } | null;
  fahrten: { fahrten: number | null; km: number | null; ziele: number | null; raketen: number | null; geblitzt: number | null } | null;
  antworten: { gesamt: number; richtig: number } | null;
  letzte_fahrten: { datum: string; spiel: string; von: string; nach: string; km: number | null; proz: number | null; radar: boolean; ende: string | null }[];
  duell: { rating: number; duelle: number; siege: number; remis: number; niederlagen: number } | null;
  ligen: { id: string; name: string; spiel: string; besitzer: boolean; mitglieder: number; seit: string }[];
  blockiert: { von_ihm: number; von_anderen: number };
};

const tag = (iso: string | null) => (iso ? fmtDatum(`${iso.slice(0, 10)}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const zeit = (iso: string | null) => (iso ? fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" }) : "–");
const zahl = (v: number | null | undefined, nachkomma = 0) => (v === null || v === undefined ? "–" : fmtZahl(Number(v), { maximumFractionDigits: nachkomma }));
const ortName = (id: string) => (textDa(`ort.${id}`) ? t(`ort.${id}` as Parameters<typeof t>[0]) : id);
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
  const [laedt, setLaedt] = useState(false);
  const laeuft = useRef(false);

  async function holen<T>(f: () => Promise<T>): Promise<T | null> {
    if (laeuft.current) return null;
    laeuft.current = true;
    setLaedt(true);
    setFehler(null);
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
    if (k) setKarte(k);
  }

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

      {karte && !laedt && <KarteAnsicht k={karte} zurueck={treffer && treffer.length > 1 ? () => setKarte(null) : null} neu={() => oeffnen(karte.id)} />}
    </Gruppe>
  );
}

function KarteAnsicht({ k, zurueck, neu }: { k: Karte; zurueck: (() => void) | null; neu: () => void }) {
  const fs = k.fahrscheine ?? { frei: 0, abo: 0, paket: 0, gruppe: 0 };
  const heimat = [k.heimat.station ? ortName(k.heimat.station) : null, k.heimat.ort, k.heimat.region].filter(Boolean).join(" · ") || "–";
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
            <b>{k.stufe?.name ?? "–"}</b>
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
                    <td>{l.spiel}</td>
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
                    <td>{f.spiel}</td>
                    <td>{[ortName(f.von), ortName(f.nach)].join(" → ")}</td>
                    <td>{f.ende === null ? t("admin.app_sp_unterwegs") : f.radar ? t("fahrtenbuch.geblitzt") : t("admin.app_sp_ergebnis_u", { km: zahl(f.km), p: zahl(f.proz, 1) })}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <p className="a-leise a-klein">{t("admin.app_sp_kommt")}</p>
    </>
  );
}
