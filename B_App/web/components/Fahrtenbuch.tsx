"use client";
// Sprint 06a/06b – Fahrtenbuch (odluke Kresimira 20. 11. 2026): osobna arhiva službenih vožnji kao mjesečni kalendar.
// Detalji (pitanja, odgovori, vozila, km po pitanju) za danas i jučer besplatno, starije s Aboom ili probom
// (public.recht 'fahrtenbuch'). Server to provjerava (Edge funkcija `fahrt` + RLS na journey_answers) – ovdje je samo
// prikaz. Pregled vožnji (journeys) i dalje stiže u preglednik; za starije dane bez Aboa prikazuje se samo km.
// Sprint 12 (odluka 20. 11. 2026): SVE lige u jednom kalendaru – dan s oznakom po ligi, dodir otvara vožnje toga dana.
// Imena stanica i vozila dolaze iz lige vožnje (ligaLaden; aktivna liga je već učitana).
import { useEffect, useMemo, useState } from "react";
import { FahrzeugBild } from "./FahrzeugBild";
import { type FahrtZeile } from "./Ansichten";
import { tagPfad, zonenDatum } from "@/lib/fahrt";
import { fahrzeugById, letzteStation } from "@/lib/netz";
import { tagNetz } from "@/lib/tagNetz";
import { km2Text, prozText } from "@/lib/spieldaten";
import { L, LIGA_EVENT, ligaInfo, ligaLaden, ligaName, type Liga } from "@/lib/liga";
import { tagFahren } from "./spiel/allgemein";
import { SERVER_AKTIV, duellFahrtenbuch, favoritSetzen, meineFahrtGleich, meineFavoriten, serverFahrt, type DuellTag, type Favorit, type ServerFahrt, type ServerTeil } from "@/lib/server";
import { BahnhofLink } from "./BahnhofLink";
import { SponsorFuer } from "./Sponsor";

import { t, tn, tx, aktuelleZone, fmtDatum, fmtZahl, tId } from "@/lib/texte";
// Sprint 25 (odluka Kresimira 24. 11. 2026): bez spominjanja Aboa dok nema odluke o pretplati – samo činjenica

export type FahrtbuchZeile = FahrtZeile & { spiel: string };

// Sprint 37: mjesec i godina u formatu jezika (Intl), dan.mjesec i kratice dana iz texte/
const monatName = (ym: string) => fmtDatum(Date.UTC(Number(ym.slice(0, 4)), Number(ym.slice(5, 7)) - 1, 15), { month: "long", year: "numeric", timeZone: "UTC" });
const datumText = (d: string) => t("datum.tag_monat", { t: Number(d.slice(8, 10)), m: Number(d.slice(5, 7)) });
// službeni datum igre (Europe/Berlin) – isto pravilo kao na serveru: danas i jučer otvoreno
const gestern = () => zonenDatum(Date.parse(`${zonenDatum(Date.now(), aktuelleZone())}T12:00:00Z`) - 86400000, aktuelleZone()); // Sprint 37: zona igre

// 06b (odluka Kresimira 20. 11. 2026): Fahrtenbuch kao mjesečni kalendar, svaki dan s poveznicom
// (?ansicht=fahrgast&fahrt=JJJJ-MM-DD). Za starije dane bez Aboa samo koliko je daleko stigao (km); danas, jučer
// i s Aboom/probom: relacija, rezultat i detalji (pitanja, odgovori, vozila).
const woche = () => t("datum.wochentage_kurz").split("|");
const kmKurz = (km: number) => t("einheit.km", { n: fmtZahl(Math.round(km)) });
const monatPlus = (ym: string, n: number) => {
  const d = new Date(Date.UTC(Number(ym.slice(0, 4)), Number(ym.slice(5, 7)) - 1 + n, 1));
  return d.toISOString().slice(0, 7);
};
const URL_PARAM = "fahrt";
// kratka oznaka igre u kalendaru (više glavnih igara, npr. de + hr): oznaka igre iz spiele.id
const kuerzel = (spiel: string) => (ligaInfo(spiel)?.id ?? spiel).slice(0, 2).toUpperCase();

