"use client";
// Sprint 77-09: Inhalte › Raspored – raspored igre (daily_offers: igra + datum → ruta + paket), zamjena za Plan pitanja i Generator.
// 1 Stanje: do kada je raspored složen, dani unaprijed, rute karte i paketi jezika igre (samo izvori igre).
// 2 Čarobnjak „Složi raspored“ (78-02: okvir Carobnjak): 1 od + broj dana (+ zamijeni postojeće) · 2 pregled (novi / postojeći / s vožnjama)
//   · 3 napredak i rezultat → admin_raspored_anwenden po DIO dana (admin poziv ima 8 s).
//   Bez zadanih ruta / paketa baza uzima sljedeće po šifri (kružno, ponavljanje dopušteno).
// 3 Tablica po danima (admin_raspored); „Promijeni“ za dan bez vožnji → admin_raspored_tag (ruta i/ili paket).
import Link from "next/link";
import { Fragment, useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { useOrtNamen } from "@/lib/orte";
import { Carobnjak, useKorak } from "./Carobnjak";
import { rutenSlozen } from "./Rute";
import { frage } from "./Dialog";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, textDa } from "@web/lib/texte";

type Quelle = { quelle: string; izdanje: string };
type Igra = { kod: string; karta: string; zemlja: string | null; jezik: string; quellen: Quelle[] | null; prvi_dan_nr: number | null };
type Tag = { datum: string; tag: number; ruta: string | null; paket: string | null; von: string | null; ziel: string | null; km: number | null; status: string; fahrten: number }; // 95-01: dan bez rute
type Ruta = { kod: string; von: string; ziel: string; km: number | null };
type Paket = { kod: string; quelle: string; izdanje: string; runde: number; nr: number; fragen: string[] };
type Meldung = { text: string; fehler?: boolean; link?: { href: string; text: string } };
type Aendern = { datum: string; ruta: string; paket: string };

