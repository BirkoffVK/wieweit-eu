"use client";
// Sprint 19c – Duell u igri (odluke Kresimira 20. i 22. 11. 2026, A_Doku/AC_Sprint/19_Sprint_Duell.md):
// - odluka Kresimira 23. 11. 2026 („cijeli duel odjednom“): izazivač odmah igra svih 5 rundi × 3 pitanja i bira područja;
//   protivnik dobiva izazov tek tada i igra ista pitanja kad hoće; 20 s po pitanju, bez odgovora = netočno (prekidač
//   zeitlimit u bazi, uključen 23. 11. 2026); između pitanja smije prekinuti;
//   rezultat (i tuđi odgovori) tek kad su oba gotova
// - odluka Kresimira 23. 11. 2026: dueli i za goste (prekidač duell_konst 'gaeste' u bazi; isključen → poruka o računu)
// - rok 24 h po igraču; „Du bist dran“ samo u igri (oznaka na 👥 Freunde), nikad e-pošta
// - protivnik: član Freundeslige (izazov iz „Deine Mitspieler“) ili nasumično (online + potvrda); otvoreni duel odmah
//   (odluka Kresimira 23. 11. 2026: bez čekanja 60 s)
// - nakon odgovora odmah točan odgovor i 4 objašnjenja (odluka 22. 11.: spoileri nisu problem)
// Sva pravila provodi baza (funkcije duell_*); ovdje je samo prikaz. Duel živi u prikazu „Freunde“ (Ligen.tsx).
import { EnterTaste } from "./ui/EnterTaste";
import { SpielerName } from "./SpielerKarte";
import { KategorieIkona } from "./KategorieIkona";
import { VarianteWahl, WeicheBereiche, WeicheSpiel, WeicheTabelle } from "./Weiche";
import { useCallback, useEffect, useRef, useState } from "react";
import { AbcdAntworten } from "./ui/AbcdAntworten";
import { teilenMeldung, teilenOderKopieren } from "@/lib/teilen";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { GegnerZeile, ProfilKarte, RanglisteTab, StatistikTab, useDuellProfil } from "./DuellProfil";
import { FahrscheinZeile, fsGesperrt, useFahrscheine } from "./Fahrscheine";
import { statistikOeffnen } from "./Statistik";
import { klang, klangVorladen } from "@/lib/klang";
import { SperreHinweis, useSperre } from "./Sperre";
import {
  DUELL_EVENT,
  duellAblehnen,
  duellAnnehmen,
  duellAntworten,
  duellBestaetigen,
  duellDetail,
  duellEinladbareLigen,
  duellFrage,
  duellLigaEinladen,
  duellRevanche,
  duellOffenErstellen,
  duellLinkCode,
  duellLinkErstellen,
  duellLinkUrl,
  duellRundeWaehlen,
  weicheStarten,
  weicheZug,
  type WeicheZug,
  duellSucheBeenden,
  duellSuchen,
  meineDuelle,
  meinDuellJezik,
  SERVER_AKTIV,
  type DuellAntwort,
  type DuellBereich,
  type DuellDetail,
  type DuellFrage,
  type DuellListeZeile,
  type DuellRunde,
  type DuellSuche,
  type EinladbareLigen,
  type MeineDuelle,
  gruppenName,
} from "@/lib/server";

import { sprachName, t, tn, tx, type TextKey } from "@/lib/texte";
import { flagge } from "@/lib/liga";
import { useVersionSperre } from "@/lib/version";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));

// nazivi područja za igrača (prijedlog Claude – neutralni, kratki)
// Sprint 30 (odluke Kresimira 23./24. 11. 2026): teme duela = 24 grupe Kataloga
export const THEMEN: Record<string, { name: TextKey }> = {
  "01": { name: "duell.thema_01" },
  "02": { name: "duell.thema_02" },
  "03": { name: "duell.thema_03" },
  "04": { name: "duell.thema_04" },
  "05": { name: "duell.thema_05" },
  "06": { name: "duell.thema_06" },
  "07": { name: "duell.thema_07" },
  "08": { name: "duell.thema_08" },
  "09": { name: "duell.thema_09" },
  "10": { name: "duell.thema_10" },
  "11": { name: "duell.thema_11" },
  "12": { name: "duell.thema_12" },
  "13": { name: "duell.thema_13" },
  "14": { name: "duell.thema_14" },
  "15": { name: "duell.thema_15" },
  "16": { name: "duell.thema_16" },
  "17": { name: "duell.thema_17" },
  "18": { name: "duell.thema_18" },
  "19": { name: "duell.thema_19" },
  "20": { name: "duell.thema_20" },
  "21": { name: "duell.thema_21" },
  "22": { name: "duell.thema_22" },
  "23": { name: "duell.thema_23" },
  "24": { name: "duell.thema_24" },
};
export const BEREICH: Record<string, { name: TextKey }> = {
  geografie: { name: "duell.bereich_geografie" },
  natur: { name: "duell.bereich_natur" },
  essen: { name: "duell.bereich_essen" },
  sport: { name: "duell.bereich_sport" },
  kultur: { name: "duell.bereich_kultur" },
  wissenschaft: { name: "duell.bereich_wissenschaft" },
  alltag: { name: "duell.bereich_alltag" },
  offen: { name: "duell.bereich_offen" },
  regional: { name: "duell.bereich_regional" },
  ...THEMEN,
};
// 75-06 (Kresimir 9. 12. 2026: nazivi grupa po ciljnoj skupini): tema (šifra grupe 01–24) → naziv grupe skupine igrača (gruppen_namen);
// ako ga skupina još nema – tekst sučelja; područja (geografie …) i dalje tekst sučelja
export const bereichName = (b: string) => (/^\d\d$/.test(b) && gruppenName(b)) || (BEREICH[b] ? t(BEREICH[b].name) : b);
// 82-03: čisti tekst (dijeljenje, aria, spojeni popisi) – samo naziv; prikaz s ikonom je <BereichMitIkona>
export const bereichText = (b: DuellBereich | null | undefined) => (b ? bereichName(b) : "");
export function BereichMitIkona({ b, groesse }: { b: string | null | undefined; groesse?: number }) {
  if (!b) return null;
  return (
    <span className="kat-mit">
      <KategorieIkona kod={b} groesse={groesse} />
      {bereichName(b)}
    </span>
  );
}

