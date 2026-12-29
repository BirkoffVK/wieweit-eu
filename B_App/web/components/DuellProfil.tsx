"use client";
// Sprint 37-01 (odluka Kresimira 25. 11. 2026, A_Doku/AC_Sprint/37-01_Sprint_Duell_Statistik.md):
// stranica Duell – kartica profila, kartice Duelle | Statistik | Rangliste, kartica protivnika u duelu.
// Mobitel prvo: bez naslova odjeljaka, brojevi s malom oznakom. Što tko vidi odlučuje server (duell_profil, duell_rangliste).
// Abo se ne reklamira (odluka 24. 11.): Konto ne vidi što bi Abo imao.
import { SpielerName } from "./SpielerKarte";
import { useEffect, useRef, useState } from "react";
import { DUELL_EVENT, duellGegnerProfil, duellProfil, duellRangliste, type DuellGegnerProfil, type DuellProfil, type DuellRangliste, type DuellThemaStat } from "@/lib/server";
import { fahrgastOeffnen } from "./Konto";
import { Tipp } from "./Tipp";
import { KategorieIkona } from "./KategorieIkona";
import { WeicheStatistik } from "./Weiche";
import { BereichBaum, type BaumZeile } from "./BereichBaum";
import { HAUPT } from "@/lib/liga";

import { fmtZahl, t, tn } from "@/lib/texte";
type ThemaText = (b: string) => string;
const proz = (r: number, n: number) => (n ? Math.round((100 * r) / n) : 0);

// profil se osvježava nakon svake radnje u duelu; bez migracije 37-01 → null (stranica radi kao prije)
export function useDuellProfil(aktiv: boolean) {
  const [p, setP] = useState<DuellProfil | null>(null);
  useEffect(() => {
    if (!aktiv) return;
    const laden = () =>
      duellProfil()
        .then(setP)
        .catch(() => setP(null));
    laden();
    window.addEventListener(DUELL_EVENT, laden);
    return () => window.removeEventListener(DUELL_EVENT, laden);
  }, [aktiv]);
  return p;
}

// pobjede · remiji · porazi: traka + „13 S · 3 U · 13 N“
function Bilanz({ s, r, n }: { s: number; r: number; n: number }) {
  const summe = s + r + n;
  if (!summe) return null;
  return (
    <div className="dp-bilanz">
      <div className="dp-balken" aria-hidden>
        {s > 0 && <span className="s" style={{ flexGrow: s }} />}
        {r > 0 && <span className="r" style={{ flexGrow: r }} />}
        {n > 0 && <span className="n" style={{ flexGrow: n }} />}
      </div>
      <span className="leise klein">
        {t("duell.st_sun", { s, r, n })}
        <Tipp text={t("tipp.duell_sun")} label={t("tipp.duell_sun_label")} />
      </span>
    </div>
  );
}

// mala krivulja ranga (bez osi; za čitač zaslona „von … auf …“)
function Verlauf({ werte }: { werte: number[] }) {
  if (werte.length < 2) return null;
  const min = Math.min(...werte);
  const max = Math.max(...werte);
  const h = 32;
  const punkte = werte.map((w, i) => `${((i / (werte.length - 1)) * 100).toFixed(2)},${(max === min ? h / 2 : h - 2 - ((w - min) / (max - min)) * (h - 4)).toFixed(2)}`).join(" ");
  const steigt = werte[werte.length - 1] >= werte[0];
  return (
    <svg className={steigt ? "dp-verlauf hoch" : "dp-verlauf runter"} viewBox={`0 0 100 ${h}`} preserveAspectRatio="none" role="img" aria-label={t("duell.st_verlauf_sr", { a: werte[0], b: werte[werte.length - 1] })}>
      <polyline points={punkte} fill="none" vectorEffect="non-scaling-stroke" />
    </svg>
  );
}

