"use client";
// Sprint 61-06 (odluke Kresimira 3./4. 12. 2026): Betrieb › Testdaten – testni podaci iz admina, bez skripti na računalu.
// Testni igrači koji voze u izabranom razdoblju, Freundesligen i dueli; admin koji pokreće (Kresimir) po želji u svemu (vožnje, lige, dueli, izazovi).
// Koraci idu redom preko Edge Function fahrt (radnja „testdaten“), svaki kratak; napredak se vidi, može se zaustaviti.
// Ponovno pokretanje dopunjuje ono što nedostaje. Brisanje u dijelovima: igrači (s vožnjama, ligama, duelima), zatim testne vožnje admina.
// 77-09 (Kresimir 10. 12. 2026: „test podatke za proizvoljan raspon datuma i u budućnosti … sve kroz wizard“): čarobnjak
// 1 igra (aktivne igre, zadano igra iz zaglavlja) · 2 raspon (i budući dani; vožnje samo za dane s rasporedom – admin_raspored) · 3 parametri ·
// 4 pregled → pokretanje s napretkom → rezultat. Svaki poziv Edge šalje `igra`.
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { Carobnjak, NapredakTraka, useKorak } from "./Carobnjak";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, type TextKey } from "@web/lib/texte";
import { igraTekst, igreRedom } from "@/lib/igre";

type Stand = { heute: string; registriert: number; gaeste: number; fahrten: number; meine_fahrten: number; von: string | null; bis: string | null; ligen: number; duelle: number };
type Fortschritt = { text: string; anteil: number };
type Igra = { kod: string; naziv: string; karta: string; jezik: string };
type RasporedTag = { datum: string; ruta: string | null; paket: string | null };

const TAG_MS = 86_400_000;
const MAX_TAGE = 400;
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const tageZwischen = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / TAG_MS);
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const kurz = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", timeZone: "UTC" });
const SCHRITTE: TextKey[] = ["admin.td_s_igra", "admin.td_s_raspon", "admin.td_s_parameter", "admin.td_s_pregled", "admin.td_s_ergebnis"];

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

// uzastopni datumi → raspon „od – do“ (za popis dana bez rasporeda)
function raspone(tage: string[]): string[] {
  const out: string[] = [];
  for (let i = 0; i < tage.length; ) {
    let j = i;
    while (j + 1 < tage.length && plus(tage[j], 1) === tage[j + 1]) j++;
    out.push(i === j ? kurz(tage[i]) : `${kurz(tage[i])}–${kurz(tage[j])}`);
    i = j + 1;
  }
  return out;
}

