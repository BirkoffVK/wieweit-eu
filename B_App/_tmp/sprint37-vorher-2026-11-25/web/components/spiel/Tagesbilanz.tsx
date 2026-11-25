"use client";
// Sprint 12 – kraj dana (iz starog Spiel.tsx): rezultat, Replay, usporedba, Fahrtenbuch dana s odgovorima, dijeljenje.
// Samo Hinfahrt (odluka Kresimira 20. 11. 2026).
import { useEffect, useRef, useState } from "react";
import type { FelderZustand, Kamera, Strecke } from "../Karte";
import Vergleich from "../Vergleich";
import { Fuss, TestTag } from "../Teile";
import { reisenUrl } from "../Navi";
import type { Ergebnis, Frage, Modus, PfadPunkt, Tag } from "@/lib/typen";
import { anteilDeutschland, flaeche, wertung, type Eintritt } from "@/lib/felder";
import { fahrzeugById, kleinAufPfad, ortBei } from "@/lib/netz";
import { kmFuer, type Ende } from "@/lib/fahrt";
import { ergebnisseLaden } from "@/lib/speicher";
import { SERVER_AKTIV, datumFuerTag } from "@/lib/server";
import { D, DE_KM2, FM, REGIO, ST, kmText, prozText } from "@/lib/spieldaten";
import { ligaName, L } from "@/lib/liga";
import { ANSICHT_EVENT, KontoBox } from "../Konto";
import { LIGA_WAHL_OEFFNEN } from "../LigaWahl";
import { LEER, REPLAY_SCHRITT_MS, TESTMODUS, hinFragen, neueFelder, segmenteAus, type Speicher } from "./allgemein";
import { Countdown, KartenRahmen, SpielKopf } from "./Teile";
import { AntwortListe } from "./Antworten";
import { BahnhofLink, BahnhofListe } from "../BahnhofLink";
import { FahrtPunkte } from "../Erfolge";
import { SPIEL_ID } from "@/lib/spieldaten";
import { SponsorFrei, SponsorFuer } from "../Sponsor";
import { useSponsoren } from "@/lib/sponsoren";
import { teilenMeldung, teilenOderKopieren } from "@/lib/teilen";

// Sprint 25: pitanje s nepriznatim upisima za koje igrač još nije izabrao kandidata (jedan po pitanju, do ponoći)
const kannPruefen = (e: Ergebnis | undefined) => !!e?.kandidatur?.offen && e.kandidatur.nr == null && e.kandidatur.upisi.length > 0;

// Sprint 28 (C4, odluka Kresimira 24. 11. 2026): nakon vožnje tri sljedeća koraka, bez naslova
function NochLust() {
  const ansicht = (a: string, ziel?: string) => {
    window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: a }));
    window.setTimeout(() => (ziel ? document.getElementById(ziel)?.scrollIntoView({ block: "start" }) : window.scrollTo(0, 0)), 80);
  };
  return (
    <div className="noch-lust">
      <button className="knopf" onClick={() => ansicht("duell")}>
        ⚔️ Duell
      </button>
      <button className="knopf" onClick={() => ansicht("ligen")}>
        👥 Freunde einladen
      </button>
      {/* Test 24. 11. 2026: lige se biraju samo gore u zaglavlju – gumb otvara taj izbornik */}
      <button className="knopf" onClick={() => window.dispatchEvent(new Event(LIGA_WAHL_OEFFNEN))}>
        🗺️ {REGIO ? "Andere Ligen" : "Regio-Ligen"}
      </button>
    </div>
  );
}

// Test 24. 11. 2026 (Kresimir): reci rezultata nikad se ne lome – ako redak ne stane, slova se smanjuju (do 10 px)
function useEinZeilig(ref: React.RefObject<HTMLElement | null>) {
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const anpassen = () => {
      for (const z of Array.from(el.children) as HTMLElement[]) {
        z.style.fontSize = "";
        let px = parseFloat(getComputedStyle(z).fontSize);
        while (z.scrollWidth > z.clientWidth + 0.5 && px > 10) {
          px -= 0.5;
          z.style.fontSize = `${px}px`;
        }
      }
    };
    anpassen();
    const ro = new ResizeObserver(anpassen);
    ro.observe(el.parentElement ?? el);
    return () => ro.disconnect();
  });
}

