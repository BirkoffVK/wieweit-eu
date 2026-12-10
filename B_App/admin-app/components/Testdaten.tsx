"use client";
// Sprint 61-06 (odluke Kresimira 3./4. 12. 2026): Betrieb › Testdaten – testni podaci iz admina, bez skripti na računalu.
// ~300 igrača koji voze zadnjih 30 dana, Freundesligen i dueli; admin koji pokreće (Kresimir) po želji u svemu (vožnje, lige, dueli, izazovi).
// Koraci idu redom preko Edge Function fahrt (radnja „testdaten“), svaki kratak; napredak se vidi, može se zaustaviti.
// Ponovno pokretanje dopunjuje ono što nedostaje. Brisanje u dijelovima: igrači (s vožnjama, ligama, duelima), zatim testne vožnje admina.
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t } from "@web/lib/texte";

type Stand = { heute: string; registriert: number; gaeste: number; fahrten: number; meine_fahrten: number; von: string | null; bis: string | null; ligen: number; duelle: number };
type Fortschritt = { text: string; anteil: number };

const TAG_MS = 86_400_000;
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const kurz = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", timeZone: "UTC" });

// korak na serveru (greška funkcije dolazi kao JSON { fehler })
async function schritt<T>(body: Record<string, unknown>): Promise<T> {
  const { data, error } = await sb().functions.invoke("fahrt", { body: { aktion: "testdaten", ...body } });
  if (error) {
    const ctx = (error as { context?: Response }).context;
    const grund = ctx ? await ctx.json().then((x: { fehler?: string }) => x.fehler).catch(() => null) : null;
    throw new Error(grund ?? error.message);
  }
  return data as T;
}

