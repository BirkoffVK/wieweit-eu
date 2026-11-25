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
import { useCallback, useEffect, useRef, useState } from "react";
import { ANSICHT_EVENT, fahrgastOeffnen } from "./Konto";
import { klang, klangVorladen } from "@/lib/klang";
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
  duellRundeWaehlen,
  duellSucheBeenden,
  duellSuchen,
  meineDuelle,
  type DuellAntwort,
  type DuellBereich,
  type DuellDetail,
  type DuellFrage,
  type DuellListeZeile,
  type DuellRunde,
  type DuellSuche,
  type EinladbareLigen,
  type MeineDuelle,
} from "@/lib/server";

const text = (e: unknown) => (e instanceof Error ? e.message : String(e));

// nazivi područja za igrača (prijedlog Claude – neutralni, kratki)
export const BEREICH: Record<DuellBereich, { emoji: string; name: string }> = {
  geografie: { emoji: "🗺️", name: "Geografie" },
  natur: { emoji: "🌿", name: "Natur & Tiere" },
  essen: { emoji: "🍽️", name: "Essen & Trinken" },
  sport: { emoji: "⚽", name: "Sport" },
  kultur: { emoji: "🎭", name: "Kultur & Medien" },
  wissenschaft: { emoji: "🔬", name: "Wissen & Technik" },
  alltag: { emoji: "🏠", name: "Alltag" },
  offen: { emoji: "🎲", name: "Bunt gemischt" },
  regional: { emoji: "📍", name: "Regional" },
};
const bereichText = (b: DuellBereich | null | undefined) => (b ? `${BEREICH[b]?.emoji ?? ""} ${BEREICH[b]?.name ?? b}` : "");

// preostalo vrijeme roka (24 h) kratko: „noch 5 Std.“ / „noch 20 Min.“
function fristText(frist: string | null): string {
  if (!frist) return "";
  const ms = Date.parse(frist) - Date.now();
  if (ms <= 0) return "Zeit abgelaufen";
  const min = Math.round(ms / 60000);
  return min >= 90 ? `noch ${Math.round(min / 60)} Std.` : `noch ${Math.max(1, min)} Min.`;
}
const ergebnisText = (e: DuellListeZeile["ergebnis"]) => (e === "sieg" ? "Gewonnen" : e === "niederlage" ? "Verloren" : e === "remis" ? "Unentschieden" : "");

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
        <b>Du bist dran</b>
        {d.dran === 1 && erste?.gegner ? ` – Duell gegen ${erste.gegner.name}` : ` in ${d.dran} Duellen`}
        {d.dran === 1 && erste?.frist ? <span className="leise klein"> · {fristText(erste.frist)}</span> : null}
      </span>
      <span aria-hidden>›</span>
    </button>
  );
}

