"use client";
// Sprint 74-06 (Kresimir 9. 12. 2026: „rute trebamo izdvojiti svakako kao posebnu karticu gore“): Inhalte › Rute.
// Trasa = redoslijed 8 povezanih kolodvora za jedan dan, po karti (igri) – neovisna o pitanjima (Plan pitanja).
// Stanje: admin_generator_stand (trase do, dani s trasom, mreža) i admin_plan_pruefen (rupe u trasama).
// Radnja: Edge Function fahrt, radnja „trassen“ – najprije rupe od Taga 1, zatim N novih dana (mreža iz baze); postojeće trase ostaju.
// 57-11: „trassen_ersetzen“ – nove rute od izabranog dana po trenutnim pravilima (nakon promjene duljine rute na Mreži).
import { useCallback, useEffect, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { frage } from "./Dialog";
import { useNetz, useOrtNamen } from "@/lib/orte";
import RutenKarte, { type Aendern, type Vorschlag } from "./RutenKarte";
import { fmtDatum, fmtZahl, t, textDa, tn, uiSprache } from "@web/lib/texte";

type Stand = { trassen_bis: string | null; trassen_tage: number; netz_orte?: number; netz_kanten?: number; trasse?: { min_km: number; max_km: number; min_luft: number } };
type Pruefung = { heute: string; trassen_luecken: { anzahl: number; daten: string[] } };
type Meldung = { text: string; fehler?: boolean };
// 74-06b/c: rute po danima (admin_trassen_liste) i karta na koju se odnose (spiele.land)
type Karta = { spiel: string; name: string; land: string | null; orte: number };
type TagRoute = { tag: number; datum: string; von: string; ziel: string; ids: string[]; km: number | null; tag_da: boolean; fahrten: number };
const LISTE_TAGE = 30;
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * 86_400_000).toISOString().slice(0, 10);
function landName(land: string | null): string {
  if (!land) return "–";
  try {
    return new Intl.DisplayNames([uiSprache() || "de-DE"], { type: "region" }).of(land) ?? land;
  } catch {
    return land;
  }
}

