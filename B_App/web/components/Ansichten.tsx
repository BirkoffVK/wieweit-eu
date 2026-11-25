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

import { t, tn, tx, fmtZahl } from "@/lib/texte";
function useErgebnisse(): TagesErgebnis[] {
  const [liste, setListe] = useState<TagesErgebnis[]>([]);
  useEffect(() => {
    setListe(Object.values(ergebnisseLaden()).sort((a, b) => b.datum.localeCompare(a.datum) || b.tag - a.tag));
  }, []);
  return liste;
}

const datumText = (iso: string) => {
  const [y, m, d] = iso.split("-");
  return t("datum.tag_monat_jahr", { t: d, m, j: y });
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
      <PfadZeile titel={t("pfad.deine_karte")} nurLeser />
      <div className="karte-rahmen">
        <Karte netz={D.netz} felder={D.felder} zustand={{ hin: ids }} pfad={null} kamera="ganz" />
      </div>
      <section className="karte-text">
        <div className="ergebnis-schild">
          <span className="leise">{t("pfad.deine_karte")}</span>
          <strong>{t("allgemein.prozent", { n: fmtZahl(g.proz, { maximumFractionDigits: 1 }) })}</strong>
          <span>
            {t("karte.n_von_feldern", { n: g.n, von: D.felder.length })}
          </span>
          <span className="leise">
            {tn("karte.tage_gespielt", liste.length)}
          </span>
        </div>
        {!liste.length && <p className="leise">{t("karte.noch_keine_fahrt")}</p>}
        <h3 className="abstand">{t("karte.nach_bundesland")}</h3>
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
          <summary aria-label={t("karte.felder_zuordnung_aria")}>ⓘ</summary>
          {t("karte.felder_zuordnung")}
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
  if (!liste.length) return <p className="leise">{t("fahrten.noch_keine")}</p>;
  return (
    <ol className="tage-liste">
      {liste.map((e) => (
        <li key={`${e.tag ?? ""}-${e.datum}`}>
          <span className="tl-datum">
            {datumText(e.datum)}
            {e.tag ? ` · ${t("spiel.tag_nr", { n: e.tag })}` : ""}
          </span>
          <span className="tl-strecke">
            {ST[e.von]?.name ?? e.von} ⇄ {ST[e.nach]?.name ?? e.nach}
            {e.rueck?.meister ? " 🏅" : ""}
          </span>
          <span className="tl-wert">
            <b>{prozText(e.proz)}</b>
          </span>
          <span className="tl-info">
            {t("fahrten.hin", { wert: e.hin.radar ? "📸" : prozText(e.hin.proz) })}
            {e.rueck ? t("fahrten.rueck", { wert: e.rueck.radar ? "📸" : prozText(e.rueck.proz) }) : ""}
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
      <h3 className="abstand">{t("stat.deine_bilanz")}</h3>
      <div className="stat-kacheln">
        <div>
          <b>{n}</b>
          <span>{t("stat.tage")}</span>
        </div>
        <div>
          <b>{streak(liste)}</b>
          <span>{t("stat.serie_kurz")}</span>
        </div>
        <div>
          <b>{prozText(schnitt)}</b>
          <span>{t("stat.schnitt_tag")}</span>
        </div>
        <div>
          <b>{prozText(best)}</b>
          <span>{t("stat.bester_tag")}</span>
        </div>
        <div>
          <b>{meister}</b>
          <span>{t("stat.meister")}</span>
        </div>
      </div>
      <h3 className="abstand">{t("stat.deine_fahrten")}</h3>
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
        <PfadZeile titel={t("hilfe.so_funktionierts")} />
        <ol className="regeln">
          <li>
            {t("regeln.r1", { n: R.fragen_pro_tag ?? 8, s: R.zeit_pro_frage_s })}
          </li>
          <li>
            {tx("regeln.r2", { seltener: <b key="s">{t("regeln.seltener")}</b> })}
          </li>
          <li>{t("regeln.r3")}</li>
          <li>{t("regeln.r4")}</li>
        </ol>
        <button className="knopf haupt" onClick={zumSpiel}>
          {t("regeln.zurueck_zum_spiel")}
        </button>
        <details className="regeln-box abstand">
          <summary>{t("regeln.mehr_details")}</summary>
          <h3>{t("regeln.raketen_titel")}</h3>
          <p>{t("regeln.raketen")}</p>
          <h3>{t("regeln.km_titel")}</h3>
          {/* zahtjev Kresimira 22. 11. 2026: km su naše zračne udaljenosti, ne stvarne duljine pruge */}
          <p>{t("regeln.km")}</p>
          <h3>{t("regeln.antworten_titel")}</h3>
          <p>{t("regeln.antworten")}</p>
          <h3>{t("regeln.freundesligen_titel")}</h3>
          <p>{t("regeln.freundesligen")}</p>
          <h3>{t("regeln.regio_titel")}</h3>
          <p>{t("regeln.regio")}</p>
          <h3>{t("regeln.duell_titel")}</h3>
          <p>{t("regeln.duell")}</p>
          <h3>{t("regeln.bp_titel")}</h3>
          <p>{t("regeln.bp")}</p>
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
      {t("regeln.knopf")}
    </button>
  );
}

// ---------- Mehr: pravila, tema, promjene, test ----------
// texte:ignore-start (Sprint 25: popis promjena ne prikazuje se do objave; prevesti kad se vrati)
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
// texte:ignore-end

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
      setHeuteFehler(e instanceof Error ? e.message : t("mehr.loeschen_fehlgeschlagen"));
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
        <h1 className="ansicht-titel">{t("navi.mehr")}</h1>

        {/* Test 24. 11. 2026 (odluke Kresimira): Mehr zbijen – naslov i gumb u jednom redu; lige kao 6 gumba (2 × 3) bez naslova;
            Ton i Design kao dva gumba an/aus; Werben na dnu. Redak o Freundesligen maknut (Freunde je u navigaciji). */}
        {SERVER_AKTIV && (
          <div className="mehr-reihe">
            <h3>{t("pfad.fahrgast")}</h3>
            <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "fahrgast" }))}>
              {t("mehr.deine_daten")}
            </button>
          </div>
        )}

        <div className="mehr-reihe">
          <h3>{t("mehr.regeln")}</h3>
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
            <h3 className="abstand">{t("test.titel")}</h3>
            <TestTag tagNr={tagNr} wechsleTag={wechsleTag} />
            {!loeschen ? (
              <button className="knopf" onClick={() => setLoeschen(true)}>
                {t("test.alle_loeschen")}
              </button>
            ) : (
              <div className="zeile">
                <button className="knopf haupt" onClick={allesLoeschen}>
                  {t("test.ja_alles")}
                </button>
                <button className="knopf" onClick={() => setLoeschen(false)}>
                  {t("allgemein.abbrechen")}
                </button>
              </div>
            )}
            {SERVER_AKTIV &&
              (heute === "frage" ? (
                <>
                  <p className="leise">{t("test.heute_hinweis")}</p>
                  <div className="zeile">
                    <button className="knopf haupt" onClick={heuteLoeschenJetzt}>
                      {t("test.ja_heute")}
                    </button>
                    <button className="knopf" onClick={() => setHeute(null)}>
                      {t("allgemein.abbrechen")}
                    </button>
                  </div>
                </>
              ) : (
                <button className="knopf" disabled={heute === "laeuft"} onClick={() => setHeute("frage")}>
                  {heute === "laeuft" ? t("test.wird_geloescht") : t("test.heute_loeschen")}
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

        <h3 className="abstand">{t("mehr.impressum")}</h3>
        <p className="leise">{t("mehr.impressum_text")}</p>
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
      <h3>{t("mehr.werben")}</h3>
      <a className="knopf" href={d.kontakt_url} target="_blank" rel="noopener noreferrer">
        {t("mehr.sponsor_werden")}
      </a>
    </div>
  );
}
