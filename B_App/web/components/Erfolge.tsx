"use client";
// Bahnpunkte i Erfolge – Sprint 20, preuređeno u Sprintu 37-06 (odluke Kresimira 26. 11. 2026,
// A_Doku/AC_Sprint/37-06_Sprint_Erfolge_Bahnpunkte.md):
// - razina igrača = „Stufe“ + broj (šesterokut); vozila su samo za odgovore
// - Erfolg = obitelj s do 8 razina: boja podloge = skupina, slika = Erfolg, rub = razina (Holz … Diamant) – ikone iz Blendera
// - Erfolgi zajedno za sve lige, samo Karte po ligi; tajni kao „???“ s nagovještajem; rijetkost „x % der Spieler“
// - „Fast geschafft“, kartice Erfolge | Bahnpunkte, Guthaben i zamjena za karte (200 / 500)
// Sve računa baza (fortschritt_berechnen); ovdje je samo prikaz.
import { SpielerName } from "./SpielerKarte";
import { Tipp } from "./Tipp";
import { useCallback, useEffect, useMemo, useState } from "react";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { Fuss, Kopf } from "./Teile";
import { PfadZeile } from "./Pfad";
import { ligaInfo, ligaName } from "@/lib/liga";
import { fest } from "@/lib/spieldaten";
import {
  ERFOLGE_PRUEFEN,
  FORTSCHRITT_EVENT,
  SERVER_AKTIV,
  abzeichenSetzen,
  bahnpunkteTauschen,
  fahrtPunkte,
  ligaMonat,
  meinFortschritt,
  spielerInfo,
  type AbzeichenInfo,
  type AndenkenTeil,
  type BahnStufe,
  type ErfolgFamilie,
  type FahrtPunkte as FahrtPunkteT,
  type LigaMonat as LigaMonatT,
  type MeinFortschritt,
  type SpielerInfo,
} from "@/lib/server";

import { t, tn, tx, fmtDatum, fmtZahl, tId, type TextKey } from "@/lib/texte";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));
const zahl = (n: number) => fmtZahl(Math.round(n));
const spielName = (s: string) => (s === "global" ? "" : ligaName(ligaInfo(s)) || s);
const datumKurz = (iso: string) => fmtDatum(iso, { day: "numeric", month: "numeric", year: "2-digit", timeZone: undefined });
const GRUPPEN = ["fahren", "wissen", "karte", "duell", "gemeinsam", "zuege", "geheim"] as const;
const QUELLE: Record<string, TextKey> = {
  fahrt: "bp.quelle_fahrt",
  ziel: "bp.quelle_ziel",
  serie: "bp.quelle_serie",
  rakete: "bp.quelle_rakete",
  antwort: "bp.quelle_antwort",
  duell: "bp.quelle_duell",
  liga: "bp.quelle_liga",
  gruppe: "bp.quelle_gruppe",
  erfolg: "bp.quelle_erfolg",
};
/** naziv razine Erfolga: 1 Holz … 8 Diamant */
export const stufeName = (n: number | null | undefined) => tId("stufe_mat.", String(Math.min(Math.max(n ?? 1, 1), 8)), "");
/** tekst Erfolga s pragom ({n}); Landesmeister 999 = „alle“ */
export const fuell = (tx_: string | null, n: number | null | undefined) =>
  (tx_ ?? "").replace("{n}", n == null ? "" : n === 999 ? t("erfolge.alle") : zahl(n));

// ───────────────────────── slike: značka (podloga + rub) i šesterokut razine ─────────────────────────
export function Abzeichen({
  ikona,
  stufe,
  groesse = 56,
  aus = false,
  verdeckt = false,
  titel,
}: {
  ikona: string;
  stufe: number | null | undefined;
  groesse?: number;
  aus?: boolean;
  verdeckt?: boolean;
  titel?: string;
}) {
  const r = Math.min(Math.max(stufe || 1, 1), 8);
  return (
    <span className={`abz${aus ? " aus" : ""}`} style={{ width: groesse, height: groesse }} title={titel} aria-hidden={titel ? undefined : true} role={titel ? "img" : undefined} aria-label={titel}>
      <img src={`/erfolge/rand/${r}.webp`} alt="" width={groesse} height={groesse} loading="lazy" />
      <img src={`/erfolge/${verdeckt ? "geheim" : ikona}.webp`} alt="" width={groesse} height={groesse} loading="lazy" />
    </span>
  );
}

