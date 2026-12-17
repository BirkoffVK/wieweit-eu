"use client";
// Sprint 96-12 (Kresimir 17. 12. 2026): Karte › Regije statistike – spoj „kolodvor IR karte → službena regija“ (96-10, statistika „osvojeno po
// područjima“) bez SQL-a: pregled po karti, regija po kolodvoru, nova regija (Wikidata QID, nazivi s Wikidate), „Dopuni automatski“
// (regija većine kolodvora iste jedinice). Baza: admin_statistik_regije, admin_statistik_regija_setzen, admin_statistik_regija_neu,
// admin_statistik_regije_dopuni.
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { aktuelleSprache, fmtZahl, t } from "@web/lib/texte";

type Regija = { qid: string; naziv: string; n: number };
type Ort = { ort: string; name: string; land: string | null; regija: string | null };
type Stanje = { regije: Regija[]; orte: Ort[] };
type Meldung = { text: string; fehler?: boolean };
const WD = "https://www.wikidata.org/wiki/Special:EntityData/";

export default function StatistikRegije() {
  const [karte, setKarte] = useState<string[]>([]);
  const [karta, setKarta] = useState("");
  const [st, setSt] = useState<Stanje | null>(null);
  const [samoBez, setSamoBez] = useState(false);
  const [trazi, setTrazi] = useState("");
  const [qid, setQid] = useState("");
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const jezik = (aktuelleSprache() || "hr").slice(0, 2);

  useEffect(() => {
    sb()
      .from("karte")
      .select("kod")
      .like("kod", "IR-%")
      .order("kod")
      .then(({ data, error }) => {
        if (error) return setMeldung({ text: aktionFehler(error), fehler: true });
        const l = ((data ?? []) as { kod: string }[]).map((x) => x.kod);
        setKarte(l);
        setKarta((k) => k || l[0] || "");
      });
  }, []);
  const laden = useCallback(() => {
    if (!karta) return;
    rpc<Stanje>("admin_statistik_regije", { p_karta: karta, p_jezik: jezik })
      .then(setSt)
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [karta, jezik]);
  useEffect(() => {
    setSt(null);
    laden();
  }, [laden]);

  async function radnja(f: () => Promise<Meldung | null>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const m = await f();
      if (m) setMeldung(m);
      laden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const setzen = (o: Ort, regija: string) =>
    radnja(async () => {
      await rpc("admin_statistik_regija_setzen", { p_karta: karta, p_ort: o.ort, p_qid: regija || null });
      return null;
    });
  const dopuni = () =>
    radnja(async () => {
      const r = await rpc<{ dodano: number; bez: number }>("admin_statistik_regije_dopuni", { p_karta: karta });
      return { text: t("admin.sr_dopuni_ok", { dodano: fmtZahl(r.dodano), bez: fmtZahl(r.bez) }) };
    });
  // nova regija: nazivi s Wikidate (svi jezici), zatim u bazu – odmah u izboru kod kolodvora
  const nova = () =>
    radnja(async () => {
      const id = qid.trim().toUpperCase();
      const res = await fetch(`${WD}${id}.json`).catch(() => null);
      const e = res && res.ok ? ((await res.json()) as { entities?: Record<string, { labels?: Record<string, { value: string }> }> }).entities?.[id] : null;
      if (!e?.labels) return { text: t("admin.sr_nova_nema"), fehler: true };
      const nazivi = Object.fromEntries(Object.entries(e.labels).map(([j, v]) => [j, v.value]));
      if (nazivi["sr-el"]) nazivi.sr = nazivi["sr-el"]; // igra piše srpski latinicom
      await rpc("admin_statistik_regija_neu", { p_qid: id, p_nazivi: nazivi });
      setQid("");
      return { text: t("admin.sr_nova_ok", { naziv: nazivi[jezik] ?? nazivi.en ?? id }) };
    });

  const bez = st?.orte.filter((o) => !o.regija).length ?? 0;
  const naziv = (q: string | null) => st?.regije.find((r) => r.qid === q)?.naziv ?? q ?? "";
  const regije = [...(st?.regije ?? [])].sort((a, b) => a.naziv.localeCompare(b.naziv));
  const vidljivi = (st?.orte ?? []).filter(
    (o) => (!samoBez || !o.regija) && (!trazi.trim() || `${o.name} ${o.land ?? ""} ${naziv(o.regija)}`.toLowerCase().includes(trazi.trim().toLowerCase()))
  );
  return (
    <Gruppe>
      <section className="a-karte a-stapel">
        <div className="a-werkzeuge">
          <h3 className="a-zwischentitel">{t("admin.sr_tab")}</h3>
          <Tipp text={t("admin.sr_hinweis")} label={t("tipp.was_ist", { name: t("admin.sr_tab") })} />
        </div>
        <div className="a-filter">
          <label>
            <span>{t("admin.sr_karta")}</span>
            <select value={karta} onChange={(e) => setKarta(e.target.value)}>
              {karte.map((k) => (
                <option key={k} value={k}>
                  {k}
                </option>
              ))}
            </select>
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={laeuft || !karta} onClick={() => void dopuni()}>
              {t("admin.sr_dopuni")}
            </button>
          </div>
        </div>
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
        {!st ? (
          <p className="a-leise">{t("allgemein.laedt")}</p>
        ) : (
          <>
            <p className="a-klein">
              <b>{t("admin.sr_regije_n", { n: fmtZahl(st.regije.filter((r) => r.n > 0).length) })}</b> -{" "}
              <span className={bez ? "a-warn" : "a-leise"}>{t("admin.sr_bez_n", { n: fmtZahl(bez) })}</span>
            </p>
            <p className="a-leise a-klein">
              {st.regije
                .filter((r) => r.n > 0)
                .sort((a, b) => b.n - a.n)
                .map((r) => `${r.naziv} (${r.n})`)
                .join(" - ")}
            </p>
            <div className="a-filter">
              <label>
                <span>{t("admin.sr_trazi")}</span>
                <input value={trazi} onChange={(e) => setTrazi(e.target.value)} />
              </label>
              <label className="a-zeile">
                <input type="checkbox" checked={samoBez} onChange={(e) => setSamoBez(e.target.checked)} /> {t("admin.sr_samo_bez")}
              </label>
              <label>
                <span>{t("admin.sr_nova")}</span>
                <input className="a-schmal" value={qid} placeholder="Q12345" onChange={(e) => setQid(e.target.value)} />
              </label>
              <button type="button" className="a-knopf" disabled={laeuft || !/^q\d+$/i.test(qid.trim())} onClick={() => void nova()}>
                {t("admin.sr_nova_knopf")}
              </button>
            </div>
            <div className="a-tab-scroll">
              <table className="a-tab a-links">
                <thead>
                  <tr>
                    <th>{t("admin.sr_kolodvor")}</th>
                    <th>{t("admin.sr_jedinica")}</th>
                    <th>{t("admin.sr_regija")}</th>
                  </tr>
                </thead>
                <tbody>
                  {vidljivi.map((o) => (
                    <tr key={o.ort}>
                      <td>{o.name}</td>
                      <td className="a-nw a-leise">{o.land ?? "–"}</td>
                      <td>
                        <select value={o.regija ?? ""} disabled={laeuft} onChange={(e) => void setzen(o, e.target.value)}>
                          <option value="">{t("admin.sr_bez_regije")}</option>
                          {regije.map((r) => (
                            <option key={r.qid} value={r.qid}>
                              {r.naziv}
                            </option>
                          ))}
                        </select>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </section>
    </Gruppe>
  );
}