export function ProfilKarte({ p, rating, s, r, n, weiche = false }: { p: DuellProfil | null; weiche?: boolean; rating: number; s: number; r: number; n: number }) {
  return (
    <div data-vodic="duel-profil" className="kasten duell-profil">
      <div className="dp-oben">
        <span className="dp-rang">
          <b>{rating}</b>
          {/* 109-08 (B3): Skretnica i klasični duel imaju svaki svoju ocjenu i omjer – piše čija je ova (vrsta zadnjeg duela) */}
          <small className="leise">
            {t("duell.st_rang")}
            {s + r + n > 0 && <> · {t(weiche ? "duell.v_weiche" : "duell.v_klassisch")}</>}
            <Tipp text={t("tipp.duell_rang")} label={t("tipp.duell_rang_label")} />
          </small>
        </span>
        {p?.verlauf && !weiche ? <Verlauf werte={p.verlauf} /> : <span className="dp-luecke" />}
        {/* 106-09: mjesto je s ljestvice klasičnog duela – uz ocjenu Skretnice se ne pokazuje */}
        {p?.platz != null && !weiche && (
          <span className="dp-platz">
            <b>{fmtZahl(p.platz)}.</b>
            <small className="leise">
              {t("duell.st_platz")}
              <Tipp text={t("tipp.duell_platz")} label={t("tipp.was_ist", { name: t("duell.st_platz") })} />
            </small>
          </span>
        )}
      </div>
      <Bilanz s={s} r={r} n={n} />
    </div>
  );
}

function GastHinweis() {
  return (
    <p className="leise klein">
      {t("duell.st_gast")}{" "}
      <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
        {t("konto.anmelden")}
      </button>
    </p>
  );
}

function ThemaZeile({ x, themaText }: { x: DuellThemaStat; themaText: ThemaText }) {
  const q = proz(x.r, x.n);
  return (
    <li className="dp-thema" title={t("duell.st_thema_title", { r: x.r, n: x.n })}>
      <span className="dp-thema-name">
        <KategorieIkona kod={x.bereich} groesse={24} />
        {themaText(x.bereich)}
      </span>
      <span className="dp-thema-balken" aria-hidden>
        <span style={{ width: `${q}%` }} />
      </span>
      <b>{q} %</b>
    </li>
  );
}

// 37-10b: tema duela → područje (stara područja ostaju svoja; teme 01–24 = grupe Kataloga, content/katalog/e01/gruppen.yaml)
const PODRUCJA = ["geografie", "natur", "essen", "sport", "kultur", "wissenschaft", "alltag", "offen", "regional"];
function themenBaum(themen: DuellThemaStat[], themaText: ThemaText): BaumZeile[] {
  const kg = HAUPT.D.katalog_gruppen ?? {};
  const proB = new Map<string, { n: number; r: number; unter: DuellThemaStat[] }>();
  for (const x of themen) {
    const b = PODRUCJA.includes(x.bereich) ? x.bereich : (kg[x.bereich] ?? x.bereich); // bez rasporeda: tema ostaje sama
    const z = proB.get(b) ?? { n: 0, r: 0, unter: [] };
    z.n += x.n;
    z.r += x.r;
    if (b !== x.bereich) z.unter.push(x);
    proB.set(b, z);
  }
  const zeile = (key: string, r: number, n: number, unter?: BaumZeile[]): BaumZeile => ({
    key,
    name: themaText(key),
    proz: proz(r, n),
    wert: `${proz(r, n)} %`,
    title: t("duell.st_thema_title", { r, n }),
    unter,
  });
  return [...proB.entries()]
    .map(([b, z]) => zeile(b, z.r, z.n, z.unter.map((u) => zeile(u.bereich, u.r, u.n)).sort((a, c) => c.proz - a.proz)))
    .sort((a, c) => c.proz - a.proz);
}