// ───────────────────────── odjeljak „Duelle“ u prikazu Freunde ─────────────────────────
export function DuellTeil({ d, fehler, oeffnen }: { d: MeineDuelle | null; fehler: string | null; oeffnen: (id: string) => void }) {
  const [suche, setSuche] = useState(false);
  if (fehler && /meine_duelle|duell_/.test(fehler)) return null; // baza još bez Sprinta 19b
  return (
    <section id="duelle" className="duell-teil">
      <h3 className="abstand">⚔️ Duelle</h3>
      {fehler && /Konto/.test(fehler) ? (
        <p className="leise klein">
          Fordere Freunde zum Quiz-Duell heraus: 5 Runden, je 3 Fragen, 20 Sekunden pro Frage – jeder spielt, wann er will. Duelle gibt es mit einem Konto (E-Mail).{" "}
          <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
            Jetzt anmelden
          </button>
        </p>
      ) : fehler ? (
        <p className="meldung">{fehler}</p>
      ) : !d ? (
        <p className="leise">Lädt …</p>
      ) : (
        <>
          <p className="leise klein">
            Rang <b>{d.wertung.rating}</b>
            {d.wertung.duelle > 0
              ? ` · ${d.wertung.siege} gewonnen · ${d.wertung.remis} unentschieden · ${d.wertung.niederlagen} verloren`
              : " · noch kein Duell gespielt"}
          </p>
          {suche ? (
            <DuellSucheBox
              start={(id) => {
                setSuche(false);
                oeffnen(id);
              }}
              schliessen={() => setSuche(false)}
            />
          ) : (
            <>
              <button className="knopf haupt" onClick={() => setSuche(true)} disabled={d.grenzen.aktiv >= d.grenzen.gleichzeitig}>
                🎲 Zufälliger Gegner
              </button>
              <p className="leise klein">
                Oder fordere jemanden aus <b>Deine Mitspieler</b> heraus. {d.grenzen.aktiv} von {d.grenzen.gleichzeitig} Duellen laufen gerade.
              </p>
            </>
          )}
          {d.duelle.length > 0 && (
            <ul className="duell-liste">
              {d.duelle.map((x) => (
                <li key={x.id}>
                  <button className={x.dran ? "dran" : ""} onClick={() => oeffnen(x.id)}>
                    <span className="duell-liste-name">
                      <b>{x.gegner ? x.gegner.name : "Offenes Duell"}</b>
                      <span className="leise klein">{zeileStatus(x)}</span>
                    </span>
                    <span className="duell-liste-stand">{x.status === "beendet" ? `${x.punkte_ich} : ${x.punkte_gegner ?? "?"}` : ""}</span>
                    <span aria-hidden>›</span>
                  </button>
                </li>
              ))}
            </ul>
          )}
        </>
      )}
    </section>
  );
}

function zeileStatus(x: DuellListeZeile): string {
  switch (x.status) {
    case "angefragt":
      return x.dran ? `⚔️ fordert dich heraus · ${fristText(x.frist)}` : `gesendet – ${x.gegner?.name ?? "Gegner"} ist dran · ${fristText(x.frist)}`;
    case "offen":
      return x.dran ? `Du bist dran · Runde ${x.runde} von 5` : "wartet auf einen Gegner";
    case "laeuft":
      return x.dran ? `⚔️ Du bist dran · Runde ${x.runde} von 5 · ${fristText(x.frist)}` : `${x.gegner?.name ?? "Gegner"} spielt gerade`;
    case "beendet":
      return `${ergebnisText(x.ergebnis)}${x.elo_diff ? ` · Rang ${x.elo_diff > 0 ? "+" : ""}${x.elo_diff}` : ""}`;
    case "abgelaufen":
      return "abgelaufen (24 Stunden ohne Zug) – zählt nicht";
    case "abgelehnt":
      return "abgelehnt";
    case "zurueckgezogen":
      return "zurückgezogen";
    default:
      return "";
  }
}

