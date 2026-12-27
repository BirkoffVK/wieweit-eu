"use client";
// Sprint 37-10 (odluke Kresimira 27. 11. 2026): statistika igrača – jedna stranica s odjeljcima.
// Pločice u Fahrgastu vode ovamo (statistikOeffnen → odjeljak). Sve brojke računa baza (meine_statistik); razinu provjerava baza:
// Gast ništa (poziv na prijavu), Konto pregled + Wissen ukratko, ostali odjeljci zaključani s gumbom za Abo, Abo i proba sve.
import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { Fuss, Kopf } from "./Teile";
import { PfadZeile } from "./Pfad";
import { Tipp } from "./Tipp";
import { Kachel } from "./ui/Kachel";
import { ChipLeiste, StatistikTab, useDuellProfil } from "./DuellProfil";
import { BEREICH, bereichName as duellBereichName, bereichText } from "./Duell";
import { KategorieIkona } from "./KategorieIkona";
import { FahrzeugBild } from "./FahrzeugBild";
import { aboGeaendert } from "./Abo";
import { BereichBaum } from "./BereichBaum";
import { HAUPT, L, LIGA_EVENT, ligaInfo, ligaLaden, ligaName, meineSpiele } from "@/lib/liga";
import { fahrtenbuchOeffnen, fahrtZeilen } from "./Fahrgast";
import Fahrtenbuch from "./Fahrtenbuch";
import { MeldungenKarte } from "./FahrgastKarten";
import { KarteInhalt } from "./Ansichten";
import { landName, regionName } from "@/lib/regionen";
import { meinArchiv, meineFahrten, meineStatistik, probeStarten, type MeineFahrt, type MeineStatistik, type StatTag } from "@/lib/server";
import { landProzText, prozText } from "@/lib/spieldaten";
import { ABO_EVENT } from "@/lib/abo";
import { SpielZnak } from "./SpielZnak";
import { SpielOptionen } from "./SpielOptionen";
import { t, tn, fmtDatum, fmtZahl, type TextKey } from "@/lib/texte";

// 90-05: „kalender“ = putni dnevnik (kalendar vožnji, prije u Putniku)
export type StatAbschnitt = "uebersicht" | "kalender" | "fahrten" | "beste" | "karte" | "serien" | "blitz" | "verlauf" | "wissen" | "antworten" | "duell";
let wunsch: { abschnitt?: StatAbschnitt; spiel?: string | null; tab?: StatTab } | null = null;
/** otvori stranicu Statistik (iz pločice u Fahrgastu): odjeljak i liga pločice */
export function statistikOeffnen(abschnitt?: StatAbschnitt, spiel?: string | null) {
  wunsch = { abschnitt, spiel };
  window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "statistik" }));
}

// 96-11 (Kresimir 17. 12. 2026): izbor jedne igre u Statistici mijenja i aktivnu igru (zaglavlje, karta u kartici Karta – crta aktivnu igru);
// promjena igre iznova složi prikaz, pa se Statistika nakon nje ponovno otvara s istom igrom i karticom (statistikNachWechsel u Spiel.tsx)
let nachWechsel = false;
function spielWechseln(spiel: string, tab: StatTab) {
  if (spiel === L.id) return;
  wunsch = { spiel, tab };
  nachWechsel = true;
  window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: spiel }));
}
export function statistikNachWechsel(): boolean {
  const x = nachWechsel;
  nachWechsel = false;
  return x;
}

const zahl = (n: number | null | undefined) => fmtZahl(Math.round(n ?? 0));
const datumKurz = (iso: string) => fmtDatum(iso, { day: "numeric", month: "numeric", timeZone: undefined });
const spielName = (s: string) => ligaName(ligaInfo(s)) || s;
// 78-00h2: pravila iz Workera – čitaju se pri iscrtavanju, ne pri učitavanju modula
const fahrzeuge = () => [...HAUPT.D.regeln.fahrzeuge, HAUPT.D.regeln.jackpot];
// 75-06: naziv teme iz naziva grupa skupine igrača (Duell.tsx bereichName); 82-03: bez emojija – ikonu crta BereichBaum / Kachel
const bereichName = (b: string | null | undefined) => (b && BEREICH[b] ? duellBereichName(b) : (b ?? ""));
// 37-12b: datum i Tag N uz rekord
const tagText = (x: StatTag | null | undefined) => (x ? fmtDatum(`${x.d.slice(0, 10)}T12:00:00Z`, { day: "numeric", month: "numeric", year: "numeric", timeZone: "UTC" }) : undefined); // 106-14: bez broja dana
const TEASER: Record<Exclude<StatAbschnitt, "uebersicht" | "duell" | "kalender">, TextKey> = {
  fahrten: "stat2.t_fahrten",
  beste: "stat2.t_beste",
  karte: "stat2.t_karte",
  serien: "stat2.t_serien",
  blitz: "stat2.t_blitz",
  verlauf: "stat2.t_verlauf",
  wissen: "stat2.t_wissen",
  antworten: "stat2.t_antworten",
};
const TITEL: Record<StatAbschnitt, TextKey> = {
  uebersicht: "stat2.s_uebersicht",
  kalender: "fahrgast.np_dnevnik",
  fahrten: "stat2.s_fahrten",
  beste: "stat2.s_beste",
  karte: "stat2.s_karte",
  serien: "stat2.s_serien",
  blitz: "stat2.s_blitz",
  verlauf: "stat2.s_verlauf",
  wissen: "stat2.s_wissen",
  antworten: "stat2.s_antworten",
  duell: "stat2.s_duell",
};

