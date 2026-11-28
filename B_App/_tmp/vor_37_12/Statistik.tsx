"use client";
// Sprint 37-10 (odluke Kresimira 27. 11. 2026): statistika igrača – jedna stranica s odjeljcima.
// Pločice u Fahrgastu vode ovamo (statistikOeffnen → odjeljak). Sve brojke računa baza (meine_statistik); razinu provjerava baza:
// Gast ništa (poziv na prijavu), Konto pregled + Wissen ukratko, ostali odjeljci zaključani s gumbom za Abo, Abo i proba sve.
import { useCallback, useEffect, useState } from "react";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { Fuss, Kopf } from "./Teile";
import { PfadZeile } from "./Pfad";
import { Tipp } from "./Tipp";
import { ChipLeiste, StatistikTab, useDuellProfil } from "./DuellProfil";
import { BEREICH, bereichText } from "./Duell";
import { FahrzeugBild } from "./FahrzeugBild";
import { aboGeaendert } from "./Abo";
import { BereichBaum } from "./BereichBaum";
import { HAUPT, ligaInfo, ligaLaden, ligaName } from "@/lib/liga";
import { REGIONEN } from "@/lib/regionen";
import { meineStatistik, probeStarten, type MeineStatistik } from "@/lib/server";
import { prozText } from "@/lib/spieldaten";
import { ABO_EVENT } from "@/lib/abo";
import { t, tn, fmtDatum, fmtZahl, type TextKey } from "@/lib/texte";

export type StatAbschnitt = "uebersicht" | "fahrten" | "beste" | "karte" | "serien" | "blitz" | "verlauf" | "wissen" | "duell";
let wunsch: { abschnitt?: StatAbschnitt; spiel?: string | null } | null = null;
/** otvori stranicu Statistik (iz pločice u Fahrgastu): odjeljak i liga pločice */
export function statistikOeffnen(abschnitt?: StatAbschnitt, spiel?: string | null) {
  wunsch = { abschnitt, spiel };
  window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "statistik" }));
}

const zahl = (n: number | null | undefined) => fmtZahl(Math.round(n ?? 0));
const datumKurz = (iso: string) => fmtDatum(iso, { day: "numeric", month: "numeric", timeZone: undefined });
const spielName = (s: string) => ligaName(ligaInfo(s)) || s;
const FAHRZEUGE = [...HAUPT.D.regeln.fahrzeuge, HAUPT.D.regeln.jackpot];
const bereichName = (b: string | null | undefined) => (b && BEREICH[b] ? `${BEREICH[b].emoji} ${t(BEREICH[b].name)}` : (b ?? ""));
const TAGESZEIT: Record<"morgen" | "mittag" | "abend" | "nacht", TextKey> = {
  morgen: "stat2.tz_morgen",
  mittag: "stat2.tz_mittag",
  abend: "stat2.tz_abend",
  nacht: "stat2.tz_nacht",
};
const TEASER: Record<Exclude<StatAbschnitt, "uebersicht" | "duell">, TextKey> = {
  fahrten: "stat2.t_fahrten",
  beste: "stat2.t_beste",
  karte: "stat2.t_karte",
  serien: "stat2.t_serien",
  blitz: "stat2.t_blitz",
  verlauf: "stat2.t_verlauf",
  wissen: "stat2.t_wissen",
};
const TITEL: Record<StatAbschnitt, TextKey> = {
  uebersicht: "stat2.s_uebersicht",
  fahrten: "stat2.s_fahrten",
  beste: "stat2.s_beste",
  karte: "stat2.s_karte",
  serien: "stat2.s_serien",
  blitz: "stat2.s_blitz",
  verlauf: "stat2.s_verlauf",
  wissen: "stat2.s_wissen",
  duell: "stat2.s_duell",
};

export function StatistikAnsicht({ nav }: { nav: React.ReactNode }) {
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <PfadZeile titel={t("pfad.statistik")} />
        <StatistikTeil />
      </section>
      <Fuss />
    </main>
  );
}