// preostalo vrijeme roka (24 h) kratko: „noch 5 Std.“ / „noch 20 Min.“
export function fristText(frist: string | null): string {
  if (!frist) return "";
  const ms = Date.parse(frist) - Date.now();
  if (ms <= 0) return t("duell.zeit_abgelaufen");
  const min = Math.round(ms / 60000);
  return min >= 90 ? t("duell.noch_std", { n: Math.round(min / 60) }) : t("duell.noch_min", { n: Math.max(1, min) });
}
const ergebnisText = (e: DuellListeZeile["ergebnis"]) => (e === "sieg" ? t("duell.gewonnen") : e === "niederlage" ? t("duell.verloren") : e === "remis" ? t("duell.unentschieden") : "");

// 90-09 (O3): jezik duela = jezik sučelja igrača (baza spieler_duell_jezik) – samo prikaz; bez odgovora servera ništa
function DuellJezikZeile() {
  const [j, setJ] = useState<{ jezik: string; ui: string | null } | null>(null);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    meinDuellJezik()
      .then((x) => setJ(x ?? null))
      .catch(() => setJ(null));
  }, []);
  if (!j?.ui) return null;
  return <p className="leise klein">{t("duell.jezik", { znak: flagge(j.ui), jezik: sprachName(j.ui) })}</p>;
}

// Varijanta C (25. 11. 2026): početna otvara prikaz Duell – određeni duel (id) ili odmah traženje protivnika (suchen)
// Sprint 37-03: definicija je u lib/server.ts (kartica igrača); ovdje ostaje izvoz za postojeće uvoze
export { DUELL_OEFFNEN, duellOeffnen, type DuellOeffnen } from "@/lib/server";

// ───────────────────────── podaci popisa (Ligen.tsx: oznaka na vrhu + odjeljak „Duelle“) ─────────────────────────
export function useMeineDuelle(aktiv: boolean) {
  const [d, setD] = useState<MeineDuelle | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const laden = useCallback(
    () =>
      meineDuelle()
        .then((x) => {
          setD(x);
          setFehler(null);
        })
        .catch((e) => setFehler(text(e))),
    []
  );
  useEffect(() => {
    if (!aktiv) return;
    laden();
    const t = window.setInterval(() => document.visibilityState === "visible" && laden(), 30000);
    window.addEventListener(DUELL_EVENT, laden);
    return () => {
      window.clearInterval(t);
      window.removeEventListener(DUELL_EVENT, laden);
    };
  }, [aktiv, laden]);
  return { d, fehler, laden };
}

// mala traka na vrhu „Freunde“: koliko duela čeka na mene
export function DuellDranHinweis({ d, oeffnen }: { d: MeineDuelle | null; oeffnen: (id: string) => void }) {
  if (!d || !d.dran) return null;
  const erste = d.duelle.find((x) => x.dran);
  return (
    <button className="duell-dran-hinweis" onClick={() => (d.dran === 1 && erste ? oeffnen(erste.id) : document.getElementById("duelle")?.scrollIntoView())}>
      <span aria-hidden>⚔️</span>
      <span>
        <b>{t("duell.du_bist_dran")}</b>
        {d.dran === 1 && erste?.gegner ? t("duell.dran_gegen", { name: erste.gegner.name }) : t("duell.dran_in", { n: d.dran })}
        {d.dran === 1 && erste?.frist ? <span className="leise klein"> · {fristText(erste.frist)}</span> : null}
      </span>
      <span aria-hidden>›</span>
    </button>
  );
}