// 90-04 (Kresimir 12. 12. 2026: Statistika kao stranica s karticama): odjeljak → kartica; vidljiva je jedna kartica, sadržaj odjeljaka isti
export type StatTab = "pregled" | "dnevnik" | "karta" | "znanje" | "duel";
const TABS: StatTab[] = ["pregled", "dnevnik", "karta", "znanje", "duel"];
const TAB_VON: Record<StatAbschnitt, StatTab> = {
  uebersicht: "pregled", serien: "pregled", blitz: "pregled", verlauf: "pregled",
  kalender: "dnevnik", fahrten: "dnevnik", beste: "dnevnik",
  karte: "karta",
  wissen: "znanje", antworten: "znanje",
  duell: "duel",
};
const TAB_TITEL: Record<StatTab, TextKey> = { pregled: "stat2.s_uebersicht", dnevnik: "fahrgast.np_dnevnik", karta: "stat2.s_karte", znanje: "stat2.s_wissen", duel: "stat2.s_duell" };
const TabKontext = createContext<StatTab>("pregled");
// adresa ?ansicht=statistik&tab=… (natrag / naprijed kao ostali prikazi)
const tabAusUrl = (): StatTab | null => {
  try {
    const x = new URLSearchParams(window.location.search).get("tab") as StatTab | null;
    return x && TABS.includes(x) ? x : null;
  } catch {
    return null;
  }
};
function tabInUrl(tab: StatTab) {
  const q = new URLSearchParams(window.location.search);
  if (q.get("tab") === tab) return;
  q.set("tab", tab);
  window.history.replaceState(window.history.state, "", `${window.location.pathname}?${q.toString()}`);
}

export function StatistikAnsicht({ nav }: { nav: React.ReactNode }) {
  const [naslov, setNaslov] = useState<TextKey>("pfad.statistik"); // 106-17 h: naslov = otvorena kartica (putni dnevnik nije „Statistika“)
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <PfadZeile titel={t(naslov)} />
        <StatistikTeil onTab={(x) => setNaslov(x === "pregled" ? "pfad.statistik" : TAB_TITEL[x])} />
      </section>
      <Fuss />
    </main>
  );
}