function StatistikTeil() {
  const [w] = useState(() => {
    const x = wunsch;
    wunsch = null;
    return x;
  });
  const [spiel, setSpiel] = useState<string | null>(w?.spiel ?? null);
  const [s, setS] = useState<MeineStatistik | null | undefined>(undefined);
  const [fehler, setFehler] = useState(false);
  const [namen, setNamen] = useState<Record<string, { name: string }>>(HAUPT.ST as Record<string, { name: string }>);
  const [ziel, setZiel] = useState<StatAbschnitt | undefined>(w?.abschnitt);

  const laden = useCallback(() => {
    setFehler(false);
    meineStatistik(spiel)
      .then(setS)
      .catch(() => (setS(null), setFehler(true)));
  }, [spiel]);
  useEffect(() => {
    laden();
    window.addEventListener(ABO_EVENT, laden);
    return () => window.removeEventListener(ABO_EVENT, laden);
  }, [laden]);
  // imena kolodvora Regio lige (Bundesliga je ugrađena)
  useEffect(() => {
    if (!spiel || spiel === HAUPT.id) return setNamen(HAUPT.ST as Record<string, { name: string }>);
    ligaLaden(spiel)
      .then((l) => setNamen({ ...(HAUPT.ST as Record<string, { name: string }>), ...(l.ST as Record<string, { name: string }>) }))
      .catch(() => {});
  }, [spiel]);
  // skok na odjeljak iz pločice
  useEffect(() => {
    if (!s || !ziel) return;
    const el = document.getElementById(`st-${ziel}`);
    if (el) el.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    setZiel(undefined);
  }, [s, ziel]);

  if (s === undefined) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (fehler || !s) return <p className="leise">{t("stat2.fehler")}</p>;
  if (s.stufe === "gast")
    return (
      <div className="st-gast">
        <p>{t("stat2.gast")}</p>
        <button className="knopf haupt" onClick={() => fahrgastOeffnen("konto")}>
          {t("konto.anmelden")}
        </button>
      </div>
    );

  const voll = s.stufe === "voll";
  const ort = (id: string) => namen[id]?.name ?? id;
  const springe = (a: StatAbschnitt) => document.getElementById(`st-${a}`)?.scrollIntoView({ behavior: "smooth", block: "start" });
  const u = s.uebersicht;

  return (
    <div className="statistik">
      {s.spiele.length > 1 && (
        <ChipLeiste label={t("stat2.liga_aria")} anzahl={s.spiele.length + 1}>
          <button type="button" className={spiel ? "" : "an"} aria-pressed={!spiel} onClick={() => setSpiel(null)}>
            {t("stat2.alle")}
          </button>
          {s.spiele.map((x) => (
            <button key={x} type="button" className={spiel === x ? "an" : ""} aria-pressed={spiel === x} onClick={() => setSpiel(x)}>
              {spielName(x)}
            </button>
          ))}
        </ChipLeiste>
      )}

      {/* A – pregled: pločice su skokovi na odjeljke */}
      <section id="st-uebersicht" className="st-abschnitt">
        <div className="stat-kacheln st-kacheln">
          <Kachel wert={zahl(u.fahrten)} text={t("stat.offizielle_fahrten")} onClick={() => springe("fahrten")} />
          <Kachel wert={t("einheit.km", { n: zahl(u.weiteste) })} text={t("stat.weiteste_fahrt")} onClick={() => springe("beste")} />
          <Kachel
            wert={prozText(u.erobert)}
            text={u.karte === HAUPT.id ? t("stat.land_erobert") : t("stat.region_erobert", { region: ligaInfo(u.karte)?.kurz || t("stat.region") })}
            onClick={() => springe("karte")}
          />
          <Kachel wert={zahl(u.serie)} text={t("stat.serie")} onClick={() => springe("serien")} />
          <Kachel wert={zahl(u.laengste)} text={t("stat.laengste_serie")} onClick={() => springe("serien")} />
          <Kachel wert={zahl(u.geblitzt)} text={t("stat.geblitzt")} onClick={() => springe("blitz")} />
          <Kachel wert={prozText(u.schnitt)} text={t("stat.schnitt_tag")} onClick={() => springe("verlauf")} />
          <Kachel wert={prozText(u.bester)} text={t("stat.bester_tag")} onClick={() => springe("beste")} />
          <Kachel wert={s.wissen_kurz.stark ? (BEREICH[s.wissen_kurz.stark]?.emoji ?? "🧠") : "🧠"} text={t("stat2.wissen_kachel")} onClick={() => springe("wissen")} />
          {/* 27. 11. 2026 (Kresimir): statistika duela na istoj stranici */}
          <Kachel wert="⚔️" text={t("stat2.s_duell")} onClick={() => springe("duell")} />
        </div>
      </section>

      {/* H – Wissen (Konto: samo jače / slabije područje) */}
      <Abschnitt id="wissen" voll={voll} probe={s.probe_moeglich} neu={laden}>
        {(s.wissen_kurz.stark || s.wissen_kurz.schwach) && (
          <p className="st-kurz">
            {s.wissen_kurz.stark && <span>{t("stat2.stark", { b: bereichName(s.wissen_kurz.stark) })}</span>}
            {s.wissen_kurz.schwach && s.wissen_kurz.schwach !== s.wissen_kurz.stark && (
              <span>{t("stat2.schwach", { b: bereichName(s.wissen_kurz.schwach) })}</span>
            )}
          </p>
        )}
        {voll && s.wissen && (
          <>
            <h3 className="st-unter">
              {t("stat2.bereiche")} <Tipp text={t("tipp.stat_vom_max")} label={t("tipp.was_ist", { name: t("stat2.vom_max_kurz") })} />
            </h3>
            {/* 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje, dodir otvara grupe Kataloga */}
            <BereichBaum
              zeilen={s.wissen.bereiche.map((b) => ({
                key: b.bereich,
                name: bereichName(b.bereich),
                proz: b.anteil,
                wert: t("stat2.vom_max", { n: zahl(b.anteil) }),
                title: tn("stat2.antworten_n", b.n),
                unter: (b.gruppen ?? []).map((g) => ({
                  key: g.gruppe,
                  name: bereichName(g.gruppe),
                  proz: g.anteil,
                  wert: t("stat2.vom_max", { n: zahl(g.anteil) }),
                  title: tn("stat2.antworten_n", g.n),
                })),
              }))}
            />
            {s.wissen.seltenste.length > 0 && (
              <>
                <h3 className="st-unter">{t("stat2.seltenste")}</h3>
                <ol className="st-liste">
                  {s.wissen.seltenste.map((x, i) => (
                    <li key={i}>
                      <b>{x.antwort}</b>
                      <span className="leise klein">
                        {x.frage} · {datumKurz(x.d)}
                      </span>
                      <span className="st-wert">{t("stat2.gleich", { n: fmtZahl(Math.round(x.share * 1000) / 10) })}</span>
                    </li>
                  ))}
                </ol>
              </>
            )}
            <h3 className="st-unter">{t("stat2.fahrzeuge")}</h3>
            <div className="st-fahrzeuge">
              {FAHRZEUGE.map((f) => (
                <span key={f.id} className="st-fz">
                  <FahrzeugBild f={f} groesse={36} />
                  <b>{zahl(s.wissen?.fahrzeuge[f.id] ?? 0)}</b>
                </span>
              ))}
            </div>
            <p className="leise klein st-fakten">
              {s.wissen.zeit_s != null && <span>{t("stat2.tempo", { n: fmtZahl(s.wissen.zeit_s) })}</span>}
              <span>{t("stat2.verziehen", { n: zahl(s.wissen.verziehen) })}</span>
              <span>{t("stat2.leer", { n: zahl(s.wissen.leer) })}</span>
            </p>
          </>
        )}
      </Abschnitt>

      {/* G – tijek i usporedba sa svima */}
      <Abschnitt id="verlauf" voll={voll} probe={s.probe_moeglich} neu={laden}>
        {voll && (
          <>
            {s.besser_als != null && (
              <p className="st-gross">
                {t("stat2.besser_als", { n: zahl(s.besser_als) })}{" "}
                <Tipp text={t("tipp.stat_besser")} label={t("tipp.was_ist", { name: t("stat2.besser_kurz") })} />
              </p>
            )}
            <Verlauf daten={s.verlauf ?? []} />
          </>
        )}
      </Abschnitt>

      {/* B – vožnje */}
      <Abschnitt id="fahrten" voll={voll} probe={s.probe_moeglich} neu={laden}>
        {voll && (
          <>
            <Kalender tage={s.kalender ?? []} />
            {(s.ligen?.length ?? 0) > 1 && (
              <ul className="st-liste kompakt">
                {s.ligen!.map((l) => (
                  <li key={l.spiel}>
                    <b>{spielName(l.spiel)}</b>
                    <span className="leise klein">{tn("stat2.fahrten_n", l.n)}</span>
                    <span className="st-wert">{prozText(l.schnitt)}</span>
                  </li>
                ))}
              </ul>
            )}
            {s.tageszeit && (
              <div className="st-tageszeit">
                {(["morgen", "mittag", "abend", "nacht"] as const).map((k) => (
                  <span key={k}>
                    <b>{zahl(s.tageszeit![k])}</b>
                    <small>{t(TAGESZEIT[k])}</small>
                  </span>
                ))}
              </div>
            )}
            {s.dauer_s != null && (
              <p className="leise klein">{t("stat2.dauer", { zeit: `${Math.floor(s.dauer_s / 60)}:${String(Math.round(s.dauer_s % 60)).padStart(2, "0")}` })}</p>
            )}
          </>
        )}
      </Abschnitt>

      {/* C – najboljih 5 */}
      <Abschnitt id="beste" voll={voll} probe={s.probe_moeglich} neu={laden}>
        {voll &&
          ((s.beste?.length ?? 0) ? (
            <ol className="st-liste">
              {s.beste!.map((b, i) => (
                <li key={i}>
                  <b>
                    {ort(b.von)} → {ort(b.nach)}
                  </b>
                  <span className="leise klein">
                    {datumKurz(b.d)}
                    {spiel ? "" : ` · ${spielName(b.spiel)}`} · {t("einheit.km", { n: zahl(b.km) })}
                  </span>
                  <span className="st-wert">{prozText(b.proz)}</span>
                </li>
              ))}
            </ol>
          ) : (
            <p className="leise">{t("stat2.nichts")}</p>
          ))}
      </Abschnitt>

      {/* D – karta */}
      <Abschnitt id="karte" voll={voll} probe={s.probe_moeglich} neu={laden}>
        {voll && s.karte_info && (
          <>
            <p className="st-gross">
              {prozText(s.karte_info.proz)} · {t("stat2.bahnhoefe", { n: zahl(s.karte_info.bahnhoefe), von: zahl(s.karte_info.bahnhoefe_alle) })}
            </p>
            {s.karte_info.laender.length > 0 && (
              <ul className="st-balken">
                {s.karte_info.laender.map((l) => (
                  <li key={l.bl}>
                    <span className="st-b-name">{REGIONEN.DE[l.bl] ?? l.bl}</span>
                    <span className="st-b-spur" aria-hidden>
                      <i style={{ width: `${Math.max(2, Math.min(100, l.proz))}%` }} />
                    </span>
                    <span className="st-b-wert">{prozText(l.proz)}</span>
                  </li>
                ))}
              </ul>
            )}
            <p className="leise klein st-fakten">
              {s.karte_info.von.length > 0 && <span>{t("stat2.oft_von", { orte: s.karte_info.von.map((x) => ort(x.id)).join(", ") })}</span>}
              {s.karte_info.nach.length > 0 && <span>{t("stat2.oft_nach", { orte: s.karte_info.nach.map((x) => ort(x.id)).join(", ") })}</span>}
            </p>
            <button className="knopf klein" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "karte" }))}>
              {t("pfad.deine_karte")}
            </button>
          </>
        )}
      </Abschnitt>

      {/* E – nizovi */}
      <Abschnitt id="serien" voll={voll} probe={s.probe_moeglich} neu={laden}>
        {voll &&
          ((s.serien?.length ?? 0) ? (
            <ul className="st-liste kompakt">
              {s.serien!.map((x, i) => (
                <li key={i}>
                  <b>{tn("stat2.tage_n", x.tage)}</b>
                  <span className="leise klein">
                    {datumKurz(x.von)} – {datumKurz(x.bis)}
                  </span>
                </li>
              ))}
            </ul>
          ) : (
            <p className="leise">{t("stat2.nichts")}</p>
          ))}
      </Abschnitt>

      {/* F – radar */}
      <Abschnitt id="blitz" voll={voll} probe={s.probe_moeglich} neu={laden}>
        {voll &&
          ((s.blitz?.length ?? 0) ? (
            <ul className="st-liste kompakt">
              {s.blitz!.map((x, i) => (
                <li key={i}>
                  <b>
                    {ort(x.von)} → {ort(x.nach)}
                  </b>
                  <span className="leise klein">
                    {datumKurz(x.d)}
                    {spiel ? "" : ` · ${spielName(x.spiel)}`}
                  </span>
                </li>
              ))}
            </ul>
          ) : (
            <p className="leise">{t("stat2.nichts")}</p>
          ))}
      </Abschnitt>

      {/* I – Duell (odluka Kresimira 27. 11. 2026): statistika duela (37-01) na istoj stranici; Duell → „Statistik“ vodi ovamo */}
      <DuellAbschnitt />
    </div>
  );
}