const TAG_MS = 86_400_000;
const DIO = 10; // dana po pozivu admin_raspored_anwenden
const MAX_TAGE = 400;
const VORHER = 7; // tablica: od danas − 7
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const tageZwischen = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / TAG_MS);
// današnji dan igre u zoni karte (kao game_today u bazi)
function heuteIn(zone: string | null): string {
  try {
    return new Intl.DateTimeFormat("en-CA", { timeZone: zone || "Europe/Berlin", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
  } catch {
    return new Date().toISOString().slice(0, 10);
  }
}
export const imIzvoru = (p: { quelle: string; izdanje: string }, q: Quelle[] | null) => (q ?? []).some((x) => x.quelle === p.quelle && x.izdanje === p.izdanje);
const statusText = (st: string) => (textDa(`admin.rsp_st_${st}`) ? t(`admin.rsp_st_${st}` as Parameters<typeof t>[0]) : st);
function fehlerText(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  if (/zajednicko:plan_fehlt/.test(m)) return t("admin.zp_fehler_plan"); // 87-08: zajednička igra bez plana za te dane
  return /admin:zeitraum/.test(m) ? t("admin.rsp_fehler_zeitraum") : aktionFehler(e);
}

export default function Raspored({ igra }: { igra: string }) {
  const [ig, setIg] = useState<Igra | null>(null);
  const [heute, setHeute] = useState("");
  const [tage, setTage] = useState<Tag[] | null>(null);
  const [rute, setRute] = useState<Ruta[]>([]);
  const [pakete, setPakete] = useState<Paket[]>([]);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [fortschritt, setFortschritt] = useState<{ n: number; von: number } | null>(null);
  const [erg, setErg] = useState<Record<string, number> | null>(null);
  // čarobnjak
  const [ab, setAb] = useState("");
  const [anzahl, setAnzahl] = useState(30);
  const [ersetzen, setErsetzen] = useState(false);
  const [loeschenAb, setLoeschenAb] = useState("");
  const [korak, setKorak] = useKorak(3, `korak-${igra}`); // više igara na stranici – korak po igri
  // tablica
  const [von, setVon] = useState("");
  const [aendern, setAendern] = useState<Aendern | null>(null);
  const ort = useOrtNamen(ig?.karta);

  const laden = useCallback(async () => {
    try {
      const { data, error } = await sb().from("igre").select("kod, karta, zemlja, jezik, quellen, prvi_dan_nr").eq("kod", igra).maybeSingle();
      if (error) throw new Error(error.message);
      if (!data) throw new Error("igra:nicht_gefunden");
      const i = data as Igra;
      const { data: k } = await sb().from("karte").select("zeitzone").eq("kod", i.karta).maybeSingle();
      const h = heuteIn((k as { zeitzone?: string } | null)?.zeitzone ?? null);
      const [ts, rs, ps] = await Promise.all([
        rpc<Tag[]>("admin_raspored", { p_igra: igra, p_ab: null, p_bis: null }),
        rpc<Ruta[]>("admin_rute", { p_karta: i.zemlja ?? i.karta }),
        rpc<Paket[]>("admin_pakete", { p_jezik: i.jezik }),
      ]);
      const alle = ts ?? [];
      setIg(i);
      setHeute(h);
      setTage(alle);
      setRute(rs ?? []);
      setPakete((ps ?? []).filter((p) => imIzvoru(p, i.quellen)));
      setVon((x) => x || plus(h, -VORHER));
      // zadano: dan nakon zadnjeg u rasporedu, ili danas
      const zadnji = alle.length ? alle[alle.length - 1].datum : null;
      setAb((x) => x || (zadnji && zadnji >= h ? plus(zadnji, 1) : h));
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
  }, [igra]);
  useEffect(() => void laden(), [laden]);

  if (!ig || !tage) return meldung ? <p className="a-meldung">{meldung.text}</p> : <section className="a-karte"><p className="a-leise">{t("allgemein.laedt")}</p></section>;

  const zadnji = tage.length ? tage[tage.length - 1].datum : null;
  const vorTage = zadnji ? Math.max(0, tageZwischen(heute, zadnji)) : 0;
  const runden = new Set(pakete.map((p) => `${p.quelle}|${p.izdanje}|${p.runde}`)).size;
  const fehlt: Meldung | null = !rute.length
    ? { text: t("admin.rsp_keine_rute"), fehler: true, link: { href: "/inhalte/rute/", text: t("admin.rsp_zu_rute") } }
    : !pakete.length
      ? { text: t("admin.rsp_keine_pakete"), fehler: true, link: { href: "/inhalte/pakete/", text: t("admin.rsp_zu_pakete") } }
      : null;
  const sichtbar = tage.filter((d) => d.datum >= von);
  // 78-02 pregled: što bi se dogodilo s danima raspona
  const bisNeu = ab ? plus(ab, anzahl - 1) : "";
  const imRaspon = ab ? tage.filter((d) => d.datum >= ab && d.datum <= bisNeu) : [];
  const mitFahrten = imRaspon.filter((d) => d.fahrten > 0).length;
  const vorhanden = imRaspon.length - mitFahrten;
  const neuTage = ab ? anzahl - imRaspon.length : 0;

  async function anwenden() {
    if (fehlt || !ab) return;
    if (ersetzen && !(await frage(t("admin.rsp_frage_ersetzen", { datum: datum(ab), n: fmtZahl(anzahl) }), t("admin.rsp_knopf")))) return;
    setKorak(3);
    setLaeuft(true);
    setMeldung(null);
    setErg(null);
    const summe: Record<string, number> = {};
    try {
      // po DIO dana; svaki poziv nastavlja iza zadnjeg dana prije svog početka (baza)
      for (let n = 0; n < anzahl; n += DIO) {
        setFortschritt({ n, von: anzahl });
        const r = await rpc<Record<string, number>>("admin_raspored_anwenden", {
          p_igra: igra,
          p_ab: plus(ab, n),
          p_tage: Math.min(DIO, anzahl - n),
          p_rute: null,
          p_pakete: null,
          p_ersetzen: ersetzen,
        });
        for (const [k, v] of Object.entries(r ?? {})) if (typeof v === "number") summe[k] = (summe[k] ?? 0) + v;
      }
      setErg(summe);
      if (summe.keine_ruta) setMeldung({ text: t("admin.rsp_keine_rute"), fehler: true, link: { href: "/inhalte/rute/", text: t("admin.rsp_zu_rute") } });
      else if (summe.kein_paket) setMeldung({ text: t("admin.rsp_keine_pakete"), fehler: true, link: { href: "/inhalte/pakete/", text: t("admin.rsp_zu_pakete") } });
      setAb("");
      await laden();
    } catch (e) {
      if (Object.keys(summe).length) setErg(summe);
      setMeldung({ text: fehlerText(e), fehler: true });
      void laden();
    } finally {
      setLaeuft(false);
      setFortschritt(null);
    }
  }

  async function tagSpeichern(a: Aendern, alt: Tag) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const st = await rpc<string>("admin_raspored_tag", {
        p_igra: igra,
        p_datum: a.datum,
        p_ruta: a.ruta && a.ruta !== alt.ruta ? a.ruta : null,
        p_paket: a.paket && a.paket !== alt.paket ? a.paket : null,
      });
      const ok = st === "neu" || st === "ersetzt";
      setMeldung({ text: ok ? t("admin.rsp_tag_gespeichert", { datum: datum(a.datum) }) : statusText(st), fehler: !ok });
      if (ok) setAendern(null);
      await laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // 78-06: kad nedostaju rute ili paketi – složi ih ovdje (rute: Edge „rute“; paketi: jedan krug po izvoru igre)
  async function vorratSlozi(art: "rute" | "pakete") {
    setLaeuft(true);
    setMeldung(null);
    try {
      if (art === "rute") {
        // 95-01: jedna ruta po datumu raspona čarobnjaka (isti generator kao Rute)
        // 96-13b: plan ruta zemlje (MT na IR-APEN)
        const r = await rutenSlozen(ig!.zemlja ?? ig!.karta, ab || heute, anzahl, false, (n, von) => setFortschritt({ n, von }));
        setFortschritt(null);
        setMeldung({ text: t("admin.rsp_rute_neu_ok", { n: fmtZahl(r.neu) }) });
      } else {
        const r = await rpc<{ krugovi: { pakete: number }[] }>("admin_pakete_igra", { p_igra: igra });
        setMeldung({ text: t("admin.rsp_pakete_neu_ok", { n: fmtZahl((r?.krugovi ?? []).reduce((a, k) => a + (k.pakete ?? 0), 0)) }) });
      }
      await laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // 78-06 (B6): budući dani bez vožnji od datuma (najranije sutra) – dani s vožnjama ostaju
  async function loeschen() {
    if (!loeschenAb) return;
    if (!(await frage(t("admin.rsp_loeschen_frage", { datum: datum(loeschenAb) }), t("admin.rsp_loeschen_knopf")))) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rpc<{ ab: string; geloescht: number; mit_fahrten: number }>("admin_raspored_loeschen", { p_igra: igra, p_ab: loeschenAb });
      setMeldung({ text: t("admin.rsp_loeschen_ok", { n: fmtZahl(r.geloescht), ab: datum(r.ab), fahrten: fmtZahl(r.mit_fahrten) }) });
      await laden();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  const rest = Object.entries(erg ?? {}).filter(([k]) => !["neu", "vorhanden", "ersetzt", "gesperrt", "keine_ruta", "kein_paket"].includes(k));

  return (
    <section className="a-karte a-stapel">
      {/* 1 – stanje igre */}
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.rsp_stand")}</h3>
        <Tipp text={t("admin.rsp_hinweis")} label={t("tipp.was_ist", { name: t("admin.rsp_titel") })} />
      </div>
      <p className="a-leise a-klein">{t("admin.rsp_igra", { igra: ig.kod, karta: ig.karta, jezik: ig.jezik, quellen: (ig.quellen ?? []).map((q) => `${q.quelle} · ed_${q.izdanje}`).join(", ") || "–" })}</p>
      <div className="a-kacheln a-kacheln-2">
        <div className="a-kachel">
          <span className="a-leise">{t("admin.rsp_bis")}</span>
          <b className={vorTage < 14 ? "a-warn" : undefined}>{datum(zadnji)}</b>
          <span className="a-leise">{t("admin.rsp_voraus", { n: fmtZahl(vorTage), heute: datum(heute) })}</span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.rsp_vorrat")}</span>
          <b>{t("admin.rsp_rute_n", { n: fmtZahl(rute.length) })}</b>
          <span className="a-leise">{t("admin.rsp_pakete_n", { n: fmtZahl(pakete.length), runden: fmtZahl(runden) })}</span>
        </div>
      </div>
      {fehlt && (
        <p className="a-hinweisbox">
          <span>
            {fehlt.text} <Link href={fehlt.link!.href}>{fehlt.link!.text}</Link>
          </span>
        </p>
      )}

      {/* 2 – čarobnjak (78-02) */}
      <Carobnjak
        titel={t("admin.rsp_titel")}
        koraci={[{ naslov: t("admin.rsp_s_zeitraum") }, { naslov: t("admin.rsp_s_pregled") }, { naslov: t("admin.rsp_s_ergebnis") }]}
        korak={korak}
        setKorak={setKorak}
        laeuft={laeuft}
        napredak={fortschritt ? { text: t("admin.pl_laeuft", { n: fmtZahl(fortschritt.n), von: fmtZahl(fortschritt.von) }), anteil: fortschritt.n / fortschritt.von } : null}
        izbor={korak > 1 && ab ? <span>{t("admin.rsp_p_zeitraum", { von: datum(ab), bis: datum(bisNeu), n: fmtZahl(anzahl) })}</span> : undefined}
        dalje={korak === 1 ? { ok: !!ab && !fehlt } : null}
      >
        {korak === 1 && (
          <>
            <div className="a-filter">
              <label>
                <span>{t("admin.pl_ab")}</span>
                <input type="date" value={ab} onChange={(e) => setAb(e.target.value)} />
                <span className="a-leise a-klein">{t("admin.pl_heute", { datum: datum(heute) })}</span>
              </label>
              <label>
                <span>{t("admin.pl_tage")}</span>
                <input className="a-schmal" type="number" min={1} max={MAX_TAGE} value={anzahl} onChange={(e) => setAnzahl(Math.max(1, Math.min(MAX_TAGE, Number(e.target.value) || 1)))} />
              </label>
              <label className="a-zeile">
                <input type="checkbox" checked={ersetzen} onChange={(e) => setErsetzen(e.target.checked)} /> {t("admin.rsp_ersetzen")}
              </label>
            </div>
            <p className="a-leise a-klein">{t("admin.rsp_info", { bis: ab ? datum(bisNeu) : "–" })}</p>
            {fehlt && (
              <div className="a-zeile">
                {!rute.length && (
                  <button type="button" className="a-knopf" disabled={laeuft} onClick={() => vorratSlozi("rute")}>
                    {t("admin.rsp_rute_slozi", { n: anzahl })}
                  </button>
                )}
                {rute.length > 0 && !pakete.length && (
                  <button type="button" className="a-knopf" disabled={laeuft} onClick={() => vorratSlozi("pakete")}>
                    {t("admin.rsp_pakete_slozi")}
                  </button>
                )}
              </div>
            )}
          </>
        )}
        {korak === 2 && (
          <>
            <ul className="a-klein">
              <li>{t("admin.rsp_p_neu", { n: fmtZahl(neuTage) })}</li>
              {vorhanden > 0 && <li>{t(ersetzen ? "admin.rsp_p_ersetzt" : "admin.rsp_p_bleiben", { n: fmtZahl(vorhanden) })}</li>}
              {mitFahrten > 0 && <li>{t("admin.rsp_p_gesperrt", { n: fmtZahl(mitFahrten) })}</li>}
              <li>{t("admin.rsp_p_vorrat", { rute: fmtZahl(rute.length), pakete: fmtZahl(pakete.length) })}</li>
            </ul>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setKorak(1)}>
                {t("admin.td_zurueck")}
              </button>
              <button type="button" className="a-knopf haupt" disabled={laeuft || !ab || !!fehlt || (!neuTage && !(ersetzen && vorhanden))} onClick={anwenden}>
                {t("admin.rsp_knopf")}
              </button>
            </div>
          </>
        )}
        {korak === 3 && (
          <>
            {erg && (
              <p className="a-hinweisbox gruen">
                <span>
                  {t("admin.rsp_erg", {
                    neu: fmtZahl(erg.neu ?? 0),
                    vorhanden: fmtZahl(erg.vorhanden ?? 0),
                    ersetzt: fmtZahl(erg.ersetzt ?? 0),
                    gesperrt: fmtZahl(erg.gesperrt ?? 0),
                  })}
                  {(erg.keine_ruta ?? 0) + (erg.kein_paket ?? 0) > 0 && ` · ${t("admin.rsp_erg_fehlt", { ruta: fmtZahl(erg.keine_ruta ?? 0), paket: fmtZahl(erg.kein_paket ?? 0) })}`}
                  {rest.length > 0 && ` · ${rest.map(([k, v]) => `${statusText(k)}: ${fmtZahl(v)}`).join(" · ")}`}
                </span>
              </p>
            )}
            {!laeuft && (
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf haupt" onClick={() => (setErg(null), setKorak(1))}>
                  {t("admin.td_neu_beginnen")}
                </button>
              </div>
            )}
          </>
        )}
      </Carobnjak>
      {meldung && (
        <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>
          {meldung.text}
          {meldung.link && (
            <>
              {" "}
              <Link href={meldung.link.href}>{meldung.link.text}</Link>
            </>
          )}
        </p>
      )}

      {/* 78-06: brisanje budućih dana bez vožnji */}
      <details className="a-stapel">
        <summary className="a-leise a-klein">{t("admin.rsp_loeschen_titel")}</summary>
        <div className="a-filter">
          <label>
            <span>{t("admin.pl_ab")}</span>
            <input type="date" value={loeschenAb} min={plus(heute, 1)} onChange={(e) => setLoeschenAb(e.target.value)} />
          </label>
          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf klein a-gefahr" disabled={laeuft || !loeschenAb} onClick={loeschen}>
              {t("admin.rsp_loeschen_knopf")}
            </button>
          </div>
        </div>
        <p className="a-leise a-klein">{t("admin.rsp_loeschen_info")}</p>
      </details>

      {/* 3 – raspored po danima */}
      <h4 className="a-zwischentitel">{t("admin.rsp_liste_titel")}</h4>
      <div className="a-filter">
        <label>
          <span>{t("admin.pl_ab")}</span>
          <input type="date" value={von} onChange={(e) => e.target.value && setVon(e.target.value)} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf klein" onClick={() => setVon(plus(von, -30))}>
            {t("admin.rsp_frueher", { n: 30 })}
          </button>
          <button type="button" className="a-knopf klein" onClick={() => setVon(plus(heute, -VORHER))}>
            {t("admin.rt_heute")}
          </button>
        </div>
      </div>
      {!sichtbar.length && <p className="a-leise">{t("admin.rsp_leer")}</p>}
      {sichtbar.length > 0 && (
        <div className="a-tab-scroll">
          <table className="a-tab a-links a-umbruch">
            <thead>
              <tr>
                <th>{t("admin.rt_datum")}</th>
                <th>{t("admin.rt_tag")}</th>
                <th>{t("admin.rsp_ruta")}</th>
                <th className="a-nw">{t("admin.rt_km")}</th>
                <th>{t("admin.rsp_paket")}</th>
                <th>{t("admin.rt_fahrten")}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {sichtbar.map((d) => (
                <Fragment key={d.datum}>
                  <tr>
                    <td className="a-nw">
                      {datum(d.datum)}
                      {d.datum === heute && (
                        <>
                          <br />
                          <b>{t("admin.rt_heute")}</b>
                        </>
                      )}
                    </td>
                    <td>{fmtZahl(d.tag)}</td>
                    <td className="a-rt-strecke">
                      {d.ruta ? (
                        <>
                          <span className="a-leise a-klein">{d.ruta}</span>
                          <br />
                          <b>{ort(d.von!)}</b> → <b>{ort(d.ziel!)}</b>
                        </>
                      ) : (
                        <span className="a-warn">{t("admin.rt_bez_rute")}</span>
                      )}
                    </td>
                    <td className="a-nw">{d.km != null ? fmtZahl(d.km) : "–"}</td>
                    <td className="a-nw">{d.paket ?? "–"}</td>
                    <td>{fmtZahl(d.fahrten)}</td>
                    <td className="a-nw">
                      {!d.fahrten && (
                        <button
                          type="button"
                          className="a-knopf klein"
                          disabled={laeuft}
                          onClick={() => (setMeldung(null), setAendern(aendern?.datum === d.datum ? null : { datum: d.datum, ruta: d.ruta ?? "", paket: d.paket ?? "" }))}
                        >
                          {t("admin.rt_aendern")}
                        </button>
                      )}
                    </td>
                  </tr>
                  {aendern?.datum === d.datum && (
                    <tr>
                      <td colSpan={7}>
                        <div className="a-filter">
                          <label>
                            <span>{t("admin.rsp_ruta")}</span>
                            <select value={aendern.ruta} onChange={(e) => setAendern({ ...aendern, ruta: e.target.value })}>
                              {rute.map((r) => (
                                <option key={r.kod} value={r.kod}>
                                  {r.kod} · {ort(r.von)} → {ort(r.ziel)}
                                  {r.km != null ? ` · ${fmtZahl(r.km)} km` : ""}
                                </option>
                              ))}
                            </select>
                          </label>
                          <label>
                            <span>{t("admin.rsp_paket")}</span>
                            <select value={aendern.paket} onChange={(e) => setAendern({ ...aendern, paket: e.target.value })}>
                              {!aendern.paket && <option value="">–</option>}
                              {pakete.map((p) => (
                                <option key={p.kod} value={p.kod}>
                                  {p.kod} · {p.quelle} · ed_{p.izdanje} · {t("admin.pkt_runde_kurz", { n: fmtZahl(p.runde) })}
                                </option>
                              ))}
                            </select>
                          </label>
                          <div className="a-zeile-rechts">
                            <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => setAendern(null)}>
                              {t("allgemein.abbrechen")}
                            </button>
                            <button
                              type="button"
                              className="a-knopf klein haupt"
                              disabled={laeuft || (aendern.ruta === d.ruta && aendern.paket === (d.paket ?? ""))}
                              onClick={() => tagSpeichern(aendern, d)}
                            >
                              {t("allgemein.speichern")}
                            </button>
                          </div>
                        </div>
                        <p className="a-leise a-klein">{t("admin.rsp_aendern_hinweis")}</p>
                      </td>
                    </tr>
                  )}
                </Fragment>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}