// ───────────────────────── nasumični protivnik ─────────────────────────
// ekran šalje znak svakih 5 s (= „online“); par se potvrđuje u 30 s; otvoreni duel može odmah (odluka 23. 11. 2026)
function DuellSucheBox({ start, schliessen }: { start: (id: string) => void; schliessen: () => void }) {
  const [s, setS] = useState<DuellSuche | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [jetzt, setJetzt] = useState(Date.now());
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
    const t = window.setInterval(fragen, 5000);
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
            <span className="duell-suche-punkt" aria-hidden /> <b>Suche Gegner …</b>
            {s?.status === "warten" ? <span className="leise klein"> · {s.sekunden} s</span> : null}
          </p>
          <p className="leise klein">Gesucht wird unter Spielern, die gerade online sind. Lass diese Seite offen. Du spielst zuerst alle Fragen, dein Gegner danach dieselben.</p>
          {/* odluka Kresimira 23. 11. 2026: otvoreni duel odmah, bez čekanja 60 s */}
          <div className="duell-offen-angebot">
            <p className="klein">
              Niemand online? Starte ein <b>offenes Duell</b>: Du spielst jetzt alle 5 Runden, wer als Nächstes einen Gegner sucht, bekommt dieselben
              Fragen – auch Stunden später. Oder fordere jemanden aus <b>Deine Mitspieler</b> heraus.
            </p>
            <button className="knopf" disabled={laeuft} onClick={offen}>
              Offenes Duell starten
            </button>
          </div>
        </>
      ) : s.status === "gefunden" ? (
        <>
          <p>
            <b>Gegner gefunden: {s.gegner?.name ?? "Fahrgast"}</b>
            {s.gegner ? <span className="leise klein"> · Rang {s.gegner.rating}</span> : null}
          </p>
          {s.ich_bestaetigt ? (
            <p className="leise klein">Warte, bis {s.gegner?.name ?? "dein Gegner"} bestätigt …</p>
          ) : (
            <>
              <p className="klein">
                Mitspielen? <span className="leise">(noch {Math.max(0, Math.round((Date.parse(s.bis) - jetzt) / 1000))} s)</span>
              </p>
              <div className="zeile">
                <button className="knopf haupt" disabled={laeuft} onClick={() => bestaetigen(true)}>
                  Mitspielen
                </button>
                <button className="knopf" disabled={laeuft} onClick={() => bestaetigen(false)}>
                  Nein
                </button>
              </div>
            </>
          )}
        </>
      ) : null}
      <button className="link-knopf klein" onClick={schliessen}>
        Suche beenden
      </button>
    </div>
  );
}

