"use client";
// Sprint 52 (razrada 1. 12. 2026, odjeljak 10): mod učenja jezika – prototip (lokalno, de ↔ hr ↔ en, linija 06 A1).
// „Lernstrecke“: linija = područje, stanica = 20 riječi; vožnja = ~10 ABCD pitanja (prepoznavanje, obrnuto, pravopis, cloze).
// Napredak u pregledniku (lib/lernen.ts); bez Aboa samo stationFrei, ostalo uz Abo / probu.
// U navigaciji glavne igre (odluka Kresimira 1. 12. 2026; NEXT_PUBLIC_WIEWEIT_LERNEN=0 skriva); izravno: ?ansicht=lernen.
// 56-01: dijelovi modula su u components/lernen/ (pregled, vožnja, dolazak, kontrola, riječi, brojevi, karta, konstante).
import { useEffect, useState } from "react";
import { Fuss, Kopf } from "./Teile";
import { PfadZeile } from "./Pfad";
import { ZAHLEN_LINIE, ZAHLEN_STATIONEN, zahlWort, zahlenFahrt } from "@/lib/zahlen";
import { klang } from "@/lib/klang";
import { aktuelleSprache, t } from "@/lib/texte";
import { stationFrei, antworten, fahrtBauen, mutterAus, mutterspracheGesetzt, mutterspracheSetzen, standLaden, standSpeichern, kontrolleBauen, kontrolleSpeichern, fahrtAbschliessen, type LernDaten, type LernFrage, type LernStand, type LernStation, type Sprache } from "@/lib/lernen";
import { ZIEL_KLJUC, LINIE_KLJUC, ZAHLEN_FARBE, linienFarbe, zahlAntwort, zahlFertig, useAbo, vorFahrtAus, type VorFahrt } from "./lernen/konstanten";
import { Uebersicht } from "./lernen/Uebersicht";
import { LernAnkunft } from "./lernen/LernAnkunft";
import { KontrolleErgebnis } from "./lernen/KontrolleErgebnis";
import { LernKartaFeld, type LernKartaIgra } from "./lernen/LernKartaFeld";
import { KartenFeld } from "./ui/KartenFeld";
import { lernDatenLaden, lernSaetzeLaden, lernSprachenGespeichert, lernSprachenLaden, lernSprachenUi } from "@/lib/lernenDaten";
import { lernRpc, lernenAbgleichen } from "@/lib/server";
import { lernGeaendert } from "@/lib/lernSync";
import { LernenUvod, lernenUvodOffen } from "./lernen/LernenUvod";
import { LernFahrt } from "./lernen/LernFahrt";