// 85 (Done/Sprint-85/47 8a): prekidač Klassisch · Weiche – Skretnica ima svoj Elo, rekord, prosjek i ljestvicu
export function StatistikTab({ p, themaText }: { p: DuellProfil | null; themaText: ThemaText }) {
  const [vrsta, setVrsta] = useState<"klassisch" | "weiche">("klassisch");
  const schalter = (
    <div className="chips dp-vrsta" role="group">
      {(["klassisch", "weiche"] as const).map((v) => (
        <button key={v} type="button" className={vrsta === v ? "an" : ""} aria-pressed={vrsta === v} onClick={() => setVrsta(v)}>
          {t(v === "klassisch" ? "duell.v_klassisch" : "duell.v_weiche")}
        </button>
      ))}
    </div>
  );
  if (vrsta === "weiche")
    return (
      <>
        {schalter}
        <WeicheStatistik />
      </>
    );
  return (
    <>
      {schalter}
      <KlassischTab p={p} themaText={themaText} />
    </>
  );
}

function KlassischTab({ p, themaText }: { p: DuellProfil | null; themaText: ThemaText }) {
  const [gegnerOffen, setGegnerOffen] = useState(false); // Kresimir 27. 11. 2026 (12:51): popis protivnika zatvoren, otvara se na dodir
  if (!p) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (p.stufe === "gast") return <GastHinweis />;
  if (!p.wertung.duelle && p.quote == null) return <p className="leise klein">{t("duell.st_leer")}</p>;
  // [vrijednost, oznaka, objašnjenje (Tipp)]
  const kacheln: [string, string, string][] = [
    [p.quote != null ? `${Math.round(p.quote * 100)} %` : "–", t("duell.st_treffer"), t("tipp.duell_treffer")],
    [p.zeit_ms != null ? t("duell.st_sekunden", { n: fmtZahl(p.zeit_ms / 1000, { maximumFractionDigits: 1 }) }) : "–", t("duell.st_zeit"), t("tipp.duell_zeit")],
    [String(p.serie ?? 0), t("duell.st_serie"), t("tipp.duell_serie")],
    [String(p.serie_max ?? 0), t("duell.st_serie_max"), t("tipp.duell_serie_max")],
    [String(p.rating_max ?? p.wertung.rating), t("duell.st_rang_max"), t("tipp.duell_rang_max")],
    [String(p.perfekt ?? 0), t("duell.st_perfekt"), t("tipp.duell_perfekt")],
  ];
  return (
    <div className="dp-statistik">
      <ul className="kacheln dp-kacheln">
        {kacheln.map(([wert, name, tipp]) => (
          <li key={name} className="kachel">
            <b>{wert}</b>
            <small className="leise">
              {name}
              <Tipp text={tipp} label={t("tipp.was_ist", { name })} />
            </small>
          </li>
        ))}
      </ul>
      {/* 37-10b (odluka Kresimira 27. 11. 2026): s punim popisom (Abo) teme u dva stupnja – područje → teme; Konto: najjača i najslabija */}
      {p.themen && p.themen.length > 2 && <BereichBaum zeilen={themenBaum(p.themen, themaText)} />}
      {p.themen && p.themen.length > 0 && p.themen.length <= 2 && (
        <ul className="dp-themen">
          {p.themen.map((x) => (
            <ThemaZeile key={x.bereich} x={x} themaText={themaText} />
          ))}
        </ul>
      )}
      {p.gegner && p.gegner.length > 0 && (
        <button type="button" className="dp-gegner-knopf" aria-expanded={gegnerOffen} onClick={() => setGegnerOffen(!gegnerOffen)}>
          {t("duell.st_gegner_liste", { n: p.gegner.length })} <span aria-hidden>{gegnerOffen ? "▾" : "▸"}</span>
        </button>
      )}
      {gegnerOffen && p.gegner && p.gegner.length > 0 && (
        <ul className="dp-gegner">
          {p.gegner.map((g) => (
            <li key={g.user}>
              <span className="dp-gegner-name">
                <b>
                  <SpielerName user={g.user} name={g.name} />
                </b>
                {g.rolle && (
                  <small className="leise">
                    {t(g.rolle === "lieblings" ? "duell.st_lieblingsgegner" : "duell.st_angstgegner")}
                    <Tipp text={t(g.rolle === "lieblings" ? "tipp.lieblingsgegner" : "tipp.angstgegner")} label={t("tipp.was_ist", { name: t(g.rolle === "lieblings" ? "duell.st_lieblingsgegner" : "duell.st_angstgegner") })} />
                  </small>
                )}
              </span>
              <span className="leise klein">{t("duell.st_sun", { s: g.s, r: g.r, n: g.n })}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

// vodoravni niz čipova liga: na mobitelu prstom, na računalu kotačić miša i strelice ‹ › (samo kad sve ne stane)
// anzahl = broj čipova (ponovna provjera rubova kad se popis promijeni, npr. filtar)
export function ChipLeiste({ children, label, anzahl }: { children: React.ReactNode; label: string; anzahl: number }) {
  const ref = useRef<HTMLDivElement>(null);
  const [rand, setRand] = useState({ links: false, rechts: false });
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const pruefen = () => {
      const vorne = el.scrollLeft > 2;
      const hinten = el.scrollLeft < el.scrollWidth - el.clientWidth - 2;
      // samo kad se stvarno promijeni – inače beskonačan krug iscrtavanja (greška 25. 11. 2026)
      setRand((alt) => (alt.links === vorne && alt.rechts === hinten ? alt : { links: vorne, rechts: hinten }));
    };
    const rad = (e: WheelEvent) => {
      if (Math.abs(e.deltaY) > Math.abs(e.deltaX) && el.scrollWidth > el.clientWidth) {
        el.scrollLeft += e.deltaY;
        e.preventDefault();
      }
    };
    pruefen();
    el.addEventListener("scroll", pruefen, { passive: true });
    el.addEventListener("wheel", rad, { passive: false });
    const ro = new ResizeObserver(pruefen);
    ro.observe(el);
    return () => {
      el.removeEventListener("scroll", pruefen);
      el.removeEventListener("wheel", rad);
      ro.disconnect();
    };
  }, [anzahl]);
  const schieben = (r: number) => ref.current?.scrollBy({ left: r * ref.current.clientWidth * 0.7, behavior: "smooth" });
  return (
    <div className="dp-chips-rahmen">
      {rand.links && (
        <button className="dp-chips-pfeil links" onClick={() => schieben(-1)} aria-label={t("duell.rl_links")}>
          ‹
        </button>
      )}
      <div className="dp-chips" ref={ref} role="group" aria-label={label}>
        {children}
      </div>
      {rand.rechts && (
        <button className="dp-chips-pfeil rechts" onClick={() => schieben(1)} aria-label={t("duell.rl_rechts")}>
          ›
        </button>
      )}
    </div>
  );
}

// zahtjev Kresimira 25. 11. 2026: jedno polje traži igrača (server, cijela ljestvica s pravim mjestom) i filtrira lige (čipovi)
export function RanglisteTab({ p }: { p: DuellProfil | null }) {
  const [liga, setLiga] = useState<string | null>(null);
  const [rl, setRl] = useState<DuellRangliste | null>(null);
  const [ligen, setLigen] = useState<{ id: string; name: string }[]>([]);
  const [fehler, setFehler] = useState(false);
  const [eingabe, setEingabe] = useState("");
  const [suche, setSuche] = useState(""); // s malim zakašnjenjem (ne poziv na svako slovo)
  const gast = p?.stufe === "gast";
  useEffect(() => {
    const z = window.setTimeout(() => setSuche(eingabe.trim().length >= 2 ? eingabe.trim() : ""), 300);
    return () => window.clearTimeout(z);
  }, [eingabe]);
  useEffect(() => {
    if (gast) return;
    let aktuell = true;
    duellRangliste(liga, suche)
      .then((x) => {
        if (!aktuell) return;
        setRl(x);
        setFehler(false);
        if (x.ligen) setLigen(x.ligen);
      })
      .catch(() => aktuell && setFehler(true));
    return () => {
      aktuell = false;
    };
  }, [liga, suche, gast]);
  if (gast || rl?.gast) return <GastHinweis />;
  const liste = rl?.liste ?? [];
  const ichDrin = liste.some((z) => z.ich);
  const q = eingabe.trim().toLocaleLowerCase();
  const ligenSicht = q.length >= 2 ? ligen.filter((l) => l.id === liga || l.name.toLocaleLowerCase().includes(q)) : ligen;
  return (
    <div className="dp-rangliste">
      <div className="dp-suche-zeile">
      <input
        className="dp-suche"
        type="search"
        value={eingabe}
        onChange={(e) => setEingabe(e.target.value)}
        placeholder={t("duell.rl_suche")}
        aria-label={t("duell.rl_suche")}
        enterKeyHint="search"
        autoComplete="off"
      />
      <Tipp text={t("tipp.duell_rangliste", { n: rl?.min ?? 10 })} label={t("tipp.duell_rangliste_label")} />
      </div>
      {ligen.length > 0 && (
        <ChipLeiste label={t("duell.rl_auswahl")} anzahl={ligenSicht.length}>
          <button className={liga == null ? "an" : ""} aria-pressed={liga == null} onClick={() => setLiga(null)}>
            {t("duell.rl_alle_ab", { n: rl?.min ?? 10 })}
          </button>
          {ligenSicht.map((l) => (
            <button key={l.id} className={liga === l.id ? "an" : ""} aria-pressed={liga === l.id} onClick={() => setLiga(l.id)}>
              {l.name}
            </button>
          ))}
        </ChipLeiste>
      )}
      {fehler ? (
        <p className="leise klein">{t("fehler.keine_verbindung")}</p>
      ) : !rl ? (
        <p className="leise">{t("allgemein.laedt")}</p>
      ) : liste.length === 0 ? (
        <p className="leise klein">{rl.suche ? t("duell.rl_kein_treffer") : t("duell.rl_leer")}</p>
      ) : (
        <ol className="dp-rl-liste">
          {liste.map((z, i) => (
            <li key={i} className={z.ich ? "ich" : ""}>
              <span className="dp-rl-platz">{z.platz}.</span>
              <span className="dp-rl-name">{z.user ? <SpielerName user={z.user} name={z.name} /> : z.name}</span>
              <b>{z.rating}</b>
            </li>
          ))}
          {!ichDrin && !rl.suche && rl.ich && (
            <>
              <li className="dp-rl-luecke" aria-hidden>
                …
              </li>
              <li className="ich">
                <span className="dp-rl-platz">{rl.ich.platz}.</span>
                <span className="dp-rl-name">{t("duell.rl_du")}</span>
                <b>{rl.ich.rating}</b>
              </li>
            </>
          )}
        </ol>
      )}
      {/* svi igrači: još nisi na ljestvici (manje od 10 završenih duela) */}
      {rl && liga == null && !rl.suche && !rl.ich && (p?.rangliste_fehlt ?? 0) > 0 && <p className="leise klein">{tn("duell.rl_noch_n", p?.rangliste_fehlt ?? 0)}</p>}
    </div>
  );
}

// kartica protivnika: jedan redak ispod zaglavlja duela
// 109-08 (B5): stand = stanje duela – omjer se čita ponovno kad duel završi; u Skretnici bez omjera klasičnih duela
export function GegnerZeile({ user, themaText, stand, weiche = false }: { user: string; themaText: ThemaText; stand?: string; weiche?: boolean }) {
  const [g, setG] = useState<DuellGegnerProfil | null>(null);
  useEffect(() => {
    duellGegnerProfil(user)
      .then(setG)
      .catch(() => setG(null));
  }, [user, stand]);
  if (!g) return null;
  const w = g.wertung;
  const teile: string[] = [];
  if (w.duelle > 0 && !weiche) teile.push(t("duell.st_sun", { s: w.siege, r: w.remis, n: w.niederlagen }));
  if (g.thema) teile.push(t("duell.gg_stark", { thema: themaText(g.thema.bereich) }));
  if (g.h2h.s + g.h2h.r + g.h2h.n > 0) teile.push(t("duell.gg_gegeneinander", { s: g.h2h.s, n: g.h2h.n }));
  if (!teile.length) return null;
  return <p className="duell-gegner-info leise klein">{teile.join(" · ")}</p>;
}
