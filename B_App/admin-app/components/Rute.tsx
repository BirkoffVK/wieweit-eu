"use client";
// Sprint 74-06 (Kresimir 9. 12. 2026: „rute trebamo izdvojiti svakako kao posebnu karticu gore“): Inhalte › Rute.
// 77-09: novi model – ruta pripada KARTI (DE/HR/GB), bez datuma (baza: rute, šifra HR-R00042). Dan dobiva rutu u kartici Raspored
// (tamo je i promjena rute jednog dana). Popis: admin_rute(karta). Radnje: Edge fahrt „rute“ (složi N ruta generatorom) i
// „ruta_neu“ (ručna ruta u prozoru s kartom: prijedlog → spremanje kao nova šifra).
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { kartaNaziv, useKarta } from "@/lib/igre";
import { frage } from "./Dialog";
import { GlavnoMjesto } from "./GlavnoMjesto";
import { Gruppe } from "./Gruppe";
import { KartaIzbor } from "./KartaIzbor";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { useNetz, useOrtNamen } from "@/lib/orte";
import RutenKarte, { type RutenWahl, type Vorschlag } from "./RutenKarte";
import { fmtDatum, fmtZahl, t, textDa } from "@web/lib/texte";

type Meldung = { text: string; fehler?: boolean };
type Regeln = { min_km: number; max_km: number; min_luft: number };
export type KartaZeile = { kod: string; naziv: string; aktiv: boolean; reihenfolge: number | null; trasse: Regeln | null; nac_karta: string | null };
type Ruta = { kod: string; von: string; ziel: string; km: number | null; ueber: string[]; ids: string[]; quelle: string };
const SEITE = 50; // „Učitaj još“ po 50 ruta
// 95-01: plan karte (karta + datum → ruta), admin_rute_stanje
type Stanje = { rute: number; heute: string; plan_od: string | null; plan_do: string | null; plan_dana: number; plan_od_danas: number };
const DIO = 14; // dana po pozivu Edge „rute“
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * 86_400_000).toISOString().slice(0, 10);
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");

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
export const rtFehler = (e: unknown) => {
  const kod = e instanceof Error ? e.message : "";
  return textDa(`admin.rt_fehler_${kod}`) ? t(`admin.rt_fehler_${kod}` as Parameters<typeof t>[0]) : aktionFehler(e);
};

// 95-01 (Kresimir 17. 12. 2026): „Složi rute“ – od datuma, broj dana, pregazi dane bez vožnji. Jedna nova ruta po datumu u plan karte i na dan
// svih igara karte (Edge fahrt „rute“ po DIO dana). Isti poziv u Rute, čarobnjacima i Rasporedu.
export async function rutenSlozen(karta: string, od: string, dana: number, pregazi: boolean, napredak?: (n: number, von: number) => void) {
  const kodovi: string[] = [];
  for (let n = 0; n < dana; n += DIO) {
    napredak?.(n, dana);
    const r = await fahrt<{ neu: number; kodovi: string[] }>({ aktion: "rute", karta, od: plus(od, n), dana: Math.min(DIO, dana - n), pregazi });
    kodovi.push(...(r.kodovi ?? []));
  }
  return { neu: kodovi.length, kodovi };
}

// 108-05 (Kresimir 27. 12. 2026): nove rute bez datuma u niz plana (Edge fahrt „rute_niz“, po DIO ruta); datum dobivaju tek u rasporedu
export async function rutenNizSlozen(plan: string, broj: number, napredak?: (n: number) => void) {
  let neu = 0;
  for (let n = 0; n < broj; n += DIO) {
    napredak?.(n);
    const r = await fahrt<{ neu: number }>({ aktion: "rute_niz", karta: plan, broj: Math.min(DIO, broj - n) });
    if (!r.neu) break;
    neu += r.neu;
  }
  return neu;
}

const zadanoOd = (s: Stanje) => (s.plan_do && s.plan_do >= s.heute ? plus(s.plan_do, 1) : s.heute); // dan nakon zadnjeg u planu, ne prije danas

function StanjeKacheln({ stanje, naziv }: { stanje: Stanje | null; naziv: string }) {
  return (
    <div className="a-kacheln a-kacheln-2">
      <div className="a-kachel">
        <span className="a-leise">{t("admin.app_gen_strecken_titel")}</span>
        <b>{stanje ? fmtZahl(stanje.rute) : "…"}</b>
        <span className="a-leise">{naziv}</span>
      </div>
      <div className="a-kachel">
        <span className="a-leise">{t("admin.rt_plan")}</span>
        <b>{stanje ? (stanje.plan_dana ? `${datum(stanje.plan_od)} – ${datum(stanje.plan_do)}` : t("admin.rt_plan_leer")) : "…"}</b>
        <span className="a-leise">{stanje ? t("admin.rt_plan_h", { n: fmtZahl(stanje.plan_od_danas), heute: datum(stanje.heute) }) : ""}</span>
      </div>
    </div>
  );
}

