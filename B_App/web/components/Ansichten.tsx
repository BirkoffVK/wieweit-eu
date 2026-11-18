"use client";
// Prikazi iz navigacije osim igre dana: Karte, Statistik, Stammtisch, Mehr.
// Podaci dolaze iz spremljenih rezultata u pregledniku (lib/speicher.ts); kasnije iz profila na serveru.
import { useEffect, useState } from "react";
import karte from "@/data/karte_de.json";
import Karte from "./Karte";
import ThemeSchalter from "./ThemeSchalter";
import { Fuss, Kopf, TestTag } from "./Teile";
import { anteilDeutschland } from "@/lib/felder";
import { D, DE_KM2, FM, ST, km2Text, prozText } from "@/lib/spieldaten";
import { ergebnisseLaden, type TagesErgebnis } from "@/lib/speicher";
import { SERVER_AKTIV } from "@/lib/server";
import { ANSICHT_EVENT } from "./Konto";

function useErgebnisse(): TagesErgebnis[] {
  const [liste, setListe] = useState<TagesErgebnis[]>([]);
  useEffect(() => {
    setListe(Object.values(ergebnisseLaden()).sort((a, b) => b.datum.localeCompare(a.datum) || b.tag - a.tag));
  }, []);
  return liste;
}

const datumText = (iso: string) => {
  const [y, m, d] = iso.split("-");
  return `${d}.${m}.${y}`;
};

// ---------- Karte: osvojena polja kroz sve dane ----------
export function KarteAnsicht({ nav }: { nav: React.ReactNode }) {
  const liste = useErgebnisse();
  const ids = new Set(liste.flatMap((e) => e.felder));
  const g = anteilDeutschland(ids, FM, DE_KM2);
  const laender = karte.laender
    .map((l) => {
      const felder = D.felder.filter((f) => f.bl === l.iso);
      const erobert = felder.filter((f) => ids.has(f.id));
      return { name: l.name, n: felder.length, e: erobert.length };
    })
    .filter((x) => x.n > 0)
    .sort((a, b) => b.e / b.n - a.e / a.n || a.name.localeCompare(b.name));
  return (
    <main className="seite">
      <Kopf nav={nav} />
      <div className="karte-rahmen">
        <Karte netz={D.netz} felder={D.felder} zustand={{ hin: ids }} pfad={null} kamera="ganz" />
      </div>
      <section className="karte-text">
        <div className="ergebnis-schild">
          <span className="leise">Deine Karte</span>
          <strong>{g.proz.toLocaleString("de-DE", { maximumFractionDigits: 1 })} %</strong>
          <span>
            {g.n} von {D.felder.length} Feldern · {km2Text(g.km2)} von {km2Text(DE_KM2)}
          </span>
          <span className="leise">
            {liste.length} {liste.length === 1 ? "Tag" : "Tage"} gespielt
          </span>
        </div>
        {!liste.length && <p className="leise">Noch keine Fahrt gespeichert – jedes Feld, das du erreichst, färbt sich hier ein.</p>}
        <h3 className="abstand">Nach Bundesland</h3>
        <ul className="land-liste">
          {laender.map((l) => (
            <li key={l.name}>
              <span className="land-name">{l.name}</span>
              <span className="land-balken" aria-hidden>
                <span style={{ width: `${(100 * l.e) / l.n}%` }} />
              </span>
              <span className="land-zahl">
                {l.e}/{l.n}
              </span>
            </li>
          ))}
        </ul>
        <p className="leise klein">Ein Feld zählt zu dem Bundesland, in dem der größte Teil seiner Fläche liegt.</p>
      </section>
      <Fuss />
    </main>
  );
}

// ---------- Statistik: povijest dana ----------
function streak(liste: TagesErgebnis[]): number {
  const tage = new Set(liste.map((e) => e.datum));
  const key = (d: Date) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const d = new Date();
  if (!tage.has(key(d))) d.setDate(d.getDate() - 1);
  let n = 0;
  while (tage.has(key(d))) {
    n++;
    d.setDate(d.getDate() - 1);
  }
  return n;
}

