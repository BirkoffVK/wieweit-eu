"use client";
import { useSponsoren } from "@/lib/sponsoren";
// Prikazi osim igre dana: Karte, Mehr, So funktioniert's; statistika za Fahrgast (od 04e Stammtisch i Statistik izlaze).
// Podaci dolaze iz spremljenih rezultata u pregledniku (lib/speicher.ts); kasnije iz profila na serveru.
import { useEffect, useState } from "react";
import Karte from "./Karte";
import ThemeSchalter from "./ThemeSchalter";
import KlangSchalter from "./KlangSchalter";
import { Fuss, Kopf, TestTag } from "./Teile";
import { anteilDeutschland } from "@/lib/felder";
import { D, DE_KM2, FM, KARTE, SPEICHER_PREFIX, SPIELE, SPIEL_ID, ST, prozText } from "@/lib/spieldaten";
import { ergebnisseLaden, heuteDatum, type TagesErgebnis } from "@/lib/speicher";
import { SERVER_AKTIV, heuteLoeschen } from "@/lib/server";
import { ANSICHT_EVENT } from "./Konto";
import { TESTMODUS, heutigerTagFuer, speicherKeyFuer } from "./spiel/allgemein";
import { PfadZeile } from "./Pfad";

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
  const laender = (KARTE.laender as { name: string; iso?: string }[])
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
      <PfadZeile titel="Deine Karte" nurLeser />
      <div className="karte-rahmen">
        <Karte netz={D.netz} felder={D.felder} zustand={{ hin: ids }} pfad={null} kamera="ganz" />
      </div>
      <section className="karte-text">
        <div className="ergebnis-schild">
          <span className="leise">Deine Karte</span>
          <strong>{g.proz.toLocaleString("de-DE", { maximumFractionDigits: 1 })} %</strong>
          <span>
            {g.n} von {D.felder.length} Feldern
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
        {/* Sprint 25 (tekst, pravilo 1.7 toč. 4): pravilo iza ⓘ */}
        <details className="leise klein info-mini">
          <summary aria-label="Wie Felder zugeordnet werden">ⓘ</summary>
          Ein Feld zählt zu dem Bundesland, in dem der größte Teil seiner Fläche liegt.
        </details>
      </section>
      <Fuss />
    </main>
  );
}

// ---------- Statistik: povijest dana (od 04e na stranici Fahrgast; odluka Kresimira 19. 11. 2026) ----------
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

// jedna vožnja u popisu „Deine Fahrten“ (lokalni rezultati ili službene vožnje sa servera)
export type FahrtZeile = {
  datum: string;
  tag?: number;
  von: string;
  nach: string;
  proz: number;
  km2: number;
  km?: number; // 06b: koliko je daleko stigao (Hin + Rück km) – Fahrtenbuch kalendar
  hin: { proz: number; radar?: boolean };
  rueck: { proz: number; radar?: boolean; meister?: boolean } | null;
};

export function FahrtenListe({ liste }: { liste: FahrtZeile[] }) {
  if (!liste.length) return <p className="leise">Noch keine Fahrt gespeichert.</p>;
  return (
    <ol className="tage-liste">
      {liste.map((e) => (
        <li key={`${e.tag ?? ""}-${e.datum}`}>
          <span className="tl-datum">
            {datumText(e.datum)}
            {e.tag ? ` · Tag ${e.tag}` : ""}
          </span>
          <span className="tl-strecke">
            {ST[e.von]?.name ?? e.von} ⇄ {ST[e.nach]?.name ?? e.nach}
            {e.rueck?.meister ? " 🏅" : ""}
          </span>
          <span className="tl-wert">
            <b>{prozText(e.proz)}</b>
          </span>
          <span className="tl-info">
            Hin {e.hin.radar ? "📸" : prozText(e.hin.proz)}
            {e.rueck ? ` · Rück ${e.rueck.radar ? "📸" : prozText(e.rueck.proz)}` : ""}
          </span>
        </li>
      ))}
    </ol>
  );
}

// lokalni prototip (bez servera): statistika iz rezultata u pregledniku
export function StatistikTeil() {
  const liste = useErgebnisse();
  const n = liste.length;
  const schnitt = n ? liste.reduce((s, e) => s + e.proz, 0) / n : 0;
  const best = n ? Math.max(...liste.map((e) => e.proz)) : 0;
  const meister = liste.filter((e) => e.rueck?.meister).length;
  return (
    <>
      <h3 className="abstand">Deine Bilanz</h3>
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
      </div>
      <h3 className="abstand">Deine Fahrten</h3>
      <FahrtenListe liste={liste} />
    </>
  );
}