function DuellAbschnitt() {
  const p = useDuellProfil(true);
  return (
    <section id="st-duell" className="st-abschnitt">
      <h2 className="st-titel">{t(TITEL.duell)}</h2>
      <StatistikTab p={p} themaText={bereichText} />
    </section>
  );
}

function Kachel({ wert, text, onClick }: { wert: React.ReactNode; text: string; onClick: () => void }) {
  return (
    <button type="button" className="st-kachel" onClick={onClick}>
      <b>{wert}</b>
      <span>{text}</span>
    </button>
  );
}

// odjeljak: naslov; bez Aboa (osim Wissen ukratko) jedan redak „što je unutra“ i gumb za Abo
function Abschnitt({ id, voll, probe, neu, children }: { id: Exclude<StatAbschnitt, "uebersicht" | "duell">; voll: boolean; probe: boolean; neu: () => void; children: React.ReactNode }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  async function testen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await probeStarten();
      aboGeaendert();
      neu();
    } catch (e) {
      setMeldung(e instanceof Error ? e.message : String(e));
    } finally {
      setLaeuft(false);
    }
  }
  return (
    <section id={`st-${id}`} className="st-abschnitt">
      <h2 className="st-titel">{t(TITEL[id])}</h2>
      {children}
      {!voll && (
        <div className="st-zu">
          <p className="leise klein">{t(TEASER[id])}</p>
          <div className="zeile">
            <button className="knopf haupt klein" onClick={() => fahrgastOeffnen("abo")}>
              {t("stat2.abo_frei")}
            </button>
            {probe && (
              <button className="knopf klein" disabled={laeuft} onClick={testen}>
                {t("stat2.probe")}
              </button>
            )}
          </div>
          {meldung && <p className="meldung">{meldung}</p>}
        </div>
      )}
    </section>
  );
}

