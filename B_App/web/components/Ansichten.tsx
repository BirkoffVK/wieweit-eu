"use client";
// Prikazi osim igre dana: Karte, Mehr, So funktioniert's; statistika za Fahrgast (od 04e Stammtisch i Statistik izlaze).
// Podaci dolaze iz spremljenih rezultata u pregledniku (lib/speicher.ts); kasnije iz profila na serveru.
import { useEffect, useState } from "react";
import Karte from "./Karte";
import ThemeSchalter from "./ThemeSchalter";
import KlangSchalter from "./KlangSchalter";
import { Fuss, Kopf, TestTag } from "./Teile";
import { anteilDeutschland } from "@/lib/felder";
import { D, DE_KM2, FM, KARTE, REGIO, SPEICHER_PREFIX, SPIELE, SPIEL_ID, ST, km2Text, prozText } from "@/lib/spieldaten";
import { LIGA_EVENT, ligaName } from "@/lib/liga";
import { ergebnisseLaden, type TagesErgebnis } from "@/lib/speicher";
import { SERVER_AKTIV } from "@/lib/server";
import { ANSICHT_EVENT } from "./Konto";
import { TESTMODUS } from "./spiel/allgemein";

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
            <b>{prozText(e.proz)}</b> · {km2Text(e.km2)}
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
  const km2 = liste.reduce((s, e) => s + e.km2, 0);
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
        <div>
          <b>{Math.round(km2 / 1000).toLocaleString("de-DE")}k</b>
          <span>km² gesamt</span>
        </div>
      </div>
      <h3 className="abstand">Deine Fahrten</h3>
      <FahrtenListe liste={liste} />
    </>
  );
}