// ───────────────────────── jedan duel ─────────────────────────
export function DuellAnsicht({ id, zurueck, oeffnen }: { id: string; zurueck: () => void; oeffnen?: (id: string) => void }) {
  const [d, setD] = useState<DuellDetail | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [frage, setFrage] = useState<Extract<DuellFrage, { frage: string }> | null>(null);
  const [laeuft, setLaeuft] = useState(false);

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
  // čekam protivnika: osvježi svakih 15 s (i kad se kartica vrati)
  const warten = !frage && d && (d.schritt.schritt === "warten" || d.schritt.schritt === "bestaetigen");
  useEffect(() => {
    if (!warten) return;
    const t = window.setInterval(() => document.visibilityState === "visible" && laden(), 15000);
    return () => window.clearInterval(t);
  }, [warten, laden]);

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

  if (fehler && !d)
    return (
      <div className="duell">
        <button className="link-knopf" onClick={zurueck}>
          ‹ Zurück
        </button>
        <p className="meldung">{fehler}</p>
      </div>
    );
  if (!d) return <p className="leise">Lädt …</p>;
  const g = d.gegner?.name ?? "Gegner";
  const s = d.schritt;

  return (
    <div className="duell">
      {!frage && (
        <button className="link-knopf" onClick={zurueck}>
          ‹ Alle Duelle
        </button>
      )}
      <div className="duell-kopf">
        <div>
          <b>{d.ich.name}</b>
          <span className="leise klein">Rang {d.ich.rating}</span>
        </div>
        <div className="duell-stand" aria-label={d.punkte_gegner == null ? `Du: ${d.punkte_ich} richtig` : `Stand ${d.punkte_ich} zu ${d.punkte_gegner}`}>
          {d.punkte_ich} : {d.punkte_gegner ?? "?"}
        </div>
        <div className="rechts">
          <b>{d.gegner ? g : "?"}</b>
          <span className="leise klein">{d.gegner ? `Rang ${d.gegner.rating}` : "noch offen"}</span>
        </div>
      </div>

      {frage ? (
        <FrageBox key={`${frage.runde}-${frage.pos}`} id={id} frage={frage} weiter={(r) => aktion(async () => naechste(r))} />
      ) : (
        <>
          <div className="duell-aktion" aria-live="polite">
            {d.status === "beendet" ? (
              <p className={`duell-ergebnis ${d.ergebnis ?? ""}`}>
                {d.ergebnis === "sieg" ? "🏆 Gewonnen!" : d.ergebnis === "niederlage" ? "Verloren" : "Unentschieden"}
                {d.elo_vorher != null && d.elo_nachher != null && (
                  <span className="leise klein">
                    {" "}
                    · Rang {d.elo_vorher} → {d.elo_nachher}
                  </span>
                )}
              </p>
            ) : d.status === "abgelaufen" ? (
              <p className="leise">Abgelaufen: 24 Stunden ohne Zug. Das Duell zählt nicht.</p>
            ) : d.status === "abgelehnt" ? (
              <p className="leise">{g} hat die Herausforderung abgelehnt.</p>
            ) : d.status === "zurueckgezogen" ? (
              <p className="leise">Herausforderung zurückgezogen.</p>
            ) : s.schritt === "annehmen" ? (
              <>
                <p>
                  <b>{g}</b> hat schon gespielt und fordert dich zum Duell heraus{d.liga ? <> (Freundesliga „{d.liga}“)</> : null}: 5 Runden, je 3 Fragen.
                  Du bekommst dieselben Fragen – spiel, wann du willst, 20 Sekunden pro Frage, Pausen zwischen den Fragen sind erlaubt. Das Ergebnis
                  seht ihr beide, sobald du fertig bist.
                </p>
                <div className="zeile">
                  <button className="knopf haupt" disabled={laeuft} onClick={() => aktion(async () => setD(await duellAnnehmen(id)))}>
                    Annehmen
                  </button>
                  <button className="knopf" disabled={laeuft} onClick={() => aktion(async () => (await duellAblehnen(id), await laden()))}>
                    Ablehnen
                  </button>
                </div>
                <p className="leise klein">{fristText(d.frist)} Zeit zum Antworten.</p>
              </>
            ) : d.status === "angefragt" ? (
              <>
                <p>
                  <b>Fertig!</b>
                </p>
                <button className="knopf klein" disabled={laeuft} onClick={() => aktion(async () => (await duellAblehnen(id), await laden()))}>
                  Zurückziehen
                </button>
              </>
            ) : s.schritt === "waehlen" ? (
              <>
                <p>
                  <b>Runde {s.runde} von 5</b> – wähle ein Gebiet. Danach kommen gleich 3 Fragen, je 20 Sekunden
                  {d.gegner ? <>; {g} bekommt später genau dieselben</> : null}.
                </p>
                <div className="duell-gebiete">
                  {s.angebot.map((b) => (
                    <button key={b} className="knopf" disabled={laeuft} onClick={() => aktion(async () => naechste(await duellRundeWaehlen(id, b)))}>
                      <span aria-hidden>{BEREICH[b]?.emoji}</span> {BEREICH[b]?.name ?? b}
                    </button>
                  ))}
                </div>
              </>
            ) : s.schritt === "frage" ? (
              <>
                <p>
                  <b>Runde {s.runde} von 5</b> · {bereichText(s.bereich)}
                  {s.pos > 1 ? ` · weiter mit Frage ${s.pos}` : ""}. Je Frage 20 Sekunden ab dem Start – zwischen den Fragen kannst du
                  unterbrechen und später weiterspielen.
                </p>
                <button className="knopf haupt gross" disabled={laeuft} onClick={() => aktion(async () => naechste(await duellFrage(id)))}>
                  {s.runde === 1 && s.pos === 1 ? "Los geht’s" : "Weiterspielen"}
                </button>
              </>
            ) : d.status === "offen" ? (
              <p className="leise">Offenes Duell: Sobald jemand einen Gegner sucht, bekommt er deine Fragen ({fristText(d.frist)}). Das Ergebnis siehst du, wenn er fertig ist.</p>
            ) : d.ich_eroeffne_runde_1 ? (
              <p className="leise">
                {g} spielt jetzt dieselben Fragen. Das Ergebnis siehst du, sobald {g} fertig ist ({fristText(d.frist)}).
              </p>
            ) : (
              <p className="leise">{g} spielt gerade seine Fragen – danach bist du dran.</p>
            )}
            {d.art === "liga" && d.status === "laeuft" && d.ich_eroeffne_runde_1 && (s.schritt === "waehlen" || s.schritt === "frage") && (
              <button className="link-knopf klein" disabled={laeuft} onClick={() => aktion(async () => (await duellAblehnen(id), await laden()))}>
                Herausforderung zurückziehen
              </button>
            )}
            {fehler && <p className="meldung">{fehler}</p>}
          </div>
          {["beendet", "abgelaufen", "abgelehnt", "zurueckgezogen"].includes(d.status) && <NachDemDuell d={d} oeffnen={oeffnen} />}
          {/* 23. 11. 2026: dok drugi igra, ekran nije slijepa ulica – kamo dalje */}
          {s.schritt === "warten" && ["angefragt", "laeuft", "offen"].includes(d.status) && (
            <div className="duell-warten">
              <p className="leise klein">
                Du musst hier nicht warten: Sobald {d.gegner ? g : "jemand eingestiegen ist und"} fertig ist, siehst du eine rote Zahl bei 👥 Freunde.
                Tippe auf eine Runde unten, um deine Fragen und Antworten anzusehen.
              </p>
              <div className="zeile">
                <button className="knopf" onClick={zurueck}>
                  ⚔️ Weitere Duelle
                </button>
                <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }))}>
                  🎫 Zur heutigen Fahrt
                </button>
              </div>
            </div>
          )}
          <RundenTabelle d={d} />
        </>
      )}
    </div>
  );
}