// ---------- So funktioniert's: upute (od 04e zasebna stranica; odluka Kresimira 19. 11. 2026) ----------
// Sprint 25 (A2, odluka Kresimira 24. 11. 2026): 4 točke, „Zurück zum Spiel“, ostalo u zatvorenom „Mehr Details“; pravilo 1.7
export function RegelnAnsicht({ nav }: { nav: React.ReactNode }) {
  const R = D.regeln;
  const zumSpiel = () => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "heute" }));
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <PfadZeile titel="So funktioniert's" />
        <ol className="regeln">
          <li>
            {R.fragen_pro_tag ?? 8} Fragen, je {R.zeit_pro_frage_s} Sekunden – rate, so oft du willst.
          </li>
          <li>
            Je <b>seltener</b> deine Antwort, desto weiter fährst du.
          </li>
          <li>Jedes Feld auf deiner Strecke gehört dir. Gewertet wird die eroberte Fläche.</li>
          <li>Pro Tag zählt eine Fahrt.</li>
        </ol>
        <button className="knopf haupt" onClick={zumSpiel}>
          Zurück zum Spiel
        </button>
        <details className="regeln-box abstand">
          <summary>Mehr Details</summary>
          <h3>Raketen und Blitzer</h3>
          <p>Zwei Antworten pro Frage sind Raketen 🚀. Wer zu weit fährt, wird geblitzt 📸 und zählt nicht im Vergleich.</p>
          <h3>Kilometer</h3>
          {/* zahtjev Kresimira 22. 11. 2026: km su naše zračne udaljenosti, ne stvarne duljine pruge */}
          <p>Luftlinie von Bahnhof zu Bahnhof, entlang der Strecke addiert – keine echten Gleislängen.</p>
          <h3>Antworten</h3>
          <p>Nicht erkannt? Nach der Fahrt reichst du pro Frage eine Antwort zur Prüfung ein. Alle gültigen Antworten gibt es nach Mitternacht.</p>
          <h3>Freundesligen</h3>
          <p>Gleiche Fahrt, eigene Tabelle. Mitspielen ohne Anmeldung, gründen mit Konto.</p>
          <h3>Regio-Ligen</h3>
          <p>Eigene Bahnhöfe und Karte je Region – offen an Tagen, an denen das Bundesliga-Dreieck durch die Region führt; kostenlos mit Konto.</p>
          <h3>Duell</h3>
          <p>15 Fragen gegen einen Gegner. Beide bekommen dieselben Fragen und spielen, wann sie wollen.</p>
          <h3>Bahnpunkte und Erfolge</h3>
          <p>Bahnpunkte gibt es für Fahrten, Ziele, Serien, Duelle und anerkannte Antworten. Dazu Erfolge zum Sammeln.</p>
        </details>
      </section>
      <Fuss />
    </main>
  );
}

// knopf „So funktioniert's“ (Mehr, Fahrgast)
export function RegelnKnopf() {
  return (
    <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "regeln" }))}>
      ❓ So funktioniert&apos;s
    </button>
  );
}