export function StufeZeichen({ nr, groesse = 28 }: { nr: number; groesse?: number }) {
  return (
    <span className="stufe-zeichen" style={{ width: groesse, height: groesse, fontSize: Math.round(groesse * (nr >= 100 ? 0.3 : 0.38)) }} role="img" aria-label={t("bp.stufe_aria", { nr })} title={t("bp.stufe_titel", { nr })}>
      <img src="/ikonen/stufe.webp" alt="" width={groesse} height={groesse} />
      <b>{nr}</b>
    </span>
  );
}

// razina i značke uz ime (Freundesliga, Mitspieler, duel, kartica igrača)
export function StufeMarke({ stufe, abzeichen }: { stufe?: BahnStufe | null; abzeichen?: AbzeichenInfo[] }) {
  if (!stufe && !abzeichen?.length) return null;
  return (
    <span className="stufe-marke">
      {stufe && <StufeZeichen nr={stufe.nr} groesse={20} />}
      {abzeichen?.map((a, i) => (
        <Abzeichen key={i} ikona={a.ikona} stufe={a.stufe} groesse={20} titel={t("bp.abzeichen_aria", { name: `${a.name} · ${stufeName(a.stufe)}` })} />
      ))}
    </span>
  );
}

// razina i značke drugih igrača – jedan upit za cijeli popis
export function useSpielerInfo(users: string[]): SpielerInfo {
  const [info, setInfo] = useState<SpielerInfo>({});
  const kljuc = [...new Set(users)].sort().join(",");
  useEffect(() => {
    if (!SERVER_AKTIV || !kljuc) return;
    let weg = false;
    const laden = () =>
      spielerInfo(kljuc.split(","))
        .then((x) => !weg && setInfo(x ?? {}))
        .catch(() => !weg && setInfo({}));
    laden();
    window.addEventListener(FORTSCHRITT_EVENT, laden);
    return () => {
      weg = true;
      window.removeEventListener(FORTSCHRITT_EVENT, laden);
    };
  }, [kljuc]);
  return info;
}

// ───────────────────────── stranica ‹ Fahrgast › Erfolge ─────────────────────────
export function ErfolgeAnsicht({ nav }: { nav: React.ReactNode }) {
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <PfadZeile titel={t("pfad.erfolge")} />
        <ErfolgeTeil />
      </section>
      <Fuss />
    </main>
  );
}

const anteil = (f: MeinFortschritt) => {
  const n = f.stufe.naechste;
  return n ? Math.min(100, ((f.summe - f.stufe.ab) / Math.max(1, n.ab - f.stufe.ab)) * 100) : 100;
};
const maxStufe = (e: ErfolgFamilie) => e.stufen?.length ?? 1;
const fertig = (e: ErfolgFamilie) => !e.verdeckt && e.stufe >= maxStufe(e);
/** napredak do sljedeće razine 0–1 (null = nema ili najviša) */
function naechsterSchritt(e: ErfolgFamilie): { von: number; bis: number; q: number } | null {
  if (e.verdeckt || !e.stufen || e.wert == null || fertig(e)) return null;
  const von = e.stufe > 0 ? e.stufen[e.stufe - 1] : 0;
  const bis = e.stufen[Math.min(e.stufe, e.stufen.length - 1)];
  if (bis === 999) return null;
  return { von, bis, q: Math.max(0, Math.min(1, (e.wert - von) / Math.max(1, bis - von))) };
}