// 107-10 / 107-15 (Kresimir 27. 12. 2026): korak „Rute“ u čarobnjacima – stanje, jedan glavni gumb i poveznica na Karte › Rute (popis ruta,
// ručna ruta, brisanje i „pregazi“ samo ondje). plan = karta plana ruta (zemlja, i kad vozi na karti IR lige).
export function RuteSazetak({ plan, naziv, onChange }: { plan: string; naziv?: string; onChange?: () => void }) {
  const [stanje, setStanje] = useState<Stanje | null>(null);
  const [od, setOd] = useState("");
  const [dana, setDana] = useState(30);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const laden = useCallback(
    () =>
      rpc<Stanje>("admin_rute_stanje", { p_karta: plan })
        .then((s) => (setStanje(s), setOd(zadanoOd(s))))
        .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true })),
    [plan],
  );
  useEffect(() => void laden(), [laden]);
  async function slozi() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rutenSlozen(plan, od, dana, false, (n, von) => setMeldung({ text: t("admin.rt_erzeugen_laeuft", { n: fmtZahl(n), von: fmtZahl(von) }) }));
      setMeldung({ text: r.neu ? t("admin.rt_erzeugt", { n: fmtZahl(r.neu), von: r.kodovi[0] ?? "", bis: r.kodovi.at(-1) ?? "" }) : t("admin.rt_erzeugt_nichts") });
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
      void laden();
      onChange?.();
    }
  }
  return (
    <>
      <StanjeKacheln stanje={stanje} naziv={kartaNaziv(plan, naziv)} />
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <div className="a-filter">
        <label>
          <span>{t("admin.rt_od")}</span>
          <input type="date" value={od} onChange={(e) => setOd(e.target.value)} />
        </label>
        <label>
          <span>{t("admin.rt_dana")}</span>
          <input className="a-schmal" type="number" min={1} max={400} value={dana} onChange={(e) => setDana(Math.min(400, Math.max(1, Number(e.target.value) || 1)))} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf haupt" disabled={laeuft || !od} onClick={() => void slozi()}>
            {t("admin.rt_erzeugen_knopf")}
          </button>
        </div>
      </div>
      <div className="a-zeile">
        <GlavnoMjesto href={`/inhalte/rute/?karta=${encodeURIComponent(plan)}`} put={["admin.nv_karte", "admin.app_gen_strecken_titel"]} />
      </div>
    </>
  );
}

