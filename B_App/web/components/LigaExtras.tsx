"use client";
// Sprint 37-02 (odluka Kresimira 25. 11. 2026, A_Doku/AC_Sprint/37-02_Sprint_Freunde_Karte_Statistik.md):
// Freundesliga – kartica lige (mjesto danas/u mjesecu, „Zusammen erobert“), karta vožnji svih članova, statistika lige.
// Karta, trase i polja iz igre prikazanog dana (Bundesliga = HAUPT ili druga igra toga dana – dopuna 37-02), ne iz aktivne lige.
// Trase i osvojena polja računaju se u igri iz dnevne tablice (od, do, km) – isto kao za vlastitu vožnju.
import { SpielerName } from "./SpielerKarte";
import { FahrzeugBild } from "./FahrzeugBild";
import { useEffect, useMemo, useState } from "react";
import Karte, { type Strecke } from "./Karte";
import { Tipp } from "./Tipp";
import { HAUPT, ligaInfo, ligaLaden, ligaName, type Liga } from "@/lib/liga";
import { ChipLeiste } from "./DuellProfil";
import { tagPfad } from "@/lib/fahrt";
import { LEERES_NETZ, netzAusPfad, tagNetz } from "@/lib/tagNetz"; // Sprint 102: mreža dana (koridor), na karti samo trase
import { fahrzeugById } from "@/lib/netz";
import { sponsorAm, useSponsoren } from "@/lib/sponsoren";
import { SponsorMarke } from "./Sponsor";
import { anteilDeutschland, eroberteIds, feldFolge } from "@/lib/felder";
import { heutigerTagFuer } from "./spiel/allgemein";
import { ligaAntworten, ligaMonat, ligaStatistik, type LigaAntworten, type LigaStatistik, type LigaTabelle } from "@/lib/server";
import type { PfadPunkt, Tag } from "@/lib/typen";
import { prozText } from "@/lib/spieldaten";

import { t, tId, tn } from "@/lib/texte";
// boje vožnji redom tablice dana (dovoljno različite i u tamnoj temi)
const FARBEN = ["#1C6E8C", "#E8743B", "#3FAD6A", "#9B5DE5", "#D64545", "#C99A06", "#FF4FA3", "#2A8DB0", "#6B8E23", "#A0522D", "#4B6CB7", "#8A949A"];
const SIVO = "#B9C3C3";
const tageZwischen = (a: string, b: string) => Math.round((Date.parse(`${a}T12:00:00Z`) - Date.parse(`${b}T12:00:00Z`)) / 86400000);

type Linie = { user: string; name: string; ich: boolean; farbe: string; pfad: PfadPunkt[]; km: number; ids: string[] };
export type LigaTag = { liga: Liga; tag: Tag | undefined; linien: Linie[]; alle: string[]; zusammen: number | null };

export function useLigaTag(tab: LigaTabelle | null, L: Liga = HAUPT): LigaTag | null {
  return useMemo(() => {
    if (!tab || L.id !== (tab.spiel ?? HAUPT.id)) return null; // podaci igre još se učitavaju
    const nr = heutigerTagFuer(L.D.spiel?.start) - tageZwischen(tab.heute, tab.datum);
    const tag = L.D.tage[nr - 1];
    if (!tag) return { liga: L, tag: undefined, linien: [], alle: [], zusammen: null };
    const linien: Linie[] = [];
    const alle = new Set<string>();
    for (const z of tab.zeilen) {
      if (!z.gefahren || z.radar || !z.von || !z.nach) continue;
      try {
        const pfad = tagPfad(tagNetz(tag, L.ST), tag);
        if (pfad.length < 2) continue;
        const km = Math.min(z.km ?? 0, pfad[pfad.length - 1].km);
        const ids = eroberteIds(feldFolge(tagNetz(tag, L.ST), pfad), km);
        ids.forEach((id) => alle.add(id));
        linien.push({ user: z.user, name: z.name, ich: z.ich, farbe: FARBEN[linien.length % FARBEN.length], pfad, km, ids });
      } catch {
        // trasa se ne može složiti (stari plan dana) – vožnja samo u tablici
      }
    }
    return { liga: L, tag, linien, alle: [...alle], zusammen: alle.size ? anteilDeutschland(alle, L.FM, L.flaeche).proz : null };
  }, [tab, L]);
}

