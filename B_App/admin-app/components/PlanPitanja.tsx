"use client";
// Sprint 74-05 (Kresimir 9. 12. 2026: „sve u adminu, klikati“ + čarobnjak korak 1, 2 …): Inhalte › Plan igre › Plan pitanja.
// 1 ciljna skupina (stanje: do kada su dani, razdoblja s izdanjima) → 2 gotova izdanja (jedno ili više) → 3 od kada i koliko dana
// → 4 pregled iz baze (admin_plan_vorschau: što se slaže iznova, novi dani, dan koji ostaje, dani bez trase, krugovi) → 5 rezultat.
// Potvrda: admin_plan_anwenden (izdanja skupine, buduće van, paketi iznova) pa admin_plan_tage po 7 dana (admin poziv ima 8 s) s napretkom.
// Trasa se nikad ne dira; dan s vožnjama skupine ostaje; noćno slaganje nastavlja s istim izdanjima.
import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { frage } from "./Dialog";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, textDa, tn } from "@web/lib/texte";

type Fertig = { edition: string; name: string; fragen: number };
type Abschnitt = { von: string; bis: string; izdanja: string; tage: number };
type Grp = { id: string; name: string; sprache: string; aktiv: boolean; haupt: boolean; izdanja: string[]; fertig: Fertig[]; bis: string | null; abschnitte: Abschnitt[] };
type Stand = { heute: string; haupt: string | null; trassen_bis: string | null; tage_bis: string | null; gruppen: Grp[] };
type Plan = { haupt: boolean; ab: string; bis: string; tage: number; erster_bleibt: boolean; danach_bis: string | null; ersetzt: number; neu: number; ohne_trasse: number; fragen: number; tage_ohne_wdh: number };
type Meldung = { text: string; fehler?: boolean };

const SCHRITTE = ["admin.pl_s1", "admin.pl_s2", "admin.pl_s3", "admin.pl_s4", "admin.pl_s5"] as const;
const DIO = 7; // dana po pozivu admin_plan_tage
const FRAGEN_PRO_TAG = 8;
const ABSCHNITTE = 4; // razdoblja u koraku 1 (ostala kao „+ n …“)

const datum = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" });
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * 86400000).toISOString().slice(0, 10);
const tageN = (n: number) => tn("admin.izd_tage_n", n);

function fehlerText(e: unknown): string {
  const kod = /plan:(\w+)/.exec(e instanceof Error ? e.message : String(e))?.[1];
  return kod && textDa(`admin.pl_fehler_${kod}`) ? t(`admin.pl_fehler_${kod}` as Parameters<typeof t>[0]) : aktionFehler(e);
}