export default function Tagesbilanz(props: {
  tagNr: number;
  tag: Tag;
  von: string;
  nach: string;
  pfad: PfadPunkt[];
  hinFolge: Eintritt[];
  erg: Ergebnis[];
  hinEnde: Ende | null;
  strecken: Strecke[];
  zustand: FelderZustand;
  klein: ReturnType<typeof kleinAufPfad>;
  nochmal: () => void;
  wechsleTag: (n: number) => void;
  nav: React.ReactNode;
  aktiv: boolean;
  hinweis?: React.ReactNode; // stanje spremanja na serveru
  speicher?: Speicher; // Sprint 25 (C1/C2/M2): Bahnpunkte i usporedba tek kad je vožnja spremljena
  kandidat?: (richtung: Modus, position: number, nr: number) => Promise<void>; // 04a
  // Test 24. 11. 2026 (odluka Kresimira, transparentnost): rezultat pri dolasku i je li dan zatvoren
  start?: { start: { km: number | null; proz: number | null; station: string | null; radar: boolean } | null | undefined; endgueltig: boolean } | null;
}) {
  const { tagNr, tag, von, nach, pfad, hinFolge, erg, hinEnde, strecken, zustand, klein, nochmal, wechsleTag, nav, aktiv, hinweis } = props;
  const R = D.regeln;
  const [kamera, setKamera] = useState<Kamera>("ganz");
  const esRef = useRef<HTMLDivElement>(null);
  useEinZeilig(esRef);
  const [kopiert, setKopiert] = useState<string | null>(null);
  const [abgKopiert, setAbgKopiert] = useState(false);
  // Sprint 31: „smanji pokrete“ → bez Replaya
  const [ruhig, setRuhig] = useState(false);
  useEffect(() => setRuhig(window.matchMedia("(prefers-reduced-motion: reduce)").matches), []);
  const sponsoren = useSponsoren(SPIEL_ID); // Sprint 23
  const fahrtDatum = datumFuerTag(tagNr);
  // ukupno osvojeno kroz sve spremljene dane lige (karta koja se puni)
  const [frueher, setFrueher] = useState<{ ids: string[]; tage: number }>({ ids: [], tage: 0 });
  useEffect(() => {
    const alle = Object.values(ergebnisseLaden());
    setFrueher({ ids: alle.flatMap((e) => (e.tag === tagNr ? [] : e.felder)), tage: alle.length });
  }, [tagNr, hinEnde]);

  const fragen = hinFragen(tag, pfad);
  const L_km = pfad[pfad.length - 1].km;
  const faktor = L_km / R.ziel_km;
  const emojis = (e: Ergebnis[], n: number) => Array.from({ length: n }, (_, k) => fahrzeugById(e[k]?.fahrzeug, R)?.emoji ?? "⚠️").join("");
  const tagProz = hinEnde?.proz ?? 0;
  const tagFelder = hinEnde?.ids ?? [];
  const gesamt = anteilDeutschland([...frueher.ids, ...tagFelder], FM, DE_KM2);
  const ligaZeile = REGIO ? `Wie weit? ${ligaName(L.info)} · Tag ${tagNr}` : `Wie weit? · Tag ${tagNr}`;
  const teilen = [
    ligaZeile,
    `🚆 ${ST[von].name} → ${ST[nach].name}`,
    hinEnde?.radar
      ? `📸 geblitzt ${emojis(erg, fragen.length)}`
      : `${kmText(hinEnde?.km ?? 0)} bis ${ST[hinEnde?.station ?? von].name} ${emojis(erg, fragen.length)}`,
    `🗺️ ${prozText(tagProz)} erobert`, // Sprint 27: bez km²
    "wieweit.com",
  ].join("\n");
  const abgelehnt = fragen
    .map((f, k) => ({ f, v: erg[k]?.versuche ?? [] }))
    .filter((x) => x.v.length)
    .map((x) => `${x.f.code ?? x.f.id} (${x.f.frage}): ${x.v.map((v) => v.text).join(", ")}`);

  // Fahrtenbuch: nakon svakog odgovora mjesto do kojeg se stiglo, vozilo, km i nova polja (km²)
  type Zeile = { nr: number; emoji: string; fahrzeug: string; fzId: string | null; ort: string; km: number; max: number; km2: number | null; antwort: string; f: Frage; e: Ergebnis | undefined };
  const buch: Zeile[] = [];
  {
    let pos = 0;
    const radar = !!hinEnde?.radar;
    fragen.forEach((f, k) => {
      const x = erg[k];
      const neu = Math.min(L_km, pos + (x?.km || 0));
      const fz = fahrzeugById(x?.fahrzeug, R);
      buch.push({
        nr: k + 1,
        emoji: fz?.emoji ?? "⚠️",
        fahrzeug: fz?.name ?? "Signalstörung",
        fzId: fz?.id ?? null,
        ort: ortBei(pfad, klein, neu),
        km: x?.km || 0,
        // Test 24. 11. 2026 (zahtjev Kresimira): najviše mogućih km na tom pitanju (najrjeđi odgovor, Rakete uključena)
        max: f.antworten.reduce((m, a) => Math.max(m, kmFuer(a, R, faktor).km), 0),
        km2: radar ? null : flaeche(neueFelder(hinFolge, pos, neu, LEER), FM),
        antwort: x?.antwort != null ? f.antworten[x.antwort]?.n ?? "–" : "–",
        f,
        e: x,
      });
      pos = neu;
    });
  }

  async function teilenKlick() {
    const m = teilenMeldung(await teilenOderKopieren({ text: teilen }), "Kopiert ✓");
    if (m) setKopiert(m);
  }


  // ---------- Replay: ubrzano ponavljanje vožnje ----------
  type Schritt = { von: number; bis: number; idx: number; emoji: string };
  const schritte: Schritt[] = [];
  {
    let a = 0;
    fragen.forEach((_, k) => {
      const e = erg[k];
      const b = Math.min(L_km, a + (e?.km || 0));
      schritte.push({ von: a, bis: b, idx: k, emoji: fahrzeugById(e?.fahrzeug, R)?.emoji ?? "⚠️" });
      a = b;
    });
  }
  const gesamtMs = schritte.length * REPLAY_SCHRITT_MS;
  const [replayAn, setReplayAn] = useState(false);
  const [replayT, setReplayT] = useState(0);
  useEffect(() => {
    if (!replayAn) return;
    const t0 = performance.now();
    let raf = 0;
    const f = (t: number) => {
      // vrijeme okvira (rAF) može biti malo prije t0 → nikad negativno
      const d = Math.max(0, t - t0);
      setReplayT(d);
      if (d < gesamtMs + 900) raf = requestAnimationFrame(f);
      else setReplayAn(false);
    };
    raf = requestAnimationFrame(f);
    return () => cancelAnimationFrame(raf);
  }, [replayAn, gesamtMs]);
  useEffect(() => {
    if (!aktiv) setReplayAn(false); // drugi prikaz otvoren: Replay stop
  }, [aktiv]);

  let karteProps = {
    km: hinEnde?.radar ? 0 : hinEnde?.km ?? 0,
    strecken,
    zustand: { ...zustand, frueher: frueher.ids } as FelderZustand,
    hier: ST[hinEnde?.station ?? von].name,
    schild: `${prozText(tagProz)} erobert`,
    ich: undefined as string | undefined,
  };
  if (replayAn && schritte.length) {
    const k = Math.max(0, Math.min(schritte.length - 1, Math.floor(replayT / REPLAY_SCHRITT_MS)));
    const p = Math.max(0, Math.min(1, (replayT - k * REPLAY_SCHRITT_MS) / (REPLAY_SCHRITT_MS * 0.85)));
    const s = schritte[k];
    const km = s.von + (s.bis - s.von) * (1 - Math.pow(1 - p, 3));
    const w = wertung(hinFolge, km, FM);
    karteProps = {
      km,
      strecken: [{ pfad, segmente: segmenteAus(erg, 0, L_km, R, { idx: s.idx, pos: km }) }],
      zustand: { hin: w.ids, frueher: frueher.ids },
      hier: ortBei(pfad, klein, km),
      schild: `Replay · ${s.idx + 1}/${schritte.length}`,
      ich: s.emoji,
    };
  }
  const replayKnopf = (
    <button
      className={replayAn ? "k-replay an" : "k-replay"}
      onClick={() => {
        if (replayAn) return setReplayAn(false);
        setReplayT(0);
        setReplayAn(true);
        window.scrollTo({ top: 0, behavior: "smooth" });
      }}
    >
      {replayAn ? "⏹ Stopp" : "▶ Replay"}
    </button>
  );

  return (
    <main className="seite bilanz-seite">
      <SpielKopf nav={nav} tagNr={tagNr} />
      <KartenRahmen
        pfad={pfad}
        strecken={karteProps.strecken}
        zustand={karteProps.zustand}
        km={karteProps.km}
        klein={klein}
        // Test 24. 11. 2026 (odluka Kresimira): „Ganze Strecke“ = kadar oko trase dana (ne cijela Njemačka); na mobitelu karta
        // upola niža (bilanz-karte), da se rezultat i „Ergebnis teilen“ vide bez skrolanja
        kamera={replayAn ? "folgt" : kamera === "ganz" ? "dreieck" : kamera}
        setKamera={replayAn ? undefined : setKamera}
        hier={karteProps.hier}
        schild={karteProps.schild}
        ich={karteProps.ich}
        extra={schritte.length && !ruhig ? replayKnopf : null}
        klasse="bilanz-karte"
      />
      <section className="karte-text">
        <div className="ende-kopf">
          <span className="leise klein-caps">Tagesbilanz</span>
          <Countdown />
        </div>
        {/* Test 24. 11. 2026 (Kresimir): smjer lijevo, postotak desno u istom retku; ispod „618 / 750 km bis Magdeburg“
            (dosegnuto / duljina trase); polja sitno ispod (km² samo u detaljima, Sprint 27) */}
        {/* Test 24. 11. 2026 (Kresimir): lijevo „Schleswig → Goslar · 336 km“, „208 km bis Uelzen · vorläufig“ i polja;
            desno veliki postotak, okomito u sredini; reci gušće (ništa se ne dodiruje) */}
        <div className="ergebnis-schild es-grid">
          {(() => {
            const vorlaeufig = SERVER_AKTIV && !!props.start && !props.start.endgueltig && props.speicher !== "spass";
            const st = props.start?.start;
            const geaendert =
              SERVER_AKTIV && props.start?.endgueltig && st && hinEnde && props.speicher !== "spass" &&
              (Math.round(st.km ?? 0) !== Math.round(hinEnde.km) || Math.round(st.proz ?? 0) !== Math.round(hinEnde.proz));
            return (
              <div className="es-links" ref={esRef}>
                <span className="leise">
                  <BahnhofLink id={von} name={ST[von].name} /> → <BahnhofLink id={nach} name={ST[nach].name} /> · {kmText(L_km)}
                </span>
                {hinEnde?.radar ? (
                  <span>📸 Geblitzt – mehr als {kmText(R.radar_ab_km * faktor)} geht ehrlich kaum.</span>
                ) : (
                  <span>
                    {kmText(hinEnde?.km ?? 0)} bis <BahnhofLink id={hinEnde?.station ?? von} name={ST[hinEnde?.station ?? von].name} />
                    {hinEnde?.station === nach ? " – Ziel erreicht!" : ""}
                    {vorlaeufig && (
                      <span className="leise" title="Endgültig nach Mitternacht">
                        {" "}
                        · vorläufig
                      </span>
                    )}
                  </span>
                )}
                <span className="leise klein">
                  {tagFelder.length} {tagFelder.length === 1 ? "Feld" : "Felder"} erobert
                </span>
                {/* nakon ponoćnog preračuna: oba stanja */}
                {geaendert && st && hinEnde ? (
                  <span className="leise klein">
                    Bei Ankunft {kmText(st.km ?? 0)} · {prozText(st.proz ?? 0)} → endgültig {kmText(hinEnde.km)} · {prozText(hinEnde.proz)}
                  </span>
                ) : null}
              </div>
            );
          })()}
          <strong className="es-proz">{prozText(tagProz)}</strong>
        </div>
        {hinweis}
        {/* Sprint 28 (C3/C4, odluke Kresimira 24. 11. 2026): rezultat → Teilen → tri sljedeća koraka → Bahnpunkte, usporedba → Fahrtenbuch → ostalo */}
        <div className="zeile">
          <button className="knopf haupt gross" onClick={teilenKlick}>
            {kopiert ?? "📤 Ergebnis teilen"}
          </button>
        </div>
        <NochLust />
        {/* Sprint 20: Bahnpunkte službene vožnje dana i novi Erfolge */}
        {/* Sprint 25 (C1/C2/M2): dok server ne potvrdi vožnju, ništa; nakon potvrde novo učitavanje (key) */}
        {props.speicher !== "sendet" && props.speicher !== "pruefe" && (
          <>
            <FahrtPunkte key={`bp|${props.speicher}`} spiel={SPIEL_ID} datum={datumFuerTag(tagNr)} />
            <Vergleich key={`vg|${props.speicher}`} datum={datumFuerTag(tagNr)} hin={hinEnde} rueck={null} />
          </>
        )}
        {/* Sprint 25 (M3): samo gost vidi gumb „Fahrten sichern“; prijavljeni ništa */}
        <KontoBox kompakt />
        <details className="strecke-heute">
          <summary>Entdecke deine heutige Strecke</summary>
          <p>
            Tagesdreieck:{" "}
            <b>
              <BahnhofListe ids={tag.stationen} name={(x) => ST[x].name} trenner=" · " />
            </b>
          </p>
          <ul>
            {[0, 1, 2].flatMap((x) =>
              [0, 1, 2]
                .filter((y) => y > x)
                .map((y) => {
                  const [a, b] = [tag.stationen[x], tag.stationen[y]];
                  const t = tag.trassen[`${a}>${b}`];
                  const deine = (a === von && b === nach) || (a === nach && b === von);
                  return (
                    <li key={a + b}>
                      {ST[a].name} – {ST[b].name}: {kmText(t?.km ?? 0)}
                      {t?.ueber.length ? (
                        <>
                          {" über "}
                          <BahnhofListe ids={t.ueber} name={(u) => ST[u].name} trenner=", " />
                        </>
                      ) : null}
                      {deine ? " · deine Strecke" : ""}
                    </li>
                  );
                })
            )}
          </ul>
          <p>
            Durchfahren:{" "}
            <BahnhofListe
              ids={pfad.filter((p) => p.km <= (hinEnde?.radar ? 0 : hinEnde?.km ?? 0) + 0.01).map((p) => p.id)}
              name={(id) => ST[id]?.name ?? id}
              trenner=" → "
            />
          </p>
          <p className="leise klein">
            Alle Fahrten ab Mitternacht unter <a href={reisenUrl()}>Reisen</a>.
          </p>
        </details>

        {/* Test 24. 11. 2026 (zahtjev Kresimira): Fahrtenbuch se može zatvoriti i otvoriti – zadano otvoreno */}
        {/* Test 24. 11. 2026 (Kresimir): isti izgled kao „Entdecke deine heutige Strecke“ */}
        <details className="strecke-heute fb-buch" open>
        <summary>Fahrtenbuch</summary>
        {/* Sprint 25 (zahtjev Kresimira 24. 11. 2026): vidljivo gdje se nepriznati odgovor može poslati na provjeru – po pitanju samo jedan */}
        {(() => {
          const n = props.kandidat ? buch.filter((z) => kannPruefen(z.e)).length : 0;
          return n ? (
            <p className="kandidat-hinweis">
              ✋ Bei {n} {n === 1 ? "Frage" : "Fragen"} kannst du bis Mitternacht je <b>eine</b> Antwort prüfen lassen.
            </p>
          ) : null;
        })()}
        <p className="leise klein">
          {fragen.some((f) => f.nur_eigene)
            ? "Tippe auf einen Halt. Alle Antworten ab Mitternacht."
            : "Tippe auf einen Halt."}
        </p>
        <ol className="fahrtenbuch">
          <li className="fb-start">
            <span className="fb-emoji">🚉</span>
            <span className="fb-ort">
              <BahnhofLink id={von} name={ST[von].name} />
            </span>
            <span className="fb-km" />
            <span className="fb-info">Abfahrt · Startfeld zählt</span>
          </li>
          {buch.map((z, k) => (
            <li key={k} className="fb-frage">
              <details>
                <summary>
                  <span className="fb-emoji" title={z.fahrzeug}>
                    {z.emoji}
                  </span>
                  {/* Sprint 28 (J1): redak = vozilo · odgovor · km; ispod sitno mjesto i pitanje u jednom redu */}
                  <span className="fb-ort fb-antwort">
                    {z.antwort}
                    {z.e?.pruefung?.some((p) => p.status === "offen") ? <span title="Antwort wird geprüft"> · ⏳</span> : null}
                    {props.kandidat && kannPruefen(z.e) ? <span className="kandidat-marke"> · ✋ prüfen</span> : null}
                    {z.e?.antwort != null && <SponsorFuer spiel={SPIEL_ID} fahrzeug={z.fzId} datum={fahrtDatum} kurz />}
                  </span>
                  <span className="fb-km" title="erreicht / höchstens möglich">
                    {/* pitanje s odgovorima tek od ponoći (nur_eigene): najveći broj još nije poznat – samo km */}
                    {z.km ? `+${Math.round(z.km)}` : "0"}
                    {z.max > 0 ? ` / ${Math.round(z.max)}` : ""} km
                    {/* Test 24. 11. 2026: km pri dolasku, kad ih je preračun promijenio */}
                    {z.e?.km_start != null && <small>vorher +{Math.round(z.e.km_start)}</small>}
                  </span>
                  <span className="fb-info fb-eine-zeile">
                    {z.ort} · {z.f.frage}
                  </span>
                </summary>
                <AntwortListe
                  f={z.f}
                  e={z.e}
                  faktor={faktor}
                  einreichen={props.kandidat ? (nr) => props.kandidat!("hin", z.nr, nr) : undefined}
                />
              </details>
            </li>
          ))}
        </ol>
        </details>
        <p className="gesamt-de">
          Deine Karte: <b>{gesamt.n}</b> von {D.felder.length} Feldern · <b>{gesamt.proz.toLocaleString("de-DE", { maximumFractionDigits: 1 })} %</b>{" "}
          {REGIO ? `der Region ${D.spiel?.kurz ?? ""}` : "Deutschlands"} erobert ({frueher.tage} {frueher.tage === 1 ? "Tag" : "Tage"})
        </p>

        <SponsorFrei d={sponsoren} fahrzeuge={buch.filter((z) => z.e?.antwort != null).map((z) => z.fzId)} datum={fahrtDatum} />

        {!SERVER_AKTIV && abgelehnt.length > 0 && (
          <button
            className="knopf"
            onClick={async () => {
              try {
                await navigator.clipboard.writeText(`Wie weit? Tag ${tagNr} – abgelehnt\n${abgelehnt.join("\n")}`);
                setAbgKopiert(true);
              } catch {}
            }}
          >
            {abgKopiert ? "Kopiert ✓ – bitte an uns schicken" : `Abgelehnte Antworten kopieren (${abgelehnt.length})`}
          </button>
        )}

        {TESTMODUS && <TestTag tagNr={tagNr} wechsleTag={wechsleTag} zuruecksetzen={nochmal} />}
      </section>
      <Fuss />
    </main>
  );
}