// kartica lige: mjesto danas, mjesto u mjesecu (Bahnpunkte), zajedno osvojeno
export function LigaKopf({ ligaId, tab, lt }: { ligaId: string; tab: LigaTabelle | null; lt: LigaTag | null }) {
  const [monatPlatz, setMonatPlatz] = useState<number | null>(null);
  useEffect(() => {
    ligaMonat(ligaId)
      .then((m) => {
        const i = m.zeilen.findIndex((z) => z.ich);
        setMonatPlatz(i >= 0 && m.zeilen[i].punkte > 0 ? m.zeilen.filter((z) => z.punkte > m.zeilen[i].punkte).length + 1 : null);
      })
      .catch(() => setMonatPlatz(null));
  }, [ligaId]);
  if (!tab) return null;
  const istHeute = tab.datum === tab.heute;
  const gefahren = tab.zeilen.filter((z) => z.gefahren).length;
  const ichIdx = tab.zeilen.findIndex((z) => z.ich && z.gefahren);
  const ich = ichIdx >= 0 ? tab.zeilen[ichIdx] : null;
  // isto mjesto kod jednakog postotka (kao u statistici)
  const platz = ich ? tab.zeilen.filter((z) => z.gefahren && (z.radar ? 0 : (z.proz ?? 0)) > (ich.radar ? 0 : (ich.proz ?? 0))).length + 1 : null;
  const kacheln: [string, string, string][] = [
    [platz ? t("ligen.k_platz_wert", { n: platz }) : "–", istHeute ? t("ligen.k_heute") : t("ligen.k_tag"), t("tipp.liga_platz_tag")],
    [monatPlatz ? t("ligen.k_platz_wert", { n: monatPlatz }) : "–", t("ligen.monat"), t("tipp.liga_platz_monat")],
    [lt?.zusammen != null ? prozText(lt.zusammen) : "–", t("ligen.k_zusammen"), t("tipp.liga_zusammen")],
  ];
  return (
    <div className="liga-kopf">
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
      <p className="leise klein">{tn("ligen.mitglieder", tab.zeilen.length)} · {t("ligen.gefahren_von", { n: gefahren, von: tab.zeilen.length })}</p>
    </div>
  );
}

// karta dana: vožnje svih članova u bojama; dodir na ime ističe jednu vožnju
export function LigaKarte({ lt }: { lt: LigaTag | null }) {
  const [fokus, setFokus] = useState<string | null>(null);
  if (!lt?.tag) return null;
  if (!lt.linien.length) return <p className="leise klein">{t("ligen.karte_leer")}</p>;
  const f = fokus && lt.linien.some((l) => l.user === fokus) ? fokus : null;
  const reihe = f ? [...lt.linien.filter((l) => l.user !== f), ...lt.linien.filter((l) => l.user === f)] : lt.linien;
  const strecken: Strecke[] = reihe.map((l) => ({ pfad: l.pfad, segmente: [{ von: 0, bis: l.km, farbe: f && l.user !== f ? SIVO : l.farbe }] }));
  const felder = f ? (lt.linien.find((l) => l.user === f)?.ids ?? []) : lt.alle;
  return (
    <>
      <div className="karte-rahmen liga-karte">
        <Karte netz={netzAusPfad(strecken.map((x) => x.pfad))} felder={lt.liga.D.felder} karte={lt.liga.karte} zustand={{ hin: felder }} pfad={null} strecken={strecken} kamera="dreieck" vonIds={[lt.tag.von]} halte={[lt.tag.von, lt.tag.ziel]} hand />
        <span className="karte-liga">{ligaName(lt.liga.info)}</span>
      </div>
      <div className="chips liga-legende" role="group" aria-label={t("ligen.karte_legende")}>
        {lt.linien.map((l) => (
          <button key={l.user} className={f === l.user ? "an" : ""} aria-pressed={f === l.user} onClick={() => setFokus(f === l.user ? null : l.user)}>
            <span className="ll-punkt" style={{ background: l.farbe }} aria-hidden />
            {l.ich ? <b>{l.name}</b> : l.name}
          </button>
        ))}
        <Tipp text={t("tipp.liga_karte")} label={t("tipp.liga_karte_label")} />
      </div>
    </>
  );
}