export function LernenAnsicht({ nav }: { nav: React.ReactNode }) {
  // 79: jezici Lernena iz baze (zadnji poznati popis odmah, osvježen u pozadini)
  const [sprachen, setSprachen] = useState<Sprache[]>(() => lernSprachenGespeichert());
  // 90-17: jezik sučelja po jeziku Lernena (zastava u paru „materinji → učim“)
  const [uiVon, setUiVon] = useState<Record<string, string>>({});
  useEffect(() => {
    lernSprachenLaden().then(setSprachen, () => {});
    lernSprachenUi().then(setUiVon, () => {});
  }, []);
  // 90-03: materinji jezik bira se ovdje (prije u Putniku); zadano: jezik sučelja
  const [mutterWahl, setMutterWahl] = useState(() => mutterspracheGesetzt());
  const mutter = mutterAus(mutterWahl || aktuelleSprache(), sprachen);
  const mutterWaehlen = (m: string) => {
    mutterspracheSetzen(m);
    setMutterWahl(m);
  };
  const [daten, setDaten] = useState<LernDaten | null>(null);
  const [voll, setVoll] = useState(false); // 73-08: paketi jezika stigli (do tada samo struktura – izbornik linija)
  const [fehler, setFehler] = useState(false);
  const [ziel, setZiel] = useState<Sprache>(() => {
    try {
      const z = localStorage.getItem(ZIEL_KLJUC) as Sprache | null;
      if (z && lernSprachenGespeichert().includes(z) && z !== mutter) return z;
    } catch {}
    return mutter === "de" ? "en" : "de";
  });
  const [stand, setStand] = useState<LernStand>(() => standLaden(ziel));
  const [fahrt, setFahrt] = useState<LernFrage[] | null>(null);
  // 105-04: usklađivanje s računom pri otvaranju, promjeni jezika, nakon vožnje i kad se veza vrati – nikad tijekom vožnje
  const faehrt = !!fahrt;
  useEffect(() => {
    if (faehrt) return;
    let aktiv = true;
    const gleich = () => void lernenAbgleichen(ziel).then((s) => aktiv && s && setStand(s));
    gleich();
    window.addEventListener("online", gleich);
    return () => {
      aktiv = false;
      window.removeEventListener("online", gleich);
    };
  }, [ziel, faehrt]);
  const [vorFahrt, setVorFahrt] = useState<VorFahrt | null>(null); // stanje prije vožnje (za dolazak: što je novo osvojeno)
  // 60-10 (odluka Kresimira 4. 12. 2026): prvo izbornik linija (bez karte), zatim otvorena linija (karta: vlak do spremljene točke)
  const [menu, setMenu] = useState(true);
  // 94-05: objavljena karta jezika koji se uči (94-07: jedina karta Lernena; null = jezik bez karte)
  const [lernKarta, setLernKarta] = useState<LernKartaIgra | null>(null);
  useEffect(() => {
    let aktiv = true;
    setLernKarta(null);
    lernRpc<LernKartaIgra | null>("lern_karta_lesen", { p_jezik: ziel })
      .then((k) => aktiv && setLernKarta(k?.daten ? k : null))
      .catch(() => {});
    return () => {
      aktiv = false;
    };
  }, [ziel]);
  const [ankunft, setAnkunft] = useState<{ richtig: number; von: number } | null>(null);
  const [kontrolle, setKontrolle] = useState<{ linie: string; zone: string } | null>(null); // vožnja je Kontrolni kolodvor
  const [kErgebnis, setKErgebnis] = useState<{ linie: string; zone: string; richtig: number; von: number } | null>(null);
  const abo = useAbo();
  const [uvod, setUvod] = useState(false); // uvod u Lernen (LernenUvod) – nakon učitavanja, bez neslaganja s prerenderom
  useEffect(() => setUvod(lernenUvodOffen()), []);

  // sadržaj iz baze: samo materinji i ciljni jezik (promjena jezika učita novi paket, stari se briše s uređaja)
  useEffect(() => {
    let aktiv = true;
    setDaten(null);
    setVoll(false);
    setFehler(false);
    lernDatenLaden([mutter, ziel], (d) => aktiv && setDaten((alt) => alt ?? d)).then(
      (d) => aktiv && (setDaten(d), setVoll(true)),
      () => aktiv && setFehler(true)
    );
    return () => {
      aktiv = false;
    };
  }, [mutter, ziel]);
  const zielSetzen = (z: Sprache) => {
    setZiel(z);
    setStand(standLaden(z));
    try {
      localStorage.setItem(ZIEL_KLJUC, z);
    } catch {}
  };
  // 79: ciljni jezik koji admin isključi (ili je sada materinji) → prvi dopušteni
  useEffect(() => {
    if (sprachen.includes(ziel) && ziel !== mutter) return;
    const z = sprachen.find((x) => x !== mutter);
    if (z) zielSetzen(z);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [sprachen, mutter, ziel]);
  const zahlenOk = ziel in zahlWort; // linija Brojevi samo za jezike s brojevima riječima (lib/zahlen.ts)
  // redoslijed kao u izborniku: Brojevi (ako ih jezik ima), pa linije iz baze
  const alleLinien = [...(zahlenOk ? [ZAHLEN_LINIE] : []), ...(daten?.linien.map((l) => l.id) ?? [])];
  const offenNr = (l: string, nr: number) => !!abo || stationFrei(alleLinien, l, nr);
  const offen = (s: LernStation) => offenNr(s.linie, s.nr);
  const [linieWahl, setLinieWahl] = useState<string | null>(() => {
    try {
      return localStorage.getItem(LINIE_KLJUC);
    } catch {
      return null;
    }
  });
  const linie = (linieWahl === ZAHLEN_LINIE && zahlenOk) || daten?.linien.some((l) => l.id === linieWahl) ? linieWahl! : (daten?.linien[0]?.id ?? "06");
  // 73-08b: rečenice (vježba „Lücke“) po liniji – učitavaju se pri otvaranju linije; bez veze vožnja radi i bez njih (druge vrste pitanja)
  const saetzeFuer = (l: string) => (daten ? lernSaetzeLaden(daten, l, [mutter, ziel]).catch(() => {}) : Promise.resolve());
  useEffect(() => {
    if (voll && !menu && linie !== ZAHLEN_LINIE) void saetzeFuer(linie);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [voll, menu, linie, mutter, ziel]);
  const linieSetzen = (l: string) => {
    setLinieWahl(l);
    try {
      localStorage.setItem(LINIE_KLJUC, l);
    } catch {}
  };

  let inhalt: React.ReactNode;
  // Kresimir 13. 12. 2026: uvod u Lernen (jezici + kako se uči) pri prvom ulasku i na zahtjev
  if (uvod && sprachen.length > 1)
    inhalt = (
      <LernenUvod sprachen={sprachen} uiVon={uiVon} mutter={mutter} ziel={ziel} mutterWaehlen={mutterWaehlen} zielSetzen={zielSetzen} fertig={() => setUvod(false)} />
    );
  else if (fehler) inhalt = <p className="meldung">{t("lernen.laden_fehler")}</p>;
  // 73-08: izbornik linija već sa strukturom; otvorena linija, vožnja i dolazak čekaju pakete jezika
  else if (!daten || (!voll && (!menu || fahrt || ankunft || kErgebnis))) inhalt = <p className="leise">{t("allgemein.laedt")}</p>;
  else if (fahrt)
    inhalt = (
      <LernFahrt
        fragen={fahrt}
        stand={stand}
        farbe={linie === ZAHLEN_LINIE ? ZAHLEN_FARBE : linienFarbe(linie)}
        onAntwort={(kod, richtig) => {
          if (kod.startsWith("K:")) return; // Kontrolni kolodvor ne mijenja stupnjeve riječi – rezultat se sprema na kraju
          setStand((st) => {
            const neu = kod.startsWith(`${ZAHLEN_LINIE}:`) ? zahlAntwort(st, kod.slice(ZAHLEN_LINIE.length + 1), richtig) : antworten(st, kod, richtig);
            standSpeichern(ziel, neu);
            lernGeaendert(ziel, kod.startsWith(`${ZAHLEN_LINIE}:`) ? undefined : kod);
            return neu;
          });
        }}
        onEnde={(richtig) => {
          if (kontrolle) {
            setStand((st) => {
              const neu = kontrolleSpeichern(st, kontrolle.linie, kontrolle.zone, richtig, fahrt.length);
              standSpeichern(ziel, neu);
              lernGeaendert(ziel);
              return neu;
            });
            setKErgebnis({ ...kontrolle, richtig, von: fahrt.length });
            setKontrolle(null);
          } else {
            // vlak na liniji (dekoracija): uspješna vožnja (≥ 70 %) = stanica naprijed; brojač vožnji za statistiku
            const anzahl = linie === ZAHLEN_LINIE ? ZAHLEN_STATIONEN.length : daten.stationen.filter((s) => s.linie === linie).length;
            setStand((st) => {
              const neu = fahrtAbschliessen(st, linie, richtig, fahrt.length, anzahl);
              standSpeichern(ziel, neu);
              lernGeaendert(ziel);
              return neu;
            });
            setAnkunft({ richtig, von: fahrt.length });
          }
          setFahrt(null);
        }}
        // 72-07: izlaz iz vožnje u svakom trenutku – odgovori su već spremljeni, vožnja se ne broji (ni Kontrolni kolodvor)
        onAbbrechen={() => {
          setFahrt(null);
          setKontrolle(null);
          setVorFahrt(null);
        }}
      />
    );
  else if (kErgebnis) inhalt = <KontrolleErgebnis {...kErgebnis} weiter={() => setKErgebnis(null)} />;
  else if (ankunft && vorFahrt)
    inhalt = <LernAnkunft daten={daten} stand={stand} karta={lernKarta} vor={vorFahrt} ergebnis={ankunft} weiter={() => setAnkunft(null)} />;
  else
    inhalt = (
      <Uebersicht
        daten={daten}
        stand={stand}
        karta={lernKarta}
        linie={linie}
        linieSetzen={linieSetzen}
        menu={menu}
        oeffnen={(l) => {
          linieSetzen(l);
          setMenu(false);
        }}
        zurueck={() => setMenu(true)}
        mutter={mutter}
        mutterWaehlen={mutterWaehlen}
        uvodNeu={() => setUvod(true)}
        uiVon={uiVon}
        ziel={ziel}
        zielSetzen={zielSetzen}
        sprachen={sprachen}
        zahlenOk={zahlenOk}
        offen={offenNr}
        abo={abo}
        starten={async () => {
          klang("signal"); // polazak
          setVorFahrt(vorFahrtAus(daten, stand, linie));
          if (linie !== ZAHLEN_LINIE) {
            await saetzeFuer(linie); // 73-08b: rečenice linije (obično već učitane pri otvaranju linije)
            return setFahrt(fahrtBauen(daten, stand, linie, mutter, ziel, offen));
          }
          const s = ZAHLEN_STATIONEN.find((x) => !zahlFertig(stand, x.id)) ?? ZAHLEN_STATIONEN[ZAHLEN_STATIONEN.length - 1];
          setFahrt(zahlenFahrt(s, ziel));
        }}
        kontrolleStarten={async (zone) => {
          klang("signal");
          await saetzeFuer(linie);
          setKontrolle({ linie, zone });
          setFahrt(kontrolleBauen(daten, linie, zone, mutter, ziel));
        }}
      />
    );
  // 60-10 / 94-05…07 / 96 (Kresimir 17. 12. 2026): karta jezika (lern_karta) s pan i zoom samo u izborniku linija (cijela mreža) i na otvorenoj
  // liniji; tijekom pitanja traka (LernTraka), na dolasku bez karte. Stara karta Njemačke s gradovima uklonjena (94-07).
  const kartePhase = !daten || fahrt || kErgebnis || ankunft || !lernKarta ? null : !menu ? "linie" : "mreza";
  return (
    <main className={`${kartePhase ? "seite lernen-seite" : "seite ohne-karte lernen-seite"}${fahrt ? " lernen-faehrt" : ""}`}>
      <Kopf nav={nav} />
      {kartePhase && lernKarta && daten && (
        <KartenFeld mini klasse="lernen-karte">
          <LernKartaFeld
            karta={lernKarta}
            daten={daten}
            stand={stand}
            linie={linie}
            cijela={kartePhase === "mreza"}
            oznaka={t("lernen.titel")}
          />
        </KartenFeld>
      )}
      <section className="karte-text lernen">
        <PfadZeile titel={t("lernen.titel")} />
        {inhalt}
      </section>
      <Fuss />
    </main>
  );
}