// ---------- So funktioniert's: upute (od 04e zasebna stranica; odluka Kresimira 19. 11. 2026) ----------
export function RegelnAnsicht({ nav }: { nav: React.ReactNode }) {
  const R = D.regeln;
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h2 className="ansicht-titel">So funktioniert&apos;s</h2>
        <p>
          Jeden Tag gibt es ein <b>Tagesdreieck</b> aus drei Bahnhöfen. Du wählst deinen Start und eines der beiden anderen als Ziel.
        </p>
        <h3>Hinfahrt</h3>
        <ul className="regeln">
          <li>
            {R.fragen_pro_tag ?? 8} Fragen, pro Frage {R.zeit_pro_frage_s} Sekunden (davor {R.lesezeit_s} Sekunden zum Lesen). Raten, so oft du willst – der Text unter der
            Frage sagt, was zählt.
          </li>
          <li>
            Je <b>seltener</b> deine Antwort, desto schneller das Fahrzeug und desto weiter fährt dein Zug Richtung Ziel.
          </li>
          <li>Zwei Antworten pro Frage sind Raketen 🚀. Wer zu viel schafft, wird geblitzt 📸 – die Fahrt zählt dann nicht im Vergleich.</li>
        </ul>
        <h3>Felder und Wertung</h3>
        <ul className="regeln">
          <li>Die Karte ist in Felder (Tarifzonen) geteilt. Dein Startfeld zählt sofort, jedes weitere, sobald dein Zug hineinfährt.</li>
          <li>Gewertet wird die eroberte Fläche in km² und in Prozent der Fläche, die auf deiner Strecke möglich war.</li>
          <li>Endstation ist das Feld, in dem dein Zug hält.</li>
          {/* zahtjev Kresimira 22. 11. 2026: km su naše zračne udaljenosti, ne stvarne duljine pruge */}
          <li>Kilometer bei Wie weit? sind unsere eigene Berechnung: Luftlinie von Bahnhof zu Bahnhof, entlang der Strecke addiert – keine echten Gleislängen.</li>
        </ul>
        {REGIO && (
          <>
            <h3>Regio {D.spiel?.kurz}</h3>
            <ul className="regeln">
              <li>Eigene Bahnhöfe und Karte der Region, {R.fragen_pro_tag ?? 6} Fragen mit Bezug zur Region. Regio-Ligen gibt es mit dem Abo.</li>
            </ul>
          </>
        )}
        <h3>Freundesligen</h3>
        <ul className="regeln">
          <li>
            Gründe eine Freundesliga und lade Freunde, Familie oder Kollegen mit einem Link ein. Alle fahren dieselbe Fahrt der Bundesliga – die
            Tabelle zeigt, wer am weitesten gekommen ist. Mitspielen geht ohne Anmeldung; gründen und einladen mit einem Konto.
          </li>
        </ul>
        <h3>Offizielle Fahrt</h3>
        <ul className="regeln">
          <li>Pro Tag zählt deine erste Fahrt. Weitere Runden sind nur zum Spaß.</li>
          <li>
            Nicht erkannte Antworten: Nach der Fahrt reichst du pro Frage <b>eine</b> zur Prüfung ein (bei nur einer automatisch). Stimmt sie, wird
            deine Fahrt nachberechnet.
          </li>
          <li>Nach der Fahrt siehst du, wie weit die anderen gekommen sind. Alle gültigen Antworten gibt es nach Mitternacht.</li>
        </ul>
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
const AENDERUNGEN: { datum: string; text: string }[] = [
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
  return (
    <main className="seite ohne-karte">
      <Kopf nav={nav} />
      <section className="karte-text">
        <h2 className="ansicht-titel">Mehr</h2>

        {SERVER_AKTIV && (
          <>
            <h3>Fahrgast</h3>
            <p className="leise">Anmeldung mit E-Mail, Abo, Fahrtenbuch, deine Bilanz, Name im Spiel, Heimat und deine Daten.</p>
            <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "fahrgast" }))}>
              👤 Zu deinen Fahrgast-Daten
            </button>
          </>
        )}

        <h3 className={SERVER_AKTIV ? "abstand" : undefined}>Regeln</h3>
        <p className="leise">Wie das Tagesdreieck, die Fahrt und die Wertung funktionieren.</p>
        <RegelnKnopf />

        {SPIELE.length > 1 && (
          <>
            <h3 className="abstand">Bundesliga und Regio-Ligen</h3>
            <p className="leise">Die Bundesliga ist kostenlos. Regio-Ligen: eigene Bahnhöfe und Karte je Region, 6 Fragen – mit dem Abo.</p>
            <ul className="spiele-liste">
              {SPIELE.map((s) => (
                <li key={s.id}>
                  {s.id === SPIEL_ID ? (
                    <b>{ligaName(s)} · hier</b>
                  ) : (
                    <button className="link-knopf" onClick={() => window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }))}>
                      {ligaName(s)}
                    </button>
                  )}
                </li>
              ))}
            </ul>
            {SERVER_AKTIV && (
              <p className="leise">
                Mit Freunden spielst du in einer Freundesliga –{" "}
                <button className="link-knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "ligen" }))}>
                  zu den Freundesligen
                </button>
              </p>
            )}
          </>
        )}

        <h3 className="abstand">Darstellung</h3>
        <div className="zeile mehr-zeile">
          <span>Helles / dunkles Design</span>
          <ThemeSchalter />
        </div>
        <div className="zeile mehr-zeile">
          <span>Ton an / aus</span>
          <KlangSchalter />
        </div>

        <h3 className="abstand">Fahrplanänderungen</h3>
        {/* Sprint 15 (E1): 3 najnovija unosa, ostali sklopljeni */}
        <ul className="aenderungen">
          {AENDERUNGEN.slice(0, 3).map((a, k) => (
            <li key={k}>
              <span className="leise">{a.datum}</span> {a.text}
            </li>
          ))}
        </ul>
        {AENDERUNGEN.length > 3 && (
          <details className="aelter">
            <summary>Ältere Änderungen ({AENDERUNGEN.length - 3})</summary>
            <ul className="aenderungen">
              {AENDERUNGEN.slice(3).map((a, k) => (
                <li key={k}>
                  <span className="leise">{a.datum}</span> {a.text}
                </li>
              ))}
            </ul>
          </details>
        )}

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
          </>
        )}

        <h3 className="abstand">Impressum</h3>
        <p className="leise">Ein Spiel von dabrory.games. Impressum und Datenschutz folgen vor dem Start.</p>
      </section>
      <Fuss />
    </main>
  );
}