export default function PlanPitanja({ spiel, geaendert }: { spiel: string; geaendert?: () => void }) {
  const [stand, setStand] = useState<Stand | null>(null);
  const [schritt, setSchritt] = useState(1);
  const [zg, setZg] = useState("");
  const [izd, setIzd] = useState<string[]>([]);
  const [ab, setAb] = useState("");
  const [tage, setTage] = useState(30);
  const [plan, setPlan] = useState<Plan | null>(null);
  const [fortschritt, setFortschritt] = useState<{ n: number; von: number } | null>(null);
  const [erg, setErg] = useState<Record<string, number> | null>(null);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [laeuft, setLaeuft] = useState(false);

  const laden = useCallback(
    () =>
      rpc<Stand>("admin_plan_stand", { p_spiel: spiel })
        .then((s) => {
          setStand(s);
          setAb((a) => a || s.heute); // 9. 12.: i prošli dani (Kresimir)
        })
        .catch((e) => setMeldung({ text: fehlerText(e), fehler: true })),
    [spiel]
  );
  useEffect(() => void laden(), [laden]);
  // korak 3: „danas“ iznova iz baze (dan igre se mijenja u ponoć, kartica je možda otvorena od jučer)
  const zuSchritt3 = () => void laden().then(() => setSchritt(3));

  const gruppe = stand?.gruppen.find((g) => g.id === zg);
  const izdName = (g: Grp, codes: string) => codes.split("+").map((c) => g.fertig.find((f) => f.edition === c)?.name ?? `ed_${c}`).join(" + ");
  const fragenGew = gruppe ? gruppe.fertig.filter((f) => izd.includes(f.edition)).reduce((n, f) => n + f.fragen, 0) : 0;
  const args = () => ({ p_spiel: spiel, p_zielgruppe: zg, p_izdanja: izd, p_ab: ab, p_tage: tage });

  function gruppeWaehlen(g: Grp) {
    setZg(g.id);
    // izdanja koja skupina već koristi (ako su gotova), inače sva gotova
    const jetzt = g.fertig.filter((f) => g.izdanja.includes(f.edition)).map((f) => f.edition);
    setIzd(jetzt.length ? jetzt : g.fertig.map((f) => f.edition));
  }
  const izdUmschalten = (e: string, an: boolean) => setIzd((alt) => (an ? [...alt, e] : alt.filter((x) => x !== e)).sort());

  async function vorschau() {
    setLaeuft(true);
    setMeldung(null);
    try {
      setPlan(await rpc<Plan>("admin_plan_vorschau", args()));
      setSchritt(4);
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  async function anwenden() {
    if (!plan || !gruppe || !(await frage(t("admin.pl_frage", { datum: datum(plan.ab), zg: gruppe.id }), t("admin.pl_bestaetigen")))) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      const p = await rpc<Plan>("admin_plan_anwenden", args());
      setPlan(p);
      const summe: Record<string, number> = p.erster_bleibt ? { gesperrt: 1 } : {};
      let n = 0;
      setFortschritt({ n, von: p.tage });
      for (let d = p.ab; d <= p.bis; d = plus(d, DIO)) {
        const bis = plus(d, DIO - 1) < p.bis ? plus(d, DIO - 1) : p.bis;
        const r = await rpc<Record<string, number>>("admin_plan_tage", { p_spiel: spiel, p_zielgruppe: gruppe.id, p_von: d, p_bis: bis });
        for (const [k, v] of Object.entries(r ?? {})) summe[k] = (summe[k] ?? 0) + v;
        n += Math.round((Date.parse(`${bis}T12:00:00Z`) - Date.parse(`${d}T12:00:00Z`)) / 86400000) + 1;
        setFortschritt({ n, von: p.tage });
      }
      setErg(summe);
      setSchritt(5);
      laden();
      geaendert?.();
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
      setFortschritt(null);
    }
  }

  function neuerPlan() {
    setSchritt(1);
    setPlan(null);
    setErg(null);
    setMeldung(null);
  }

  const Knoepfe = ({ weiter, weiterText, aus }: { weiter?: () => void; weiterText?: string; aus?: boolean }) => (
    <div className="a-zeile">
      {schritt > 1 && (
        <button type="button" className="a-knopf" disabled={laeuft} onClick={() => (setMeldung(null), setSchritt(schritt - 1))}>
          {t("admin.pl_zurueck")}
        </button>
      )}
      {weiter && (
        <button type="button" className="a-knopf haupt" disabled={laeuft || aus} onClick={weiter}>
          {weiterText ?? t("admin.pl_weiter")}
        </button>
      )}
    </div>
  );

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.pl_titel")}</h3>
        <Tipp text={t("admin.pl_hinweis")} label={t("tipp.was_ist", { name: t("admin.pl_titel") })} />
      </div>
      <ol className="a-schritte" aria-label={t("admin.pl_schritt", { n: schritt, von: SCHRITTE.length })}>
        {SCHRITTE.map((k, i) => (
          <li key={k} className={i + 1 === schritt ? "an" : i + 1 < schritt ? "gotov" : undefined} aria-current={i + 1 === schritt ? "step" : undefined}>
            {i + 1}. {t(k)}
          </li>
        ))}
      </ol>
      {/* trag izbora: što je izabrano u prethodnim koracima */}
      {gruppe && schritt > 1 && (
        <p className="a-hinweisbox">
          <span>
            <b>{t("admin.pl_izabrano")}:</b> {gruppe.id} · {gruppe.name}
            {schritt > 2 && izd.length > 0 && ` · ${izdName(gruppe, izd.join("+"))}`}
            {schritt > 3 && ab && ` · ${t("admin.pl_ab")} ${datum(plan?.ab ?? ab)} · ${tageN(tage)}`}
          </span>
        </p>
      )}
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {!stand && !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>}

      {/* 1 – ciljna skupina */}
      {stand && schritt === 1 && (
        <>
          <div className="a-stapel">
            {stand.gruppen.map((g) => (
              <label key={g.id} className={zg === g.id ? "a-pl-wahl an" : "a-pl-wahl"}>
                <input type="radio" name="pl-zg" checked={zg === g.id} onChange={() => gruppeWaehlen(g)} />
                <span className="a-pl-info">
                  <b>
                    {g.id} · {g.name} {g.haupt ? t("admin.pl_haupt") : ""}
                  </b>
                  <span className="a-leise a-klein">{g.bis ? t("admin.pl_bis", { datum: datum(g.bis) }) : t("admin.pl_keine_tage")}</span>
                  {g.abschnitte.slice(0, ABSCHNITTE).map((a) => (
                    <span key={a.von} className="a-leise a-klein">
                      {t("admin.pl_abschnitt", { von: datum(a.von), bis: datum(a.bis), izdanja: izdName(g, a.izdanja), tage: tageN(a.tage) })}
                    </span>
                  ))}
                  {g.abschnitte.length > ABSCHNITTE && <span className="a-leise a-klein">+ {fmtZahl(g.abschnitte.length - ABSCHNITTE)} …</span>}
                </span>
              </label>
            ))}
          </div>
          <Knoepfe weiter={() => setSchritt(2)} aus={!gruppe} />
        </>
      )}

      {/* 2 – gotova izdanja */}
      {gruppe && schritt === 2 && (
        <>
          {gruppe.fertig.length ? (
            <div className="a-stapel">
              {gruppe.fertig.map((f) => (
                <label key={f.edition} className="a-zeile">
                  <input type="checkbox" checked={izd.includes(f.edition)} onChange={(e) => izdUmschalten(f.edition, e.target.checked)} />{" "}
                  {t("admin.pl_izdanje", { name: f.name, n: fmtZahl(f.fragen), tage: tageN(Math.floor(f.fragen / FRAGEN_PRO_TAG)) })}
                </label>
              ))}
            </div>
          ) : (
            <p className="a-hinweisbox">
              <Link href="/inhalte/izdanja/">{t("admin.pl_keine_fertig")}</Link>
            </p>
          )}
          <Knoepfe weiter={zuSchritt3} aus={!izd.length} />
        </>
      )}

      {/* 3 – od kada i koliko dana */}
      {gruppe && stand && schritt === 3 && (
        <>
          <div className="a-filter">
            <label>
              <span>{t("admin.pl_ab")}</span>
              <input type="date" value={ab} onChange={(e) => setAb(e.target.value)} />
              <span className="a-leise a-klein">{t("admin.pl_heute", { datum: datum(stand.heute) })}</span>
            </label>
            <label>
              <span>{t("admin.pl_tage")}</span>
              <input type="number" min={1} max={400} value={tage} onChange={(e) => setTage(Math.max(1, Math.min(400, Number(e.target.value) || 1)))} />
            </label>
          </div>
          <p className="a-leise a-klein">{t("admin.pl_info_tage", { tage: tageN(Math.floor(fragenGew / FRAGEN_PRO_TAG)) })}</p>
          <Knoepfe weiter={vorschau} weiterText={t("admin.pl_vorschau_knopf")} aus={!ab} />
        </>
      )}

      {/* 4 – pregled iz baze */}
      {gruppe && plan && schritt === 4 && (
        <>
          <ul className="a-stapel">
            <li>
              <b>{t("admin.pl_v_tage", { von: datum(plan.ab), bis: datum(plan.bis), tage: tageN(plan.tage) })}</b>
            </li>
            {plan.erster_bleibt && <li>{t("admin.pl_v_erster", { datum: datum(ab) })}</li>}
            {plan.ersetzt > 0 && <li>{t("admin.pl_v_ersetzt", { n: fmtZahl(plan.ersetzt) })}</li>}
            {plan.neu > 0 && <li>{t("admin.pl_v_neu", { n: fmtZahl(plan.neu) })}</li>}
            {plan.danach_bis && <li>{t("admin.pl_v_danach", { bis: datum(plan.bis), zadnji: datum(plan.danach_bis) })}</li>}
            <li>
              {t("admin.pl_v_fragen", {
                n: fmtZahl(plan.fragen),
                tage: tageN(plan.tage_ohne_wdh),
                runden: fmtZahl(plan.tage_ohne_wdh ? Math.ceil(plan.tage / plan.tage_ohne_wdh) : 0),
              })}
            </li>
            {plan.ohne_trasse > 0 && <li className="a-meldung">{t("admin.pl_v_trasse", { n: fmtZahl(plan.ohne_trasse) })}</li>}
            {!gruppe.haupt && <li className="a-leise">{t("admin.pl_v_spiel")}</li>}
          </ul>
          {fortschritt && <p className="a-hinweisbox">{t("admin.pl_laeuft", { n: fmtZahl(fortschritt.n), von: fmtZahl(fortschritt.von) })}</p>}
          <Knoepfe weiter={anwenden} weiterText={t("admin.pl_bestaetigen")} aus={plan.tage < 1} />
        </>
      )}

      {/* 5 – rezultat */}
      {gruppe && plan && erg && schritt === 5 && (
        <>
          <p className="a-hinweisbox gruen">{t("admin.pl_fertig", { zg: gruppe.id, von: datum(plan.ab), bis: datum(plan.bis) })}</p>
          <p className="a-leise a-klein">
            {t("admin.pl_erg", {
              neu: fmtZahl(erg.neu ?? 0),
              ersetzt: fmtZahl(erg.ersetzt ?? 0),
              gesperrt: fmtZahl(erg.gesperrt ?? 0),
              keine: fmtZahl(erg.keine_trasse ?? 0),
            })}
          </p>
          <div className="a-zeile">
            <button type="button" className="a-knopf haupt" onClick={neuerPlan}>
              {t("admin.pl_neu_plan")}
            </button>
          </div>
        </>
      )}
    </section>
  );
}