export function StatistikAnsicht({ nav }: { nav: React.ReactNode }) {
  const liste = useErgebnisse();
  const n = liste.length;
  const schnitt = n ? liste.reduce((s, e) => s + e.proz, 0) / n : 0;
  const best = n ? Math.max(...liste.map((e) => e.proz)) : 0;
  const meister = liste.filter((e) => e.rueck?.meister).length;
  const km2 = liste.reduce((s, e) => s + e.km2, 0);
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h2 className="ansicht-titel">Statistik</h2>
        <div className="stat-kacheln">
          <div>
            <b>{n}</b>
            <span>Tage</span>
          </div>
          <div>
            <b>{streak(liste)}</b>
            <span>Serie</span>
          </div>
          <div>
            <b>{prozText(schnitt)}</b>
            <span>Ø pro Tag</span>
          </div>
          <div>
            <b>{prozText(best)}</b>
            <span>Bester Tag</span>
          </div>
          <div>
            <b>{meister}</b>
            <span>🏅 Meister</span>
          </div>
          <div>
            <b>{Math.round(km2 / 1000).toLocaleString("de-DE")}k</b>
            <span>km² gesamt</span>
          </div>
        </div>
        <h3 className="abstand">Deine Fahrten</h3>
        {!n && <p className="leise">Noch keine Fahrt gespeichert.</p>}
        <ol className="tage-liste">
          {liste.map((e) => (
            <li key={`${e.tag}-${e.datum}`}>
              <span className="tl-datum">
                {datumText(e.datum)} · Tag {e.tag}
              </span>
              <span className="tl-strecke">
                {ST[e.von]?.name ?? e.von} ⇄ {ST[e.nach]?.name ?? e.nach}
                {e.rueck?.meister ? " 🏅" : ""}
              </span>
              <span className="tl-wert">
                <b>{prozText(e.proz)}</b> · {km2Text(e.km2)}
              </span>
              <span className="tl-info">
                Hin {e.hin.radar ? "📸" : prozText(e.hin.proz)}
                {e.rueck ? ` · Rück ${e.rueck.radar ? "📸" : prozText(e.rueck.proz)}` : " · Rückfahrt offen"}
              </span>
            </li>
          ))}
        </ol>
      </section>
      <Fuss />
    </main>
  );
}

// ---------- Stammtisch: lige (s backendom) ----------
export function StammtischAnsicht({ nav }: { nav: React.ReactNode }) {
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h2 className="ansicht-titel">🍻 Stammtisch</h2>
        <p>
          <b>Bald:</b> eigene Ligen mit Familie, Freunden und Kollegen – Wochen- und Monatstabelle, wer am meisten erobert hat, und das Replay
          eurer Fahrten auf einer Karte.
        </p>
        <p className="leise">Kommt zusammen mit der Anmeldung. Spielen geht weiterhin ohne Konto.</p>
      </section>
      <Fuss />
    </main>
  );
}

// ---------- Mehr: pravila, tema, promjene, test ----------
const AENDERUNGEN: { datum: string; text: string }[] = [
  { datum: "18.11.2026", text: "Fahrgast (👤 oben): Name im Spiel, Heimat, deine Bilanz, Daten herunterladen oder löschen." },
  { datum: "17.11.2026", text: "Test: Anmeldung mit E-Mail und Code (ohne Passwort) – deine Fahrten auf allen Geräten." },
  { datum: "17.11.2026", text: "Tagesbilanz: Fahrtenbuch und Antworten in einer Liste – tippe auf einen Halt für alle gültigen Antworten." },
  { datum: "17.11.2026", text: "Test mit Server: Antworten werden auf dem Server geprüft, die erste Fahrt des Tages wird offiziell gespeichert, weitere Runden nur zum Spaß." },
  { datum: "17.11.2026", text: "Radar schon ab 110 % der Strecke (ein, zwei Raketen sind okay). Reisebericht entfernt." },
  { datum: "17.11.2026", text: "Tagesdreieck: drei Bahnhöfe pro Tag – Start wählen, dann eines der zwei Ziele. Über 50 neue Kategorien." },
  { datum: "17.11.2026", text: "Navigation, Karte und Statistik; auf großen Bildschirmen Karte links, Fragen rechts." },
  { datum: "17.11.2026", text: "Felder (Tarifzonen) und Flächenwertung in km² und %; Startfeld zählt; Rückfahrt auf anderem Weg, 4 Stunden später (spätestens 23:30)." },
  { datum: "16.11.2026", text: "Prototyp „Bahn-Netz“: Fahrkarte, Hin- und Rückfahrt, Fahrtenbuch." },
];