// ───────────────────────── odjeljak „Duelle“ u prikazu Freunde ─────────────────────────
export function DuellTeil({ d, fehler, oeffnen, startSuche }: { d: MeineDuelle | null; fehler: string | null; oeffnen: (id: string) => void; startSuche?: boolean }) {
  const [suche, setSuche] = useState(!!startSuche); // varijanta C: „Duell starten“ s početne
  // Sprint 37-01: kartice umjesto naslova odjeljaka; profil (statistika) sa servera po razini – bez migracije samo popis kao prije
  const [tab, setTab] = useState<"duelle" | "statistik" | "rangliste">("duelle");
  const [alleFertig, setAlleFertig] = useState(false);
  const profil = useDuellProfil(!fehler);
  const fs = useFahrscheine(!fehler); // Sprint 37-04: slanje izazova troši Fahrschein (gost: samo primljeni izazovi)
  const sperre = useSperre(); // 45-02c2c: vlastita blokada (tvrda zaključava novi duel)
  const hart = sperre?.stufe === "hart";
  if (fehler && /meine_duelle|duell_/.test(fehler)) return null; // baza još bez Sprinta 19b
  const aktiv = (x: DuellListeZeile) => x.status === "angefragt" || x.status === "angebot" || x.status === "offen" || x.status === "laeuft";
  const zeile = (x: DuellListeZeile) => (
    <li key={x.id}>
      <button className={x.dran ? "dran" : !aktiv(x) && x.status !== "beendet" ? "grau" : ""} onClick={() => oeffnen(x.id)}>
        <span className="duell-liste-name">
          {/* Sprint 25 (N7): završen ili odbijen duel bez protivnika = protivnik je obrisao profil */}
          {/* 73-08: bez protivnika – naslov kaže je li se još traži ili nitko nije došao (prije oba „Offenes Duell“) */}
          <b>
            {x.gegner
              ? x.gegner.name
              : x.status === "beendet" || x.status === "abgelehnt"
                ? t("duell.geloeschter_fahrgast")
                : aktiv(x)
                  ? t("duell.gegner_gesucht")
                  : t("duell.ohne_gegner")}
          </b>
          <span className="leise klein">{zeileStatus(x)}</span>
        </span>
        <span aria-hidden>›</span>
      </button>
    </li>
  );
  return (
    <section id="duelle" className="duell-teil">
      {/* Test 24. 11. 2026 (odluka Kresimira): bez drugog naslova „⚔️ Duelle“ – stranica već ima naslov „Duell“ */}
      {/* 44-02: poruka baze „duell:konto“ (isti tekst kao prije migracije) – bez traženja riječi, radi na svakom jeziku */}
      {fehler && fehler === t("db.duell_konto") ? (
        <p className="leise klein">
          {/* Sprint 25 (I10, tekst): kratko */}
          {t("duell.teaser")}{" "}
          <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
            {t("konto.anmelden")}
          </button>
        </p>
      ) : fehler ? (
        <p className="meldung">{fehler}</p>
      ) : !d ? (
        <p className="leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <ProfilKarte p={profil} rating={d.wertung.rating} s={d.wertung.siege} r={d.wertung.remis} n={d.wertung.niederlagen} />
          {/* 72-04: gostu napomenu zamjenjuje gumb „mit Konto“ */}
          {fs.st?.angemeldet !== false && <FahrscheinZeile st={fs.st} laden={fs.laden} />}
          <SperreHinweis sperre={sperre} />
          {suche && !hart ? (
            <DuellSucheBox
              // 25. 11. 2026: već postoji otvoreni duel (baza dopušta 1) – nakon 6 s bez protivnika ne stvarati novi (greška),
              // nego tražiti dalje uz kratku napomenu
              offenDa={d.duelle.some((x) => x.art === "offen" && x.status === "offen" && !x.gegner)}
              start={(id) => {
                setSuche(false);
                oeffnen(id);
              }}
              schliessen={() => setSuche(false)}
            />
          ) : (
            <>
              {fs.st && !fs.st.angemeldet ? (
                // 72-04: gost – gumb sam kaže da treba račun i otvara prijavu (ne dva onemogućena gumba sa sitnim tekstom)
                <div className="zeile">
                  <button className="knopf haupt" onClick={() => fahrgastOeffnen("konto")}>
                    {t("duell.starten_mit_konto")}
                  </button>
                </div>
              ) : (
                <div data-vodic="duel-start" className="zeile">
                  {/* Sprint 30 (E1, odluka Kresimira 23. 11. 2026): jedan gumb – protivnika sustav nađe sam */}
                  <button className="knopf haupt" onClick={() => setSuche(true)} disabled={hart || d.grenzen.aktiv >= d.grenzen.gleichzeitig || fsGesperrt(fs.st)}>
                    {t("duell.starten")}
                  </button>
                  {/* Sprint 28 (E3): izazov prijatelju poveznicom */}
                  <FreundHerausfordern oeffnen={oeffnen} disabled={hart || d.grenzen.aktiv >= d.grenzen.gleichzeitig || fsGesperrt(fs.st)} />
                </div>
              )}
              {/* 90-09: na kojem jeziku igrač igra duel */}
              <DuellJezikZeile />
              {/* 73-08: cijena prije pokretanja (rezervacija se vraća ako duel ne počne – fahrschein_rueck) */}
              {fs.st?.angemeldet && <p className="leise klein">{t("duell.kosten_hinweis")}</p>}
              {/* Sprint 25 (tekst): granica tek kad je dosegnuta */}
              {d.grenzen.aktiv >= d.grenzen.gleichzeitig && <p className="leise klein">{t("duell.max_laufen", { n: d.grenzen.gleichzeitig })}</p>}
            </>
          )}
          {profil && (
            <div className="duell-tabs-zeile">
              {/* 72-04: kartice mijenjaju sadržaj na mjestu – „Statistik“ vodi na drugu stranicu, pa je poveznica izvan trake */}
              <div className="duell-tabs" role="tablist" aria-label={t("navi.duell")}>
                {(["duelle", "rangliste"] as const).map((k) => (
                  <button key={k} role="tab" id={`dt-${k}`} aria-selected={tab === k} aria-controls="dt-inhalt" className={tab === k ? "an" : ""} onClick={() => setTab(k)}>
                    {t(k === "duelle" ? "duell.tab_duelle" : "duell.tab_rangliste")}
                  </button>
                ))}
              </div>
              <button className="link-knopf" onClick={() => statistikOeffnen("duell")}>
                {t("duell.tab_statistik")} ›
              </button>
            </div>
          )}
          <div data-vodic="duel-liste" id="dt-inhalt" role={profil ? "tabpanel" : undefined} aria-labelledby={profil ? `dt-${tab}` : undefined}>
            {tab === "statistik" && profil ? (
              <StatistikTab p={profil} themaText={bereichText} />
            ) : tab === "rangliste" && profil ? (
              <RanglisteTab p={profil} />
            ) : (
              (() => {
                // redom: na potezu i aktivni (poslužitelj ih šalje prve), zatim završeni – prvih 5, ostalo na „Alle anzeigen“
                const offen = d.duelle.filter(aktiv);
                const fertig = d.duelle.filter((x) => !aktiv(x));
                const zeigen = alleFertig ? fertig : fertig.slice(0, 5);
                return d.duelle.length > 0 ? (
                  <>
                    <ul className="duell-liste">
                      {offen.map(zeile)}
                      {zeigen.map(zeile)}
                    </ul>
                    {fertig.length > 5 && !alleFertig && (
                      <button className="link-knopf klein" onClick={() => setAlleFertig(true)}>
                        {t("duell.alle_anzeigen", { n: fertig.length })}
                      </button>
                    )}
                  </>
                ) : (
                  // 72-04: prazno stanje kaže što dalje
                  <p className="leise">{t("duell.liste_leer")}</p>
                );
              })()
            )}
          </div>
        </>
      )}
    </section>
  );
}

// 85: Skretnica u popisu s oznakom vrste
export function zeileStatus(x: DuellListeZeile): string {
  const s = statusText(x);
  return x.variante === "weiche" ? `${t("duell.v_weiche")} · ${s}` : s;
}
function statusText(x: DuellListeZeile): string {
  switch (x.status) {
    case "angefragt":
      return x.dran ? t("duell.z_fordert", { frist: fristText(x.frist) }) : t("duell.z_gesendet", { name: x.gegner?.name ?? t("duell.gegner"), frist: fristText(x.frist) });
    case "offen":
      return x.dran ? t("duell.z_offen_dran", { r: x.runde }) : t("duell.z_wartet");
    case "laeuft":
      return x.dran ? t("duell.z_laeuft_dran", { r: x.runde, frist: fristText(x.frist) }) : t("duell.z_spielt", { name: x.gegner?.name ?? t("duell.gegner") });
    case "beendet":
      // Sprint 25 (I6): rezultat i promjena ranga u jednom redu, pravi minus
      return `${ergebnisText(x.ergebnis)} ${x.punkte_ich} : ${x.punkte_gegner ?? "?"}${x.elo_diff ? ` · ${x.elo_diff > 0 ? "+" : "−"}${Math.abs(x.elo_diff)}` : ""}`;
    case "abgelaufen":
      return t("duell.z_abgelaufen");
    case "abgelehnt":
      return t("duell.z_abgelehnt");
    case "zurueckgezogen":
      return t("duell.z_zurueckgezogen");
    default:
      return "";
  }
}

