"use client";
// Sprint 12 – sitni dijelovi igre dana (iz starog Spiel.tsx): zaglavlje igre, karta s natpisom, legenda, brojač pitanja,
// odbrojavanje do sutra, stanje spremanja, tekst pitanja.
import { useEffect, useLayoutEffect, useRef, useState } from "react";
import Karte, { type FelderZustand, type Kamera, type Strecke } from "../Karte";
import ThemeSchalter from "../ThemeSchalter";
import KlangSchalter from "../KlangSchalter";
import { HilfeKnopf, KontoKnopf } from "../Konto";
import { Marke } from "../Teile";
import LigaWahl from "../LigaWahl";
import type { Ergebnis, PfadPunkt, Regeln } from "@/lib/typen";
import { fahrzeugById, kleinAufPfad, ortNahe } from "@/lib/netz";
import { D, SPIEL_ID } from "@/lib/spieldaten";
import { SponsorFrei, SponsorMarke } from "../Sponsor";
import { sponsorAm, useSponsoren } from "@/lib/sponsoren";
import type { Speicher } from "./allgemein";

// zaglavlje igre dana: marka, navigacija, liga, Tag, (km uživo), pomoć, račun, tema.
// liga = false usred vožnje (pitanja): promjena lige bi prekinula vožnju, a na mobitelu nema mjesta.
export function SpielKopf({ nav, tagNr, extra, liga = true }: { nav: React.ReactNode; tagNr: number; extra?: React.ReactNode; liga?: boolean }) {
  return (
    <header className="kopf">
      <Marke />
      {nav}
      <div className="kopf-info">
        {liga && <LigaWahl />}
        <span className="kopf-tag">Tag {tagNr}</span>
        {extra}
        <HilfeKnopf />
        <KontoKnopf />
        <KlangSchalter />
        <ThemeSchalter />
      </div>
    </header>
  );
}

export function KartenRahmen(props: {
  pfad: PfadPunkt[];
  strecken: Strecke[];
  zustand: FelderZustand;
  km: number;
  klein: ReturnType<typeof kleinAufPfad>;
  kamera: Kamera;
  setKamera?: (k: Kamera) => void;
  hier: string;
  schild: string;
  reichweite?: { faktor: number; ziel: number } | null;
  ich?: string;
  extra?: React.ReactNode; // npr. gumb Replay preko karte
}) {
  const { pfad, strecken, zustand, km, klein, kamera, setKamera, hier, schild, reichweite, ich, extra } = props;
  return (
    <div className="karte-rahmen">
      <Karte netz={D.netz} felder={D.felder} zustand={zustand} pfad={pfad} km={km} strecken={strecken} klein={klein} kamera={kamera} ich={ich} />
      {extra}
      <div className="k-ortsschild">
        <b>{hier}</b>
        <span>{schild}</span>
      </div>
      {reichweite && (
        <div className="k-wegweiser">
          <small>Mit der nächsten Antwort</small>
          {[...D.regeln.fahrzeuge, D.regeln.jackpot].reverse().map((f) => {
            const plus = f.km * reichweite.faktor;
            const ziel = Math.min(reichweite.ziel, km + plus);
            return (
              <div key={f.id}>
                <span>
                  {f.emoji} {ortNahe(pfad, klein, ziel)}
                </span>
                <b>{Math.round(plus)}</b>
              </div>
            );
          })}
        </div>
      )}
      {setKamera && (
        <div className="k-kamera">
          <button className={kamera === "folgt" ? "an" : ""} onClick={() => setKamera("folgt")}>
            Kamera folgt
          </button>
          <button className={kamera === "ganz" ? "an" : ""} onClick={() => setKamera("ganz")}>
            Ganze Strecke
          </button>
        </div>
      )}
    </div>
  );
}

export function StadtKarte({ id, name }: { id: string; name: string }) {
  const t = D.texte[id];
  return (
    <div className="stadt">
      <h3>
        {t?.gruss && <span className="gruss">{t.gruss}</span>} {name}
      </h3>
      {t?.text && <p>{t.text}</p>}
    </div>
  );
}

// Sprint 23: s datumom se uz vozilo prikazuje sponzor toga dana; ispod legende „Dein Logo hier?“ za slobodna mjesta
export function Legende({ R, faktor, datum }: { R: Regeln; faktor: number; datum?: string }) {
  const sp = useSponsoren(datum ? SPIEL_ID : null);
  const alle = [...R.fahrzeuge, R.jackpot];
  return (
    <>
    <div className="legende">
      {alle.map((f) => {
        const b = datum ? sponsorAm(sp, f.id, datum) : null;
        return (
          <div key={f.id} className="leg-item">
            <span className="leg-emoji" style={{ borderColor: f.farbe }}>
              {f.emoji}
            </span>
            <span className="leg-name">{f.name}</span>
            <span className="leg-km">+{Math.round(f.km * faktor)}</span>
            {b && <SponsorMarke b={b} kurz />}
          </div>
        );
      })}
      <div className="leg-pfeil">
        <span>häufige Antwort</span>
        <span>seltene Antwort →</span>
      </div>
    </div>
    {datum && <SponsorFrei d={sp} fahrzeuge={alle.map((f) => f.id)} datum={datum} />}
    </>
  );
}