// ---------- Mehr: pravila, tema, promjene, test ----------
export const AENDERUNGEN: { datum: string; text: string }[] = [
  { datum: "20.11.2026", text: "Freundesligen: gründe eine Liga, lade Freunde mit einem Link ein und vergleicht jeden Tag eure Fahrt." },
  { datum: "20.11.2026", text: "Ligen: Bundesliga und die Regio-Ligen in einem Spiel – oben neben dem Tag wechseln. Eine Fahrt pro Tag, nur noch die Hinfahrt." },
  { datum: "20.11.2026", text: "Abo: alle Regio-Ligen und dein ganzes Fahrtenbuch; 14 Tage gratis testen, jederzeit mit einem Klick kündbar." },
  { datum: "19.11.2026", text: "Bahnhöfe: jede der 81 Stationen hat jetzt einen eigenen Text – und unter Reisen eine eigene Seite." },
  { datum: "19.11.2026", text: "Navigation: Heute · Reisen · Karte · Mehr. Deine Statistik ist jetzt unter 👤 Fahrgast, die Regeln unter ❓ (So funktioniert's)." },
  { datum: "19.11.2026", text: "Im Vergleich: nach der Fahrt siehst du, wie weit die anderen heute gekommen sind (ab 20 Fahrten, Hin und Rück)." },
  { datum: "19.11.2026", text: "Alle gültigen Antworten einer Frage gibt es jetzt nach Mitternacht – am Tag selbst siehst du deine eigenen." },
  { datum: "19.11.2026", text: "Nicht erkannte Antworten: Pro Frage reichst du nach der Fahrt eine zur Prüfung ein (bei nur einer automatisch)." },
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
  const [loeschen, setLoeschen] = useState(false);
  function allesLoeschen() {
    try {
      for (const k of Object.keys(localStorage)) if (k.startsWith(SPEICHER_PREFIX)) localStorage.removeItem(k);
    } catch {}
    window.location.reload(); // i igra dana kreće ispočetka
  }
  // Test 24. 11. 2026 (odluka Kresimira): današnje vožnje prijavljenog igrača na serveru (sve lige) + lokalne kopije današnjeg dana
  const [heute, setHeute] = useState<null | "frage" | "laeuft">(null);
  const [heuteFehler, setHeuteFehler] = useState<string | null>(null);
  async function heuteLoeschenJetzt() {
    setHeute("laeuft");
    setHeuteFehler(null);
    try {
      await heuteLoeschen();
    } catch (e) {
      setHeute(null);
      setHeuteFehler(e instanceof Error ? e.message : "Löschen fehlgeschlagen");
      return;
    }
    try {
      const datum = heuteDatum();
      for (const s of SPIELE) {
        localStorage.removeItem(speicherKeyFuer(s.id, heutigerTagFuer(s.start)));
        const k = `wieweit:${s.id}:ergebnisse`;
        const roh = localStorage.getItem(k);
        if (!roh) continue;
        const alle = JSON.parse(roh) as Record<string, TagesErgebnis>;
        for (const t of Object.keys(alle)) if (alle[t]?.datum === datum) delete alle[t];
        localStorage.setItem(k, JSON.stringify(alle));
      }
    } catch {}
    window.location.reload();
  }
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h1 className="ansicht-titel">Mehr</h1>

        {/* Test 24. 11. 2026 (odluke Kresimira): Mehr zbijen – naslov i gumb u jednom redu; lige kao 6 gumba (2 × 3) bez naslova;
            Ton i Design kao dva gumba an/aus; Werben na dnu. Redak o Freundesligen maknut (Freunde je u navigaciji). */}
        {SERVER_AKTIV && (
          <div className="mehr-reihe">
            <h3>Fahrgast</h3>
            <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "fahrgast" }))}>
              👤 Deine Daten
            </button>
          </div>
        )}

        <div className="mehr-reihe">
          <h3>Regeln</h3>
          <RegelnKnopf />
        </div>

        {/* Test 24. 11. 2026 (Kresimir): izbor lige samo gore u zaglavlju – u Mehr se ne ponavlja */}
        <div className="mehr-raster zwei">
          <KlangSchalter text />
          <ThemeSchalter text />
        </div>

        {/* Sprint 25 (D5, odluka Kresimira 24. 11. 2026): „Fahrplanänderungen“ maknute do objave – popis AENDERUNGEN ostaje u kodu */}

        {/* Sprint 15 (E2): razvojni alati samo u Testmodusu – jedan prekidač (TESTMODUS) prije objave uklanja sve */}
        {TESTMODUS && (
          <>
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
            {SERVER_AKTIV &&
              (heute === "frage" ? (
                <>
                  <p className="leise">Deine heutigen Fahrten in allen Ligen und die heutigen Bahnpunkte werden gelöscht.</p>
                  <div className="zeile">
                    <button className="knopf haupt" onClick={heuteLoeschenJetzt}>
                      Ja, heute löschen
                    </button>
                    <button className="knopf" onClick={() => setHeute(null)}>
                      Abbrechen
                    </button>
                  </div>
                </>
              ) : (
                <button className="knopf" disabled={heute === "laeuft"} onClick={() => setHeute("frage")}>
                  {heute === "laeuft" ? "Wird gelöscht …" : "Heutige Fahrten löschen"}
                </button>
              ))}
            {heuteFehler && (
              <p className="leise" role="alert">
                {heuteFehler}
              </p>
            )}
          </>
        )}

        {/* Sprint 27 (A5): ponuda sponzorskih mjesta u Mehr; Test 24. 11.: prije Impressuma (vlastita stranica – razgovor nakon testiranja) */}
        <WerbenZeile />

        <h3 className="abstand">Impressum</h3>
        <p className="leise">Ein Spiel von dabrory.games. Impressum und Datenschutz folgen vor dem Start.</p>
      </section>
      <Fuss />
    </main>
  );
}

// Sprint 27 (A5): „Werben bei Wie weit?“ – poveznica iz content/sponsoren.yaml (kontakt_url)
function WerbenZeile() {
  const d = useSponsoren(SPIEL_ID);
  if (!d?.kontakt_url) return null;
  return (
    <div className="mehr-reihe abstand">
      <h3>Werben</h3>
      <a className="knopf" href={d.kontakt_url} target="_blank" rel="noopener noreferrer">
        Sponsor werden
      </a>
    </div>
  );
}
