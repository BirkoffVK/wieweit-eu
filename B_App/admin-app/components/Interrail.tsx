"use client";
// Sprint 87-03 (Kresimir 12. 12. 2026): Igre › Interrail – Interrail regije (razina 2 Vožnje), popis iz 87-01a.
// Popis (admin_ir_regije): šifra, naziv, dijelovi karte (podebljano = karta postoji, crveno = nema obrisa), jezici (prvi = osnovni,
// crveno = još bez oznake u `jezici`), igre na kartama zemalja regije, broj pitanja s razinom ir:<šifra>.
// Uređivanje i nova regija: admin_ir_speichern (naziv de / en / hr, područje, dijelovi, jezici, manjinski, stanovnici).
// 87-14a (15. 12. 2026): odjeljak Kontinenti – ista tablica (vrsta = kontinent, šifra KO-EU); igre = igre na karti kontinenta, pitanja = zajednička.
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, uiSprache } from "@web/lib/texte";

type Regija = {
  sifra: string; vrsta: "ir" | "kontinent"; podrucje: string; naziv: Record<string, string>; stanovnika: number | null; reihenfolge: number; manjinski: string[];
  dijelovi: { kod: string; karta: boolean; obris: boolean }[]; jezici: { kod: string; postoji: boolean }[]; igre: string[]; pitanja: number;
};
type Meldung = { text: string; fehler?: boolean };

const NAZIV_JEZICI = ["de", "en", "hr"];
const liste = (s: string) => s.split(/[,\s]+/).map((x) => x.trim()).filter(Boolean);
const nazivVon = (r: Regija) => r.naziv[uiSprache().split("-")[0]] ?? r.naziv.de ?? r.sifra;

function fehlerText(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  return /ir:(unos|sifra)/.test(m) ? t("admin.ir_fehler_unos") : aktionFehler(e);
}

export default function Interrail() {
  const [regije, setRegije] = useState<Regija[] | null>(null);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [offen, setOffen] = useState<string | null>(null); // šifra u uređivanju ("" = nova)

  const laden = useCallback(() => {
    rpc<Regija[]>("admin_ir_regije")
      .then(setRegije)
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);
  useEffect(() => laden(), [laden]);

  async function speichern(sifra: string, p: Record<string, unknown>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      await rpc("admin_ir_speichern", { p_sifra: sifra, p });
      setMeldung({ text: t("admin.ir_gespeichert", { kod: sifra }) });
      setOffen(null);
      laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  if (!regije) return <Gruppe>{meldung ? <div className="a-meldung">{meldung.text}</div> : <p className="a-leise">{t("allgemein.laedt")}</p>}</Gruppe>;
  const bearbeitet = offen ? (regije.find((r) => r.sifra === offen) ?? null) : null;
  const ir = regije.filter((r) => r.vrsta !== "kontinent");
  const kontinenti = regije.filter((r) => r.vrsta === "kontinent");

  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.ir_titel", { n: fmtZahl(ir.length) })}</h2>
        <Tipp text={t("admin.ir_tipp")} label={t("tipp.was_ist", { name: t("admin.ir_tab") })} />
      </div>
      <p className="a-leise a-klein">{t("admin.ir_legende")}</p>
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
        </div>
      )}
      <section className="a-karte a-stapel">
        <Tablica regije={ir} bearbeiten={setOffen} />
        <div className="a-zeile">
          <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setOffen("")}>
            {t("admin.ir_neu")}
          </button>
        </div>
        {offen != null && !(bearbeitet?.vrsta === "kontinent" || offen === "KO") && (
          <RegijaBearbeiten key={offen || "neu"} r={bearbeitet} laeuft={laeuft} schliessen={() => setOffen(null)} speichern={speichern} />
        )}
      </section>
      <h2 className="a-zwischentitel">{t("admin.ir_kontinenti", { n: fmtZahl(kontinenti.length) })}</h2>
      <p className="a-leise a-klein">{t("admin.ir_kontinenti_h")}</p>
      <section className="a-karte a-stapel">
        <Tablica regije={kontinenti} bearbeiten={setOffen} />
        <div className="a-zeile">
          <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setOffen("KO")}>
            {t("admin.ir_neu_kontinent")}
          </button>
        </div>
        {offen != null && (bearbeitet?.vrsta === "kontinent" || offen === "KO") && (
          <RegijaBearbeiten key={offen} r={bearbeitet} kontinent laeuft={laeuft} schliessen={() => setOffen(null)} speichern={speichern} />
        )}
      </section>
    </Gruppe>
  );
}