// liga vožnje (imena stanica, vozila): aktivna odmah, ostale se učitavaju
function useLiga(spiel: string): Liga | null {
  const [l, setL] = useState<Liga | null>(spiel === L.id ? L : null);
  useEffect(() => {
    if (spiel === L.id) return setL(L);
    let weg = false;
    ligaLaden(spiel)
      .then((x) => !weg && setL(x))
      .catch(() => !weg && setL(null));
    return () => {
      weg = true;
    };
  }, [spiel]);
  return l;
}

// Sprint 19c (odluka Kresimira 20. 11. 2026): završeni dueli u kalendaru (dan završetka) s protivnikom i rezultatom – ⚔️ u danu.
// Gost / baza bez 19b: prazno bez greške.
function useDuelleImMonat(monat: string): DuellTag[] {
  const [d, setD] = useState<DuellTag[]>([]);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    let weg = false;
    const bis = new Date(Date.UTC(Number(monat.slice(0, 4)), Number(monat.slice(5, 7)), 0)).toISOString().slice(0, 10);
    duellFahrtenbuch(`${monat}-01`, bis)
      .then((x) => !weg && setD(x ?? []))
      .catch(() => !weg && setD([]));
    return () => {
      weg = true;
    };
  }, [monat]);
  return d;
}
const duellErgebnis = (e: DuellTag["ergebnis"]) => (e === "sieg" ? t("fahrtenbuch.gewonnen") : e === "niederlage" ? t("fahrtenbuch.verloren") : t("fahrtenbuch.unentschieden"));

// 37-13 (odluka Kresimira 27. 11. 2026): odigraj dan „nur zum Spaß“ (prijelaz na taj dan u igri; liga po potrebi)
const tagSpielen = (spiel: string, d: string) => tagFahren(spiel, d, L.id, ligaInfo(spiel)?.start, LIGA_EVENT);
function TagFahrenKnopf({ spiel, d }: { spiel: string; d: string }) {
  return (
    <button className="knopf haupt klein fb-fahren" onClick={() => tagSpielen(spiel, d)}>
      {t("fahrtenbuch.tag_fahren")}
    </button>
  );
}
function useFavoriten() {
  const [liste, setListe] = useState<Favorit[]>([]);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    meineFavoriten()
      .then(setListe)
      .catch(() => setListe([]));
  }, []);
  const umschalten = async (spiel: string, d: string) => {
    const an = !liste.some((f) => f.spiel === spiel && f.d === d);
    setListe((l) => (an ? [{ spiel, d }, ...l] : l.filter((f) => !(f.spiel === spiel && f.d === d))));
    try {
      await favoritSetzen(spiel, d, an);
    } catch {
      setListe((l) => (an ? l.filter((f) => !(f.spiel === spiel && f.d === d)) : [{ spiel, d }, ...l])); // natrag
    }
  };
  return { liste, umschalten };
}