// ───────────────────────── nasumični protivnik ─────────────────────────
// ekran šalje znak svakih 5 s (= „online“); par se potvrđuje u 30 s; otvoreni duel može odmah (odluka 23. 11. 2026)
function DuellSucheBox({ start, schliessen, offenDa }: { start: (id: string) => void; schliessen: () => void; offenDa?: boolean }) {
  const [s, setS] = useState<DuellSuche | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [jetzt, setJetzt] = useState(Date.now());
  useVersionSperre(true); // Sprint 40: traženje drži rezerviran Fahrschein
  const gestartet = useRef(false);
  // povratne funkcije u refu: ponovno iscrtavanje roditelja (osvježavanje popisa) ne smije prekinuti traženje
  const startRef = useRef(start);
  startRef.current = start;

  const fragen = useCallback(async () => {
    if (gestartet.current) return;
    try {
      const r = await duellSuchen();
      setS((alt) => (r.status === "gefunden" && !r.gegner && alt?.status === "gefunden" ? { ...r, gegner: alt.gegner } : r));
      setFehler(null);
      if (r.status === "start" && !gestartet.current) {
        gestartet.current = true;
        startRef.current(r.duell);
      }
    } catch (e) {
      setFehler(text(e));
    }
  }, []);

  useEffect(() => {
    fragen();
    const t = window.setInterval(fragen, 3000); // Sprint 30: brže, jer se nakon ~6 s kreće bez protivnika
    const u = window.setInterval(() => setJetzt(Date.now()), 1000);
    return () => {
      window.clearInterval(t);
      window.clearInterval(u);
      if (!gestartet.current) duellSucheBeenden().catch(() => {});
    };
  }, [fragen]);

  async function bestaetigen(ja: boolean) {
    if (!s || s.status !== "gefunden") return;
    setLaeuft(true);
    try {
      const r = await duellBestaetigen(s.duell, ja);
      if (r.status === "start") {
        gestartet.current = true;
        startRef.current(r.duell);
      } else if (!ja || r.status === "abgebrochen" || r.status === "weg") {
        gestartet.current = true; // odbio sam → server je već prekinuo traženje
        schliessen();
      } else setS((alt) => (r.status === "gefunden" && alt?.status === "gefunden" ? { ...r, gegner: r.gegner ?? alt.gegner } : r));
    } catch (e) {
      setFehler(text(e));
    } finally {
      setLaeuft(false);
    }
  }
  // Sprint 30 (E1): nitko online u nekoliko sekundi → igrač odmah igra (otvoreni duel), protivnik dolazi kasnije
  useEffect(() => {
    if (s?.status === "warten" && s.sekunden >= 6 && !offenDa && !gestartet.current && !laeuft && !fehler) void offen();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [s]);
  async function offen() {
    setLaeuft(true);
    try {
      gestartet.current = true; // duell_offen_erstellen sam završava traženje
      const id = await duellOffenErstellen();
      startRef.current(id);
    } catch (e) {
      gestartet.current = false;
      setFehler(text(e));
      setLaeuft(false);
    }
  }

  return (
    <div className="duell-suche" aria-live="polite">
      {fehler ? (
        <p className="meldung">{fehler}</p>
      ) : !s || s.status === "warten" ? (
        <>
          <p>
            <span className="duell-suche-punkt" aria-hidden /> <b>{t("duell.suche")}</b>
            {s?.status === "warten" ? <span className="leise klein"> · {t("einheit.sekunden", { n: s.sekunden })}</span> : null}
          </p>
          {offenDa && s?.status === "warten" && s.sekunden >= 6 && <p className="leise klein">{t("duell.offen_wartet_schon")}</p>}
        </>
      ) : s.status === "gefunden" ? (
        <>
          <p>
            <b>{t("duell.gefunden", { name: s.gegner?.name ?? t("allgemein.fahrgast") })}</b>
            {s.gegner ? <span className="leise klein"> · {t("duell.rang_text", { n: s.gegner.rating })}</span> : null}
          </p>
          {s.ich_bestaetigt ? (
            <p className="leise klein">{t("duell.warte_bestaetigt", { name: s.gegner?.name ?? t("duell.dein_gegner") })}</p>
          ) : (
            <>
              <p className="klein">
                {t("duell.mitspielen_frage")} <span className="leise">{t("duell.noch_s", { n: Math.max(0, Math.round((Date.parse(s.bis) - jetzt) / 1000)) })}</span>
              </p>
              <div className="zeile">
                <button className="knopf haupt" disabled={laeuft} onClick={() => bestaetigen(true)}>
                  {t("einladung.mitspielen")}
                </button>
                <button className="knopf" disabled={laeuft} onClick={() => bestaetigen(false)}>
                  {t("allgemein.nein")}
                </button>
              </div>
            </>
          )}
        </>
      ) : null}
      <button className="link-knopf klein" onClick={schliessen}>
        {t("duell.suche_beenden")}
      </button>
    </div>
  );
}

// ───────────────────────── jedan duel ─────────────────────────
export function DuellAnsicht({ id, zurueck, oeffnen, meldeTitel }: { id: string; zurueck: () => void; oeffnen?: (id: string) => void; meldeTitel?: (t: string) => void }) {
  const [d, setD] = useState<DuellDetail | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [frage, setFrage] = useState<Extract<DuellFrage, { frage: string }> | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  // 85: Skretnica – izbor vrste (null = još nije izabrano), igra u tijeku
  const [vrsta, setVrsta] = useState<"klassisch" | "weiche" | null>(null);
  const [weiche, setWeiche] = useState<Extract<WeicheZug, { ende: false }> | null>(null);
  useVersionSperre(!!frage || !!weiche || laeuft || d?.schritt.schritt === "waehlen"); // Sprint 40: ne usred duela

  const laden = useCallback(
    () =>
      duellDetail(id)
        .then((x) => {
          setD(x);
          setFehler(null);
        })
        .catch((e) => setFehler(text(e))),
    [id]
  );
  useEffect(() => {
    laden();
  }, [laden]);
  // čekam protivnika: osvježi (Sprint 30, I4: duel po rundama svakih 4 s, inače 15 s; i kad se kartica vrati)
  const warten = !frage && d && (d.schritt.schritt === "warten" || d.schritt.schritt === "bestaetigen");
  const live = d?.modus === "runden" && d.status === "laeuft";
  useEffect(() => {
    if (!warten) return;
    const t = window.setInterval(() => document.visibilityState === "visible" && laden(), live ? 4000 : 15000);
    return () => window.clearInterval(t);
  }, [warten, live, laden]);

  // 85: potez Skretnice – igra ili kraj (detalj duela)
  const weicheWeiter = useCallback((r: WeicheZug) => {
    if (r.ende) {
      setWeiche(null);
      setD(r.duell);
    } else setWeiche(r);
  }, []);
  const naechste = useCallback(
    async (r: DuellFrage) => {
      if ("frage" in r) setFrage(r);
      else {
        setFrage(null);
        setD(r.duell);
      }
    },
    []
  );
  async function aktion(f: () => Promise<unknown>) {
    setLaeuft(true);
    setFehler(null);
    try {
      await f();
    } catch (e) {
      setFehler(text(e));
    } finally {
      setLaeuft(false);
    }
  }

  // Sprint 24: zvuk kraja duela – jednom po duelu (i kad izazivač tek kasnije otvori gotov duel)
  const endStatus = d?.status;
  const endErgebnis = d?.ergebnis;
  useEffect(() => {
    if (endStatus !== "beendet" || !endErgebnis || endErgebnis === "remis") return;
    const k = `wieweit:klang:duell:${id}`;
    try {
      if (localStorage.getItem(k)) return;
      localStorage.setItem(k, "1");
    } catch {
      return;
    }
    klang(endErgebnis === "sieg" ? "duell_sieg" : "duell_niederlage");
  }, [endStatus, endErgebnis, id]);

  // Test 24. 11. 2026: naslov u putu iznad duela („‹ Duell › gegen Anna“)
  const geladen = d != null;
  const gegnerName = d?.gegner?.name;
  useEffect(() => {
    if (geladen) meldeTitel?.(t("duell.titel_gegen", { name: gegnerName ?? t("duell.gegner") }));
  }, [geladen, gegnerName, meldeTitel]);

  if (fehler && !d)
    return (
      <div className="duell">
        <p className="meldung">{fehler}</p>
      </div>
    );
  if (!d) return <p className="leise">{t("allgemein.laedt")}</p>;
  const g = d.gegner?.name ?? t("duell.gegner");
  const s = d.schritt;
  const istWeiche = d.variante === "weiche";
  // 85: „{n} von 15“ samo u klasičnom duelu; Skretnica: broj točnih
  const meinStand = istWeiche ? t("duell.w_stand", { r: d.punkte_ich }) : t("duell.von_15", { n: d.punkte_ich });

  return (
    <div className="duell">
      {/* Test 24. 11. 2026: „‹ Duell › gegen …“ je u putu iznad (naslov stranice) */}
      {/* Test 24. 11. 2026 (odluka Kresimira): na mobitelu dok je pitanje na ekranu – jedan uski redak bez okvira i bez Ranga,
          desno „R1 · 1/3“ (CSS .duell-kopf.bei-frage) */}
      <div className={frage ? "duell-kopf bei-frage" : "duell-kopf"}>
        <div>
          <b>{d.ich.name}</b>
          <span className="leise klein duell-rang">{t("duell.rang_text", { n: d.ich.rating })}</span>
        </div>
        <div className="duell-stand" aria-label={d.punkte_gegner == null ? t("duell.stand_du", { n: d.punkte_ich }) : t("duell.stand", { a: d.punkte_ich, b: d.punkte_gegner })}>
          {d.punkte_ich} : {d.punkte_gegner ?? "?"}
        </div>
        <div className="rechts">
          <b>{d.gegner ? <SpielerName user={d.gegner.user} name={g} /> : "?"}</b>
          <span className="leise klein duell-rang">{d.gegner ? t("duell.rang_text", { n: d.gegner.rating }) : t("duell.noch_offen")}</span>
        </div>
        {frage && (
          <span className="leise klein duell-kopf-runde" aria-hidden>
            {t("duell.kopf_runde", { r: frage.runde, p: frage.pos })}
          </span>
        )}
      </div>
      {/* Sprint 37-01: kartica protivnika – jedan redak (ne za vrijeme pitanja) */}
      {!frage && d.gegner && <GegnerZeile user={d.gegner.user} themaText={bereichText} />}

      {weiche ? (
        <WeicheSpiel key={id} id={id} start={weiche} fertig={weicheWeiter} />
      ) : frage ? (
        <FrageBox key={`${frage.runde}-${frage.pos}`} id={id} frage={frage} weiter={(r) => aktion(async () => naechste(r))} />
      ) : (
        <>
          <div className="duell-aktion" aria-live="polite">
            {d.status === "beendet" ? (
              <p className={`duell-ergebnis ${d.ergebnis ?? ""}`}>
                {d.ergebnis === "sieg" ? t("duell.e_gewonnen") : d.ergebnis === "niederlage" ? t("duell.verloren") : t("duell.unentschieden")}
                {d.elo_vorher != null && d.elo_nachher != null && (
                  <span className="leise klein">
                    {" "}
                    {t("duell.rang_aenderung", { a: d.elo_vorher, b: d.elo_nachher })}
                  </span>
                )}
              </p>
            ) : d.status === "abgelaufen" ? (
              <p className="leise">{t("duell.abgelaufen")}</p>
            ) : d.status === "abgelehnt" ? (
              // Sprint 25 (I1): odbiti može samo izazvani (spieler_b); izazivač = ich_eroeffne_runde_1
              d.ich_eroeffne_runde_1 ? (
                <>
                  <p className="leise">{t("duell.hat_abgelehnt", { name: g })}</p>
                  <button className="knopf" onClick={zurueck}>
                    {t("duell.anderen_suchen")}
                  </button>
                </>
              ) : (
                <p className="leise">{t("duell.du_abgelehnt")}</p>
              )
            ) : d.status === "zurueckgezogen" ? (
              <p className="leise">{t("duell.zurueckgezogen")}</p>
            ) : s.schritt === "annehmen" ? (
              <>
                <p>
                  {tx("duell.fordert_heraus", { name: <b key="n">{g}</b> })}{d.liga ? <> ({t("antwort.zitat", { text: d.liga })})</> : null} · {t("duell.15_fragen")}
                </p>
                <div className="zeile">
                  <button className="knopf haupt" disabled={laeuft} onClick={() => aktion(async () => setD(await duellAnnehmen(id)))}>
                    {t("duell.annehmen")}
                  </button>
                  <button className="knopf" disabled={laeuft} onClick={() => aktion(async () => (await duellAblehnen(id), await laden()))}>
                    {t("duell.ablehnen")}
                  </button>
                </div>
                <p className="leise klein">{fristText(d.frist)}</p>
              </>
            ) : d.status === "angefragt" ? (
              <>
                <p>
                  <b>{meinStand}</b> · {t("duell.ist_dran", { name: g })} · {fristText(d.frist)}
                </p>
                {/* Sprint 26 (I5): povlačenje nije glavna radnja – mala poveznica */}
                <button className="link-knopf klein" disabled={laeuft} onClick={() => aktion(async () => (await duellAblehnen(id), await laden()))}>
                  {t("duell.zurueckziehen")}
                </button>
              </>
            ) : s.schritt === "waehlen" && s.weiche && vrsta === null ? (
              // 85: izazivač prije prvog odgovora bira vrstu duela
              <VarianteWahl gesperrt={laeuft} waehlen={(w) => setVrsta(w ? "weiche" : "klassisch")} />
            ) : s.schritt === "waehlen" && vrsta === "weiche" ? (
              <WeicheBereiche gesperrt={laeuft} starten={(b) => aktion(async () => weicheWeiter(await weicheStarten(id, b)))} />
            ) : s.schritt === "weiche" ? (
              <>
                <p>
                  <b>{t("duell.v_weiche")}</b> · {(d.weiche_bereiche ?? []).map((b) => bereichName(b)).join(" · ")}
                </p>
                <button className="knopf haupt gross" disabled={laeuft} onClick={() => aktion(async () => weicheWeiter(await weicheZug(id, null)))}>
                  {t("duell.los")}
                </button>
              </>
            ) : s.schritt === "waehlen" ? (
              <>
                <p>
                  <b>{t("duell.runde_von", { r: s.runde })}</b> · {t("duell.gebiet_waehlen")}
                </p>
                <div className="duell-gebiete">
                  {s.angebot.map((b) => (
                    <button key={b} className="knopf" disabled={laeuft} onClick={() => aktion(async () => naechste(await duellRundeWaehlen(id, b)))}>
                      <BereichMitIkona b={b} />
                    </button>
                  ))}
                </div>
              </>
            ) : s.schritt === "frage" ? (
              <>
                <p>
                  <b>{t("duell.runde_von", { r: s.runde })}</b> · <BereichMitIkona b={s.bereich} />
                  {s.pos > 1 ? t("duell.frage_n", { n: s.pos }) : ""}
                </p>
                <button className="knopf haupt gross" disabled={laeuft} onClick={() => aktion(async () => naechste(await duellFrage(id)))}>
                  {s.runde === 1 && s.pos === 1 ? t("duell.los") : t("duell.weiterspielen")}
                </button>
              </>
            ) : d.status === "offen" ? (
              <>
                <p className="leise">
                  <b>{meinStand}</b> · {t("duell.z_wartet")}
                </p>
                {d.ich_eroeffne_runde_1 && s.schritt === "warten" && <LinkTeilen id={id} />}
              </>
            ) : d.ich_eroeffne_runde_1 && !live ? (
              <p className="leise">
                <b>{meinStand}</b> · {t("duell.ist_dran", { name: g })} · {fristText(d.frist)}
              </p>
            ) : (
              <p className="leise">{live ? t("duell.spielt_runde", { name: g, r: d.runde ?? 1 }) : t("duell.spielt_danach", { name: g })}</p>
            )}
            {d.art === "liga" && d.status === "laeuft" && d.ich_eroeffne_runde_1 && (s.schritt === "waehlen" || s.schritt === "frage" || s.schritt === "weiche") && (
              <button className="link-knopf klein" disabled={laeuft} onClick={() => aktion(async () => (await duellAblehnen(id), await laden()))}>
                {t("duell.zurueckziehen")}
              </button>
            )}
            {fehler && <p className="meldung">{fehler}</p>}
          </div>
          {["beendet", "abgelaufen", "zurueckgezogen"].includes(d.status) && <NachDemDuell d={d} oeffnen={oeffnen} />}
          {/* 23. 11. 2026: dok drugi igra, ekran nije slijepa ulica – kamo dalje */}
          {s.schritt === "warten" && ["angefragt", "laeuft", "offen"].includes(d.status) && (
            <div className="duell-warten">
              <div className="zeile">
                <button className="knopf" onClick={zurueck}>
                  {t("duell.weitere")}
                </button>
                <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }))}>
                  {t("duell.zur_fahrt")}
                </button>
              </div>
            </div>
          )}
          {istWeiche ? <WeicheTabelle id={id} beendet={d.status === "beendet"} /> : <RundenTabelle d={d} />}
        </>
      )}
    </div>
  );
}

