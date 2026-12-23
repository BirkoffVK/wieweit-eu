"use client";
// Prikazi osim igre dana: Karte, Mehr, So funktioniert's; statistika za Fahrgast (od 04e Stammtisch i Statistik izlaze).
// Podaci dolaze iz spremljenih rezultata u pregledniku (lib/speicher.ts); kasnije iz profila na serveru.
import { useEffect, useState } from "react";
import Karte from "./Karte";
import ThemeSchalter from "./ThemeSchalter";
import KlangSchalter from "./KlangSchalter";
import { Fuss, Kopf, TestTag } from "./Teile";
import { anteilDeutschland } from "@/lib/felder";
import { LEERES_NETZ } from "@/lib/tagNetz"; // Sprint 102-04: „Moja karta“ – samo polja
import { D, DE_KM2, FM, KARTE, SPEICHER_PREFIX, SPIELE, SPIEL_ID, ST, prozText } from "@/lib/spieldaten";
import { ergebnisseLaden, heuteDatum, type TagesErgebnis } from "@/lib/speicher";
import { SERVER_AKTIV, heuteLoeschen, meineFahrten, tagAnzeige } from "@/lib/server";
import { ANSICHT_EVENT } from "./Konto";
import { statistikOeffnen } from "./Statistik";
import { PROSLAVA_TEST } from "./Proslava";
import { heutigerTagFuer, speicherKeyFuer, useTestmodus } from "./spiel/allgemein";
import { PfadZeile } from "./Pfad";
import { Kachel } from "./ui/Kachel";

import { t, tn, tx, fmtZahl, PSEUDO, uiSprache, uiSpracheSetzen } from "@/lib/texte";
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
// 73-07: u Supabase načinu iz baze (službene vožnje ove lige, kao „Deutschland erobert“ u Statistici – jedini izvor istine);
// prije su se čitali samo rezultati spremljeni u ovom pregledniku (drugi uređaj ili stariji dani nisu se vidjeli). Lokalno samo bez servera
// ili kad baza nije dostupna. Vožnje s radarom ne osvajaju polja, ali se broje kao dan.
function useKartenDaten(): { ids: Set<string>; tage: number } | null {
  const lokal = useErgebnisse();
  const [server, setServer] = useState<{ ids: Set<string>; tage: number } | null | "lokal">(SERVER_AKTIV ? null : "lokal");
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    meineFahrten()
      .then((f) => {
        const meine = f.filter((x) => x.spiel === SPIEL_ID && !x.superseded_at);
        setServer({
          ids: new Set(meine.filter((x) => !x.hin_result?.radar).flatMap((x) => x.hin_result?.ids ?? [])),
          tage: new Set(meine.map((x) => x.datum)).size,
        });
      })
      .catch(() => setServer("lokal"));
  }, []);
  if (server === "lokal") return { ids: new Set(lokal.flatMap((e) => e.felder)), tage: lokal.length };
  return server;
}

// 90-05: „Deine Karte“ je kartica Karte na stranici Statistika – ?ansicht=karte i ANSICHT_EVENT „karte“ vode tamo.
// Lokalni prototip (bez servera, bez Statistike) i dalje ima zasebnu stranicu.
export function KarteAnsicht({ nav }: { nav: React.ReactNode }) {
  useEffect(() => {
    if (SERVER_AKTIV) statistikOeffnen("karte");
  }, []);
  if (SERVER_AKTIV) return null;
  return (
    <main className="seite">
      <Kopf nav={nav} />
      <PfadZeile titel={t("pfad.deine_karte")} nurLeser />
      <KarteInhalt />
      <Fuss />
    </main>
  );
}

export function KarteInhalt() {
  const daten = useKartenDaten();
  const ids = daten?.ids ?? new Set<string>();
  const tage = daten?.tage ?? 0;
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
    <>
      <div className="karte-rahmen">
        <Karte netz={LEERES_NETZ} felder={D.felder} zustand={{ hin: ids }} pfad={null} kamera="ganz" hand />
        {/* 73-06: legenda – ista boja kao „heute erobert“ u Tagesbilanzu */}
        <p className="k-legende">
          <span className="kl-feld hin" aria-hidden /> {t("karte.leg_erobert")}
        </p>
      </div>
      <section className="karte-text">
        <div className="ergebnis-schild">
          <span className="leise">{t("pfad.deine_karte")}</span>
          <strong>{daten ? t("allgemein.prozent", { n: fmtZahl(g.proz, { maximumFractionDigits: 1 }) }) : "…"}</strong>
          <span>
            {daten ? t("karte.n_von_feldern", { n: g.n, von: D.felder.length }) : t("allgemein.laedt")}
          </span>
          <span className="leise">
            {daten ? tn("karte.tage_gespielt", tage) : " "}
          </span>
        </div>
        {daten && !tage && <p className="leise">{t("karte.noch_keine_fahrt")}</p>}
        <h2 className="abschnitt-titel">{t("karte.nach_bundesland")}</h2>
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
    </>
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
  km?: number; // 06b: koliko je daleko stigao – Fahrtenbuch kalendar
  hin: { proz: number; radar?: boolean };
};