export default function Fahrtenbuch({ liste, archiv, spiel = L.id }: { liste: FahrtbuchZeile[]; archiv: boolean; spiel?: string }) {
  const fav = useFavoriten();
  const meineFav = fav.liste.filter((f) => f.spiel === spiel).sort((a, b) => b.d.localeCompare(a.d));
  const istFav = (d: string) => meineFav.some((f) => f.d === d);
  const start = ligaInfo(spiel)?.start ?? "2026-11-01";
  const heute = zonenDatum(Date.now(), aktuelleZone());
  const g = gestern();
  const proTag = new Map<string, FahrtbuchZeile[]>();
  for (const e of liste) proTag.set(e.datum, [...(proTag.get(e.datum) ?? []), e]);
  // u danu: najprije aktivna liga, zatim redoslijed iz spiele.yaml
  const reihe = (a: FahrtbuchZeile, b: FahrtbuchZeile) => (a.spiel === L.id ? -1 : b.spiel === L.id ? 1 : a.spiel.localeCompare(b.spiel));
  const [wahl, setWahl] = useState<string | null>(null);
  const [monat, setMonat] = useState(heute.slice(0, 7));
  const duelle = useDuelleImMonat(monat);
  const duelleAm = (d: string) => duelle.filter((x) => x.tag === d);
  // poveznica dana (npr. iz e-pošte ili spremljena): otvori taj dan i njegov mjesec
  useEffect(() => {
    const d = new URLSearchParams(window.location.search).get(URL_PARAM);
    if (d && /^\d{4}-\d{2}-\d{2}$/.test(d)) {
      setWahl(d);
      setMonat(d.slice(0, 7));
    }
  }, []);
  if (!liste.length) return <p className="leise">{t("fahrtenbuch.noch_keine")}</p>;

  const erster = liste.reduce((m, e) => (e.datum < m ? e.datum : m), heute).slice(0, 7);
  const tage = new Date(Date.UTC(Number(monat.slice(0, 4)), Number(monat.slice(5, 7)), 0)).getUTCDate();
  const versatz = (new Date(`${monat}-01T12:00:00Z`).getUTCDay() + 6) % 7; // ponedjeljak = 0
  const imMonat = liste.filter((e) => e.datum.startsWith(monat)).length;
  const mehrereLigen = new Set(liste.map((e) => e.spiel)).size > 1;

  const waehlen = (d: string, ev: React.MouseEvent) => {
    ev.preventDefault();
    const neu = wahl === d ? null : d;
    setWahl(neu);
    const p = new URLSearchParams(window.location.search);
    if (neu) p.set(URL_PARAM, neu);
    else p.delete(URL_PARAM);
    window.history.replaceState(null, "", `?${p.toString()}`);
  };
  const link = (d: string) => `?${new URLSearchParams({ ansicht: "fahrgast", [URL_PARAM]: d }).toString()}`;
  const fahrten = wahl ? [...(proTag.get(wahl) ?? [])].sort(reihe) : [];

  return (
    <>
      {/* Test 24. 11. 2026 (Kresimir: tekst ispod naslova – treba li?): legenda maknuta; Fahrgast pokazuje jednu ligu,
          broj vožnji stoji uz mjesec, a za stariji dan to piše kad ga se otvori */}
      <div className="fb-kal-kopf">
        <button className="knopf klein" disabled={monat <= erster} onClick={() => setMonat(monatPlus(monat, -1))} aria-label={t("fahrtenbuch.monat_zurueck")}>
          ‹
        </button>
        <b>
          {monatName(monat)} <span className="leise klein">· {tn("stat2.tage_n", imMonat)}</span>{/* 73-07: broj odvoženih dana riječima */}
        </b>
        <button className="knopf klein" disabled={monat >= heute.slice(0, 7)} onClick={() => setMonat(monatPlus(monat, 1))} aria-label={t("fahrtenbuch.monat_weiter")}>
          ›
        </button>
      </div>
      {/* 37-13: favoriti ove lige – skok na dan */}
      {meineFav.length > 0 && (
        <div className="chips fb-favoriten">
          <span className="leise klein">★ {t("fahrtenbuch.favoriten")}</span>
          {meineFav.map((f) => (
            <button
              key={f.d}
              className={wahl === f.d ? "an" : ""}
              onClick={() => {
                setWahl(f.d);
                setMonat(f.d.slice(0, 7));
              }}
            >
              {datumText(f.d)}
            </button>
          ))}
        </div>
      )}
      <div className="fb-kal">
        {woche().map((w) => (
          <span key={w} className="fb-kal-wt">
            {w}
          </span>
        ))}
        {Array.from({ length: versatz }, (_, k) => (
          <span key={`l${k}`} />
        ))}
        {Array.from({ length: tage }, (_, k) => {
          const d = `${monat}-${String(k + 1).padStart(2, "0")}`;
          const fs = [...(proTag.get(d) ?? [])].sort(reihe);
          const du = duelleAm(d).length;
          if (!fs.length && du)
            return (
              <a key={d} href={link(d)} onClick={(ev) => waehlen(d, ev)} className={`fb-kal-tag leer mit-duell${d === heute ? " heute" : ""}${wahl === d ? " gewaehlt" : ""}`}>
                <span className="fb-kal-nr">{k + 1}</span>
                <span className="fb-kal-duell" aria-label={tn("fahrtenbuch.duelle_aria", du)}>⚔️</span>
              </a>
            );
          if (!fs.length && d < heute && d >= start && (archiv || d >= g))
            return (
              <a key={d} href={link(d)} onClick={(ev) => waehlen(d, ev)} className={`fb-kal-tag leer spielbar${wahl === d ? " gewaehlt" : ""}`}>
                <span className="fb-kal-nr">{k + 1}</span>
                {istFav(d) && <span className="fb-kal-fav" aria-hidden>★</span>}
              </a>
            );
          if (!fs.length)
            return (
              <span key={d} className={`fb-kal-tag leer${d === heute ? " heute" : ""}`}>
                {k + 1}
              </span>
            );
          const f = fs[0];
          const staerke = f.hin.radar ? 0 : Math.min(1, Math.max(0.15, f.proz / 100));
          return (
            <a
              key={d}
              href={link(d)}
              onClick={(ev) => waehlen(d, ev)}
              className={`fb-kal-tag${d === heute ? " heute" : ""}${wahl === d ? " gewaehlt" : ""}`}
              style={{ "--staerke": staerke } as React.CSSProperties}
              title={fs.map((x) => ligaName(ligaInfo(x.spiel))).join(", ")}
            >
              <span className="fb-kal-nr">{k + 1}</span>
              <span className="fb-kal-km">{f.hin.radar ? "📸" : Math.round(f.km ?? 0)}</span>
              {istFav(d) && <span className="fb-kal-fav" aria-hidden>★</span>}
              {du > 0 && (
                <span className="fb-kal-duell" aria-label={tn("fahrtenbuch.duelle_aria", du)}>
                  ⚔️
                </span>
              )}
              {mehrereLigen && (
                <span className="fb-kal-ligen">
                  {fs.map((x) => (
                    <i key={x.spiel}>{kuerzel(x.spiel)}</i>
                  ))}
                </span>
              )}
            </a>
          );
        })}
      </div>
      {wahl && (
        <div className="fb-tag">
          {SERVER_AKTIV && wahl <= heute && (
            <button
              className={istFav(wahl) ? "fb-stern an" : "fb-stern"}
              aria-pressed={istFav(wahl)}
              aria-label={t(istFav(wahl) ? "fahrtenbuch.favorit_aus" : "fahrtenbuch.favorit_an")}
              title={t(istFav(wahl) ? "fahrtenbuch.favorit_aus" : "fahrtenbuch.favorit_an")}
              onClick={() => fav.umschalten(spiel, wahl)}
            >
              {istFav(wahl) ? "★" : "☆"}
            </button>
          )}
          {!fahrten.length ? (
            <>
              <p className="leise klein fb-tag-kopf">{t("fahrtenbuch.tag_keine_fahrt", { datum: datumText(wahl) })}</p>
              {wahl < heute && wahl >= start && (archiv || wahl >= g) && <TagFahrenKnopf spiel={spiel} d={wahl} />}
            </>
          ) : (
            fahrten.map((e) => <TagFahrt key={e.spiel} e={e} offen={archiv || e.datum >= g} mitLiga={mehrereLigen} heute={heute} />)
          )}
          {duelleAm(wahl).map((x) => (
            <p key={x.id} className="fb-duell klein">
              {tx("fahrtenbuch.duell_zeile", { gegner: <b key="g">{x.gegner ?? t("allgemein.fahrgast")}</b>, ich: x.punkte_ich, er: x.punkte_gegner, ergebnis: duellErgebnis(x.ergebnis) })}
            </p>
          ))}
        </div>
      )}
    </>
  );
}