// kalendar: zadnjih 26 tjedana, stupac = tjedan (pon–ned), boja = % dana
function Kalender({ tage }: { tage: { d: string; proz: number; n: number }[] }) {
  const map = new Map(tage.map((x) => [x.d, x]));
  const heute = new Date();
  const ende = new Date(Date.UTC(heute.getFullYear(), heute.getMonth(), heute.getDate()));
  const wt = (ende.getUTCDay() + 6) % 7; // 0 = pon
  const start = new Date(ende.getTime() - (25 * 7 + wt) * 86400000);
  const wochen: { d: string; x?: { proz: number; n: number }; zukunft: boolean }[][] = [];
  for (let w = 0; w < 26; w++) {
    const spalte = [];
    for (let k = 0; k < 7; k++) {
      const dt = new Date(start.getTime() + (w * 7 + k) * 86400000);
      const d = dt.toISOString().slice(0, 10);
      spalte.push({ d, x: map.get(d), zukunft: dt > ende });
    }
    wochen.push(spalte);
  }
  return (
    <div className="st-kalender" role="img" aria-label={t("stat2.kalender_aria", { n: tage.length })}>
      {wochen.map((sp, i) => (
        <div key={i} className="st-kal-woche">
          {sp.map((z) => (
            <i
              key={z.d}
              className={z.zukunft ? "leer" : z.x ? "an" : ""}
              style={z.x ? { opacity: 0.25 + 0.75 * Math.min(1, z.x.proz / 100) } : undefined}
              title={z.x ? `${datumKurz(z.d)}: ${prozText(z.x.proz)}` : datumKurz(z.d)}
            />
          ))}
        </div>
      ))}
    </div>
  );
}