// ───────────────────────── nakon duela: Revanche, Teilen, poziv u Freundesligu (odluka Kresimira 23. 11. 2026) ─────────
// Sprint 28 (E3, odluka Kresimira 24. 11. 2026): „Freund herausfordern“ – ti igraš odmah, prijatelj dobiva poveznicu
function FreundHerausfordern({ oeffnen, disabled }: { oeffnen?: (id: string) => void; disabled?: boolean }) {
  const [laeuft, setLaeuft] = useState(false);
  const [fehler, setFehler] = useState<string | null>(null);
  async function los() {
    setLaeuft(true);
    setFehler(null);
    try {
      const r = await duellLinkErstellen();
      oeffnen?.(r.duell);
    } catch (e) {
      setFehler(text(e));
    } finally {
      setLaeuft(false);
    }
  }
  return (
    <>
      <button className="knopf" disabled={laeuft || disabled} onClick={los}>
        {t("duell.freund_herausfordern")}
      </button>
      {fehler && <p className="meldung klein">{fehler}</p>}
    </>
  );
}

// nakon odigranih pitanja: poveznica za prijatelja (WhatsApp, Signal …)
function LinkTeilen({ id }: { id: string }) {
  const [code, setCode] = useState<string | null>(null);
  const [kopiert, setKopiert] = useState<string | null>(null);
  useEffect(() => {
    duellLinkCode(id)
      .then(setCode)
      .catch(() => setCode(null));
  }, [id]);
  if (!code) return null;
  const url = duellLinkUrl(code);
  async function teilen() {
    const txt = t("duell.teilen_einladung");
    const m = teilenMeldung(await teilenOderKopieren({ title: t("duell.teilen_titel"), text: txt, url }));
    if (m) setKopiert(m);
  }
  return (
    <button className="knopf haupt" onClick={teilen}>
      {kopiert ?? t("duell.link_schicken")}
    </button>
  );
}