export default function Testdaten() {
  const { spiel } = useAdmin();
  const [s, setS] = useState<Stand | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [fs, setFs] = useState<Fortschritt | null>(null);
  const stopp = useRef(false);
  const [korak, setKorak] = useKorak(SCHRITTE.length); // 78-02: okvir čarobnjaka, korak u adresi
  const [ergebnis, setErgebnis] = useState<{ text: string; fehler?: boolean } | null>(null);
  // 1 – igra
  const [igre, setIgre] = useState<Igra[]>([]);
  const [igra, setIgra] = useState("");
  // 2 – raspon
  const [von, setVon] = useState("");
  const [bis, setBis] = useState("");
  const [raspored, setRaspored] = useState<{ fuer: string; tage: Set<string> } | null>(null);
  // 3 – parametri
  const [reg, setReg] = useState(100);
  const [gaeste, setGaeste] = useState(200);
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
  const [loeschenFrage, setLoeschenFrage] = useState(false);

  useEffect(() => {
    rpc<{ schluessel: string; wert: string }[]>("admin_einstellungen")
      .then((l) => {
        const w = l.find((x) => x.schluessel === "testmodus_emails")?.wert ?? "";
        testerGespeichert.current = w;
        setTester(w);
      })
      .catch(() => setTester(""));
    sb()
      .from("igre")
      .select("kod, naziv, karta, jezik")
      .eq("aktiv", true)
      .order("reihenfolge")
      .order("nr")
      .then(({ data, error }) => {
        if (error) return setMeldung({ text: error.message, fehler: true });
        const l = (data ?? []) as Igra[];
        setIgre(l);
        setIgra((x) => x || (l.some((g) => g.kod === spiel) ? spiel : (l[0]?.kod ?? "")));
      });
  }, [spiel]);
  const sprachen = [...sprachenText.toLowerCase().matchAll(/([a-z]{2})\s*(\d{1,3})/g)].map((m) => ({ sprache: m[1], anteil: Math.min(100, Number(m[2])) }));

  const laden = useCallback(() => {
    rpc<Stand>("admin_testdaten_stand")
      .then((x) => {
        setS(x);
        setVon((v) => v || plus(x.heute, -30));
        setBis((v) => v || plus(x.heute, 30));
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, []);
  useEffect(() => laden(), [laden]);

  // 2: dani raspona koji imaju raspored (ruta + paket) – samo njih generator ispunjava vožnjama
  const rasponOk = !!von && !!bis && bis >= von && tageZwischen(von, bis) < MAX_TAGE;
  const rasporedKljuc = `${igra}|${von}|${bis}`;
  useEffect(() => {
    if (korak < 2 || !igra || !rasponOk) return;
    let aktuell = true;
    rpc<RasporedTag[]>("admin_raspored", { p_igra: igra, p_ab: von, p_bis: bis })
      .then((l) => aktuell && setRaspored({ fuer: rasporedKljuc, tage: new Set((l ?? []).filter((x) => x.ruta && x.paket).map((x) => x.datum)) }))
      .catch((e) => aktuell && setMeldung({ text: aktionFehler(e), fehler: true }));
    return () => {
      aktuell = false;
    };
  }, [korak, igra, von, bis, rasponOk, rasporedKljuc]);

  const alleTage = useMemo(() => {
    const l: string[] = [];
    if (rasponOk) for (let d = von; d <= bis; d = plus(d, 1)) l.push(d);
    return l;
  }, [von, bis, rasponOk]);
  const rasporedAktuell = raspored?.fuer === rasporedKljuc ? raspored.tage : null;
  const tage = rasporedAktuell ? alleTage.filter((d) => rasporedAktuell.has(d)) : [];
  const ohne = rasporedAktuell ? alleTage.filter((d) => !rasporedAktuell.has(d)) : [];
  const zukunft = s ? tage.filter((d) => d > s.heute).length : 0;

  // broj vožnji po danu: rast min → max, vikend +15 %, šum ±10 %; prvi dan ispod praga statistike (ponovljivo)
  const anzahlFuer = (d: string, i: number, n: number) => {
    const tt = n > 1 ? i / (n - 1) : 1;
    const wt = new Date(`${d}T12:00:00Z`).getUTCDay();
    const rausch = 0.9 + ((((Math.sin(i * 12.9898) * 43758.5453) % 1) + 1) % 1) * 0.2;
    const x = Math.round((min + (max - min) * Math.pow(tt, 1.3)) * (wt === 0 || wt === 6 ? 1.15 : 1) * rausch);
    return i === 0 ? Math.min(x, 25) : x;
  };
  const fahrtenGeplant = tage.reduce((a, d, i) => a + anzahlFuer(d, i, tage.length), 0);
  const paramOk = max >= min && sprachen.reduce((a, x) => a + x.anteil, 0) <= 100;

  async function ablauf(f: () => Promise<string>) {
    setLaeuft(true);
    stopp.current = false;
    setMeldung(null);
    try {
      return { text: await f() };
    } catch (e) {
      return { text: aktionFehler(e), fehler: true };
    } finally {
      setLaeuft(false);
      setFs(null);
      laden();
    }
  }

  const erzeugen = async () => {
    setKorak(5);
    setErgebnis(null);
    const r = await ablauf(async () => {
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
        const r = await schritt<{ gesamt: number; soll: number; fertig: boolean }>({ schritt: "spieler", igra, registriert: reg, gaeste, von, bis });
        melde(t("admin.app_td_p_spieler", { n: fmtZahl(r.gesamt), von: fmtZahl(r.soll) }));
        if (r.fertig || stopp.current) break;
      }
      fertigSchritte++;
      // 2. vožnje dan po dan (samo dani s rasporedom; i budući dani)
      let fahrten = 0;
      for (const [i, d] of tage.entries()) {
        if (stopp.current) return t("admin.app_td_angehalten");
        melde(t("admin.app_td_p_tag", { datum: kurz(d), i: i + 1, n: tage.length }));
        const r = await schritt<{ fahrten: number }>({ schritt: "tag", igra, datum: d, anzahl: anzahlFuer(d, i, tage.length), ich, sprachen });
        fahrten += r.fahrten;
        fertigSchritte++;
      }
      // 3. lige, 4. dueli, 5. Bahnpunkte i Erfolge
      melde(t("admin.app_td_p_ligen"));
      await schritt({ schritt: "ligen", igra, anzahl: ligen, ich });
      fertigSchritte++;
      melde(t("admin.app_td_p_duelle"));
      const rd = await schritt<{ zu_wenig_fragen?: boolean }>({ schritt: "duelle", igra, anzahl: duelle, ich, von, bis });
      const hinweis = rd.zu_wenig_fragen ? " " + t("admin.app_td_keine_duelle") : "";
      fertigSchritte++;
      for (let offset = 0; ; offset += 25) {
        if (stopp.current) return t("admin.app_td_angehalten");
        const r = await schritt<{ weiter: boolean; gesamt: number }>({ schritt: "fortschritt", igra, offset, limit: 25, ich });
        melde(t("admin.app_td_p_fortschritt", { n: fmtZahl(Math.min(offset + 25, r.gesamt)), von: fmtZahl(r.gesamt) }));
        if (!r.weiter) break;
      }
      fertigSchritte++;
      return t("admin.app_td_fertig", { fahrten: fmtZahl(fahrten) }) + hinweis;
    });
    setErgebnis(r);
  };

  // brisanje: igrači su zajednički za sve igre; na kraju svaka aktivna igra iznova računa statistiku svojih dana (77-09)
  const loeschen = async () => {
    setLoeschenFrage(false);
    const r = await ablauf(async () => {
      const start = (s?.registriert ?? 0) + (s?.gaeste ?? 0);
      for (;;) {
        const r = await schritt<{ rest: number; fertig?: boolean }>({ schritt: "loeschen", igra, limit: 25 });
        setFs({ text: r.fertig ? t("admin.app_td_p_aufraeumen") : t("admin.app_td_p_loeschen", { n: fmtZahl(r.rest) }), anteil: start ? 1 - r.rest / start : 1 });
        if (r.fertig) break;
      }
      for (const g of igre.filter((x) => x.kod !== igra)) {
        setFs({ text: t("admin.td_p_statistik", { igra: g.kod }), anteil: 1 });
        await schritt({ schritt: "loeschen", igra: g.kod, limit: 25 });
      }
      return t("admin.app_td_geloescht");
    });
    setMeldung(r);
  };

  const spieler = (s?.registriert ?? 0) + (s?.gaeste ?? 0);
  const igraObj = igre.find((g) => g.kod === igra);
  const zahlFeld = (label: TextKey, hinweis: TextKey, wert: number, setz: (n: number) => void, untere: number, obere: number) => (
    <div className="a-regel">
      <label>
        <span>{t(label)}</span>
        <span className="a-leise a-klein">{t(hinweis)}</span>
      </label>
      <div className="a-regel-wert">
        <input className="a-schmal" type="number" min={untere} max={obere} value={wert} aria-label={t(label)} onChange={(e) => setz(Math.max(untere, Math.min(obere, Number(e.target.value) || untere)))} />
      </div>
    </div>
  );
  return (
    <Gruppe bereich="betrieb">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_testdaten")}</h2>
        <Tipp text={t("admin.app_td_tipp")} label={t("tipp.was_ist", { name: t("admin.app_testdaten") })} />
      </div>

      {/* stanje: testni igrači su zajednički za sve igre (admin_testdaten_stand broji sve igre) */}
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
      {s && <p className="a-leise a-klein">{t("admin.td_stand_alle")}</p>}

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {fs && <NapredakTraka n={fs} onStopp={() => (stopp.current = true)} />}

      {/* 77-09: čarobnjak */}
      <Carobnjak
        titel={t("admin.app_td_erzeugen_titel")}
        koraci={SCHRITTE.map((k) => ({ naslov: t(k) }))}
        korak={korak}
        setKorak={setKorak}
        laeuft={laeuft}
        izbor={
          korak > 1 && korak < 5 && igraObj ? (
            <span>
              <b>{t("admin.td_izabrano")}:</b> {igraTekst(igraObj.kod, igraObj.naziv)}
              {korak > 2 && ` · ${datum(von)} – ${datum(bis)} · ${t("admin.td_tage_mit", { n: fmtZahl(tage.length) })}`}
            </span>
          ) : undefined
        }
        dalje={korak === 1 ? { ok: !!igra } : korak === 2 ? { ok: rasponOk && tage.length > 0 } : korak === 3 ? { ok: paramOk } : null}
      >
        {/* 1 – igra */}
        {korak === 1 && (
          <>
            <p className="a-leise a-klein">{t("admin.td_igra_h")}</p>
            {/* 79 (Kresimir 11. 12.): padajući izbornik umjesto kartica */}
            <div className="a-filter">
              <label>
                <span>{t("admin.start_s_igra")}</span>
                <select value={igra} onChange={(e) => setIgra(e.target.value)}>
                  <option value="">–</option>
                  {igreRedom(igre, (g) => g.kod, (g) => g.naziv).map((g) => (
                    <option key={g.kod} value={g.kod}>
                      {igraTekst(g.kod, g.naziv)}
                    </option>
                  ))}
                </select>
              </label>
            </div>
            {!igre.length && <p className="a-leise">{t("allgemein.laedt")}</p>}
          </>
        )}

        {/* 2 – raspon (proizvoljno, i budući dani) */}
        {korak === 2 && (
          <>
            <p className="a-leise a-klein">{t("admin.td_raspon_h")}</p>
            <div className="a-filter">
              <label>
                <span>{t("admin.app_gen_ab")}</span>
                <input type="date" value={von} onChange={(e) => setVon(e.target.value)} />
              </label>
              <label>
                <span>{t("admin.app_gen_bis")}</span>
                <input type="date" value={bis} min={von} onChange={(e) => setBis(e.target.value)} />
              </label>
            </div>
            {!rasponOk ? (
              <p className="a-meldung">{t("admin.td_raspon_fehler", { n: fmtZahl(MAX_TAGE) })}</p>
            ) : !rasporedAktuell ? (
              <p className="a-leise">{t("allgemein.laedt")}</p>
            ) : (
              <div className="a-stapel">
                <p className={tage.length ? "a-hinweisbox gruen" : "a-meldung"}>
                  {t("admin.td_raspon_stand", { mit: fmtZahl(tage.length), alle: fmtZahl(alleTage.length), ohne: fmtZahl(ohne.length), zukunft: fmtZahl(zukunft) })}
                </p>
                {ohne.length > 0 && (
                  <p className="a-leise a-klein">
                    {t("admin.td_raspon_ohne", { tage: raspone(ohne).slice(0, 8).join(", ") + (raspone(ohne).length > 8 ? " …" : "") })}{" "}
                    <Link href="/inhalte/spielplan/">{t("admin.td_zum_raspored")}</Link>
                  </p>
                )}
              </div>
            )}
          </>
        )}

        {/* 3 – parametri: svi parametri generiranja, svaki s objašnjenjem */}
        {korak === 3 && (
          <>
            <div className="a-regeln">
              {zahlFeld("admin.app_td_registriert", "admin.td_h_registriert", reg, setReg, 0, 500)}
              {zahlFeld("admin.app_td_gaeste", "admin.td_h_gaeste", gaeste, setGaeste, 0, 1000)}
              {zahlFeld("admin.app_td_pro_tag_von", "admin.td_h_pro_tag_von", min, setMin, 1, 2000)}
              {zahlFeld("admin.app_td_pro_tag_bis", "admin.td_h_pro_tag_bis", max, setMax, 1, 2000)}
              {zahlFeld("admin.app_td_ligen", "admin.td_h_ligen", ligen, setLigen, 0, 100)}
              {zahlFeld("admin.app_td_duelle", "admin.td_h_duelle", duelle, setDuelle, 0, 5000)}
              <div className="a-regel">
                <label htmlFor="a-td-sprachen">
                  <span>{t("admin.app_td_sprachen")}</span>
                  <span className="a-leise a-klein">{t("admin.app_td_sprachen_tipp")}</span>
                </label>
                <div className="a-regel-wert">
                  <input id="a-td-sprachen" value={sprachenText} onChange={(e) => setSprachenText(e.target.value)} placeholder="hr 30, en 10" />
                </div>
              </div>
              <div className="a-regel">
                <label htmlFor="a-td-tester">
                  <span>{t("admin.app_td_tester")}</span>
                  <span className="a-leise a-klein">{t("admin.app_td_tester_tipp")}</span>
                </label>
                <div className="a-regel-wert">
                  <input id="a-td-tester" type="text" inputMode="email" size={40} value={tester ?? ""} disabled={tester == null} onChange={(e) => setTester(e.target.value)} placeholder="ime@primjer.hr" />
                </div>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.app_td_ich_immer")}</p>
            {max < min && <p className="a-meldung">{t("admin.td_fehler_min_max")}</p>}
            {sprachen.reduce((a, x) => a + x.anteil, 0) > 100 && <p className="a-meldung">{t("admin.td_fehler_sprachen")}</p>}
          </>
        )}

        {/* 4 – pregled → pokreni (73-09: upis u živu bazu tek nakon ovog pregleda) */}
        {korak === 4 && (
          <>
            <ul className="a-klein">
              <li>{t("admin.td_p_igra", { igra: igraTekst(igra, igraObj?.naziv) })}</li>
              <li>{t("admin.td_p_tage", { n: fmtZahl(tage.length), von: datum(tage[0] ?? von), bis: datum(tage[tage.length - 1] ?? bis), zukunft: fmtZahl(zukunft), ohne: fmtZahl(ohne.length) })}</li>
              <li>{t("admin.td_p_spieler", { reg: fmtZahl(reg), gaeste: fmtZahl(gaeste) })}</li>
              <li>{t("admin.td_p_fahrten", { n: fmtZahl(fahrtenGeplant), min: fmtZahl(min), max: fmtZahl(max) })}</li>
              <li>{t("admin.td_p_sprachen", { sprachen: sprachen.length ? sprachen.map((x) => `${x.sprache} ${x.anteil} %`).join(", ") : "–", jezik: igraObj?.jezik ?? "–" })}</li>
              <li>{t("admin.td_p_ligen_duelle", { ligen: fmtZahl(ligen), duelle: fmtZahl(duelle) })}</li>
              <li>{t("admin.td_p_tester", { tester: tester?.trim() || "–" })}</li>
            </ul>
            <p className="a-meldung">{t("admin.td_p_warnung")}</p>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setKorak(3)}>
                {t("admin.td_zurueck")}
              </button>
              <button type="button" className="a-knopf haupt" disabled={laeuft || !tage.length || !paramOk} onClick={erzeugen}>
                {t("admin.app_td_erzeugen_ja")}
              </button>
            </div>
          </>
        )}

        {/* 5 – napredak i rezultat */}
        {korak === 5 && (
          <>
            {laeuft && !fs && <p className="a-leise">{t("allgemein.laedt")}</p>}
            {ergebnis && <p className={ergebnis.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{ergebnis.text}</p>}
            {/* 78-02: korak 5 otvoren iz adrese bez pokretanja → samo natrag / ispočetka */}
            {!laeuft && (
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" onClick={() => setKorak(4)}>
                  {t("admin.td_zurueck")}
                </button>
                <button type="button" className="a-knopf haupt" onClick={() => (setErgebnis(null), setKorak(1))}>
                  {t("admin.td_neu_beginnen")}
                </button>
              </div>
            )}
          </>
        )}
      </Carobnjak>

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