// statistika lige (Gast/Konto: tekući mjesec, Abo: sve – odlučuje server)
export function LigaStatistikTab({ ligaId }: { ligaId: string }) {
  const [s, setS] = useState<LigaStatistik | null>(null);
  const [fehler, setFehler] = useState(false);
  const [spiel, setSpiel] = useState<string | null>(null); // dopuna 37-02: null = Bundesliga, inače druga igra
  const [spiele, setSpiele] = useState<string[]>([]);
  useEffect(() => {
    let aktuell = true;
    ligaStatistik(ligaId, spiel)
      .then((x) => {
        if (!aktuell) return;
        setS(x);
        setFehler(false);
        if (x.spiele) setSpiele(x.spiele);
      })
      .catch(() => aktuell && setFehler(true));
    return () => {
      aktuell = false;
    };
  }, [ligaId, spiel]);
  // igre koje su članovi vozili u razdoblju
  const auswahl =
    spiele.length > 1 ? (
      <ChipLeiste label={t("ligen.spiel_auswahl_statistik")} anzahl={spiele.length}>
        {spiele.map((id) => {
          const an = (s?.spiel ?? HAUPT.id) === id;
          return (
            <button key={id} className={an ? "an" : ""} aria-pressed={an} onClick={() => setSpiel(id === HAUPT.id ? null : id)}>
              {ligaName(ligaInfo(id)) || id}
            </button>
          );
        })}
      </ChipLeiste>
    ) : null;
  if (fehler) return <p className="leise klein">{t("fehler.keine_verbindung")}</p>;
  if (!s) return <p className="leise">{t("allgemein.laedt")}</p>;
  const mit = s.mitglieder.filter((m) => m.tage > 0);
  if (!mit.length)
    return (
      <>
        {auswahl}
        <p className="leise klein">{t("ligen.st_leer")}</p>
      </>
    );
  const maxSiege = mit.reduce((a, m) => (m.siege > a.siege ? m : a), mit[0]);
  const maxSerie = mit.reduce((a, m) => (m.serie_max > a.serie_max ? m : a), mit[0]);
  const kacheln: [string, string, string, string][] = [
    [s.rekord ? prozText(s.rekord.proz) : "–", s.rekord?.name ?? "", t("ligen.st_rekord"), t("tipp.liga_rekord")],
    [String(maxSiege.siege), maxSiege.siege ? maxSiege.name : "", t("ligen.st_siege_meiste"), t("tipp.liga_siege")],
    [String(maxSerie.serie_max), maxSerie.serie_max ? maxSerie.name : "", t("ligen.st_serie_laengste"), t("tipp.liga_serie")],
  ];
  return (
    <div className="dp-statistik">
      {auswahl}
      <p className="leise klein">{s.zeitraum === "monat" ? t("ligen.st_monat") : t("ligen.st_alle")}</p>
      <LigaStatistikKarte s={s} />
      <ul className="kacheln dp-kacheln">
        {kacheln.map(([wert, wer, name, tipp]) => (
          <li key={name} className="kachel">
            <b>{wert}</b>
            {wer && <span className="klein ls-wer">{wer}</span>}
            <small className="leise">
              {name}
              <Tipp text={tipp} label={t("tipp.was_ist", { name })} />
            </small>
          </li>
        ))}
      </ul>
      <div className="ls-tabelle" role="table" aria-label={t("ligen.st_tabelle")}>
        <div className="ls-zeile ls-kopf leise klein" role="row">
          <span role="columnheader" />
          <span role="columnheader">{t("ligen.st_tage")}</span>
          <span role="columnheader">
            {t("ligen.st_schnitt")}
            <Tipp text={t("tipp.liga_schnitt")} label={t("tipp.was_ist", { name: t("ligen.st_schnitt") })} />
          </span>
          <span role="columnheader">{t("ligen.st_siege")}</span>
          <span role="columnheader">{t("ligen.st_serie")}</span>
        </div>
        {mit.map((m) => (
          <div key={m.user} className={m.ich ? "ls-zeile ich" : "ls-zeile"} role="row">
            <span role="cell" className="ls-name">
              <SpielerName user={m.user} name={m.name} />
            </span>
            <span role="cell">{m.tage}</span>
            <span role="cell">{m.schnitt != null ? prozText(m.schnitt) : "–"}</span>
            <span role="cell">{m.siege}</span>
            <span role="cell">{m.serie}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

// dopuna 3 (odluka Kresimira 25. 11. 2026): šarena karta osvojenog u razdoblju – po polju boja člana koji ga je najčešće osvojio
// (jednako često: onaj koji je u tablici statistike više). Trase i polja računa igra iz vožnji (kao karta dana).
function LigaStatistikKarte({ s }: { s: LigaStatistik }) {
  // redoslijed i boje kao tablica statistike (stabilno dok se statistika ne učita iznova)
  const reihe = useMemo(() => s.mitglieder.filter((m) => m.tage > 0), [s]);
  const spielId = s.spiel ?? HAUPT.id;
  const [L, setL] = useState<Liga>(HAUPT);
  const [fokus, setFokus] = useState<string | null>(null);
  useEffect(() => {
    if (spielId === HAUPT.id) return setL(HAUPT);
    ligaLaden(spielId)
      .then(setL)
      .catch(() => setL(HAUPT));
  }, [spielId]);
  const daten = useMemo(() => {
    if (L.id !== spielId || !s.fahrten?.length || !s.heute) return null;
    const heuteNr = heutigerTagFuer(L.D.spiel?.start);
    const folgen = new Map<string, ReturnType<typeof feldFolge> | null>();
    const zaehler = new Map<string, Map<string, number>>();
    const alle = new Set<string>();
    for (const [user, tagIso, von, nach, km] of s.fahrten) {
      const nr = heutigerTagFuer(L.D.spiel?.start) - tageZwischen(s.heute, tagIso);
      const tag = L.D.tage[nr - 1];
      if (!tag || nr > heuteNr) continue;
      const key = `${nr}|${von}|${nach}`;
      if (!folgen.has(key)) {
        try {
          const pfad = tagPfad(tagNetz(tag, L.ST), tag);
          folgen.set(key, pfad.length > 1 ? feldFolge(tagNetz(tag, L.ST), pfad) : null);
        } catch {
          folgen.set(key, null);
        }
      }
      const folge = folgen.get(key);
      if (!folge) continue;
      for (const id of eroberteIds(folge, km)) {
        alle.add(id);
        const m = zaehler.get(id) ?? new Map<string, number>();
        m.set(user, (m.get(user) ?? 0) + 1);
        zaehler.set(id, m);
      }
    }
    const rang = new Map(reihe.map((r, i) => [r.user, i]));
    const farbe = new Map(reihe.map((r, i) => [r.user, FARBEN[i % FARBEN.length]]));
    const sieger: Record<string, string> = {};
    const anzahl = new Map<string, number>();
    for (const [id, m] of zaehler) {
      let best: string | null = null;
      for (const [u, n] of m) {
        const b = best ? (m.get(best) ?? 0) : -1;
        if (n > b || (n === b && (rang.get(u) ?? 99) < (rang.get(best!) ?? 99))) best = u;
      }
      if (best) {
        sieger[id] = best;
        anzahl.set(best, (anzahl.get(best) ?? 0) + 1);
      }
    }
    return { sieger, farbe, anzahl, zusammen: alle.size ? anteilDeutschland(alle, L.FM, L.flaeche).proz : null };
  }, [L, spielId, s.fahrten, s.heute, reihe]);
  if (!daten) return null;
  const feldFarben: Record<string, string> = {};
  for (const [id, u] of Object.entries(daten.sieger)) if (!fokus || u === fokus) feldFarben[id] = daten.farbe.get(u) ?? SIVO;
  const legende = reihe.filter((r) => (daten.anzahl.get(r.user) ?? 0) > 0);
  return (
    <>
      <div className="karte-rahmen liga-karte">
        <Karte netz={LEERES_NETZ} felder={L.D.felder} karte={L.karte} zustand={{}} pfad={null} strecken={[]} kamera="ganz" feldFarben={feldFarben} hand />
        <span className="karte-liga">{ligaName(L.info)}</span>
      </div>
      {daten.zusammen != null && (
        <p className="klein">
          {t("ligen.st_zusammen", { proz: prozText(daten.zusammen) })}
          <Tipp text={t("tipp.liga_statistik_karte")} label={t("tipp.liga_statistik_karte_label")} />
        </p>
      )}
      <div className="chips liga-legende" role="group" aria-label={t("ligen.karte_legende")}>
        {legende.map((r) => (
          <button key={r.user} className={fokus === r.user ? "an" : ""} aria-pressed={fokus === r.user} onClick={() => setFokus(fokus === r.user ? null : r.user)}>
            <span className="ll-punkt" style={{ background: daten.farbe.get(r.user) }} aria-hidden />
            {r.ich ? <b>{r.name}</b> : r.name}
            <span className="leise klein">{daten.anzahl.get(r.user)}</span>
          </button>
        ))}
      </div>
    </>
  );
}

// dopuna 5 (odluke Kresimira 25. 11. 2026): kako je član odgovorio – pitanje, odgovor, vozilo (s logom sponzora ako je prodan),
// km, rijetkost, „wie du“. Pravila vidljivosti provodi server; ovdje samo prikaz i poruka.
export function LigaAntwortenListe({ ligaId, user, datum, heute, spiel, L }: { ligaId: string; user: string; datum: string; heute: string; spiel: string | null; L: Liga }) {
  const [a, setA] = useState<LigaAntworten | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const sp = useSponsoren(L.id);
  useEffect(() => {
    ligaAntworten(ligaId, user, datum, spiel)
      .then(setA)
      .catch((e) => {
        const m = e instanceof Error ? e.message : String(e);
        setFehler(
          m.includes("liga_antworten_erst_fahren")
            ? t("ligen.antw_erst_fahren")
            : m.includes("liga_antworten_konto")
              ? t("ligen.antw_konto")
              : m.includes("liga_antworten_keine_fahrt")
                ? t("ligen.antw_keine")
                : t("fehler.keine_verbindung")
        );
      });
  }, [ligaId, user, datum, spiel]);
  if (fehler) return <p className="leise klein lt-antworten">{fehler}</p>;
  if (!a) return <p className="leise klein lt-antworten">{t("allgemein.laedt")}</p>;
  // tekst pitanja: ista pitanja kao vožnja člana (trasa od–do toga dana)
  let fragen: { frage: string }[] = [];
  let trasse = 0; // duljina trase (km) – za „% od mogućeg“
  try {
    const nr = heutigerTagFuer(L.D.spiel?.start) - tageZwischen(heute, datum);
    const tag = L.D.tage[nr - 1];
    if (tag) {
      const pfad = tagPfad(tagNetz(tag, L.ST), tag);
      fragen = tag.fragen;
      trasse = pfad[pfad.length - 1]?.km ?? 0;
    }
  } catch {
    fragen = [];
  }
  const R = L.D.regeln;
  // dopuna 6 (odluka Kresimira 25. 11. 2026): koliko je od najboljeg mogućeg na tom pitanju osvojeno
  // (najrjeđi odgovor = km_anteil_max × trasa = 100 %; Raketa ide preko, prikaz najviše 100 %)
  const maxKm = (R.km_anteil_max ?? 0.125) * trasse;
  const proz = (km: number) => (maxKm > 0 ? Math.min(100, Math.round((100 * km) / maxKm)) : null);
  return (
    <ol className="lt-antworten">
      {a.antworten.map((x) => {
        const fz = fahrzeugById(x.fahrzeug, R);
        const b = sponsorAm(sp, fz?.id, datum);
        return (
          <li key={x.pos}>
            {/* Test 26. 11. 2026 (Kresimir, iPhone): kompaktno – pitanje u jednom retku, zatim odgovor i brojke bez riječi
                koje se same razumiju; usporedba samo mjesto u ligi i najbolji odgovor lige (kad nije isti) */}
            <span className="leise klein lta-frage" title={fragen[x.pos - 1]?.frage}>
              {fragen[x.pos - 1]?.frage ?? t("ligen.k_platz_wert", { n: x.pos })}
            </span>
            <span className="lta-zeile">
              <span className="lta-fz" title={fz ? tId("fahrzeug.", fz.id, fz.name) : t("fahrzeug.signalstoerung")}>
                {fz ? <FahrzeugBild f={fz} groesse={34} titel={false} spiel={L.id} datum={datum} /> : "⚠️"}
              </span>
              <b className={x.antwort ? "lta-antwort" : "lta-antwort lta-nichts"}>{x.antwort ?? (x.eingabe || "–")}</b>
              {x.gleich && <span className="lta-gleich">{t("ligen.antw_wie_du")}</span>}
              <span className="lta-rechts leise klein">
                {t("einheit.plus_km", { n: Math.round(x.km) })}
                {proz(x.km) != null && (
                  <>
                    {" · "}
                    <b className="lta-max">{t("ligen.antw_max", { p: proz(x.km) ?? 0 })}</b>
                  </>
                )}
                {(x.liga_n ?? 0) > 1 && <> · {t("ligen.antw_liga_platz", { platz: x.liga_platz ?? 1, n: x.liga_n ?? 0 })}</>}
              </span>
            </span>
            {x.liga_beste && x.liga_beste.antwort !== x.antwort && (
              <span className="lta-vergleich leise klein">{t("ligen.antw_beste", { antwort: x.liga_beste.antwort, km: Math.round(x.liga_beste.km) })}</span>
            )}
            {b && (
              <span className="lta-sponsor">
                <SponsorMarke b={b} kurz />
              </span>
            )}
          </li>
        );
      })}
    </ol>
  );
}