// tijek: tjedni prosjek – ti (teal) i svi igrači na iste dane (siva)
function Verlauf({ daten }: { daten: { woche: string; ich: number; alle: number | null }[] }) {
  if (daten.length < 2) return <p className="leise klein">{t("stat2.verlauf_wenig")}</p>;
  const W = 320;
  const H = 120;
  const x = (i: number) => 8 + (i * (W - 16)) / (daten.length - 1);
  const y = (p: number) => H - 8 - (Math.max(0, Math.min(100, p)) * (H - 16)) / 100;
  const linie = (k: "ich" | "alle") =>
    daten
      .map((d, i) => (d[k] == null ? null : `${x(i).toFixed(1)},${y(d[k] as number).toFixed(1)}`))
      .filter(Boolean)
      .join(" ");
  return (
    <figure className="st-verlauf">
      <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={t("stat2.verlauf_aria")}>
        <line x1="8" x2={W - 8} y1={y(50)} y2={y(50)} className="st-v-mitte" />
        <polyline points={linie("alle")} className="st-v-alle" />
        <polyline points={linie("ich")} className="st-v-ich" />
      </svg>
      <figcaption className="leise klein">
        <span className="st-v-l ich">{t("stat2.ich")}</span> <span className="st-v-l alle">{t("stat2.alle_spieler")}</span> ·{" "}
        {datumKurz(daten[0].woche)} – {datumKurz(daten[daten.length - 1].woche)}
      </figcaption>
    </figure>
  );
}