// broj pitanja i točke napretka (vozilo po odgovoru)
export function FragenZaehler({ i, n, erg, fertig }: { i: number; n: number; erg: Ergebnis[]; fertig?: boolean }) {
  const R = D.regeln;
  return (
    <div className="zaehler">
      <span className="zaehler-nr">
        Frage <b>{i + 1}</b>/{n}
      </span>
      <span className="zaehler-punkte" aria-hidden>
        {Array.from({ length: n }, (_, k) => {
          const f = k < i || (fertig && k === i) ? fahrzeugById(erg[k]?.fahrzeug, R) : null;
          const cls = k < i || (fertig && k === i) ? "erledigt" : k === i ? "jetzt" : "";
          return <span key={k} className={cls} style={f ? { background: f.farbe, borderColor: f.farbe } : undefined} />;
        })}
      </span>
    </div>
  );
}

export function Countdown() {
  const [jetzt, setJetzt] = useState(() => Date.now());
  useEffect(() => {
    const t = setInterval(() => setJetzt(Date.now()), 30000);
    return () => clearInterval(t);
  }, []);
  const morgen = new Date(jetzt);
  morgen.setHours(24, 0, 0, 0);
  const min = Math.max(0, Math.round((morgen.getTime() - jetzt) / 60000));
  return (
    <span className="countdown">
      Neue Fahrkarten in {Math.floor(min / 60)} h {min % 60} min
    </span>
  );
}

// stanje spremanja službene vožnje (Supabase način, Sprint 02c)
export function SpeicherHinweis({
  s,
  meldung,
  wiederholen,
  stand,
  nb,
  nbOk,
}: {
  s: Speicher;
  meldung: string | null;
  wiederholen?: () => void;
  stand?: number | null;
  nb?: boolean;
  nbOk?: () => void;
}) {
  const text: Partial<Record<Speicher, string>> = {
    pruefe: "☁️ Verbinde mit dem Server …",
    sendet: "☁️ Wird gespeichert …",
    offiziell: "✅ Offizielle Fahrt gespeichert",
    anderes: "ℹ️ Deine offizielle Fahrt wurde bereits auf einem anderen Gerät abgeschlossen.",
    spass: "🎈 Nur zum Spaß – diese Runde zählt nicht.",
    offline: "⚠️ Keine Verbindung zum Server.",
    fehler: "⚠️ Nicht gespeichert.",
  };
  if (!text[s]) return null;
  const art = s === "offiziell" ? "ok" : s === "fehler" || s === "offline" ? "fehler" : s === "spass" || s === "anderes" ? "spass" : "";
  const zeit = stand && (s === "offiziell" || s === "anderes") ? new Date(stand).toLocaleTimeString("de-DE", { hour: "2-digit", minute: "2-digit" }) : null;
  return (
    <>
      {nb && nbOk && (
        <div className="speicher-hinweis ok">
          <span>🔄 Deine Fahrt wurde nachberechnet – wir haben deine Antworten geprüft. Details im Fahrtenbuch.</span>
          <button className="knopf" onClick={nbOk}>
            OK
          </button>
        </div>
      )}
      <div className={`speicher-hinweis ${art}`}>
        <span>
          {text[s]}
          {zeit ? ` · Stand: ${zeit}` : ""}
          {meldung && (s === "fehler" || s === "offline") ? ` ${meldung}` : ""}
        </span>
        {wiederholen && (
          <button className="knopf" onClick={wiederholen}>
            Erneut senden
          </button>
        )}
      </div>
    </>
  );
}

// Tekst pitanja u polju stalne visine (zahtjev Kresimira 20. 11. 2026): dugačka pitanja se smanjuju dok ne stanu,
// pa se raspored ekrana ne pomiče od pitanja do pitanja. Od 1,35 rem (kao h2) do najmanje 13 px.
export function FrageText({ text }: { text: string }) {
  const ref = useRef<HTMLHeadingElement>(null);
  useLayoutEffect(() => {
    const el = ref.current;
    if (!el) return;
    const passen = () => {
      const max = parseFloat(getComputedStyle(document.documentElement).fontSize || "16") * 1.35;
      let px = Math.round(max);
      el.style.fontSize = `${px}px`;
      while (el.scrollHeight > el.clientHeight + 1 && px > 13) {
        px -= 1;
        el.style.fontSize = `${px}px`;
      }
    };
    passen();
    window.addEventListener("resize", passen);
    return () => window.removeEventListener("resize", passen);
  }, [text]);
  return (
    <h2 ref={ref} className="frage-text">
      {text}
    </h2>
  );
}