function StatistikTeil({ onTab }: { onTab: (tab: StatTab) => void }) {
  const [w] = useState(() => {
    const x = wunsch;
    wunsch = null;
    return x;
  });
  const [spiel, setSpiel] = useState<string | null>(w?.spiel ?? null);
  const [s, setS] = useState<MeineStatistik | null | undefined>(undefined);
  const [fehler, setFehler] = useState(false);
  const [namen, setNamen] = useState<Record<string, { name: string }>>(HAUPT.ST as Record<string, { name: string }>);
  const [regije, setRegije] = useState<Record<string, string>>({});
  const [ziel, setZiel] = useState<StatAbschnitt | undefined>(w?.abschnitt);
  const [tab, setTabRoh] = useState<StatTab>(() => w?.tab ?? (w?.abschnitt ? TAB_VON[w.abschnitt] : (tabAusUrl() ?? "pregled")));
  // kartica se otvara s otvorenim odjeljcima (inače bi kartica Karta / Putni dnevnik pokazala samo sklopljene naslove)
  const setTab = (x: StatTab) => {
    setTabRoh(x);
    tabInUrl(x);
    setAuf((o) => ({ ...o, ...Object.fromEntries((Object.keys(TAB_VON) as StatAbschnitt[]).filter((a) => TAB_VON[a] === x).map((a) => [a, true])) }));
  };
  useEffect(() => tabInUrl(tab), []); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => onTab(tab), [tab]); // eslint-disable-line react-hooks/exhaustive-deps
  // Kresimir 27. 11. 2026 (13:57): poglavlja na sklapanje – otvoren samo pregled i vrh Wissena, sve od „Seltenste Antworten“ dolje zatvoreno
  const [auf, setAuf] = useState<Record<string, boolean>>({ wissen: true });
  const klapp = (k: string) => setAuf((o) => ({ ...o, [k]: !o[k] }));
  const oeffnenUndZeigen = (keys: string[], el: string) => {
    setAuf((o) => ({ ...o, ...Object.fromEntries(keys.map((k) => [k, true])) }));
    window.setTimeout(() => document.getElementById(el)?.scrollIntoView({ behavior: "smooth", block: "start" }), 60);
  };
  const [aListe, setAListe] = useState<"raketen" | "einzig" | null>(null); // 12:58: pločica u „Antworten“ otvara popis
  const [mass, setMass] = useState<"max" | "richtig">("max"); // 37-12b: Wissen – % od najviše mogućih km ili % točnih

  // 90-05: putni dnevnik (kalendar) – vožnje i pravo na stariju arhivu, kao dosad u Putniku
  const [fahrten, setFahrten] = useState<MeineFahrt[] | null>(null);
  const [archiv, setArchiv] = useState(false);
  useEffect(() => {
    meineFahrten()
      .then(setFahrten)
      .catch(() => setFahrten([]));
    const archivLaden = () =>
      meinArchiv()
        .then(setArchiv)
        .catch(() => setArchiv(false));
    archivLaden();
    window.addEventListener(ABO_EVENT, archivLaden);
    return () => window.removeEventListener(ABO_EVENT, archivLaden);
  }, []);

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
  // imena kolodvora ostalih glavnih igara (Bundesliga je ugrađena); „Alle“ = sve lige u kojima je igrač vozio (Kresimir 12:51: imena su falila)
  const spieleKey = s && s.stufe !== "gast" ? (s.spiele ?? []).join(",") : "";
  useEffect(() => {
    const ids = (spiel ? [spiel] : spieleKey.split(",")).filter((x) => x && x !== HAUPT.id);
    const basis = HAUPT.ST as Record<string, { name: string }>;
    // 106-17 l: nazivi pokrajina iz karata (iso → naziv); kontinent: naziv zemlje na jeziku igrača (landName)
    const izKarata = (ks: { laender: unknown }[]) => Object.fromEntries(ks.flatMap((k) => (k.laender as { name: string; iso?: string }[]).flatMap((x) => (x.iso?.includes("-") ? [[x.iso, x.name]] : []))));
    if (!ids.length) {
      setRegije(izKarata([HAUPT.karte]));
      return setNamen(basis);
    }
    let weg = false;
    Promise.all(ids.map((id) => ligaLaden(id).catch(() => null))).then((ls) => {
      if (weg) return;
      const st: Record<string, { name: string }>[] = ls.flatMap((l) => (l ? [l.ST] : []));
      setNamen(Object.assign({}, basis, ...st));
      setRegije(izKarata([HAUPT.karte, ...ls.flatMap((l) => (l ? [l.karte] : []))]));
    });
    return () => {
      weg = true;
    };
  }, [spiel, spieleKey]);
  // skok na odjeljak iz pločice
  useEffect(() => {
    if (!s || !ziel) return;
    setAuf((o) => ({ ...o, [ziel]: true }));
    setTabRoh(TAB_VON[ziel]);
    tabInUrl(TAB_VON[ziel]);
    const id = window.setTimeout(() => {
      const el = document.getElementById(`st-${ziel}`);
      if (el) el.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    }, 60);
    setZiel(undefined);
    return () => window.clearTimeout(id);
  }, [s, ziel]);

  if (s === undefined) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (fehler || !s) return <p className="leise">{t("stat2.fehler")}</p>;
  if (s.stufe === "gast")
    return (
      <>
        <div className="st-gast">
          <p>{t("stat2.gast")}</p>
          <button className="knopf haupt" onClick={() => fahrgastOeffnen("konto")}>
            {t("konto.anmelden")}
          </button>
        </div>
        {/* 90-05: gost bez statistike i dalje ima putni dnevnik (prije u Putniku) */}
        {fahrten && fahrten.length > 0 && (
          <section id="st-kalender" className="st-abschnitt">
            <Fahrtenbuch liste={fahrtZeilen(fahrten)} archiv={archiv} spiel={L.id} />
          </section>
        )}
      </>
    );

  const voll = s.stufe === "voll";
  const ort = (id: string) => namen[id]?.name ?? id;
  const springe = (a: StatAbschnitt) => (setTab(TAB_VON[a]), oeffnenUndZeigen([a], `st-${a}`));
  const u = s.uebersicht;
  // 90-04: izbor igre – „sve“, moje igre (znak + naziv), ostale igre s vožnjama u izborniku
  const meine = meineSpiele().map((x) => x.id);
  const ostale = s.spiele.filter((x) => !meine.includes(x));

  return (
    <TabKontext.Provider value={tab}>
    <div className="statistik">
      {(s.spiele.length > 1 || meine.length > 1) && (
        <ChipLeiste label={t("stat2.liga_aria")} anzahl={meine.length + 2}>
          <button type="button" className={spiel ? "" : "an"} aria-pressed={!spiel} onClick={() => setSpiel(null)}>
            {t("stat2.alle")}
          </button>
          {meine.map((x) => (
            <button key={x} type="button" className={spiel === x ? "an" : ""} aria-pressed={spiel === x} onClick={() => (setSpiel(x), spielWechseln(x, tab))}>
              <span aria-hidden="true">
                <SpielZnak s={ligaInfo(x)} />
              </span>{" "}
              {spielName(x)}
            </button>
          ))}
          {ostale.length > 0 && (
            <select
              className="st-ostale"
              value={spiel && ostale.includes(spiel) ? spiel : ""}
              aria-label={t("stat2.ostale")}
              onChange={(e) => e.target.value && (setSpiel(e.target.value), spielWechseln(e.target.value, tab))}
            >
              <option value="">{t("stat2.ostale")}</option>
              <SpielOptionen liste={ostale.map((x) => ligaInfo(x)).filter((x): x is NonNullable<typeof x> => !!x)} name={(x) => spielName(x.id)} />
            </select>
          )}
        </ChipLeiste>
      )}

      {/* 90-04: kartice (jedna vidljiva) */}
      <div data-vodic="st-tabs" className="st-tabs" role="tablist" aria-label={t("pfad.statistik")}>
        {TABS.map((x) => (
          <button key={x} type="button" role="tab" aria-selected={tab === x} className={tab === x ? "an" : ""} onClick={() => setTab(x)}>
            {t(TAB_TITEL[x])}
          </button>
        ))}
      </div>

      {/* 90-05: putni dnevnik (kalendar; ?fahrt=JJJJ-MM-DD otvara dan) – vožnje izabrane igre ili svih */}
      {tab === "dnevnik" && (
        <section id="st-kalender" className="st-abschnitt">
          {fahrten ? (
            <Fahrtenbuch
              key={spiel ?? "alle"}
              liste={fahrtZeilen(spiel ? fahrten.filter((x) => x.spiel === spiel) : fahrten)}
              archiv={archiv}
              spiel={spiel ?? L.id}
            />
          ) : (
            <p className="leise">{t("allgemein.laedt")}</p>
          )}
        </section>
      )}
      {/* 90-05: karta igre (prije zaseban prikaz „Deine Karte“) */}
      {tab === "karta" && <KarteInhalt />}

      {/* A – pregled: pločice su skokovi na odjeljke */}
      {tab === "pregled" && (
      <section id="st-uebersicht" className="st-abschnitt">
        <div className="kacheln breit st-kacheln">
          <Kachel wert={zahl(u.fahrten)} text={t("stat.offizielle_fahrten")} onClick={() => springe("fahrten")} />
          {/* 37-12: ukupno km (vidi i Konto) */}
          <Kachel wert={t("einheit.km", { n: zahl(u.gesamt_km) })} text={t("stat2.gesamt_km_kachel")} onClick={() => springe("fahrten")} />
          <Kachel wert={t("einheit.km", { n: zahl(u.weiteste) })} text={t("stat.weiteste_fahrt")} unter={tagText(u.weiteste_d)} onClick={() => springe("beste")} />
          <Kachel
            wert={landProzText(u.erobert)}
            text={t("karte.flaeche_erobert")}
            unter={spiel ? undefined : spielName(u.karte)}
            onClick={() => springe("karte")}
          />
          <Kachel wert={zahl(u.serie)} text={t("stat.serie")} onClick={() => springe("serien")} />
          <Kachel wert={zahl(u.laengste)} text={t("stat.laengste_serie")} onClick={() => springe("serien")} />
          <Kachel wert={zahl(u.geblitzt)} text={t("stat.geblitzt")} onClick={() => springe("blitz")} />
          <Kachel wert={prozText(u.schnitt)} text={t("stat.schnitt_tag")} onClick={() => springe("verlauf")} />
          <Kachel wert={prozText(u.bester)} text={t("stat.bester_tag")} unter={tagText(u.bester_d)} onClick={() => springe("beste")} />
          <Kachel wert={s.wissen_kurz.stark ? <KategorieIkona kod={s.wissen_kurz.stark} groesse={40} /> : "🧠"} text={t("stat2.wissen_kachel")} onClick={() => springe("wissen")} />
          {/* 27. 11. 2026 (Kresimir): statistika duela na istoj stranici */}
          <Kachel wert="💬" text={t("stat2.antworten_kachel")} onClick={() => springe("antworten")} />
          <Kachel wert="⚔️" text={t("stat2.s_duell")} onClick={() => springe("duell")} />
        </div>
      </section>
      )}

      {/* H – Wissen (Konto: samo jače / slabije područje) */}
      <Abschnitt id="wissen" zahl={s.wissen ? zahl(s.wissen.gesamt) : undefined} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.wissen} umschalten={() => klapp("wissen")}>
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
            {/* 37-12b: mjera – % od najviše mogućih km ili % točnih odgovora */}
            <div className="chips st-mass" role="group">
              {(["max", "richtig"] as const).map((m) => (
                <button key={m} type="button" className={mass === m ? "an" : ""} aria-pressed={mass === m} onClick={() => setMass(m)}>
                  {t(m === "max" ? "stat2.mass_max" : "stat2.mass_richtig")}
                </button>
              ))}
            </div>
            {/* 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje, dodir otvara grupe Kataloga */}
            <BereichBaum
              zeilen={s.wissen.bereiche.map((b) => {
                const pb = mass === "max" ? b.anteil : (b.richtig ?? 0);
                return {
                  key: b.bereich,
                  name: bereichName(b.bereich),
                  proz: pb,
                  wert: mass === "max" ? t("stat2.vom_max", { n: zahl(pb) }) : t("stat2.richtig_proz", { n: zahl(pb) }),
                  title: tn("stat2.antworten_n", b.n),
                  unter: (b.gruppen ?? []).map((g) => {
                    const pg = mass === "max" ? g.anteil : (g.richtig ?? 0);
                    return {
                      key: g.gruppe,
                      name: bereichName(g.gruppe),
                      proz: pg,
                      wert: mass === "max" ? t("stat2.vom_max", { n: zahl(pg) }) : t("stat2.richtig_proz", { n: zahl(pg) }),
                      title: tn("stat2.antworten_n", g.n),
                    };
                  }),
                };
              })}
            />
            {s.wissen.seltenste.length > 0 && (
              <>
                <KlappTitel id="st-seltenste" titel={t("stat2.seltenste")} auf={!!auf.seltenste} umschalten={() => klapp("seltenste")} />
                {auf.seltenste && (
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
                )}
              </>
            )}
            <KlappTitel titel={t("stat2.fahrzeuge")} auf={!!auf.fahrzeuge} umschalten={() => klapp("fahrzeuge")} />
            {auf.fahrzeuge && (
            <div className="st-fahrzeuge">
              {fahrzeuge().map((f) => {
                const n = s.wissen?.fahrzeuge[f.id] ?? 0;
                const summe = Object.values(s.wissen?.fahrzeuge ?? {}).reduce((a, b) => a + b, 0);
                return (
                  <span key={f.id} className="st-fz">
                    <FahrzeugBild f={f} groesse={36} />
                    <b>{zahl(n)}</b>
                    {/* 37-12: udio u % */}
                    <small className="leise">{t("allgemein.prozent", { n: summe ? Math.round((100 * n) / summe) : 0 })}</small>
                  </span>
                );
              })}
            </div>
            )}
            {(s.positionen?.length ?? 0) > 1 && (
              <>
                <KlappTitel
                  titel={t("stat2.positionen_titel")}
                  tipp={<Tipp text={t("tipp.stat_positionen")} label={t("tipp.was_ist", { name: t("stat2.positionen_titel") })} />}
                  auf={!!auf.positionen}
                  umschalten={() => klapp("positionen")}
                />
                {auf.positionen && <Saeulen proz werte={s.positionen!.map((p) => ({ k: String(p.pos), wert: p.proz ?? 0, label: String(p.pos) }))} />}
              </>
            )}
            <p className="leise klein st-fakten">
              {s.wissen.zeit_s != null && <span>{t("stat2.tempo", { n: fmtZahl(s.wissen.zeit_s) })}</span>}
              <span>{t("stat2.verziehen", { n: zahl(s.wissen.verziehen) })}</span>
              <span>{t("stat2.leer", { n: zahl(s.wissen.leer) })}</span>
            </p>
          </>
        )}
      </Abschnitt>

      {/* 37-12 – odgovori: pogodak, iz prve, originalnost, zanimljivosti, promašaji, početna slova */}
      <Abschnitt id="antworten" zahl={s.antworten ? zahl(s.antworten.gesamt) : undefined} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.antworten} umschalten={() => klapp("antworten")}>
        {voll && s.antworten && s.antworten.gesamt > 0 && (
          <>
            <div className="kacheln st-mini">
              {/* Kresimir 27. 11. 2026 (12:54 / 12:58): Raketen kao pločica uz ostale (roza); pločica koja se može dodirnuti nešto i radi */}
              {s.raketen && s.raketen.n > 0 && (
                <KachelKlick
                  className="st-rakete"
                  wert={zahl(s.raketen.n)}
                  text={tn("stat2.raketen_wort", s.raketen.n)}
                  tipp={<Tipp text={t("tipp.stat_raketen")} label={t("tipp.was_ist", { name: tn("stat2.raketen_wort", 2) })} />}
                  unter={s.raketen.letzte ? t("stat2.raketen_zuletzt", { antwort: s.raketen.letzte.antwort }) : undefined}
                  offen={aListe === "raketen"}
                  onClick={(s.raketen.liste?.length ?? 0) > 0 ? () => setAListe(aListe === "raketen" ? null : "raketen") : undefined}
                />
              )}
              <KachelKlick
                wert={t("allgemein.prozent", { n: Math.round((100 * s.antworten.richtig) / s.antworten.gesamt) })}
                text={t("stat2.richtig_kachel", { r: zahl(s.antworten.richtig), g: zahl(s.antworten.gesamt) })}
                onClick={s.antworten.fehler.length > 0 ? () => oeffnenUndZeigen(["antworten"], "st-fehler") : undefined}
              />
              <KachelKlick
                wert={t("allgemein.prozent", { n: s.antworten.richtig ? Math.round((100 * s.antworten.erste) / s.antworten.richtig) : 0 })}
                text={t("stat2.erste_kachel")}
              />
              <KachelKlick
                wert={zahl(s.antworten.einzig)}
                text={t("stat2.einzig_kachel")}
                tipp={<Tipp text={t("tipp.stat_einzig")} label={t("tipp.was_ist", { name: t("stat2.einzig_kachel") })} />}
                offen={aListe === "einzig"}
                onClick={(s.einzig_liste?.length ?? 0) > 0 ? () => setAListe(aListe === "einzig" ? null : "einzig") : undefined}
              />
              {s.antworten.gleich_schnitt != null && (
                <KachelKlick
                  wert={t("allgemein.prozent", { n: fmtZahl(s.antworten.gleich_schnitt, { maximumFractionDigits: 1 }) })}
                  text={t("stat2.gleich_kachel")}
                  tipp={<Tipp text={t("tipp.stat_gleich")} label={t("tipp.was_ist", { name: t("stat2.gleich_kachel") })} />}
                  onClick={(s.wissen?.seltenste.length ?? 0) > 0 ? () => oeffnenUndZeigen(["wissen", "seltenste"], "st-seltenste") : undefined}
                />
              )}
            </div>
            {/* 12:58: popis ispod pločica (Raketen / nur du) */}
            {aListe && (
              <ul className="st-liste kompakt st-aliste">
                {(aListe === "raketen" ? (s.raketen?.liste ?? []) : (s.einzig_liste ?? [])).map((x, i) => (
                  <li key={i}>
                    <b>{x.antwort}</b>
                    <span className="leise klein">
                      {x.frage} · {datumKurz(x.d)}
                    </span>
                  </li>
                ))}
              </ul>
            )}
            <p className="leise klein st-fakten">
              {s.antworten.falsch != null && <span>{t("stat2.falsch_n", { n: zahl(s.antworten.falsch) })}</span>}
              {s.antworten.ohne != null && <span>{t("stat2.ohne_n", { n: zahl(s.antworten.ohne) })}</span>}
              {!!s.antworten.anerkannt && <span>{tn("stat2.anerkannt_n", s.antworten.anerkannt)}</span>}
            </p>
            <ul className="st-fakten-liste">
              {s.antworten.schnellste && (
                <li>
                  {t("stat2.schnellste", { antwort: s.antworten.schnellste.antwort, s: fmtZahl(s.antworten.schnellste.s, { maximumFractionDigits: 1 }) })}
                  <span className="leise klein"> · {s.antworten.schnellste.frage}</span>
                </li>
              )}
              {s.antworten.meiste_km && (
                <li>
                  {t("stat2.meiste_km", { antwort: s.antworten.meiste_km.antwort, km: zahl(s.antworten.meiste_km.km) })}
                  <span className="leise klein"> · {s.antworten.meiste_km.frage}</span>
                </li>
              )}
              {s.antworten.laengste && (
                <li>
                  {t("stat2.laengste", { antwort: s.antworten.laengste.antwort })}
                  <span className="leise klein"> · {s.antworten.laengste.frage}</span>
                </li>
              )}
            </ul>
            {s.antworten.fehler.length > 0 && (
              <>
                <h3 className="st-unter" id="st-fehler">{t("stat2.fehler_titel")}</h3>
                <ul className="st-liste kompakt">
                  {s.antworten.fehler.map((f, i) => (
                    <li key={i}>
                      <b>{f.text}</b>
                      <span className="leise klein">
                        {f.frage} · {datumKurz(f.d)}
                      </span>
                    </li>
                  ))}
                </ul>
              </>
            )}
            {s.antworten.buchstaben.length > 0 && (
              <>
                <h3 className="st-unter">{t("stat2.buchstaben_titel")}</h3>
                <div className="st-buchstaben">
                  {s.antworten.buchstaben.map((b) => (
                    <span key={b.b}>
                      <b>{b.b}</b>
                      <small>{zahl(b.n)}×</small>
                    </span>
                  ))}
                </div>
              </>
            )}
          </>
        )}
      </Abschnitt>

      {/* G – tijek i usporedba sa svima */}
      <Abschnitt id="verlauf" zahl={s.uebersicht.fahrten ? prozText(s.uebersicht.schnitt) : undefined} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.verlauf} umschalten={() => klapp("verlauf")}>
        {voll && (
          <>
            {s.besser_als != null && (
              <p className="st-gross">
                {t("stat2.besser_als", { n: zahl(s.besser_als) })}{" "}
                <Tipp text={t("tipp.stat_besser")} label={t("tipp.was_ist", { name: t("stat2.besser_kurz") })} />
              </p>
            )}
            {s.vergleich && s.vergleich.von > 0 && (
              <p className="st-kurz">
                <span>{t("stat2.vergleich", { ueber: zahl(s.vergleich.ueber), von: zahl(s.vergleich.von) })}</span>
                {s.vergleich.top10 > 0 && <span>{tn("stat2.top10", s.vergleich.top10)}</span>}
              </p>
            )}
            <Verlauf daten={s.verlauf ?? []} />
            {(s.tage14?.length ?? 0) > 1 && (
              <>
                <h3 className="st-unter">{t("stat2.tage14_titel")}</h3>
                <Saeulen
                  proz
                  werte={s.tage14!.map((x) => ({
                    k: x.d,
                    wert: x.ich,
                    label: x.d.slice(8, 10),
                    marke: x.alle ?? undefined,
                    leise: x.alle != null && x.ich < x.alle,
                  }))}
                />
                <p className="leise klein st-legende-strich">{t("stat2.tage14_legende")}</p>
              </>
            )}
          </>
        )}
      </Abschnitt>

      {/* B – vožnje */}
      <Abschnitt id="fahrten" zahl={zahl(s.uebersicht.fahrten)} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.fahrten} umschalten={() => klapp("fahrten")}>
        {voll && (
          <>
            <Kalender tage={s.kalender ?? []} />
            {s.fahrten_mehr && (
              <p className="st-kurz">
                <span>{t("stat2.median_proz", { p: prozText(s.fahrten_mehr.median_proz ?? 0) })}</span>
                <span>{t("stat2.schwaechste", { p: prozText(s.fahrten_mehr.schwaechste ?? 0) })}</span>
                <span>{tn("stat2.ziel_n", s.fahrten_mehr.ziel)}</span>
              </p>
            )}
            {/* 37-12 (odluka Kresimira 11:57): gdje staneš – samo % duljine rute, bez mjesta */}
            {s.halt && s.halt.some((n) => n > 0) && (
              <>
                <h3 className="st-unter">
                  {t("stat2.halt_titel")} <Tipp text={t("tipp.stat_halt")} label={t("tipp.was_ist", { name: t("stat2.halt_titel") })} />
                </h3>
                {/* Kresimir 12:34: udio vožnji u % (ne broj) */}
                <Saeulen
                  proz
                  relativ
                  werte={anteile(s.halt).map((p, i) => ({ k: String(i), wert: p, label: i === 10 ? t("stat2.halt_ziel") : String(i * 10), hervor: i === 10 }))}
                />
              </>
            )}
            {s.wochentage && s.wochentage.some((w) => w.n > 0) && (
              <>
                <h3 className="st-unter">{t("stat2.wochentage_titel")}</h3>
                <Saeulen proz werte={s.wochentage.map((w) => ({ k: String(w.tag), wert: w.proz ?? 0, label: t(WOCHENTAG[w.tag - 1]) }))} />
              </>
            )}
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
            {/* 37-12b (odluka Kresimira 12:23): vožnje po satu – 24 stupca umjesto 4 dijela dana */}
            {s.stunden && s.stunden.some((n) => n > 0) && (
              <>
                <h3 className="st-unter">{t("stat2.stunden_titel")}</h3>
                <Saeulen
                  klein
                  proz
                  relativ
                  werte={anteile(s.stunden).map((p, h) => ({ k: String(h), wert: p, label: h % 3 === 0 ? String(h) : "", hervor: p === Math.max(...anteile(s.stunden!)) && p > 0 }))}
                />
              </>
            )}
            {s.dauer_s != null && (
              <p className="leise klein">{t("stat2.dauer", { zeit: `${Math.floor(s.dauer_s / 60)}:${String(Math.round(s.dauer_s % 60)).padStart(2, "0")}` })}</p>
            )}
          </>
        )}
      </Abschnitt>

      {/* C – najboljih 5 */}
      <Abschnitt id="beste" zahl={s.uebersicht.fahrten ? prozText(s.uebersicht.bester) : undefined} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.beste} umschalten={() => klapp("beste")}>
        {voll &&
          ((s.beste?.length ?? 0) ? (
            <ol className="st-liste">
              {/* 37-12b: dodir otvara taj dan u Fahrtenbuchu */}
              {s.beste!.map((b, i) => (
                <li key={i} className="klickbar">
                  <button type="button" className="st-zeile" onClick={() => fahrtenbuchOeffnen(b.d, b.spiel)}>
                    <b>
                      {ort(b.von)} → {ort(b.nach)}
                    </b>
                    <span className="leise klein">
                      {datumKurz(b.d)}
                      {spiel ? "" : ` · ${spielName(b.spiel)}`} · {t("einheit.km", { n: zahl(b.km) })}
                    </span>
                    <span className="st-wert">{prozText(b.proz)} ›</span>
                  </button>
                </li>
              ))}
            </ol>
          ) : (
            <p className="leise">{t("stat2.nichts")}</p>
          ))}
      </Abschnitt>

      {/* D – karta */}
      <Abschnitt id="karte" zahl={landProzText(s.uebersicht.erobert)} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.karte} umschalten={() => klapp("karte")}>
        {voll && s.karte_info && (
          <>
            <p className="st-gross">
              {t("karte.proz_flaeche", { proz: landProzText(s.karte_info.proz) })} · {t("stat2.bahnhoefe", { n: zahl(s.karte_info.bahnhoefe), von: zahl(s.karte_info.bahnhoefe_alle) })}
            </p>
            {s.karte_info.laender.length > 0 && (
              <ul className="st-balken">
                {s.karte_info.laender.map((l) => (
                  <li key={l.bl}>
                    <span className="st-b-name">{l.name || regionName(l.bl.replace("-", "|")) || regije[l.bl] || (l.bl.includes("-") ? l.bl : landName(l.bl))}</span>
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
          </>
        )}
      </Abschnitt>

      {/* E – nizovi */}
      <Abschnitt id="serien" zahl={s.uebersicht.laengste ? tn("stat2.tage_n", s.uebersicht.laengste) : undefined} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.serien} umschalten={() => klapp("serien")}>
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
      <Abschnitt id="blitz" zahl={zahl(s.uebersicht.geblitzt)} voll={voll} probe={s.probe_moeglich} neu={laden} auf={!!auf.blitz} umschalten={() => klapp("blitz")}>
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
      {/* 90-05: moje prijave odgovora (prije u Putniku) – ispod Antworten */}
      {tab === "znanje" && <MeldungenKarte />}
      {tab === "duel" && <DuellAbschnitt auf={!!auf.duell || tab === "duel"} umschalten={() => klapp("duell")} />}
    </div>
    </TabKontext.Provider>
  );
}

// udjeli u % (zbroj 100) iz brojeva
const anteile = (l: number[]) => {
  const summe = l.reduce((a, b) => a + b, 0);
  return l.map((n) => (summe ? (100 * n) / summe : 0));
};
const WOCHENTAG: TextKey[] = ["stat2.wt_1", "stat2.wt_2", "stat2.wt_3", "stat2.wt_4", "stat2.wt_5", "stat2.wt_6", "stat2.wt_7"];

// 37-12: jednostavni stupci (bez biblioteka) – vrijednost iznad, oznaka ispod
// proz: vrijednosti su postoci (0–100) – visina prema 100 %, oznaka „x %“
// 37-12b: marke = crtica (npr. prosjek svih), leise = prigušen stupac (ispod prosjeka), klein = bez brojke iznad (24 sata)
function Saeulen({
  werte,
  proz = false,
  klein = false,
  relativ = false,
}: {
  werte: { k: string; wert: number; label: string; hervor?: boolean; marke?: number; leise?: boolean }[];
  proz?: boolean;
  klein?: boolean;
  relativ?: boolean; // udjeli (zbroj 100 %): visina prema najvećem stupcu
}) {
  const max = proz && !relativ ? 100 : Math.max(1, ...werte.map((w) => w.wert));
  return (
    <div className={klein ? "st-saeulen klein" : "st-saeulen"} style={{ gridTemplateColumns: `repeat(${werte.length}, minmax(0, 1fr))` }}>
      {werte.map((w) => (
        <div key={w.k} className={`st-saeule${w.hervor ? " an" : ""}${w.leise ? " leise" : ""}`} title={klein ? `${w.k}: ${proz ? t("allgemein.prozent", { n: fmtZahl(Math.round(w.wert)) }) : zahl(w.wert)}` : undefined}>
          {!klein && <small>{proz ? t("allgemein.prozent", { n: fmtZahl(Math.round(w.wert)) }) : zahl(w.wert)}</small>}
          <span className="st-s-spur" aria-hidden>
            <i style={{ height: `${Math.max(w.wert > 0 ? 4 : 0, (100 * w.wert) / max)}%` }} />
            {w.marke != null && <b className="st-s-marke" style={{ bottom: `${Math.min(100, (100 * w.marke) / max)}%` }} />}
          </span>
          <small className="leise">{w.label}</small>
        </div>
      ))}
    </div>
  );
}

// pločica u „Antworten“: s onClick je gumb (otvara popis ili skače na odjeljak), bez njega samo prikaz; ⓘ ostaje izvan gumba
function KachelKlick({
  wert,
  text,
  tipp,
  unter,
  offen,
  className,
  onClick,
}: {
  wert: React.ReactNode;
  text: string;
  tipp?: React.ReactNode;
  unter?: string;
  offen?: boolean;
  className?: string;
  onClick?: () => void;
}) {
  const inhalt = (
    <>
      <b>{wert}</b>
      <span>{text}</span>
      {unter && <small className="st-unter-text">{unter}</small>}
    </>
  );
  return (
    <div className={`kachel st-kachel${onClick ? " klick" : ""}${offen ? " offen" : ""}${className ? ` ${className}` : ""}`}>
      {onClick ? (
        <button type="button" className="st-k-knopf" aria-expanded={offen ?? undefined} onClick={onClick}>
          {inhalt}
        </button>
      ) : (
        <div className="st-k-knopf">{inhalt}</div>
      )}
      {tipp && <span className="st-k-tipp">{tipp}</span>}
    </div>
  );
}

function DuellAbschnitt({ auf, umschalten }: { auf: boolean; umschalten: () => void }) {
  const p = useDuellProfil(true);
  return (
    <section id="st-duell" className="st-abschnitt">
      <KlappTitel h2 titel={t(TITEL.duell)} auf={auf} umschalten={umschalten} zahl={p?.wertung ? zahl(p.wertung.rating) : undefined} />
      {auf && <StatistikTab p={p} themaText={bereichText} />}
    </section>
  );
}

// 13:57: naslov na sklapanje (h2 = poglavlje, h3 = dio poglavlja); ⓘ ostaje izvan gumba
// 73-07: zahl = sažetak uz naslov poglavlja (npr. „Fahrten · 33“), vidi se i kad je sklopljeno
function KlappTitel({ titel, auf, umschalten, tipp, id, h2 = false, zahl }: { titel: string; auf: boolean; umschalten: () => void; tipp?: React.ReactNode; id?: string; h2?: boolean; zahl?: string }) {
  const knopf = (
    <button type="button" className="st-klapp" aria-expanded={auf} onClick={umschalten}>
      <span className="st-klapp-pfeil" aria-hidden>
        ▸
      </span>
      {titel}
      {zahl && <span className="st-klapp-zahl">· {zahl}</span>}
    </button>
  );
  return h2 ? (
    <h2 className={auf ? "st-titel klapp auf" : "st-titel klapp"} id={id}>
      {knopf}
      {tipp}
    </h2>
  ) : (
    <h3 className={auf ? "st-unter klapp auf" : "st-unter klapp"} id={id}>
      {knopf}
      {tipp}
    </h3>
  );
}

// odjeljak: naslov; bez Aboa (osim Wissen ukratko) jedan redak „što je unutra“ i gumb za Abo
// 13:57: s Aboom / probom poglavlje se sklapa (naslov = gumb); bez Aboa uvijek otvoreno (kratko: jedan redak + gumb za Abo)
function Abschnitt({
  id,
  voll,
  probe,
  neu,
  auf,
  umschalten,
  zahl,
  children,
}: {
  id: Exclude<StatAbschnitt, "uebersicht" | "duell" | "kalender">;
  zahl?: string;
  voll: boolean;
  probe: boolean;
  neu: () => void;
  auf: boolean;
  umschalten: () => void;
  children: React.ReactNode;
}) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const tab = useContext(TabKontext); // 90-04: odjeljak samo na svojoj kartici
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
  if (TAB_VON[id] !== tab) return null;
  return (
    <section id={`st-${id}`} className="st-abschnitt">
      {voll ? <KlappTitel h2 titel={t(TITEL[id])} auf={auf} umschalten={umschalten} zahl={zahl} /> : <h2 className="st-titel">{t(TITEL[id])}</h2>}
      {(!voll || auf) && children}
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