function Tablica(p: { regije: Regija[]; bearbeiten: (sifra: string) => void }) {
  return (
    <div className="a-tab-scroll">
      <table className="a-tab a-links">
        <thead>
          <tr>
            <th>{t("admin.ir_f_sifra")}</th>
            <th>{t("admin.ir_f_naziv")}</th>
            <th>{t("admin.ir_f_dijelovi")}</th>
            <th>{t("admin.ir_f_jezici")}</th>
            <th>{t("admin.ir_f_stan")}</th>
            <th>{t("admin.ir_f_igre")}</th>
            <th>{t("admin.ir_f_pitanja")}</th>
            <th />
          </tr>
        </thead>
        <tbody>
          {p.regije.map((r) => (
            <tr key={r.sifra}>
              <td>
                <code>{r.sifra}</code>
              </td>
              <td>{nazivVon(r)}</td>
              <td>
                {r.dijelovi.map((x, i) => (
                  <span key={x.kod}>
                    {i > 0 && ", "}
                    <span className={x.obris ? undefined : "a-warn"}>{x.karta ? <b>{x.kod}</b> : x.kod}</span>
                  </span>
                ))}
              </td>
              <td>
                {r.jezici.map((j, i) => (
                  <span key={j.kod}>
                    {i > 0 && ", "}
                    <span className={j.postoji ? undefined : "a-warn"}>{i === 0 ? <b>{j.kod}</b> : j.kod}</span>
                  </span>
                ))}
                {r.manjinski.length > 0 && <span className="a-leise a-klein"> ({r.manjinski.join(", ")})</span>}
              </td>
              <td>{r.stanovnika == null ? "–" : fmtZahl(r.stanovnika)}</td>
              <td>{r.igre.join(", ") || "–"}</td>
              <td>{fmtZahl(r.pitanja)}</td>
              <td>
                <button type="button" className="a-link-knopf" onClick={() => p.bearbeiten(r.sifra)}>
                  {t("admin.nz_bearbeiten")}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function RegijaBearbeiten(p: { r: Regija | null; kontinent?: boolean; laeuft: boolean; schliessen: () => void; speichern: (sifra: string, x: Record<string, unknown>) => void }) {
  const r = p.r;
  const [sifra, setSifra] = useState(r?.sifra ?? (p.kontinent ? "KO-" : "IR-"));
  const [podrucje, setPodrucje] = useState(r?.podrucje ?? "EU");
  const [naziv, setNaziv] = useState<Record<string, string>>(() => ({ ...Object.fromEntries(NAZIV_JEZICI.map((j) => [j, ""])), ...(r?.naziv ?? {}) }));
  const [dijelovi, setDijelovi] = useState((r?.dijelovi ?? []).map((x) => x.kod).join(", "));
  const [jezici, setJezici] = useState((r?.jezici ?? []).map((x) => x.kod).join(", "));
  const [manjinski, setManjinski] = useState((r?.manjinski ?? []).join(", "));
  const [stan, setStan] = useState(r?.stanovnika == null ? "" : String(r.stanovnika));
  const sifraOk = p.kontinent ? /^KO-[A-Z]{2}$/.test(sifra) : /^IR-[A-Z0-9-]+$/.test(sifra);
  const feld = (id: string, label: string, wert: string, setze: (v: string) => void, hinweis?: string, schmal?: boolean) => (
    <div className="a-regel">
      <label htmlFor={id}>
        <span>{label}</span>
        {hinweis && <span className="a-leise a-klein">{hinweis}</span>}
      </label>
      <div className="a-regel-wert">
        <input id={id} className={schmal ? "a-schmal" : "a-nz-text"} value={wert} onChange={(e) => setze(e.target.value)} />
      </div>
    </div>
  );
  return (
    <div className="a-regeln a-stapel">
      <h3>{r ? r.sifra : t(p.kontinent ? "admin.ir_neu_kontinent" : "admin.ir_neu")}</h3>
      {!r && feld("a-ir-sifra", t("admin.ir_f_sifra"), sifra, (v) => setSifra(v.toUpperCase().replace(/[^A-Z0-9-]/g, "")), undefined, true)}
      {Object.keys(naziv).map((j) => feld(`a-ir-naziv-${j}`, `${t("admin.ir_f_naziv")} (${j})`, naziv[j], (v) => setNaziv({ ...naziv, [j]: v })))}
      {feld("a-ir-podrucje", t("admin.ir_f_podrucje"), podrucje, (v) => setPodrucje(v.toUpperCase().replace(/[^A-Z]/g, "").slice(0, 2)), undefined, true)}
      {feld("a-ir-dijelovi", t("admin.ir_f_dijelovi"), dijelovi, setDijelovi, t("admin.ir_dijelovi_h"))}
      {feld("a-ir-jezici", t("admin.ir_f_jezici"), jezici, setJezici, t("admin.ir_jezici_h"))}
      {feld("a-ir-manjinski", t("admin.ir_f_manjinski"), manjinski, setManjinski)}
      {feld("a-ir-stan", t("admin.ir_f_stan"), stan, (v) => setStan(v.replace(/[^0-9.,]/g, "")), undefined, true)}
      <div className="a-regeln-knoepfe">
        <button type="button" className="a-knopf" disabled={p.laeuft} onClick={p.schliessen}>
          {t("admin.ig_schliessen")}
        </button>
        <button
          type="button"
          className="a-knopf haupt"
          disabled={p.laeuft || !sifraOk || podrucje.length !== 2}
          onClick={() =>
            p.speichern(sifra, {
              naziv, podrucje, dijelovi: liste(dijelovi.toUpperCase()), jezici: liste(jezici.toLowerCase()), manjinski: liste(manjinski.toLowerCase()),
              stanovnika: stan.replace(",", "."),
            })
          }
        >
          {t("admin.es_speichern")}
        </button>
      </div>
    </div>
  );
}