function NachDemDuell({ d, oeffnen }: { d: DuellDetail; oeffnen?: (id: string) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ ok: boolean; text: string } | null>(null);
  const [info, setInfo] = useState<EinladbareLigen | null>(null);
  const [liga, setLiga] = useState("");
  const [einladenOffen, setEinladenOffen] = useState(false);
  const g = d.gegner?.name ?? t("duell.gegner");
  useEffect(() => {
    if (!d.gegner) return;
    duellEinladbareLigen(d.id)
      .then((x) => {
        setInfo(x);
        setLiga(x.ligen.find((l) => !l.eingeladen)?.id ?? "");
      })
      .catch(() => setInfo(null));
  }, [d.id, d.gegner]);

  async function revanche() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const neu = await duellRevanche(d.id);
      oeffnen?.(neu);
    } catch (e) {
      setMeldung({ ok: false, text: text(e) });
    } finally {
      setLaeuft(false);
    }
  }
  async function teilen() {
    const url = window.location.origin;
    const stand = `${d.punkte_ich} : ${d.punkte_gegner ?? "?"}`;
    const txt =
      d.ergebnis === "sieg"
        ? t("duell.teilen_sieg", { name: g, stand })
        : d.ergebnis === "niederlage"
          ? // Sprint 25 (I2, odluka Kresimira 24. 11.): „knapp“ samo kod razlike do 2
            d.punkte_gegner != null && d.punkte_gegner - d.punkte_ich <= 2
            ? t("duell.teilen_knapp", { name: g, stand })
            : t("duell.teilen_niederlage", { name: g, stand })
          : t("duell.teilen_remis", { name: g, stand });
    const r = await teilenOderKopieren({ title: t("duell.teilen_titel"), text: txt, url });
    const m = teilenMeldung(r, t("duell.text_kopiert"));
    if (m) setMeldung({ ok: r === "kopiert", text: m });
  }
  async function einladen() {
    if (!liga) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      await duellLigaEinladen(d.id, liga);
      setMeldung({ ok: true, text: t("duell.eingeladen") });
      setInfo((x) => (x ? { ...x, ligen: x.ligen.map((l) => (l.id === liga ? { ...l, eingeladen: true } : l)) } : x));
    } catch (e) {
      setMeldung({ ok: false, text: text(e) });
    } finally {
      setLaeuft(false);
    }
  }
  const offeneLigen = info?.ligen.filter((l) => !l.eingeladen) ?? [];
  return (
    <div className="duell-danach">
      <div className="zeile">
        {d.gegner && (
          <button className="knopf haupt" disabled={laeuft} onClick={revanche}>
            {t("duell.revanche")}
          </button>
        )}
        {d.status === "beendet" && (
          <button className="knopf" onClick={teilen}>
            {t("duell.teilen")}
          </button>
        )}
        <FreundHerausfordern oeffnen={oeffnen} />
      </div>
      {/* Sprint 30 (I9): jedan red; izbor lige tek nakon dodira */}
      {info && !info.gemeinsam && d.gegner && !einladenOffen && (
        <button className="link-knopf" onClick={() => setEinladenOffen(true)}>
          {t("duell.in_liga_einladen", { name: g })}
        </button>
      )}
      {info && !info.gemeinsam && d.gegner && einladenOffen && (
        <div className="duell-einladen">
          {!info.angemeldet ? (
            <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
              {t("ligen.zum_einladen_anmelden")}
            </button>
          ) : !info.ligen.length ? (
            <p className="leise klein">{t("duell.zuerst_liga")}</p>
          ) : offeneLigen.length ? (
            <div className="zeile">
              {offeneLigen.length > 1 && (
                <select value={liga} onChange={(e) => setLiga(e.target.value)} aria-label={t("duell.freundesliga")}>
                  {offeneLigen.map((l) => (
                    <option key={l.id} value={l.id}>
                      {l.name}
                    </option>
                  ))}
                </select>
              )}
              <button className="knopf" disabled={laeuft || !liga} onClick={einladen}>
                {offeneLigen.length === 1 ? t("duell.in_x_einladen", { name: offeneLigen[0].name }) : t("duell.einladen")}
              </button>
            </div>
          ) : (
            <p className="leise klein">{t("duell.eingeladen")}</p>
          )}
        </div>
      )}
      {meldung && <p className={meldung.ok ? "ok klein" : "meldung klein"}>{meldung.text}</p>}
    </div>
  );
}