// ───────────────────────── nakon duela: Revanche, Teilen, poziv u Freundesligu (odluka Kresimira 23. 11. 2026) ─────────
function NachDemDuell({ d, oeffnen }: { d: DuellDetail; oeffnen?: (id: string) => void }) {
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ ok: boolean; text: string } | null>(null);
  const [info, setInfo] = useState<EinladbareLigen | null>(null);
  const [liga, setLiga] = useState("");
  const g = d.gegner?.name ?? "Gegner";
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
    const t =
      d.ergebnis === "sieg"
        ? `⚔️ Ich habe im „Wie weit?“-Duell gegen ${g} ${stand} gewonnen! Traust du dich auch?`
        : d.ergebnis === "niederlage"
          ? `⚔️ Im „Wie weit?“-Duell gegen ${g} knapp verloren (${stand}). Wer fordert mich heraus?`
          : `⚔️ „Wie weit?“-Duell gegen ${g}: unentschieden (${stand})!`;
    try {
      if (navigator.share) await navigator.share({ title: "Wie weit? – Duell", text: t, url });
      else {
        await navigator.clipboard.writeText(`${t} ${url}`);
        setMeldung({ ok: true, text: "Text kopiert – füge ihn in WhatsApp, Signal oder eine E-Mail ein." });
      }
    } catch {
      // abgebrochen
    }
  }
  async function einladen() {
    if (!liga) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      await duellLigaEinladen(d.id, liga);
      setMeldung({ ok: true, text: `${g} sieht deine Einladung beim nächsten Besuch unter 👥 Freunde.` });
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
            ⚔️ Revanche
          </button>
        )}
        {d.status === "beendet" && (
          <button className="knopf" onClick={teilen}>
            📤 Teilen
          </button>
        )}
      </div>
      {d.gegner && <p className="leise klein">Revanche: Du spielst zuerst neue Fragen, {g} bekommt sie danach.</p>}
      {info && !info.gemeinsam && d.gegner && (
        <div className="duell-einladen">
          <p className="klein">
            <b>{g}</b> ist in keiner deiner Freundesligen. Lade {g} ein – dann spielt ihr täglich zusammen und kannst du {g} jederzeit herausfordern.
          </p>
          {!info.angemeldet ? (
            <p className="leise klein">
              Einladen kannst du mit einem Konto (E-Mail).{" "}
              <button className="link-knopf" onClick={() => fahrgastOeffnen("konto")}>
                Jetzt anmelden
              </button>
            </p>
          ) : !info.ligen.length ? (
            <p className="leise klein">Gründe zuerst eine Freundesliga (oben unter Freundesligen), dann kannst du {g} einladen.</p>
          ) : offeneLigen.length ? (
            <div className="zeile">
              {offeneLigen.length > 1 && (
                <select value={liga} onChange={(e) => setLiga(e.target.value)} aria-label="Freundesliga">
                  {offeneLigen.map((l) => (
                    <option key={l.id} value={l.id}>
                      {l.name}
                    </option>
                  ))}
                </select>
              )}
              <button className="knopf" disabled={laeuft || !liga} onClick={einladen}>
                👥 {offeneLigen.length === 1 ? `In „${offeneLigen[0].name}“ einladen` : "Einladen"}
              </button>
            </div>
          ) : (
            <p className="leise klein">Eingeladen – {g} sieht die Einladung unter 👥 Freunde.</p>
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
  return (
    <div className="duell-frage">
      <p className="leise klein">
        Runde {frage.runde} · Frage {frage.pos} von 3 · {bereichText(frage.bereich)}
      </p>
      {!ohneZeit && (
        <div className="duell-zeit" role="timer" aria-label={`${Math.ceil(rest)} Sekunden`}>
          <span style={{ width: `${(antwort ? 0 : rest / 20) * 100}%` }} className={rest < 5 ? "knapp" : ""} />
          <b>{antwort ? "" : `${Math.ceil(rest)} s`}</b>
        </div>
      )}
      <h3 className="duell-frage-text">{frage.frage}</h3>
      <ol className="duell-antworten">
        {frage.antworten.map((t, i) => {
          const richtig = antwort && antwort.richtige === i;
          const falsch = antwort && gewaehlt === i && !richtig;
          return (
            <li key={i}>
              <button
                className={richtig ? "richtig" : falsch ? "falsch" : gewaehlt === i ? "gewaehlt" : ""}
                disabled={gesendet.current}
                onClick={() => senden(i)}
              >
                <span className="duell-marke" aria-hidden>
                  {richtig ? "✓" : falsch ? "✗" : ""}
                </span>
                <span>
                  {t}
                  {richtig && <span className="sr"> – richtig</span>}
                  {falsch && <span className="sr"> – falsch</span>}
                </span>
              </button>
              {antwort?.erklaerungen?.[i] && <p className="duell-erklaerung klein">{antwort.erklaerungen[i]}</p>}
            </li>
          );
        })}
      </ol>
      <div aria-live="assertive">
        {antwort && (
          <p className={`duell-urteil ${antwort.richtig ? "ok" : "meldung"}`}>
            {antwort.richtig ? "✓ Richtig!" : antwort.zu_spaet || antwort.deine == null ? "⏱ Zeit abgelaufen" : "✗ Leider falsch"}
          </p>
        )}
      </div>
      {fehler && <p className="meldung">{fehler}</p>}
      {(antwort || fehler) && (
        <button className="knopf haupt gross" onClick={naechsteFrage}>
          {zuende || !antwort ? "Weiter" : "Nächste Frage"}
        </button>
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
            <span className="duell-r-punkte" aria-label="deine Antworten">
              {punkte(r?.ich ?? []).map((p, k) => (
                <i key={k} className={p === "✓" ? "r" : p === "✗" ? "f" : ""}>
                  {p}
                </i>
              ))}
            </span>
            <span className="duell-r-mitte">
              <span className="leise klein">Runde {i + 1}</span>
              <span className="klein">{r ? bereichText(r.bereich) : "–"}</span>
            </span>
            <span className="duell-r-punkte rechts" aria-label="Antworten des Gegners">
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
                          {f.meine === j ? " · du" : ""}
                          {f.gegner === j ? ` · ${d.gegner?.name ?? "Gegner"}` : ""}
                        </span>
                        <span className="leise klein">{a.erklaerung}</span>
                      </li>
                    ))}
                  </ul>
                  {f.meine == null && <p className="leise klein">Du: Zeit abgelaufen</p>}
                </div>
              ))}
            </div>
          )}
        </li>
      ))}
    </ol>
  );
}