function TagFahrt({ e, offen, mitLiga, heute }: { e: FahrtbuchZeile; offen: boolean; mitLiga: boolean; heute: string }) {
  const liga = useLiga(e.spiel);
  const name = (id: string) => liga?.ST[id]?.name ?? id;
  const titel = mitLiga ? <span className="fb-liga">{ligaName(ligaInfo(e.spiel))}</span> : null;
  if (!offen)
    return (
      <p className="fb-tag-kopf">
        {titel}
        <b>{datumText(e.datum)}</b> · {e.hin.radar ? t("fahrtenbuch.geblitzt") : t("fahrtenbuch.weit_gekommen", { km: kmKurz(e.km ?? 0) })}
        <br />
        <span className="leise klein fb-schloss">
          {t("fahrtenbuch.aeltere_tage")}
        </span>
      </p>
    );
  return (
    <>
      <p className="fb-tag-kopf">
        {titel}
        <b>{datumText(e.datum)}</b> <BahnhofLink id={e.von} name={name(e.von)} /> → <BahnhofLink id={e.nach} name={name(e.nach)} />
        <br />
        <span className="leise klein">{e.hin.radar ? t("fahrtenbuch.geblitzt") : `${kmKurz(e.km ?? 0)} · ${prozText(e.proz)} · ${km2Text(e.km2)}`}</span>
      </p>
      {/* 37-13: stariji dan ponovno „nur zum Spaß“; 68-04 (Kresimir 6. 12. 2026): žuto, iznad prve stanice */}
      {e.datum < heute && <TagFahrenKnopf spiel={e.spiel} d={e.datum} />}
      <Detail datum={e.datum} spiel={e.spiel} liga={liga} />
    </>
  );
}