export function MehrAnsicht({ nav, tagNr, wechsleTag }: { nav: React.ReactNode; tagNr: number; wechsleTag: (n: number) => void }) {
  const R = D.regeln;
  const sperre = Number.isFinite(R.rueckfahrt_sperre_h) ? R.rueckfahrt_sperre_h : 4;
  const spaet = R.rueckfahrt_spaetestens ?? "23:30";
  const [loeschen, setLoeschen] = useState(false);
  function allesLoeschen() {
    try {
      for (const k of Object.keys(localStorage)) if (k.startsWith("wieweit:de:")) localStorage.removeItem(k);
    } catch {}
    window.location.reload(); // i igra dana kreće ispočetka
  }
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h2 className="ansicht-titel">Mehr</h2>

        {SERVER_AKTIV && (
          <>
            <h3>Fahrgast</h3>
            <p className="leise">Name im Spiel, Heimat, deine Bilanz, Anmeldung mit E-Mail und deine Daten.</p>
            <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "fahrgast" }))}>
              👤 Zu deinen Fahrgast-Daten
            </button>
          </>
        )}

        <h3>Regeln</h3>
        <ul className="regeln">
          <li>Jeden Tag ein Tagesdreieck aus drei Bahnhöfen: Du wählst deinen Start und eines der beiden anderen als Ziel.</li>
          <li>
            Hinfahrt: 8 Fragen, pro Frage {R.zeit_pro_frage_s} Sekunden (davor {R.lesezeit_s} zum Lesen). Je seltener deine Antwort, desto schneller das
            Fahrzeug.
          </li>
          <li>Die Karte ist in Felder geteilt. Dein Startfeld zählt sofort, jedes weitere, sobald dein Zug hineinfährt.</li>
          <li>Gewertet wird die eroberte Fläche in km² und in Prozent der Fläche, die auf deiner Strecke möglich war.</li>
          <li>
            Rückfahrt: {sperre} Stunden nach der Hinfahrt (abends nur 1 Stunde), Start bis spätestens {spaet} Uhr – 8 neue Fragen auf einem anderen
            Weg zurück. Wer zurück ins
            Startfeld kommt, wird Streckenmeister 🏅 und das Startfeld zählt doppelt.
          </li>
          <li>Zwei Antworten pro Frage sind Raketen 🚀. Wer zu viel schafft, wird geblitzt 📸.</li>
        </ul>

        <h3 className="abstand">Darstellung</h3>
        <div className="zeile mehr-zeile">
          <span>Helles / dunkles Design</span>
          <ThemeSchalter />
        </div>

        <h3 className="abstand">Fahrplanänderungen</h3>
        <ul className="aenderungen">
          {AENDERUNGEN.map((a, k) => (
            <li key={k}>
              <span className="leise">{a.datum}</span> {a.text}
            </li>
          ))}
        </ul>

        <h3 className="abstand">Test (Prototyp)</h3>
        <TestTag tagNr={tagNr} wechsleTag={wechsleTag} />
        {!loeschen ? (
          <button className="knopf" onClick={() => setLoeschen(true)}>
            Alle gespeicherten Fahrten löschen
          </button>
        ) : (
          <div className="zeile">
            <button className="knopf haupt" onClick={allesLoeschen}>
              Ja, alles löschen
            </button>
            <button className="knopf" onClick={() => setLoeschen(false)}>
              Abbrechen
            </button>
          </div>
        )}

        <h3 className="abstand">Impressum</h3>
        <p className="leise">Ein Spiel von dabrory.games. Impressum und Datenschutz folgen vor dem Start.</p>
      </section>
      <Fuss />
    </main>
  );
}