// ───────────────────────── pitanje (20 s) ─────────────────────────
function FrageBox({ id, frage, weiter }: { id: string; frage: Extract<DuellFrage, { frage: string }>; weiter: (r: DuellFrage) => void }) {
  const ohneZeit = frage.sekunden == null; // 23. 11. 2026: svatko svojim tempom
  const ende = useRef(Date.now() + (frage.sekunden ?? 0) * 1000);
  const [rest, setRest] = useState(frage.sekunden ?? 0);
  const [antwort, setAntwort] = useState<DuellAntwort | null>(null);
  const [gewaehlt, setGewaehlt] = useState<number | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [erklOffen, setErklOffen] = useState<number[]>([]); // Sprint 26 (E2): ostala objašnjenja na dodir
  const gesendet = useRef(false);

  const senden = useCallback(
    async (a: number | null) => {
      if (gesendet.current) return;
      gesendet.current = true;
      setGewaehlt(a);
      try {
        const r = await duellAntworten(id, frage.runde, frage.pos, a);
        klang(r.richtig ? "duell_richtig" : "duell_falsch"); // Sprint 24
        setAntwort(r);
      } catch (e) {
        setFehler(text(e));
      }
    },
    [id, frage.runde, frage.pos]
  );
  const tick = useRef(0); // Sprint 24: otkucaj u zadnjih 5 sekundi (jednom po sekundi)
  useEffect(() => {
    klangVorladen(["duell_tick", "duell_richtig", "duell_falsch", "duell_sieg", "duell_niederlage"]);
  }, []);
  useEffect(() => {
    if (antwort || ohneZeit) return;
    const t = window.setInterval(() => {
      const r = Math.max(0, (ende.current - Date.now()) / 1000);
      setRest(r);
      const s = Math.ceil(r);
      if (s > 0 && s <= 5 && s !== tick.current) {
        tick.current = s;
        klang("duell_tick");
      }
      if (r <= 0) senden(null); // vrijeme isteklo
    }, 200);
    return () => window.clearInterval(t);
  }, [antwort, senden, ohneZeit]);

  async function naechsteFrage() {
    try {
      weiter(await duellFrage(id));
    } catch (e) {
      setFehler(text(e));
    }
  }
  const zuende = antwort && antwort.schritt.schritt !== "frage";
  // Test 24. 11. 2026 (odluka Kresimira): dok je pitanje na ekranu, na mobitelu bez gornjeg zaglavlja i bez retka „‹ Duell › …“
  useEffect(() => {
    document.body.classList.add("duell-frage-an");
    return () => document.body.classList.remove("duell-frage-an");
  }, []);
  return (
    <div className="duell-frage">
      <p className="leise klein">
        <span className="duell-meta-rf">
          {t("duell.meta", { r: frage.runde, p: frage.pos })}{" "}
        </span>
        <BereichMitIkona b={frage.bereich} />
      </p>
      {!ohneZeit && (
        <div className="duell-zeit" role="timer" aria-label={t("duell.sekunden_aria", { n: Math.ceil(rest) })}>
          <span style={{ width: `${(antwort ? 0 : rest / 20) * 100}%` }} className={rest < 5 ? "knapp" : ""} />
          <b>{antwort ? "" : t("einheit.sekunden", { n: Math.ceil(rest) })}</b>
        </div>
      )}
      <h3 className="duell-frage-text">{frage.frage}</h3>
      {/* 56-01: zajednički ABCD popis (components/ui/AbcdAntworten) */}
      <AbcdAntworten
        optionen={frage.antworten}
        richtige={antwort ? antwort.richtige : null}
        gewaehlt={gewaehlt}
        gesperrt={gesendet.current}
        onWaehlen={senden}
        zusatz={(i) =>
          // Test 24. 11. 2026 (Kresimir: „pitanja skakuću“): objašnjenja više ne ulaze između odgovora – ⓘ stoji u retku
          // odgovora (desno), a tekst u bloku rezultata ispod; odgovori ostaju na mjestu
          antwort?.erklaerungen?.[i] && antwort.richtige !== i && gewaehlt !== i ? (
            <button
              className={erklOffen.includes(i) ? "duell-erkl-knopf an" : "duell-erkl-knopf"}
              onClick={() => setErklOffen((x) => (x.includes(i) ? x.filter((y) => y !== i) : [...x, i]))}
              aria-label={t("duell.erklaerung_zeigen")}
              aria-pressed={erklOffen.includes(i)}
            >
              ⓘ
            </button>
          ) : null
        }
      />
      <div aria-live="assertive">
        {antwort && (
          <p className={`duell-urteil ${antwort.richtig ? "ok" : "meldung"}`}>
            {antwort.richtig ? t("duell.richtig") : antwort.zu_spaet || antwort.deine == null ? t("duell.zeit_um") : t("duell.falsch")}
          </p>
        )}
      </div>
      {fehler && <p className="meldung">{fehler}</p>}
      {/* Test 24. 11. 2026 (odluka Kresimira): gumb za dalje u kartici, kao u vožnji (ne više u traci dolje) */}
      {(antwort || fehler) && (
        <>
          <EnterTaste onEnter={naechsteFrage} />
          <button className="knopf haupt gross" onClick={naechsteFrage}>
            {zuende || !antwort ? t("allgemein.weiter") : t("frage.naechste")}
          </button>
        </>
      )}
      {/* Sprint 26 (E2, odluka Kresimira 24. 11. 2026): objašnjenje uz točan i vlastiti odgovor odmah, ostala na ⓘ – sada u
          bloku ispod odgovora (Test 24. 11.) */}
      {antwort?.erklaerungen && (
        <div className="duell-erklaerungen">
          {frage.antworten.map((antw, i) =>
            antwort.erklaerungen?.[i] && (antwort.richtige === i || gewaehlt === i || erklOffen.includes(i)) ? (
              <p key={i} className="duell-erklaerung klein">
                <b>
                  {antwort.richtige === i ? "✓ " : gewaehlt === i ? "✗ " : ""}
                  {antw}:
                </b>{" "}
                {antwort.erklaerungen[i]}
              </p>
            ) : null
          )}
        </div>
      )}
    </div>
  );
}