export default function Testdaten() {
  const [s, setS] = useState<Stand | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [erzeugenFrage, setErzeugenFrage] = useState(false); // 73-09: potvrda prije upisa u živu bazu
  const [fs, setFs] = useState<Fortschritt | null>(null);
  const stopp = useRef(false);
  // obrazac
  const [reg, setReg] = useState(100);
  const [gaeste, setGaeste] = useState(200);
  const [von, setVon] = useState("");
  const [bis, setBis] = useState("");
  const [min, setMin] = useState(60);
  const [max, setMax] = useState(200);
  const [ligen, setLigen] = useState(20);
  const [duelle, setDuelle] = useState(600);
  const ich = true; // 68-01 (Kresimir 6. 12. 2026): admin uvijek dobiva testne vožnje – inače ne vidi statistike
  // 68-01: jezici sadržaja testnih igrača („hr 30, en 10“ = 30 % hrvatski, 10 % engleski, ostatak jezik igre)
  const [sprachenText, setSprachenText] = useState("hr 30, en 10");
  // 68-04 (Kresimir 6. 12. 2026): e-pošta računa u igri koji dobivaju testne vožnje (= testmodus_emails, Pravila › Test)
  const [tester, setTester] = useState<string | null>(null);
  const testerGespeichert = useRef<string | null>(null);
  useEffect(() => {
    rpc<{ schluessel: string; wert: string }[]>("admin_einstellungen")
      .then((l) => {
        const w = l.find((x) => x.schluessel === "testmodus_emails")?.wert ?? "";
        testerGespeichert.current = w;
        setTester(w);
      })
      .catch(() => setTester(""));
  }, []);
  const sprachen = [...sprachenText.toLowerCase().matchAll(/([a-z]{2})\s*(\d{1,3})/g)].map((m) => ({ sprache: m[1], anteil: Math.min(100, Number(m[2])) }));
  const [loeschenFrage, setLoeschenFrage] = useState(false);

  const laden = useCallback(() => {
    rpc<Stand>("admin_testdaten_stand")
      .then((x) => {
        setS(x);
        setVon((v) => v || plus(x.heute, -30));
        setBis((v) => v || x.heute);
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, []);
  useEffect(() => laden(), [laden]);

  async function ablauf(f: () => Promise<string>) {
    setLaeuft(true);
    stopp.current = false;
    setMeldung(null);
    try {
      setMeldung({ text: await f() });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
      setFs(null);
      laden();
    }
  }

  // broj vožnji po danu: rast min → max, vikend +15 %, šum ±10 %; prvi dan ispod praga statistike (ponovljivo)
  const anzahlFuer = (d: string, i: number, n: number) => {
    const tt = n > 1 ? i / (n - 1) : 1;
    const wt = new Date(`${d}T12:00:00Z`).getUTCDay();
    const rausch = 0.9 + ((Math.sin(i * 12.9898) * 43758.5453) % 1 + 1) % 1 * 0.2;
    const x = Math.round((min + (max - min) * Math.pow(tt, 1.3)) * (wt === 0 || wt === 6 ? 1.15 : 1) * rausch);
    return i === 0 ? Math.min(x, 25) : x;
  };

  const erzeugen = () =>
    ablauf(async () => {
      const tage: string[] = [];
      for (let d = von; d <= bis; d = plus(d, 1)) tage.push(d);
      const schritte = 1 + tage.length + 3;
      let fertigSchritte = 0;
      const melde = (text: string) => setFs({ text, anteil: fertigSchritte / schritte });
      // 68-04: promijenjena e-pošta testnih računa najprije u postavke (generator je čita iz baze)
      if (tester != null && tester.trim() !== (testerGespeichert.current ?? "").trim()) {
        await rpc("admin_einstellungen_setzen", { p: { testmodus_emails: tester.trim() } });
        testerGespeichert.current = tester.trim();
      }
      // 1. igrači (po 30 po pozivu)
      for (;;) {
        const r = await schritt<{ gesamt: number; soll: number; fertig: boolean }>({ schritt: "spieler", registriert: reg, gaeste, von, bis });
        melde(t("admin.app_td_p_spieler", { n: fmtZahl(r.gesamt), von: fmtZahl(r.soll) }));
        if (r.fertig || stopp.current) break;
      }
      fertigSchritte++;
      // 2. vožnje dan po dan
      let fahrten = 0;
      for (const [i, d] of tage.entries()) {
        if (stopp.current) return t("admin.app_td_angehalten");
        melde(t("admin.app_td_p_tag", { datum: kurz(d), i: i + 1, n: tage.length }));
        const r = await schritt<{ fahrten: number }>({ schritt: "tag", datum: d, anzahl: anzahlFuer(d, i, tage.length), ich, sprachen });
        fahrten += r.fahrten;
        fertigSchritte++;
      }
      // 3. lige, 4. dueli, 5. Bahnpunkte i Erfolge
      melde(t("admin.app_td_p_ligen"));
      await schritt({ schritt: "ligen", anzahl: ligen, ich });
      fertigSchritte++;
      melde(t("admin.app_td_p_duelle"));
      const rd = await schritt<{ zu_wenig_fragen?: boolean }>({ schritt: "duelle", anzahl: duelle, ich, von, bis });
      const hinweis = rd.zu_wenig_fragen ? " " + t("admin.app_td_keine_duelle") : "";
      fertigSchritte++;
      for (let offset = 0; ; offset += 25) {
        if (stopp.current) return t("admin.app_td_angehalten");
        const r = await schritt<{ weiter: boolean; gesamt: number }>({ schritt: "fortschritt", offset, limit: 25, ich });
        melde(t("admin.app_td_p_fortschritt", { n: fmtZahl(Math.min(offset + 25, r.gesamt)), von: fmtZahl(r.gesamt) }));
        if (!r.weiter) break;
      }
      fertigSchritte++;
      return t("admin.app_td_fertig", { fahrten: fmtZahl(fahrten) }) + hinweis;
    });

  const loeschen = () =>
    ablauf(async () => {
      setLoeschenFrage(false);
      const start = (s?.registriert ?? 0) + (s?.gaeste ?? 0);
      for (;;) {
        const r = await schritt<{ rest: number; fertig?: boolean }>({ schritt: "loeschen", limit: 25 });
        setFs({ text: r.fertig ? t("admin.app_td_p_aufraeumen") : t("admin.app_td_p_loeschen", { n: fmtZahl(r.rest) }), anteil: start ? 1 - r.rest / start : 1 });
        if (r.fertig) break;
      }
      return t("admin.app_td_geloescht");
    });

  const spieler = (s?.registriert ?? 0) + (s?.gaeste ?? 0);
  return (
    <Gruppe bereich="betrieb">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_testdaten")}</h2>
        <Tipp text={t("admin.app_td_tipp")} label={t("tipp.was_ist", { name: t("admin.app_testdaten") })} />
      </div>

      {s && (
        <div className="a-kacheln a-kacheln-3">
          <div className="a-kachel">
            <span className="a-leise">{t("admin.app_td_spieler")}</span>
            <b>{fmtZahl(spieler)}</b>
            <span className="a-leise">{t("admin.app_td_spieler_u", { reg: fmtZahl(s.registriert), gaeste: fmtZahl(s.gaeste) })}</span>
          </div>
          <div className="a-kachel">
            <span className="a-leise">{t("admin.app_td_fahrten")}</span>
            <b>{fmtZahl(s.fahrten)}</b>
            <span className="a-leise">
              {s.von ? `${datum(s.von)} – ${datum(s.bis)} · ` : ""}
              {t("admin.app_td_meine", { n: fmtZahl(s.meine_fahrten) })}
            </span>
          </div>
          <div className="a-kachel">
            <span className="a-leise">{t("admin.app_td_gemeinsam")}</span>
            <b>{fmtZahl(s.ligen)}</b>
            <span className="a-leise">{t("admin.app_td_gemeinsam_u", { duelle: fmtZahl(s.duelle) })}</span>
          </div>
        </div>
      )}

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {fs && (
        <div className="a-karte a-stapel">
          <div className="a-fortschritt">
            <div className="a-balken">
              <div style={{ width: `${Math.round(100 * Math.min(1, fs.anteil))}%` }} />
            </div>
            <span className="a-klein">{Math.round(100 * Math.min(1, fs.anteil))} %</span>
          </div>
          <div className="a-nav-zeile">
            <span className="a-leise a-klein">{fs.text}</span>
            <button type="button" className="a-knopf klein" onClick={() => (stopp.current = true)}>
              {t("admin.app_td_anhalten")}
            </button>
          </div>
        </div>
      )}

      <section className="a-karte a-stapel">
        <h3 className="a-zwischentitel">{t("admin.app_td_erzeugen_titel")}</h3>
        <div className="a-filter">
          <label>
            <span>{t("admin.app_td_registriert")}</span>
            <input className="a-schmal" type="number" min={0} max={500} value={reg} onChange={(e) => setReg(Math.max(0, Math.min(500, Number(e.target.value) || 0)))} />
          </label>
          <label>
            <span>{t("admin.app_td_gaeste")}</span>
            <input className="a-schmal" type="number" min={0} max={1000} value={gaeste} onChange={(e) => setGaeste(Math.max(0, Math.min(1000, Number(e.target.value) || 0)))} />
          </label>
          <label>
            <span>{t("admin.app_gen_ab")}</span>
            <input type="date" value={von} max={bis} onChange={(e) => setVon(e.target.value)} />
          </label>
          <label>
            <span>{t("admin.app_gen_bis")}</span>
            <input type="date" value={bis} min={von} max={s?.heute} onChange={(e) => setBis(e.target.value)} />
          </label>
        </div>
        <div className="a-filter">
          <label>
            <span>{t("admin.app_td_pro_tag_von")}</span>
            <input className="a-schmal" type="number" min={1} max={2000} value={min} onChange={(e) => setMin(Math.max(1, Number(e.target.value) || 1))} />
          </label>
          <label>
            <span>{t("admin.app_td_pro_tag_bis")}</span>
            <input className="a-schmal" type="number" min={1} max={2000} value={max} onChange={(e) => setMax(Math.max(1, Number(e.target.value) || 1))} />
          </label>
          <label>
            <span>{t("admin.app_td_ligen")}</span>
            <input className="a-schmal" type="number" min={0} max={100} value={ligen} onChange={(e) => setLigen(Math.max(0, Math.min(100, Number(e.target.value) || 0)))} />
          </label>
          <label>
            <span>{t("admin.app_td_duelle")}</span>
            <input className="a-schmal" type="number" min={0} max={5000} value={duelle} onChange={(e) => setDuelle(Math.max(0, Math.min(5000, Number(e.target.value) || 0)))} />
          </label>
        </div>
        <div className="a-filter">
          <label>
            <span>
              {t("admin.app_td_sprachen")} <Tipp text={t("admin.app_td_sprachen_tipp")} label={t("tipp.was_ist", { name: t("admin.app_td_sprachen") })} />
            </span>
            <input value={sprachenText} onChange={(e) => setSprachenText(e.target.value)} placeholder="hr 30, en 10" />
          </label>
          <label>
            <span>
              {t("admin.app_td_tester")} <Tipp text={t("admin.app_td_tester_tipp")} label={t("tipp.was_ist", { name: t("admin.app_td_tester") })} />
            </span>
            <input type="text" inputMode="email" size={40} value={tester ?? ""} disabled={tester == null} onChange={(e) => setTester(e.target.value)} placeholder="ime@primjer.hr" />
          </label>
        </div>
        <p className="a-leise a-klein">{t("admin.app_td_ich_immer")}</p>
        {/* 73-09 (odluka Kresimira 8. 12. 2026): kartica ostaje i na produkciji, ali upis u živu bazu traži potvrdu */}
        {!erzeugenFrage ? (
          <div className="a-nav-zeile">
            <span className="a-leise a-klein">{t("admin.app_td_erzeugen_info")}</span>
            <button type="button" className="a-knopf haupt" disabled={laeuft || !von || !bis || bis < von || max < min} onClick={() => setErzeugenFrage(true)}>
              {t("admin.app_td_erzeugen_knopf")}
            </button>
          </div>
        ) : (
          <div className="a-hinweisbox a-stapel">
            <p className="a-meldung">{t("admin.app_td_erzeugen_frage", { reg: fmtZahl(reg), gaeste: fmtZahl(gaeste), von: von.split("-").reverse().join("."), bis: bis.split("-").reverse().join(".") })}</p>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf klein" onClick={() => setErzeugenFrage(false)}>
                {t("admin.pa_abbrechen")}
              </button>
              <button type="button" className="a-knopf klein haupt" disabled={laeuft} onClick={() => (setErzeugenFrage(false), erzeugen())}>
                {t("admin.app_td_erzeugen_ja")}
              </button>
            </div>
          </div>
        )}
      </section>

      <section className="a-karte a-stapel">
        <h3 className="a-zwischentitel">{t("admin.app_td_loeschen_titel")}</h3>
        {!loeschenFrage ? (
          <div className="a-nav-zeile">
            <span className="a-leise a-klein">{t("admin.app_td_loeschen_info")}</span>
            <button type="button" className="a-knopf klein" disabled={laeuft || (!spieler && !s?.meine_fahrten)} onClick={() => setLoeschenFrage(true)}>
              {t("admin.app_td_loeschen_oeffnen")}
            </button>
          </div>
        ) : (
          <div className="a-hinweisbox a-stapel">
            <p className="a-meldung">{t("admin.app_td_loeschen_frage", { spieler: fmtZahl(spieler), fahrten: fmtZahl((s?.fahrten ?? 0) + (s?.meine_fahrten ?? 0)) })}</p>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf klein" onClick={() => setLoeschenFrage(false)}>
                {t("admin.pa_abbrechen")}
              </button>
              <button type="button" className="a-knopf klein a-gefahr" disabled={laeuft} onClick={loeschen}>
                {t("admin.app_td_loeschen_knopf")}
              </button>
            </div>
          </div>
        )}
      </section>
    </Gruppe>
  );
}
