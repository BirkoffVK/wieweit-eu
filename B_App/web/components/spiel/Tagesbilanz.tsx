"use client";
// Sprint 12 – kraj dana (iz starog Spiel.tsx): rezultat, Replay, usporedba, Fahrtenbuch dana s odgovorima, dijeljenje.
// Samo Hinfahrt (odluka Kresimira 20. 11. 2026).
import { useEffect, useState } from "react";
import type { FelderZustand, Kamera, Strecke } from "../Karte";
import Vergleich from "../Vergleich";
import { KontoBox } from "../Konto";
import { Fuss, TestTag } from "../Teile";
import { reisenUrl } from "../Navi";
import type { Ergebnis, Frage, Modus, PfadPunkt, Tag } from "@/lib/typen";
import { anteilDeutschland, flaeche, wertung, type Eintritt } from "@/lib/felder";
import { fahrzeugById, kleinAufPfad, ortBei } from "@/lib/netz";
import type { Ende } from "@/lib/fahrt";
import { ergebnisseLaden } from "@/lib/speicher";
import { SERVER_AKTIV, datumFuerTag } from "@/lib/server";
import { D, DE_KM2, FM, REGIO, ST, km2Text, kmText, prozText } from "@/lib/spieldaten";
import { ligaName, L } from "@/lib/liga";
import { LEER, REPLAY_SCHRITT_MS, TESTMODUS, hinFragen, neueFelder, segmenteAus } from "./allgemein";
import { Countdown, KartenRahmen, SpielKopf } from "./Teile";
import { AntwortListe } from "./Antworten";
import { BahnhofLink, BahnhofListe } from "../BahnhofLink";
import { FahrtPunkte } from "../Erfolge";
import { SPIEL_ID } from "@/lib/spieldaten";
import { SponsorFrei, SponsorFuer } from "../Sponsor";
import { useSponsoren } from "@/lib/sponsoren";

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
  kandidat?: (richtung: Modus, position: number, nr: number) => Promise<void>; // 04a
}) {
  const { tagNr, tag, von, nach, pfad, hinFolge, erg, hinEnde, strecken, zustand, klein, nochmal, wechsleTag, nav, aktiv, hinweis } = props;
  const R = D.regeln;
  const [kamera, setKamera] = useState<Kamera>("ganz");
  const [kopiert, setKopiert] = useState(false);
  const [abgKopiert, setAbgKopiert] = useState(false);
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
  const tagKm2 = hinEnde?.km2 ?? 0;
  const tagMoeglich = hinEnde?.moeglich ?? 0;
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
    `🗺️ ${prozText(tagProz)} · ${km2Text(tagKm2)} erobert`,
    "wieweit.com",
  ].join("\n");
  const abgelehnt = fragen
    .map((f, k) => ({ f, v: erg[k]?.versuche ?? [] }))
    .filter((x) => x.v.length)
    .map((x) => `${x.f.code ?? x.f.id} (${x.f.frage}): ${x.v.map((v) => v.text).join(", ")}`);

  // Fahrtenbuch: nakon svakog odgovora mjesto do kojeg se stiglo, vozilo, km i nova polja (km²)
  type Zeile = { nr: number; emoji: string; fahrzeug: string; fzId: string | null; ort: string; km: number; km2: number | null; antwort: string; f: Frage; e: Ergebnis | undefined };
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
        km2: radar ? null : flaeche(neueFelder(hinFolge, pos, neu, LEER), FM),
        antwort: x?.antwort != null ? f.antworten[x.antwort]?.n ?? "–" : "–",
        f,
        e: x,
      });
      pos = neu;
    });
  }

  async function teilenKlick() {
    try {
      if (navigator.share) await navigator.share({ text: teilen });
      else {
        await navigator.clipboard.writeText(teilen);
        setKopiert(true);
      }
    } catch {}
  }

  const startKm2 = FM[hinFolge[0]?.id]?.a ?? 0;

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
    schild: `${km2Text(tagKm2)} erobert`,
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
      schild: `Replay · ${s.idx + 1}/${schritte.length} · ${km2Text(w.km2)}`,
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
    <main className="seite">
      <SpielKopf nav={nav} tagNr={tagNr} />
      <KartenRahmen
        pfad={pfad}
        strecken={karteProps.strecken}
        zustand={karteProps.zustand}
        km={karteProps.km}
        klein={klein}
        kamera={replayAn ? "folgt" : kamera}
        setKamera={replayAn ? undefined : setKamera}
        hier={karteProps.hier}
        schild={karteProps.schild}
        ich={karteProps.ich}
        extra={schritte.length ? replayKnopf : null}
      />
      <section className="karte-text">
        <div className="ende-kopf">
          <span className="leise klein-caps">Tagesbilanz</span>
          <Countdown />
        </div>
        <div className="ergebnis-schild">
          <span className="leise">
            <BahnhofLink id={von} name={ST[von].name} /> → <BahnhofLink id={nach} name={ST[nach].name} />
          </span>
          <strong>{prozText(tagProz)}</strong>
          <span>
            <b>{km2Text(tagKm2)}</b> von {km2Text(tagMoeglich)} erobert · {tagFelder.length} {tagFelder.length === 1 ? "Feld" : "Felder"}
          </span>
          {hinEnde?.radar ? (
            <span>📸 Geblitzt – mehr als {kmText(R.radar_ab_km * faktor)} geht ehrlich kaum.</span>
          ) : (
            <span>
              {kmText(hinEnde?.km ?? 0)} bis <BahnhofLink id={hinEnde?.station ?? von} name={ST[hinEnde?.station ?? von].name} />
              {hinEnde?.station === nach ? " – Ziel erreicht!" : ""}
            </span>
          )}
        </div>
        {hinweis}
        {/* Sprint 20: Bahnpunkte službene vožnje dana i novi Erfolge */}
        <FahrtPunkte spiel={SPIEL_ID} datum={datumFuerTag(tagNr)} />
        <Vergleich datum={datumFuerTag(tagNr)} hin={hinEnde} rueck={null} />
        <KontoBox kompakt />
        <p className="gesamt-de">
          Deine Karte: <b>{gesamt.n}</b> von {D.felder.length} Feldern · <b>{gesamt.proz.toLocaleString("de-DE", { maximumFractionDigits: 1 })} %</b>{" "}
          {REGIO ? `der Region ${D.spiel?.kurz ?? ""}` : "Deutschlands"} erobert ({frueher.tage} {frueher.tage === 1 ? "Tag" : "Tage"})
        </p>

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
            Alle Fahrten des Tages gibt es nach Mitternacht unter <a href={reisenUrl()}>Reisen</a>.
          </p>
        </details>

        <h3 className="abstand">Fahrtenbuch</h3>
        <p className="leise klein">
          {fragen.some((f) => f.nur_eigene)
            ? "Tippe auf einen Halt für die Frage und deine Antwort. Alle gültigen Antworten siehst du nach Mitternacht."
            : "Tippe auf einen Halt für die Frage und alle gültigen Antworten mit ihren Kilometern."}
        </p>
        <ol className="fahrtenbuch">
          <li className="fb-start">
            <span className="fb-emoji">🚉</span>
            <span className="fb-ort">
              <BahnhofLink id={von} name={ST[von].name} />
            </span>
            <span className="fb-km">{!hinEnde?.radar && startKm2 ? <small>+{km2Text(startKm2)}</small> : null}</span>
            <span className="fb-info">Abfahrt · Startfeld zählt</span>
          </li>
          {buch.map((z, k) => (
            <li key={k} className="fb-frage">
              <details>
                <summary>
                  <span className="fb-emoji" title={z.fahrzeug}>
                    {z.emoji}
                  </span>
                  <span className="fb-ort">{z.ort}</span>
                  <span className="fb-km">
                    {z.km ? `+${Math.round(z.km)} km` : "0 km"}
                    {z.km2 ? <small>+{km2Text(z.km2)}</small> : null}
                  </span>
                  <span className="fb-info">
                    {z.nr} · {z.fahrzeug} · <b>{z.antwort}</b>
                    {z.e?.pruefung?.some((p) => p.status === "offen") ? <span title="Antwort wird geprüft"> · ⏳</span> : null}
                    {z.e?.antwort != null && <SponsorFuer spiel={SPIEL_ID} fahrzeug={z.fzId} datum={fahrtDatum} kurz />}
                  </span>
                  <span className="fb-frage-text">{z.f.frage}</span>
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
        <SponsorFrei d={sponsoren} fahrzeuge={buch.filter((z) => z.e?.antwort != null).map((z) => z.fzId)} datum={fahrtDatum} />

        <pre className="teilen">{teilen}</pre>
        <div className="zeile">
          <button className="knopf haupt" onClick={teilenKlick}>
            {kopiert ? "Kopiert ✓" : "Ergebnis teilen"}
          </button>
        </div>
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

        <p className="leise klein">Heute ist deine Fahrt vorbei – morgen gibt es neue Fahrkarten und neue Fragen.</p>
        {TESTMODUS && <TestTag tagNr={tagNr} wechsleTag={wechsleTag} zuruecksetzen={nochmal} />}
      </section>
      <Fuss />
    </main>
  );
}