function Detail({ datum, spiel, liga }: { datum: string; spiel: string; liga: Liga | null }) {
  const [f, setF] = useState<ServerFahrt | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [gleich, setGleich] = useState<Record<number, number>>({}); // 37-12b: pozicija → udio igrača s istim odgovorom
  useEffect(() => {
    meineFahrtGleich(datum, spiel)
      .then((l) => setGleich(Object.fromEntries(l.filter((x) => x.share != null).map((x) => [x.pos, x.share as number]))))
      .catch(() => setGleich({}));
  }, [datum, spiel]);
  useEffect(() => {
    let weg = false;
    serverFahrt(datum, spiel)
      .then((r) => !weg && (r.fahrt ? setF(r.fahrt) : setFehler(t("fahrtenbuch.keine_fahrt_gespeichert"))))
      .catch((x) => !weg && setFehler(x instanceof Error ? x.message : String(x)));
    return () => {
      weg = true;
    };
  }, [datum, spiel]);
  if (fehler) return <p className="meldung klein">{fehler}</p>;
  if (!f || !liga) return <p className="leise klein">{t("allgemein.laedt")}</p>;
  return (
    <div className="fb-detail">
      <Teil teil={f.hin} von={f.von} liga={liga} datum={datum} spiel={spiel} start={f.hin_start ?? null} endgueltig={!!f.endgueltig} gleich={gleich} />
    </div>
  );
}

