"use client";
// Sprint 74-06 (Kresimir 9. 12. 2026: „rute trebamo izdvojiti svakako kao posebnu karticu gore“): Inhalte › Rute.
// 77-09: novi model – ruta pripada KARTI (DE/HR/GB), bez datuma (baza: rute, šifra HR-R00042). Dan dobiva rutu u kartici Raspored
// (tamo je i promjena rute jednog dana). Popis: admin_rute(karta). Radnje: Edge fahrt „rute“ (složi N ruta generatorom) i
// „ruta_neu“ (ručna ruta u prozoru s kartom: prijedlog → spremanje kao nova šifra).
import { useCallback, useEffect, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { useNetz, useOrtNamen } from "@/lib/orte";
import RutenKarte, { type RutenWahl, type Vorschlag } from "./RutenKarte";
import { fmtDatum, fmtZahl, t, textDa } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Meldung = { text: string; fehler?: boolean };
type Regeln = { min_km: number; max_km: number; min_luft: number };
type KartaZeile = { kod: string; naziv: string; aktiv: boolean; reihenfolge: number | null; trasse: Regeln | null };
type Ruta = { kod: string; von: string; ziel: string; km: number | null; ueber: string[]; ids: string[]; quelle: string };
const SEITE = 50; // „Učitaj još“ po 50 ruta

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

function RutenDerKarte({ karta }: { karta: KartaZeile }) {
  const [rute, setRute] = useState<Ruta[] | null>(null);
  const [zeigen, setZeigen] = useState(SEITE);
  const [anzahl, setAnzahl] = useState(30);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const netz = useNetz(karta.kod);
  const ort = useOrtNamen(karta.kod);
  const [wahl, setWahl] = useState<RutenWahl | null>(null); // nova ruta (prozor s kartom)
  const [ansicht, setAnsicht] = useState<Ruta | null>(null); // postojeća ruta na karti

  const laden = useCallback(() => {
    rpc<Ruta[]>("admin_rute", { p_karta: karta.kod })
      .then((r) => setRute(r ?? []))
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [karta.kod]);
  useEffect(() => {
    setRute(null);
    setZeigen(SEITE);
    setMeldung(null);
    laden();
  }, [laden]);

  async function erzeugen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await fahrt<{ neu: number; kodovi: string[] }>({ aktion: "rute", karta: karta.kod, anzahl });
      setMeldung({
        text: r.neu ? t("admin.rt_erzeugt", { n: fmtZahl(r.neu), von: r.kodovi[0] ?? "", bis: r.kodovi.at(-1) ?? "" }) : t("admin.rt_erzeugt_nichts"),
      });
      laden();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // prijedlog: isti izbor + seed → spremanje ponavlja isti upit, pa se sprema točno prikazana ruta
  const wunsch = (w: RutenWahl) => ({ karta: karta.kod, von: w.von || null, ziel: w.ziel || null, seed: w.seed || null });
  async function vorschlagen(w: RutenWahl) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await fahrt<{ vorschau: Vorschlag }>({ aktion: "ruta_neu", ...wunsch(w), speichern: false });
      setWahl({ ...w, vorschlag: r.vorschau });
    } catch (e) {
      setWahl({ ...w, vorschlag: null });
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  async function speichern(w: RutenWahl) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await fahrt<{ gespeichert: boolean; kod: string; ruta: Vorschlag }>({ aktion: "ruta_neu", ...wunsch(w), speichern: true });
      setMeldung({ text: t("admin.rt_neu_gespeichert", { kod: r.kod, von: ort(r.ruta.von), ziel: ort(r.ruta.ziel) }) });
      setWahl(null);
      laden();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  const r = karta.trasse;
  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.app_gen_strecken_titel")}</h3>
        <Tipp text={t("admin.rt_hinweis_karta")} label={t("tipp.was_ist", { name: t("admin.app_gen_strecken_titel") })} />
      </div>
      <div className="a-kacheln a-kacheln-2">
        <div className="a-kachel">
          <span className="a-leise">{t("admin.app_gen_strecken_titel")}</span>
          <b>{rute ? fmtZahl(rute.length) : "…"}</b>
          <span className="a-leise">{karta.naziv}</span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.rt_netz")}</span>
          <b>{fmtZahl(netz.orte.length)}</b>
          <span className="a-leise">{t("admin.app_gen_netz", { orte: fmtZahl(netz.orte.length), kanten: fmtZahl(netz.kanten.length) })}</span>
        </div>
      </div>

      {meldung && !wahl && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}

      {/* složi N ruta (generator, iza postojećih šifri) */}
      <div className="a-filter">
        <label>
          <span>{t("admin.rt_erzeugen_label")}</span>
          <input className="a-schmal" type="number" min={1} max={500} value={anzahl} onChange={(e) => setAnzahl(Math.min(500, Math.max(1, Number(e.target.value) || 1)))} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf haupt" disabled={laeuft || !netz.orte.length} onClick={erzeugen}>
            {t("admin.rt_erzeugen_knopf")}
          </button>
          <button
            type="button"
            className="a-knopf"
            disabled={laeuft || !netz.orte.length}
            onClick={() => (setMeldung(null), setWahl({ von: "", ziel: "", seed: "", alt: [], vorschlag: null }))}
          >
            {t("admin.rt_neu_knopf")}
          </button>
        </div>
      </div>
      <p className="a-leise a-klein">
        {r ? t("admin.app_gen_strecken_regeln", { min: fmtZahl(r.min_km), max: fmtZahl(r.max_km), luft: fmtZahl(r.min_luft) }) + " " : ""}
        {t("admin.rt_regeln_info")}
      </p>

      {rute && !rute.length && <p className="a-leise">{t("admin.rt_leer_karta")}</p>}
      {!rute && !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>}
      {rute && rute.length > 0 && (
        <div className="a-tab-scroll">
          <table className="a-tab a-links a-umbruch">
            <thead>
              <tr>
                <th>{t("admin.rt_kod")}</th>
                <th>{t("admin.rt_strecke")}</th>
                <th>{t("admin.rt_bahnhoefe")}</th>
                <th className="a-nw">{t("admin.rt_km")}</th>
                <th>{t("admin.rt_quelle")}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {rute.slice(0, zeigen).map((x) => (
                <tr key={x.kod}>
                  <td className="a-nw">{x.kod}</td>
                  <td className="a-rt-strecke">
                    <b>{ort(x.von)}</b> → <b>{ort(x.ziel)}</b>
                  </td>
                  <td className="a-rt-orte">{x.ids.map(ort).join(" · ")}</td>
                  <td className="a-nw">{x.km != null ? fmtZahl(Number(x.km)) : "–"}</td>
                  <td className="a-nw">{t(x.quelle === "rucno" ? "admin.rt_quelle_rucno" : "admin.rt_quelle_generator")}</td>
                  <td className="a-nw">
                    <button type="button" className="a-knopf klein" onClick={() => setAnsicht(x)}>
                      {t("admin.rt_zeigen")}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {rute && rute.length > zeigen && (
        <div className="a-zeile">
          <button type="button" className="a-knopf klein" onClick={() => setZeigen((n) => n + SEITE)}>
            {t("admin.ui_mehr")}
          </button>
          <span className="a-leise a-klein">
            {fmtZahl(zeigen)} / {fmtZahl(rute.length)}
          </span>
        </div>
      )}

      {/* nova ruta u prozoru s kartom */}
      {wahl && (
        <RutenKarte
          karta={karta.kod}
          netz={netz}
          a={wahl}
          titel={t("admin.rt_neu_titel", { karta: karta.naziv })}
          laeuft={laeuft}
          fehler={meldung?.fehler ? meldung.text : null}
          ort={ort}
          setA={(a) => (setMeldung(null), setWahl(a))}
          vorschlagen={vorschlagen}
          speichern={speichern}
          schliessen={() => (setMeldung(null), setWahl(null))}
        />
      )}
      {/* postojeća ruta na karti (samo prikaz) */}
      {ansicht && (
        <RutenKarte
          karta={karta.kod}
          netz={netz}
          a={{ von: ansicht.von, ziel: ansicht.ziel, seed: "", alt: ansicht.ids, vorschlag: null }}
          titel={t("admin.rt_ansicht_titel", { kod: ansicht.kod })}
          laeuft={false}
          fehler={null}
          ort={ort}
          schliessen={() => setAnsicht(null)}
        />
      )}
    </section>
  );
}

export default function Rute() {
  const { spiel } = useAdmin();
  const [karten, setKarten] = useState<KartaZeile[] | null>(null);
  const [karta, setKarta] = useState("");
  const [fehler, setFehler] = useState<string | null>(null);

  // karte (DE/HR/GB); zadano: karta igre iz zaglavlja, inače prva aktivna
  useEffect(() => {
    let aktiv = true;
    Promise.all([
      sb().from("karte").select("kod, naziv, aktiv, reihenfolge, trasse").order("reihenfolge", { nullsFirst: false }).order("kod"),
      spiel ? sb().from("igre").select("karta").eq("kod", spiel).maybeSingle() : Promise.resolve({ data: null, error: null }),
    ])
      .then(([k, i]) => {
        if (!aktiv) return;
        if (k.error) throw k.error;
        const liste = (k.data ?? []) as KartaZeile[];
        setKarten(liste);
        const vonSpiel = (i.data as { karta?: string } | null)?.karta;
        setKarta(vonSpiel && liste.some((x) => x.kod === vonSpiel) ? vonSpiel : (liste.find((x) => x.aktiv) ?? liste[0])?.kod ?? "");
      })
      .catch((e) => aktiv && setFehler(aktionFehler(e)));
    return () => {
      aktiv = false;
    };
  }, [spiel]);

  const k = karten?.find((x) => x.kod === karta);
  return (
    <Gruppe bereich="inhalte">
      {fehler && <p className="a-meldung">{fehler}</p>}
      {!karten && !fehler && (
        <section className="a-karte">
          <p className="a-leise">{t("allgemein.laedt")}</p>
        </section>
      )}
      {karten && (
        <div className="a-filter">
          <label>
            <span>{t("admin.rt_karta_label")}</span>
            <select value={karta} onChange={(e) => setKarta(e.target.value)}>
              {abc(karten, (x) => x.naziv).map((x) => (
                <option key={x.kod} value={x.kod}>
                  {x.naziv} ({x.kod}){x.aktiv ? "" : ` · ${t("admin.rt_karta_inaktiv")}`}
                </option>
              ))}
            </select>
          </label>
        </div>
      )}
      {k && <RutenDerKarte key={k.kod} karta={k} />}
    </Gruppe>
  );
}