// Fahrgast kompakt (odluka Kresimira 27. 11. 2026): Erfolge imaju vlastitu karticu; kartica bodova otvara karticu „Bahnpunkte“
let tabWunsch: "erfolge" | "bahnpunkte" | null = null;
export function erfolgeOeffnen(tab: "erfolge" | "bahnpunkte") {
  tabWunsch = tab;
  window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "erfolge" }));
}

export function ErfolgeTeil({ karte = false }: { karte?: boolean }) {
  const [f, setF] = useState<MeinFortschritt | null | undefined>(undefined);
  const [fehler, setFehler] = useState<string | null>(null);
  const [tab, setTab] = useState<"erfolge" | "bahnpunkte">(() => tabWunsch ?? "erfolge");
  useEffect(() => {
    if (!karte) tabWunsch = null;
  }, [karte]);
  const [filter, setFilter] = useState<"alle" | "erreicht" | "offen">("alle");
  // 56-05 (odluka Kresimira 3. 12. 2026): kod „Alle“ po grupi osvojeni + jedan sljedeći, ostali iza „+ N weitere“
  const [offeneGruppen, setOffeneGruppen] = useState<Set<string>>(new Set());
  const [meldung, setMeldung] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const laden = useCallback(
    () =>
      meinFortschritt()
        .then((x) => {
          setF(x);
          setFehler(null);
        })
        .catch((e) => {
          setF(null);
          setFehler(text(e));
        }),
    []
  );
  useEffect(() => {
    laden();
    window.addEventListener(FORTSCHRITT_EVENT, laden);
    return () => window.removeEventListener(FORTSCHRITT_EVENT, laden);
  }, [laden]);

  const nachId = useMemo(() => Object.fromEntries((f?.familien ?? []).map((e) => [e.id, e])), [f]);
  if (fehler && /mein_fortschritt/.test(fehler)) return <p className="leise">{t("erfolge.nicht_eingerichtet")}</p>;
  if (fehler) return <p className="meldung">{fehler}</p>;
  if (f === undefined) return <p className="leise">{t("allgemein.laedt")}</p>;
  if (!f) return <p className="leise">{t("erfolge.noch_keine")}</p>;
  if (karte) {
    const erreicht = f.familien.filter((e) => e.stufe > 0);
    const gewaehltK = f.abzeichen
      .map((k) => f.familien.find((e) => `${e.id}@${e.spiel}` === k))
      .filter((e): e is ErfolgFamilie => !!e && e.stufe > 0);
    const zeigen = (gewaehltK.length ? gewaehltK : [...erreicht].sort((a, b) => b.stufe - a.stufe)).slice(0, 3);
    return (
      <div className="fg-erf-reihe">
        <button type="button" className="bp-kopf bp-knopf" onClick={() => erfolgeOeffnen("bahnpunkte")}>
          <BpInhalt f={f} />
          <span className="bp-pfeil" aria-hidden>
            ›
          </span>
        </button>
        <button type="button" className="bp-kopf bp-knopf erf-kurz" onClick={() => erfolgeOeffnen("erfolge")}>
          <span className="erf-kurz-text">
            <b>{t("pfad.erfolge")}</b>
            <span className="leise klein">
              {erreicht.length} / {f.familien.length}
            </span>
          </span>
          <span className="erf-kurz-abz">
            {zeigen.map((e) => (
              <Abzeichen key={`${e.id}@${e.spiel}`} ikona={e.ikona} stufe={e.stufe} groesse={34} titel={`${e.name} · ${stufeName(e.stufe)}`} />
            ))}
          </span>
          <span className="bp-pfeil" aria-hidden>
            ›
          </span>
        </button>
      </div>
    );
  }

  const gewaehlt = f.abzeichen
    .map((k) => f.familien.find((e) => `${e.id}@${e.spiel}` === k))
    .filter((e): e is ErfolgFamilie => !!e && e.stufe > 0);
  const fast = f.familien
    .map((e) => ({ e, s: naechsterSchritt(e) }))
    .filter((x) => x.s && x.s.q > 0)
    .sort((a, b) => (b.s?.q ?? 0) - (a.s?.q ?? 0))
    .slice(0, 3);
  const sichtbar = f.familien.filter((e) => (filter === "erreicht" ? e.stufe > 0 : filter === "offen" ? !fertig(e) : true));

  async function abzeichen(e: ErfolgFamilie) {
    if (!f || e.stufe < 1) return;
    const key = `${e.id}@${e.spiel}`;
    const neu = f.abzeichen.includes(key) ? f.abzeichen.filter((x) => x !== key) : [...f.abzeichen, key];
    if (neu.length > 3) {
      setMeldung(t("erfolge.max_abzeichen"));
      return;
    }
    setMeldung(null);
    try {
      const r = await abzeichenSetzen(neu);
      setF({ ...f, abzeichen: r });
    } catch (err) {
      setMeldung(text(err));
    }
  }
  async function tauschen(art: "fahrschein" | "gruppe") {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await bahnpunkteTauschen(art, 1);
      setMeldung(t("erfolge.getauscht", { n: r.anzahl, art: t(art === "gruppe" ? "erfolge.art_gruppe" : "erfolge.art_fahrschein") }));
      await laden();
    } catch (err) {
      setMeldung(text(err));
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <div className="erfolge">
      <div className="bp-kopf">
        <BpInhalt f={f} />
        <Tipp text={t("tipp.bahnpunkte")} label={t("tipp.bahnpunkte_label")} />
      </div>
      {gewaehlt.length > 0 && (
        <p className="erf-gewaehlt">
          {gewaehlt.map((e) => (
            <Abzeichen key={`${e.id}@${e.spiel}`} ikona={e.ikona} stufe={e.stufe} groesse={32} titel={`${e.name} · ${stufeName(e.stufe)}`} />
          ))}
        </p>
      )}

      {fast.length > 0 && (
        <div className="erf-fast">
          <h4>{t("erfolge.fast")}</h4>
          <ul>
            {fast.map(({ e, s }) => (
              <li key={`${e.id}@${e.spiel}`}>
                <Abzeichen ikona={e.ikona} stufe={e.stufe + 1} groesse={36} aus />
                <span>
                  {/* Kresimir 27. 11. 2026: „noch N bis …“ u retku naziva (redak manje) */}
                  <span className="erf-fast-kopf">
                    <span>
                      <b>{e.name}</b>
                      {spielName(e.spiel) && <span className="leise"> · {spielName(e.spiel)}</span>}
                    </span>
                    <span className="leise klein">{t("erfolge.fast_noch", { n: zahl(Math.max(0, (s?.bis ?? 0) - (e.wert ?? 0))), stufe: stufeName(e.stufe + 1) })}</span>
                  </span>
                  <span className="bp-balken klein">
                    <span style={{ width: `${Math.round((s?.q ?? 0) * 100)}%` }} />
                  </span>
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="erf-tabs" role="tablist">
        {(["erfolge", "bahnpunkte"] as const).map((k) => (
          <button key={k} role="tab" aria-selected={tab === k} className={tab === k ? "an" : ""} onClick={() => setTab(k)}>
            {t(k === "erfolge" ? "erfolge.tab_erfolge" : "erfolge.tab_bahnpunkte")}
          </button>
        ))}
      </div>

      {tab === "erfolge" && (
        <>
          <div className="chips erf-filter">
            {(["alle", "erreicht", "offen"] as const).map((k) => (
              <button key={k} className={filter === k ? "an" : ""} aria-pressed={filter === k} onClick={() => setFilter(k)}>
                {t(k === "alle" ? "erfolge.filter_alle" : k === "erreicht" ? "erfolge.filter_erreicht" : "erfolge.filter_offen")}
              </button>
            ))}
            <Tipp text={t("tipp.abzeichen_lesen")} label={t("tipp.abzeichen_lesen_label")} />
          </div>
          {GRUPPEN.map((g) => {
            const liste = sichtbar.filter((e) => e.gruppe === g);
            if (!liste.length) return null;
            const naechster = liste.find((e) => e.stufe === 0);
            const kurz = filter === "alle" && !offeneGruppen.has(g);
            const zeigen = kurz ? liste.filter((e) => e.stufe > 0 || e === naechster) : liste;
            const rest = liste.length - zeigen.length;
            return (
              <div key={g} className={`erfolg-gruppe erf-g-${g}`}>
                <h2 className="abschnitt-titel">
                  {tId("erfolg_gruppe.", g, g)}
                  <span className="leise klein">
                    {liste.filter((e) => e.stufe > 0).length} / {liste.length}
                  </span>
                </h2>
                <ul className="erf-liste">
                  {zeigen.map((e) => (
                    <ErfolgKarte key={`${e.id}@${e.spiel}`} e={e} gewaehlt={f.abzeichen.includes(`${e.id}@${e.spiel}`)} onTippen={() => abzeichen(e)} />
                  ))}
                </ul>
                {rest > 0 && (
                  <button type="button" className="link-knopf erf-weitere" onClick={() => setOffeneGruppen((alt) => new Set(alt).add(g))}>
                    {tn("erfolge.weitere", rest)}
                  </button>
                )}
              </div>
            );
          })}
          <p className="leise klein">
            {t("erfolge.tippe_abzeichen")}
            <Tipp text={t("tipp.abzeichen")} label={t("tipp.abzeichen_label")} />
          </p>
        </>
      )}

      {tab === "bahnpunkte" && (
        <div className="erf-bp">
          <div className="kasten erf-guthaben">
            <img src="/ikonen/bahnpunkte.webp" alt="" width={44} height={44} />
            <span>
              <span className="leise klein">{t("erfolge.guthaben")}</span>
              <b>{t("bp.n_bahnpunkte", { n: zahl(f.guthaben) })}</b>
              <span className="leise klein">{t("erfolge.gesamt_getauscht", { g: zahl(f.summe), e: zahl(f.getauscht) })}</span>
            </span>
            <Tipp text={t("tipp.tausch", { tage: f.tausch.tage })} label={t("tipp.tausch_label")} />
          </div>
          <ul className="erf-tausch">
            {(["fahrschein", "gruppe"] as const).map((art) => {
              const preis = art === "gruppe" ? f.tausch.gruppe : f.tausch.fahrschein;
              const platz = art === "gruppe" ? f.tausch.platz_gruppe : f.tausch.platz;
              const grund = !f.tausch.konto ? t("erfolge.tausch_konto") : f.guthaben < preis ? t("erfolge.tausch_zu_wenig") : platz < 1 ? t("erfolge.tausch_voll") : null;
              return (
                <li key={art}>
                  <img src={`/ikonen/${art === "gruppe" ? "gruppenfahrschein" : "fahrschein"}.webp`} alt="" width={40} height={40} />
                  <span>
                    <b>{t(art === "gruppe" ? "erfolge.tausch_gruppe" : "erfolge.tausch_fahrschein", { p: zahl(preis) })}</b>
                    {grund && <span className="leise klein">{grund}</span>}
                  </span>
                  <button className="knopf klein" disabled={!!grund || laeuft} onClick={() => tauschen(art)}>
                    {t("erfolge.tausch_knopf")}
                  </button>
                </li>
              );
            })}
          </ul>
          {Object.keys(f.pro_spiel).length > 0 && (
            <p className="leise klein">
              {Object.entries(f.pro_spiel)
                .sort(([a], [b]) => (a === "de" ? -1 : b === "de" ? 1 : a === "global" ? 1 : b === "global" ? -1 : a.localeCompare(b)))
                .map(([s, p]) => `${s === "global" ? t("erfolge.global") : spielName(s)} ${zahl(p)}`)
                .join(" · ")}
            </p>
          )}
          <Verlauf f={f} nachId={nachId} />
        </div>
      )}
      {meldung && <p className="meldung klein">{meldung}</p>}
    </div>
  );
}

function ErfolgKarte({ e, gewaehlt, onTippen }: { e: ErfolgFamilie; gewaehlt: boolean; onTippen: () => void }) {
  const s = naechsterSchritt(e);
  const ziel = e.stufen ? e.stufen[Math.min(e.stufe, e.stufen.length - 1)] : undefined;
  const pct = e.stufe > 0 && e.selten ? e.selten[String(e.stufe)] : undefined;
  const liga = spielName(e.spiel);
  return (
    <li>
      <button className={`erf-karte${e.stufe > 0 ? " ja" : ""}${gewaehlt ? " gewaehlt" : ""}`} disabled={e.stufe < 1} onClick={onTippen} aria-pressed={e.stufe > 0 ? gewaehlt : undefined}>
        <Abzeichen ikona={e.ikona} stufe={e.stufe || 1} groesse={56} aus={e.stufe < 1} verdeckt={e.verdeckt} />
        <span className="erf-inhalt">
          <span className="erf-name">
            <b>{e.verdeckt ? t("erfolge.verdeckt") : e.name}</b>
            {liga && <span className="leise"> · {liga}</span>}
            {gewaehlt && <span className="erfolg-stern" aria-label={t("erfolge.als_abzeichen")}> ★</span>}
          </span>
          {e.stufe > 0 && (
            <span className={`erf-stufe m${Math.min(e.stufe, 8)}`}>
              {stufeName(e.stufe)}
              {fertig(e) && maxStufe(e) > 1 ? ` · ${t("erfolge.max")}` : ""}
              {pct != null ? <span className="leise"> · {t("erfolge.selten", { p: fmtZahl(pct) })}</span> : null}
            </span>
          )}
          <span className="erf-text">{e.verdeckt ? e.hinweis : ziel === 1 && e.text_eins ? e.text_eins : fuell(e.text, ziel)}</span>
          {s && (
            <span className="erf-fortschritt">
              <span className="bp-balken klein">
                <span style={{ width: `${Math.round(s.q * 100)}%` }} />
              </span>
              <span className="leise klein">
                {zahl(e.wert ?? 0)} / {zahl(s.bis)}
              </span>
            </span>
          )}
          {!e.verdeckt && maxStufe(e) > 1 && (
            <span className="erf-punkte" aria-hidden>
              {Array.from({ length: maxStufe(e) }, (_, i) => (
                <i key={i} className={i < e.stufe ? `an m${i + 1}` : ""} />
              ))}
            </span>
          )}
        </span>
      </button>
      {e.teile && e.teile.length > 0 && <AndenkenListe teile={e.teile} />}
    </li>
  );
}

// 37-07: stavke zbirke – skupljene sa slikom, ostale sive; tajne „???“ s nagovještajem; 37-07b: uz svaku koliko puta (zbirka = zbroj)
function AndenkenListe({ teile }: { teile: AndenkenTeil[] }) {
  const [offen, setOffen] = useState(false);
  const n = teile.filter((x) => x.erreicht).length;
  return (
    <div className="erf-teile">
      <button className="link-knopf klein" aria-expanded={offen} onClick={() => setOffen(!offen)}>
        {t("erfolge.andenken_zeigen", { n, von: teile.length })} {offen ? "▴" : "▾"}
      </button>
      {offen && (
        <ul>
          {teile.map((x) => (
            <li key={x.id} className={x.erreicht ? "ja" : ""}>
              <Abzeichen ikona={x.ikona} stufe={6} groesse={32} aus={!x.erreicht} verdeckt={x.verdeckt} />
              <span>
                <b>{x.verdeckt ? t("erfolge.verdeckt") : x.name}</b>
                <span className="leise klein">{x.verdeckt ? x.hinweis : x.text}</span>
              </span>
              {!!x.anzahl && <span className="erf-mal">{t("erfolge.andenken_mal", { n: zahl(x.anzahl) })}</span>}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

function Verlauf({ f, nachId }: { f: MeinFortschritt; nachId: Record<string, ErfolgFamilie> }) {
  const tage = useMemo(() => {
    const m = new Map<string, { quelle: string; punkte: number }[]>();
    for (const v of f.verlauf) m.set(v.tag, [...(m.get(v.tag) ?? []), v]);
    return [...m.entries()];
  }, [f.verlauf]);
  return (
    <>
      {tage.length > 0 && (
        <div className="erf-verlauf">
          <h4>{t("erfolge.verlauf")}</h4>
          <ul>
            {tage.map(([tag, posten]) => (
              <li key={tag} className="klein">
                <span>
                  <b>{datumKurz(tag)}</b>{" "}
                  <span className="leise">{posten.map((p) => `${QUELLE[p.quelle] ? t(QUELLE[p.quelle]) : p.quelle} +${zahl(p.punkte)}`).join(" · ")}</span>
                </span>
                <b>+{zahl(posten.reduce((a, p) => a + p.punkte, 0))}</b>
              </li>
            ))}
          </ul>
        </div>
      )}
      {f.letzte.length > 0 && (
        <details className="bp-letzte">
          <summary>{t("bp.letzte")}</summary>
          <ul>
            {f.letzte.map((b, i) => (
              <li key={i} className="klein">
                <span>
                  {b.quelle === "erfolg" && b.erfolg
                    ? `${nachId[b.erfolg]?.name ?? t("bp.quelle_erfolg")} · ${stufeName(b.stufe)}`
                    : QUELLE[b.quelle]
                      ? t(QUELLE[b.quelle])
                      : b.quelle}
                  <span className="leise">
                    {spielName(b.spiel) ? ` · ${spielName(b.spiel)}` : ""} · {datumKurz(b.am)}
                  </span>
                </span>
                <b>+{zahl(b.punkte)}</b>
              </li>
            ))}
          </ul>
        </details>
      )}
      {f.tausch_liste.length > 0 && (
        <details className="bp-letzte">
          <summary>{t("erfolge.eingetauscht")}</summary>
          <ul>
            {f.tausch_liste.map((x, i) => (
              <li key={i} className="klein">
                <span>
                  {x.anzahl} × {t(x.art === "gruppe" ? "erfolge.art_gruppe" : "erfolge.art_fahrschein")}
                  <span className="leise"> · {datumKurz(x.am)}</span>
                </span>
                <b>−{zahl(x.punkte)}</b>
              </li>
            ))}
          </ul>
        </details>
      )}
    </>
  );
}

// ───────────────────────── Tagesbilanz: „+57 Bahnpunkte“ i nove razine Erfolga ─────────────────────────
export function FahrtPunkte({ spiel, datum }: { spiel: string; datum: string }) {
  const [p, setP] = useState<FahrtPunkteT | null>(null);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    let weg = false;
    fahrtPunkte(spiel, datum)
      .then((x) => {
        if (weg) return;
        setP(x);
        // Sprint 37-08: novi Erfolg → proslava (najviše jedna dnevno; fanfara svira proslava) – nakon gonga cilja
        if (x?.neue_erfolge?.length) window.setTimeout(() => window.dispatchEvent(new Event(ERFOLGE_PRUEFEN)), 1800);
      })
      .catch(() => !weg && setP(null));
    return () => {
      weg = true;
    };
  }, [spiel, datum]);
  if (!p || (!p.punkte && !p.neue_erfolge.length)) return null;
  return (
    <div className="bp-heute">
      <button className="bp-heute-kopf" onClick={() => fahrgastOeffnen("erfolge")}>
        <StufeZeichen nr={p.stufe.nr} groesse={30} />
        <span>
          <b>{t("bp.plus_bahnpunkte", { n: zahl(p.punkte) })}</b>
          <span className="leise klein"> {fest(t("bp.gesamt_stufe", { n: zahl(p.summe), stufe: p.stufe.nr }))}</span>
        </span>
        <span aria-hidden>›</span>
      </button>
      {p.neue_erfolge.length > 0 && (
        <ul className="bp-neu">
          {p.neue_erfolge.map((e) => (
            <li key={`${e.id}:${e.stufe ?? "t"}`}>
              <Abzeichen ikona={e.ikona} stufe={e.stufe ?? 6} groesse={28} />{" "}
              {e.teil
                ? tx("bp.neues_andenken", { name: <b key="n">{e.name}</b> })
                : tx("bp.neuer_erfolg", { name: <b key="n">{`${e.name} · ${stufeName(e.stufe)}`}</b> })}
              {e.punkte > 0 ? <span className="leise"> +{e.punkte}</span> : null}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

// ───────────────────────── Freundesliga: mjesečna tablica Bahnpunkte ─────────────────────────
const monatPlus = (iso: string, n: number) => {
  const d = new Date(Date.UTC(Number(iso.slice(0, 4)), Number(iso.slice(5, 7)) - 1 + n, 1));
  return d.toISOString().slice(0, 10);
};
export function LigaMonatTabelle({ liga }: { liga: string }) {
  const [monat, setMonat] = useState<string | undefined>(undefined);
  const [mt, setT] = useState<LigaMonatT | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    ligaMonat(liga, monat)
      .then((x) => {
        setT(x);
        setFehler(null);
      })
      .catch((e) => setFehler(text(e)));
  }, [liga, monat]);
  const info = useSpielerInfo(mt?.zeilen.map((z) => z.user) ?? []);
  if (fehler) return <p className="meldung">{/liga_monat/.test(fehler) ? t("erfolge.monatstabelle_bald") : fehler}</p>;
  if (!mt) return <p className="leise">{t("allgemein.laedt")}</p>;
  const jetzt = new Date().toISOString().slice(0, 7);
  return (
    <>
      <div className="chips liga-tage">
        <button onClick={() => setMonat(monatPlus(mt.monat, -1))} aria-label={t("erfolge.frueherer_monat")}>
          ‹
        </button>
        <span className="leise klein">
          {fmtDatum(Date.UTC(Number(mt.monat.slice(0, 4)), Number(mt.monat.slice(5, 7)) - 1, 15), { month: "long", year: "numeric", timeZone: "UTC" })}
        </span>
        <button disabled={mt.monat.slice(0, 7) >= jetzt} onClick={() => setMonat(monatPlus(mt.monat, 1))} aria-label={t("erfolge.spaeterer_monat")}>
          ›
        </button>
      </div>
      <ol className="liga-tabelle">
        {mt.zeilen.map((z, k) => (
          <li key={z.user} className={z.ich ? "ich" : ""}>
            <span className="lt-platz">{z.punkte > 0 ? k + 1 : "–"}</span>
            <span className="lt-name">
              <span>
                <SpielerName user={z.user} name={z.name} /> <StufeMarke stufe={z.stufe} abzeichen={info[z.user]?.abzeichen} />
              </span>
            </span>
            <span className="lt-wert">
              <b>{zahl(z.punkte)}</b>
              <span className="leise klein">{t("bp.bahnpunkte")}</span>
            </span>
          </li>
        ))}
      </ol>
    </>
  );
}

// „1.279 Bahnpunkte · Stufe 8“, traka i „noch … bis Stufe 9 · diesen Monat +…“
function BpInhalt({ f }: { f: MeinFortschritt }) {
  const n = f.stufe.naechste;
  const a = anteil(f);
  return (
    <>
      <StufeZeichen nr={f.stufe.nr} groesse={44} />
      <span className="bp-text">
        <span>{tx("bp.kopf", { punkte: <b key="p">{t("bp.n_bahnpunkte", { n: zahl(f.summe) })}</b>, stufe: <b key="s">{f.stufe.nr}</b> })}</span>
        <span className="bp-balken" role="progressbar" aria-valuenow={Math.round(a)} aria-valuemin={0} aria-valuemax={100}>
          <span style={{ width: `${a}%` }} />
        </span>
        <span className="leise klein">
          {n ? fest(t("bp.noch_bis", { n: zahl(n.ab - f.summe), nr: n.nr })) : t("bp.hoechste_stufe")} {t("bp.diesen_monat", { n: zahl(f.monat) })}
          {f.guthaben !== f.summe ? ` · ${t("erfolge.guthaben_kurz", { n: zahl(f.guthaben) })}` : ""}
        </span>
      </span>
    </>
  );
}