// Sprint 23: sponzor vozila na dan te vožnje (povijest ostaje – zakup po datumu)
// Test 24. 11. 2026 (transparentnost): rezultat pri dolasku i km po pitanju prije preračuna
function Teil({
  teil,
  von,
  liga,
  datum,
  spiel,
  start,
  endgueltig,
  gleich = {},
}: {
  gleich?: Record<number, number>;
  teil: ServerTeil;
  von: string;
  liga: Liga;
  datum: string;
  spiel: string;
  start: ServerFahrt["hin_start"];
  endgueltig: boolean;
}) {
  const ende = teil.ende;
  // 106-12: zadnji dostignuti kolodvor iz trase dana; dan bez trase (stariji od rasporeda) ostaje na spremljenom
  const bis = useMemo(() => {
    const pocetak = liga.D.spiel?.start;
    const tag = pocetak ? liga.D.tage[Math.round((Date.parse(`${datum}T12:00:00Z`) - Date.parse(`${pocetak}T12:00:00Z`)) / 86400000)] : undefined;
    if (!tag || tag.von !== von || ende.radar) return ende.station;
    try {
      return letzteStation(tagPfad(tagNetz(tag, liga.ST), tag), ende.km).id;
    } catch {
      return ende.station;
    }
  }, [liga, datum, von, ende]);
  const name = (id: string) => liga.ST[id]?.name ?? id;
  return (
    <ol className="fahrtenbuch">
      <li className="fb-start">
        <span className="fb-emoji">🚉</span>
        <span className="fb-ort">
          <BahnhofLink id={von} name={name(von)} />
        </span>
        <span className="fb-km" />
        <span className="fb-info">{t("fahrt.abfahrt")}</span>
      </li>
      {teil.fragen.map((q, k) => {
        const e = teil.erg[k];
        const fz = fahrzeugById(e?.fahrzeug, liga.D.regeln);
        const antwort = e?.antwort != null ? (q.antworten[e.antwort]?.n ?? e.eingabe ?? "–") : e?.eingabe || "–";
        return (
          <li key={k} className="fb-frage">
            <span className="fb-emoji" title={fz ? tId("fahrzeug.", fz.id, fz.name) : ""}>
              {fz ? <FahrzeugBild f={fz} groesse={40} titel={false} spiel={spiel} datum={datum} /> : "⏸️"}
            </span>
            {/* Sprint 28 (J1): odgovor igrača najuočljiviji, km desno, pitanje sitno ispod u jednom redu */}
            <span className="fb-ort fb-antwort">
              {antwort}
              {e?.antwort != null && <SponsorFuer spiel={spiel} fahrzeug={fz?.id} datum={datum} kurz />}
            </span>
            <span className="fb-km">
              {e?.km ? t("einheit.plus_km", { n: Math.round(e.km) }) : t("einheit.km", { n: 0 })}
              {e?.km_start != null && <small>{t("fahrtenbuch.vorher", { n: Math.round(e.km_start) })}</small>}
            </span>
            <span className="fb-info fb-eine-zeile">
              {k + 1} · {q.frage}
              {/* 37-12b: koliko je igrača dalo isti odgovor */}
              {gleich[k + 1] != null && e?.antwort != null && <> · {t("stat2.gleich", { n: fmtZahl(Math.round(gleich[k + 1] * 1000) / 10) })}</>}
            </span>
          </li>
        );
      })}
      <li className="fb-start">
        <span className="fb-emoji">{ende.radar ? "📸" : "🏁"}</span>
        <span className="fb-ort">
          {tx("fahrt.endstation", { ort: <BahnhofLink key="o" id={bis} name={name(bis)} /> })}
        </span>
        <span className="fb-km">{km2Text(ende.km2)}</span>
        <span className="fb-info">{ende.radar ? t("fahrtenbuch.geblitzt_wertung") : t("fahrtenbuch.der_moeglichen_flaeche", { proz: prozText(ende.proz) })}</span>
      </li>
      {endgueltig && start && (Math.round(start.km ?? 0) !== Math.round(ende.km) || Math.round(start.proz ?? 0) !== Math.round(ende.proz)) ? (
        <li className="fb-wende">
          {t("fahrtenbuch.bei_ankunft", { km: fmtZahl(Math.round(start.km ?? 0)), proz: prozText(start.proz ?? 0) })}{" "}
          {t("fahrtenbuch.km_proz", { km: fmtZahl(Math.round(ende.km)), proz: prozText(ende.proz) })}
        </li>
      ) : null}
    </ol>
  );
}