export function FahrtenListe({ liste }: { liste: FahrtZeile[] }) {
  if (!liste.length) return <p className="leise">{t("fahrten.noch_keine")}</p>;
  return (
    <ol className="tage-liste">
      {liste.map((e) => (
        <li key={`${e.tag ?? ""}-${e.datum}`}>
          <span className="tl-datum">
            {datumText(e.datum)}
            {e.tag ? ` · ${t("spiel.tag_nr", { n: tagAnzeige(e.tag) })}` : ""}
          </span>
          <span className="tl-strecke">
            {ST[e.von]?.name ?? e.von} → {ST[e.nach]?.name ?? e.nach}
          </span>
          <span className="tl-wert">
            <b>{prozText(e.proz)}</b>
          </span>
          <span className="tl-info">
            {t("fahrten.hin", { wert: e.hin.radar ? "📸" : prozText(e.hin.proz) })}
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
  return (
    <>
      <h2 className="abschnitt-titel">{t("stat.deine_bilanz")}</h2>
      <div className="kacheln breit">
        <Kachel wert={n} text={t("stat.tage")} />
        <Kachel wert={streak(liste)} text={t("stat.serie_kurz")} />
        <Kachel wert={prozText(schnitt)} text={t("stat.schnitt_tag")} />
        <Kachel wert={prozText(best)} text={t("stat.bester_tag")} />
      </div>
      <h2 className="abschnitt-titel">{t("stat.deine_fahrten")}</h2>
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
        {/* 15. 12. 2026: popis čarobnjaka je u izborniku ❓ u zaglavlju (Konto.tsx HilfeKnopf), ne na ovoj stranici */}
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

// Odluka Kresimira 26. 11. 2026: stranica „Mehr“ izlazi iz navigacije – sve ostalo već postoji u zaglavlju (❓, 👤, 🔇, 🌙);
// na dno Fahrgasta idu samo razvojni alati (Testmodus) i „Sponsor werden“; Impressum i Datenschutz su u podnožju.
export function MehrTeil({ tagNr, wechsleTag }: { tagNr: number; wechsleTag: (n: number) => void }) {
  const TESTMODUS = useTestmodus(); // Sprint 39: samo testeri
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
        for (const t of Object.keys(alle))
          if (alle[t]?.datum === datum) {
            // 23. 12. 2026 (Kresimir: „mislio sam da je obrisano svugdje, a nije“): stanje vožnje pod brojem dana koji je igra sama
            // upisala uz današnji rezultat (tag-N) – heutigerTagFuer(s.start) iz popisa igara zna dati drugi N nego raspored dana igre
            const n = Number(t.replace(/^tag-/, ""));
            if (n > 0) localStorage.removeItem(speicherKeyFuer(s.id, n));
            delete alle[t];
          }
        localStorage.setItem(k, JSON.stringify(alle));
      }
    } catch {}
    window.location.reload();
  }
  return (
    <>
        {/* Sprint 15 (E2): razvojni alati samo u Testmodusu – jedan prekidač (TESTMODUS) prije objave uklanja sve */}
        {TESTMODUS && (
          <>
            <h2 className="abschnitt-titel">{t("test.titel")}</h2>
            <TestTag tagNr={tagNr} wechsleTag={wechsleTag} />
            {/* 27. 11. 2026 (zahtjev Kresimira): proslavu pokrenuti prisilno – najviša dosegnuta razina, baza se ne mijenja */}
            {SERVER_AKTIV && (
              <button className="knopf" onClick={() => window.dispatchEvent(new Event(PROSLAVA_TEST))}>
                {t("test.proslava")}
              </button>
            )}
            {/* 44-01: pseudo-jezik – svaki tekst u [zagradama]; što ostane bez zagrada, nije izvučeno u datoteku jezika */}
            <button className="knopf" onClick={() => uiSpracheSetzen(uiSprache() === PSEUDO ? "" : PSEUDO)}>
              {t(uiSprache() === PSEUDO ? "test.pseudo_aus" : "test.pseudo_an")}
            </button>
            {!loeschen ? (
              // 72-05: opasna radnja – crveni obrub; potvrda crvena
              <button className="knopf gefahr-rand" onClick={() => setLoeschen(true)}>
                {t("test.alle_loeschen")}
              </button>
            ) : (
              <div className="zeile">
                <button className="knopf gefahr" onClick={allesLoeschen}>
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
                    <button className="knopf gefahr" onClick={heuteLoeschenJetzt}>
                      {t("test.ja_heute")}
                    </button>
                    <button className="knopf" onClick={() => setHeute(null)}>
                      {t("allgemein.abbrechen")}
                    </button>
                  </div>
                </>
              ) : (
                <button className="knopf gefahr-rand" disabled={heute === "laeuft"} onClick={() => setHeute("frage")}>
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

        {/* Sprint 27 (A5): ponuda sponzorskih mjesta – 90-03: u podnožju (Teile.tsx Fuss) */}
    </>
  );
}

// Sprint 27 (A5): „Werben bei Wie weit?“ – poveznica iz content/sponsoren.yaml (kontakt_url)