const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const kurz = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", timeZone: "UTC" });
const tageZwischen = (von: string, bis: string) => Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${von}T12:00:00Z`)) / 86_400_000);
export const ROUTEN_WARNUNG_TAGE = 60; // manje od toga trasa unaprijed → upozorenje (Rute i Stanje igre)

// poziv Edge Function fahrt; greška dolazi kao JSON { fehler } (kod)
async function fahrt<T>(body: Record<string, unknown>): Promise<T> {
  const { data, error } = await sb().functions.invoke("fahrt", { body });
  if (error) {
    const ctx = (error as { context?: Response }).context;
    const grund = ctx ? await ctx.json().then((x: { fehler?: string }) => x.fehler).catch(() => null) : null;
    throw new Error(grund ?? error.message);
  }
  return data as T;
}
const rtFehler = (e: unknown) => {
  const kod = e instanceof Error ? e.message : "";
  return textDa(`admin.rt_fehler_${kod}`) ? t(`admin.rt_fehler_${kod}` as Parameters<typeof t>[0]) : aktionFehler(e);
};

// zajedničko s Generator.tsx (upozorenja u Stanju igre)
export async function streckenErzeugen(spiel: string, dazu: number): Promise<string> {
  const r = await fahrt<{ neu: number; luecken: number; bis: string | null }>({ aktion: "trassen", spiel, tage: dazu });
  return r.neu ? t("admin.app_gen_strecken_ergebnis", { n: fmtZahl(r.neu), luecken: fmtZahl(r.luecken), bis: datum(r.bis) }) : t("admin.app_gen_strecken_nichts");
}

function RutenSpiel({ spiel }: { spiel: string }) {
  const [s, setS] = useState<Stand | null>(null);
  const [p, setP] = useState<Pruefung | null>(null);
  const [tage, setTage] = useState(100);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [von, setVon] = useState("");
  const [liste, setListe] = useState<{ karta: Karta | null; tage: TagRoute[] } | null>(null);
  const ort = useOrtNamen(spiel);
  const netz = useNetz(spiel);
  const [aendern, setAendern] = useState<Aendern | null>(null);
  const [ersetzenAb, setErsetzenAb] = useState("");

  const laden = useCallback(() => {
    Promise.all([rpc<Stand[]>("admin_generator_stand", { p_spiel: spiel }), rpc<Pruefung>("admin_plan_pruefen", { p_spiel: spiel })])
      .then(([st, pr]) => {
        setS(st[0] ?? null);
        setP(pr);
        setVon((x) => x || pr.heute);
        setErsetzenAb((x) => x || pr.heute);
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [spiel]);
  useEffect(() => laden(), [laden]);
  const listeLaden = useCallback(() => {
    if (!von) return;
    rpc<{ karta: Karta | null; tage: TagRoute[] }>("admin_trassen_liste", { p_spiel: spiel, p_ab: von, p_tage: LISTE_TAGE })
      .then(setListe)
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [spiel, von]);
  useEffect(() => listeLaden(), [listeLaden]);

  async function erzeugen(dazu: number) {
    setLaeuft(true);
    setMeldung(null);
    try {
      setMeldung({ text: await streckenErzeugen(spiel, dazu) });
      laden();
      listeLaden();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // 57-11: nove rute od dana po trenutnim pravilima (dani s vožnjama ostaju; složeni dani zadržavaju pitanja)
  async function ersetzen() {
    if (!ersetzenAb || !(await frage(t("admin.rt_ersetzen_frage", { datum: datum(ersetzenAb) }), t("admin.rt_ersetzen_knopf")))) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await fahrt<{ neu: number; tage: number; gesperrt: number }>({ aktion: "trassen_ersetzen", spiel, ab: ersetzenAb });
      setMeldung({ text: t("admin.rt_ersetzt", { n: fmtZahl(r.neu), datum: datum(ersetzenAb), tage: fmtZahl(r.tage), gesperrt: fmtZahl(r.gesperrt) }) });
      laden();
      listeLaden();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // 74-06d: prijedlog (isti izbor + seed → spremanje ponavlja isti upit, pa se sprema točno prikazana ruta)
  async function vorschlagen(a: Aendern) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await fahrt<{ vorschau: Vorschlag }>({ aktion: "trasse_aendern", spiel, datum: a.datum, von: a.von || null, ziel: a.ziel || null, seed: a.seed || null });
      setAendern({ ...a, vorschlag: r.vorschau });
    } catch (e) {
      setAendern({ ...a, vorschlag: null });
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  async function speichern(a: Aendern) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await fahrt<{ trasse: Vorschlag }>({ aktion: "trasse_aendern", spiel, datum: a.datum, von: a.von || null, ziel: a.ziel || null, seed: a.seed || null, speichern: true });
      setMeldung({ text: t("admin.rt_gespeichert", { datum: datum(a.datum), von: ort(r.trasse.von), ziel: ort(r.trasse.ziel) }) });
      setAendern(null);
      listeLaden();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  if (!s || !p) return meldung ? <p className="a-meldung">{meldung.text}</p> : <section className="a-karte"><p className="a-leise">{t("allgemein.laedt")}</p></section>;
  const vorTage = s.trassen_bis ? tageZwischen(p.heute, s.trassen_bis) : -1;
  const luecken = p.trassen_luecken;

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.app_gen_strecken_titel")}</h3>
        <Tipp text={t("admin.rt_hinweis")} label={t("tipp.was_ist", { name: t("admin.app_gen_strecken_titel") })} />
      </div>
      {liste?.karta && <p className="a-leise">{t("admin.rt_karta", { land: landName(liste.karta.land), spiel: liste.karta.spiel })}</p>}
      <div className="a-kacheln a-kacheln-2">
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_trassen")}</span>
          <b className={vorTage < ROUTEN_WARNUNG_TAGE ? "a-warn" : undefined}>{datum(s.trassen_bis)}</b>
          <span className="a-leise">{t("admin.app_gen_trassen_u", { n: fmtZahl(s.trassen_tage) })}</span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.rt_netz")}</span>
          <b>{fmtZahl(s.netz_orte ?? 0)}</b>
          <span className="a-leise">{s.netz_orte != null ? t("admin.app_gen_netz", { orte: fmtZahl(s.netz_orte), kanten: fmtZahl(s.netz_kanten ?? 0) }) : "–"}</span>
        </div>
      </div>

      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {luecken.anzahl > 0 && (
        <div className="a-hinweisbox">
          <div className="a-nav-zeile">
            <span>{tn("admin.app_gen_p_trassen", luecken.anzahl, { beispiele: luecken.daten.map(kurz).join(", ") + (luecken.anzahl > luecken.daten.length ? " …" : "") })}</span>
            <button type="button" className="a-knopf klein haupt" disabled={laeuft} onClick={() => erzeugen(0)}>
              {t("admin.app_gen_p_trassen_knopf")}
            </button>
          </div>
        </div>
      )}
      {vorTage < ROUTEN_WARNUNG_TAGE && <p className="a-hinweisbox">{tn("admin.app_gen_p_strecken", Math.max(0, vorTage))}</p>}

      <div className="a-filter">
        <label>
          <span>{t("admin.app_gen_strecken_label")}</span>
          <input className="a-schmal" type="number" min={0} max={800} value={tage} onChange={(e) => setTage(Math.min(800, Math.max(0, Number(e.target.value) || 0)))} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf haupt" disabled={laeuft || !s.netz_orte} onClick={() => erzeugen(tage)}>
            {t("admin.app_gen_strecken_knopf")}
          </button>
        </div>
      </div>
      <p className="a-leise a-klein">
        {s.trasse ? t("admin.app_gen_strecken_regeln", { min: fmtZahl(s.trasse.min_km), max: fmtZahl(s.trasse.max_km), luft: fmtZahl(s.trasse.min_luft) }) + " " : ""}
        {t("admin.app_gen_strecken_info")}
      </p>

      {/* 57-11: nove rute od dana (nakon promjene pravila rute na Mreži) */}
      <h4 className="a-zwischentitel">{t("admin.rt_ersetzen_titel")}</h4>
      <div className="a-filter">
        <label>
          <span>{t("admin.rt_ersetzen_ab")}</span>
          <input type="date" min={p.heute} value={ersetzenAb} onChange={(e) => e.target.value && setErsetzenAb(e.target.value)} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf haupt" disabled={laeuft || !s.netz_orte || !ersetzenAb || ersetzenAb < p.heute} onClick={ersetzen}>
            {t("admin.rt_ersetzen_knopf")}
          </button>
        </div>
      </div>
      <p className="a-leise a-klein">{t("admin.rt_ersetzen_info")}</p>

      {/* 74-06b: rute po danima – 30 dana od izabranog datuma */}
      <h4 className="a-zwischentitel">{t("admin.rt_liste_titel")}</h4>
      <div className="a-filter">
        <label>
          <span>{t("admin.pl_ab")}</span>
          <input type="date" value={von} onChange={(e) => e.target.value && setVon(e.target.value)} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf klein" onClick={() => setVon(plus(von, -LISTE_TAGE))}>
            {t("admin.rt_frueher", { n: LISTE_TAGE })}
          </button>
          <button type="button" className="a-knopf klein" onClick={() => setVon(plus(von, LISTE_TAGE))}>
            {t("admin.rt_spaeter", { n: LISTE_TAGE })}
          </button>
        </div>
      </div>
      {liste && !liste.tage.length && <p className="a-leise">{t("admin.rt_leer")}</p>}
      {liste && liste.tage.length > 0 && (
        <div className="a-tab-scroll">
          <table className="a-tab a-links a-umbruch">
            <thead>
              <tr>
                <th>{t("admin.rt_tag")}</th>
                <th>{t("admin.rt_datum")}</th>
                <th>{t("admin.rt_strecke")}</th>
                <th>{t("admin.rt_bahnhoefe")}</th>
                <th className="a-nw">{t("admin.rt_km")}</th>
                <th>{t("admin.rt_fahrten")}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {liste.tage.map((r) => (
                <tr key={r.datum}>
                  <td>{fmtZahl(r.tag)}</td>
                  <td className="a-nw">
                    {datum(r.datum)}
                    {r.datum === p.heute && (
                      <>
                        <br />
                        <b>{t("admin.rt_heute")}</b>
                      </>
                    )}
                  </td>
                  <td className="a-rt-strecke">
                    <b>{ort(r.von)}</b> → <b>{ort(r.ziel)}</b>
                  </td>
                  <td className="a-rt-orte">{r.ids.map(ort).join(" · ")}</td>
                  <td className="a-nw">{r.km != null ? fmtZahl(r.km) : "–"}</td>
                  <td>{r.tag_da ? fmtZahl(r.fahrten) : <span className="a-leise a-klein">{t("admin.rt_ohne_tag")}</span>}</td>
                  <td className="a-nw">
                    {r.datum >= p.heute && !r.fahrten && (
                      <button
                        type="button"
                        className="a-knopf klein"
                        disabled={laeuft}
                        onClick={() => (setMeldung(null), setAendern({ datum: r.datum, von: r.von, ziel: r.ziel, seed: "", alt: r.ids, vorschlag: null }))}
                      >
                        {t("admin.rt_aendern")}
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* 74-06e: promjena rute u prozoru s kartom */}
      {aendern && (
        <RutenKarte
          spiel={spiel}
          netz={netz}
          a={aendern}
          datumText={datum(aendern.datum)}
          laeuft={laeuft}
          fehler={meldung?.fehler ? meldung.text : null}
          ort={ort}
          setA={(a) => (setMeldung(null), setAendern(a))}
          vorschlagen={vorschlagen}
          speichern={speichern}
          schliessen={() => (setMeldung(null), setAendern(null))}
        />
      )}
    </section>
  );
}

export default function Rute() {
  const { ich, spiel } = useAdmin();
  const spiele = spiel ? ich.spiele.filter((s) => s.id === spiel) : ich.spiele;
  return (
    <Gruppe bereich="inhalte">
      {spiele.map((s) => (
        <div key={s.id} className="a-stapel">
          {spiele.length > 1 && <h2 className="a-zwischentitel">{s.name}</h2>}
          <RutenSpiel spiel={s.id} />
        </div>
      ))}
    </Gruppe>
  );
}