// ───────────────────────── pregled rundi ─────────────────────────
const punkte = (xs: boolean[] | null, n = 3) =>
  Array.from({ length: n }, (_, i) => (xs == null ? "?" : xs[i] === true ? "✓" : xs[i] === false ? "✗" : "·"));

function RundenTabelle({ d }: { d: DuellDetail }) {
  const [offen, setOffen] = useState<number | null>(null);
  const runden: (DuellRunde | null)[] = Array.from({ length: 5 }, (_, i) => d.runden.find((r) => r.nr === i + 1) ?? null);
  return (
    <ol className="duell-runden">
      {runden.map((r, i) => (
        <li key={i}>
          <button disabled={!r?.fragen} onClick={() => setOffen(offen === i ? null : i)} aria-expanded={offen === i}>
            <span className="duell-r-punkte" aria-label={t("duell.deine_antworten")}>
              {punkte(r?.ich ?? []).map((p, k) => (
                <i key={k} className={p === "✓" ? "r" : p === "✗" ? "f" : ""}>
                  {p}
                </i>
              ))}
            </span>
            <span className="duell-r-mitte">
              <span className="leise klein">{t("duell.runde_n", { n: i + 1 })}</span>
              <span className="klein">{r ? <BereichMitIkona b={r.bereich} groesse={18} /> : "–"}</span>
            </span>
            <span className="duell-r-punkte rechts" aria-label={t("duell.antworten_gegner")}>
              {punkte(r ? r.gegner : []).map((p, k) => (
                <i key={k} className={p === "✓" ? "r" : p === "✗" ? "f" : ""}>
                  {p}
                </i>
              ))}
            </span>
          </button>
          {offen === i && r?.fragen && (
            <div className="duell-r-detail">
              {r.fragen.map((f, k) => (
                <div key={k} className="duell-r-frage">
                  <p className="klein">
                    <b>{f.frage}</b>
                  </p>
                  <ul>
                    {f.antworten.map((a, j) => (
                      <li key={j} className={a.richtig ? "richtig" : ""}>
                        <span className="klein">
                          {a.richtig ? "✓ " : ""}
                          {a.text}
                          {f.meine === j ? t("duell.marke_du") : ""}
                          {f.gegner === j ? ` · ${d.gegner?.name ?? t("duell.gegner")}` : ""}
                        </span>
                        <span className="leise klein">{a.erklaerung}</span>
                      </li>
                    ))}
                  </ul>
                  {f.meine == null && <p className="leise klein">{t("duell.du_zeit")}</p>}
                </div>
              ))}
            </div>
          )}
        </li>
      ))}
    </ol>
  );
}