// Karte › Rute (107-15: glavno mjesto za rute; čarobnjaci pokazuju samo RuteSazetak).
// 95-01: dva gumba – „Obriši rute“ (admin_rute_obrisati) i „Složi rute“ (rutenSlozen).
// 96-13b: plan = zemlja nacionalne lige koja vozi na karti IR lige (MT na IR-APEN) – mreža s karte, plan, popis i brisanje ruta zemlje
export function RutenDerKarte({ karta, plan = karta, naziv, onChange }: { karta: string; plan?: string; naziv?: string; onChange?: () => void }) {
  const [rute, setRute] = useState<Ruta[] | null>(null);
  const [stanje, setStanje] = useState<Stanje | null>(null);
  const [regeln, setRegeln] = useState<Regeln | null>(null);
  const [zeigen, setZeigen] = useState(SEITE);
  const [od, setOd] = useState("");
  const [dana, setDana] = useState(30);
  const [pregazi, setPregazi] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const netz = useNetz(karta);
  const ort = useOrtNamen(karta);
  const [wahl, setWahl] = useState<RutenWahl | null>(null); // nova ruta (prozor s kartom)
  const [ansicht, setAnsicht] = useState<Ruta | null>(null); // postojeća ruta na karti

  const laden = useCallback(() => {
    rpc<Ruta[]>("admin_rute", { p_karta: plan })
      .then((r) => setRute(r ?? []))
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
    rpc<Stanje>("admin_rute_stanje", { p_karta: plan })
      .then((s) => {
        setStanje(s);
        setOd((x) => x || zadanoOd(s));
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [plan]);
  useEffect(() => {
    setRute(null);
    setStanje(null);
    setOd("");
    setZeigen(SEITE);
    setMeldung(null);
    laden();
    sb()
      .from("karte")
      .select("trasse")
      .eq("kod", karta)
      .maybeSingle()
      .then(({ data }) => setRegeln(((data as { trasse?: Regeln | null } | null)?.trasse ?? null)));
  }, [laden, karta]);

  async function loeschen() {
    if (!(await frage(t("admin.rt_loeschen_frage", { karta: naziv ?? karta }), t("admin.rt_loeschen_knopf")))) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rpc<{ rute: number; dana: number }>("admin_rute_obrisati", { p_karta: plan });
      setMeldung({ text: t("admin.rt_loeschen_ok", { rute: fmtZahl(r.rute), dana: fmtZahl(r.dana) }) });
      laden();
      onChange?.();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  async function erzeugen() {
    if (!od) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rutenSlozen(plan, od, dana, pregazi, (n, von) => setMeldung({ text: t("admin.rt_erzeugen_laeuft", { n: fmtZahl(n), von: fmtZahl(von) }) }));
      setMeldung({ text: r.neu ? t("admin.rt_erzeugt", { n: fmtZahl(r.neu), von: r.kodovi[0] ?? "", bis: r.kodovi.at(-1) ?? "" }) : t("admin.rt_erzeugt_nichts") });
      laden();
      onChange?.();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // prijedlog: isti izbor + seed → spremanje ponavlja isti upit, pa se sprema točno prikazana ruta
  const wunsch = (w: RutenWahl) => ({ karta, von: w.von || null, ziel: w.ziel || null, seed: w.seed || null });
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
      onChange?.();
    } catch (e) {
      setMeldung({ text: rtFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  const r = regeln;
  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.app_gen_strecken_titel")}</h3>
        <Tipp text={t("admin.rt_hinweis_plan")} label={t("tipp.was_ist", { name: t("admin.app_gen_strecken_titel") })} />
      </div>
      <StanjeKacheln stanje={stanje} naziv={naziv ?? karta} />

      {meldung && !wahl && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}

      {/* gumb 1: obriši rute */}
      <div className="a-zeile">
        <button type="button" className="a-knopf" disabled={laeuft || !stanje?.rute} onClick={() => void loeschen()}>
          {t("admin.rt_loeschen_knopf")}
        </button>
      </div>

      {/* gumb 2: složi rute – od datuma, broj dana, pregazi dane bez vožnji */}
      <div className="a-filter">
        <label>
          <span>{t("admin.rt_od")}</span>
          <input type="date" value={od} onChange={(e) => setOd(e.target.value)} />
        </label>
        <label>
          <span>{t("admin.rt_dana")}</span>
          <input className="a-schmal" type="number" min={1} max={400} value={dana} onChange={(e) => setDana(Math.min(400, Math.max(1, Number(e.target.value) || 1)))} />
        </label>
        <label className="a-zeile">
          <input type="checkbox" checked={pregazi} onChange={(e) => setPregazi(e.target.checked)} /> {t("admin.rt_pregazi")}
          <Tipp text={t("admin.rt_pregazi_tipp")} label={t("tipp.was_ist", { name: t("admin.rt_pregazi") })} />
        </label>
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf haupt" disabled={laeuft || !od || !netz.orte.length} onClick={() => void erzeugen()}>
            {t("admin.rt_erzeugen_knopf")}
          </button>
          {/* zemlja na karti IR lige: ručna ruta bi se spremila karti IR lige, ne zemlji (Edge ruta_neu ne zna za plan) – zato bez gumba */}
          {plan === karta && (
            <button
              type="button"
              className="a-knopf"
              disabled={laeuft || !netz.orte.length}
              onClick={() => (setMeldung(null), setWahl({ von: "", ziel: "", seed: "", alt: [], vorschlag: null }))}
            >
              {t("admin.rt_neu_knopf")}
            </button>
          )}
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
          karta={karta}
          netz={netz}
          a={wahl}
          titel={t("admin.rt_neu_titel", { karta: naziv ?? karta })}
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
          karta={karta}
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

const PRAZNO: KartaZeile[] = [];
export default function Rute() {
  const [karten, setKarten] = useState<KartaZeile[] | null>(null);
  const [karta, setKarta] = useKarta(karten ?? PRAZNO); // 107-09: adresa (?karta=) → zapamćena karta; igra u zaglavlju postavlja kartu
  const [fehler, setFehler] = useState<string | null>(null);

  useEffect(() => {
    let aktiv = true;
    sb()
      .from("karte")
      .select("kod, naziv, aktiv, reihenfolge, trasse, nac_karta")
      .then(({ data, error }) => {
        if (!aktiv) return;
        if (error) setFehler(aktionFehler(error));
        else setKarten((data ?? []) as KartaZeile[]);
      });
    return () => {
      aktiv = false;
    };
  }, []);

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
          <KartaIzbor karten={karten} value={karta} onChange={setKarta} />
        </div>
      )}
      {/* 96-13: zemlja koja vozi na karti IR lige (MT) – mreža s te karte, plan i rute zemlje */}
      {k && <RutenDerKarte key={k.kod} karta={k.nac_karta ?? k.kod} plan={k.kod} naziv={kartaNaziv(k.kod, k.naziv)} />}
    </Gruppe>
  );
}
