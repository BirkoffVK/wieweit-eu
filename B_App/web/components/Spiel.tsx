"use client";
// Igra – ljuska (Sprint 12, odluke Kresimira 20. 11. 2026): jedna aplikacija za sve lige.
//   Spiel        – učitava aktivnu ligu (78-00h2: popis igara i podaci igre iz Workera /daten/*, ništa ugrađeno) i na promjenu lige iznova složi igru
//   SpielAnsicht – prikazi (Heute · Karte · Mehr · Fahrgast · Regeln), dan igre
//   igra dana    – components/spiel/ (Partie, Tagesbilanz, Antworten, Teile, allgemein)
// Adresa: /de/ = Bundesliga (Sprint 60: Regio lige ukinute, Worker stare /de/regio/… šalje na /de/); promjena lige
// u igri mijenja adresu bez ponovnog učitavanja. Kasnije: /liga/<kod> (privatna liga), /duell/<kod> (dvoboj).
// Rückfahrt je izbačen (odluka 20. 11. 2026); stari kod: B_App/web/_tmp/Spiel-vor-refaktoringa-2026-11-20.tsx.txt.
import Pozadina, { useLandFarben } from "./Pozadina";
import { VodicHost } from "./Vodic";
import { Willkommen, willkommenOffen } from "./Willkommen";
import type { SpielInfo } from "@/lib/typen";
import { BedingungenHinweis } from "./Bedingungen";
import { MassnahmenHinweis } from "./Sperre";
import { useCallback, useEffect, useRef, useState } from "react";
import { DUELL_EVENT, SERVER_AKTIV, tageLaden, tageLadeFehler, tageLadeFehlerMerken, igraMerken, spieleSetzen, datumFuerTag, duellDran, gruppeDran, duellLinkAnnehmen, gastErlauben, rechtNachholen, meinStatus, onlineMelden, profilLaden, sprachenEinstellen, zusammenfuehren, type AboStatus } from "@/lib/server";
import { D, SPIEL_ID } from "@/lib/spieldaten";
import { LIGA_EVENT, LIGEN, igrenLaden, igrenListeLaden, ligaAusUrl, ligaInfo, ligaLaden, ligaSetzen, meineGeaendert, meineSpiele, meineSpieleSetzen, sucheljeZa, ortsSpracheLaden, startMerken, type Liga, eigeneMerken, igraUredjaja, igraZaZemlju, izabranaNac, landTitel, startPfad } from "@/lib/liga";
import { ABO_EVENT, ABO_WACHE_EVENT, zahlungAusLink } from "@/lib/abo";
import { tagFehler } from "@/lib/tagplan";
import Navi, { ANSICHTEN, type Ansicht } from "./Navi";
import { FahrgastAnsicht } from "./Fahrgast";
import { ErfolgeAnsicht } from "./Erfolge";
import { StatistikAnsicht, statistikNachWechsel, statistikOeffnen } from "./Statistik";
import { Fuss, Kopf, Marke, TestTag } from "./Teile";
import { KarteAnsicht, RegelnAnsicht } from "./Ansichten";
import { LigenAnsicht } from "./Ligen";
import { LernenAnsicht } from "./Lernen";
import { ANSICHT_EVENT, KontoHinweis, anmeldeHinweisTeile, bereichZeigen, fahrgastOeffnen, hinweisMerken } from "./Konto";
import { familieKodMerken } from "./Familie";
import Partie from "./spiel/Partie";
import { DUELL_OEFFNEN, type DuellOeffnen } from "./Duell";
import { SpielerKarteHost } from "./SpielerKarte";
import { ProslavaHost } from "./Proslava";
import { PfadKontext, type PfadSchritt } from "./Pfad";

// Test 24. 11. 2026: glavne stranice (donja navigacija) i imena u putu „‹ Mehr › Fahrgast“
const OBEN: Ansicht[] = ["heute", "ligen", "duell", "lernen"]; // 26. 11. 2026: bez „Mehr“; Sprint 52: Lernen
const PFAD_NAME: Record<Ansicht, TextKey> = {
  heute: "navi.heute",
  ligen: "navi.freunde",
  duell: "navi.duell",
  mehr: "navi.mehr",
  fahrgast: "pfad.fahrgast",
  regeln: "hilfe.so_funktionierts",
  karte: "pfad.deine_karte",
  erfolge: "pfad.erfolge",
  statistik: "pfad.statistik",
  lernen: "lernen.titel",
};
// stranica otvorena izravno (adresa, Reisen, e-pošta): karta i Erfolge su pod Fahrgast (26. 11. 2026: „Mehr“ više nema)
// 72-05: i Fahrgast / upute otvoreni izravno imaju put „‹ Heute › …“ (na mobitelu inače bez puta, a u donjoj navigaciji ništa označeno)
// 73-08: put = mjesto u strukturi (glavna stranica › Fahrgast › podstranica, najviše tri razine), ne povijest kojom je igrač došao
const strukturPfad = (a: Ansicht, wurzel: Ansicht): Ansicht[] =>
  a === "karte" || a === "erfolge" || a === "statistik" ? [wurzel, "fahrgast"] : a === "fahrgast" || a === "regeln" || a === "mehr" ? [wurzel] : [];
const standardPfad = (a: Ansicht): Ansicht[] => strukturPfad(a, "heute");
import { HEUTE_EVENT, TAG_EVENT, heutigerTag, startTag, tagWunschNehmen, useTestmodus } from "./spiel/allgemein";

import { PSEUDO, fmtDatum, spracheBereit, spracheSetzen, t, uiGespeichert, uiNeu, uiNeuMerken, uiSprache, uiSpracheSetzen, type TextKey } from "@/lib/texte";
import { versionBeiWechsel, versionStarten } from "@/lib/version";
const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";
const text = (e: unknown) => (e instanceof Error ? e.message : String(e));

// 109-08 (B2): prije nego što je jezik zemlje poznat nema teksta („Lädt …“ iz builda bio je njemački svima, a Worker ga ne smije mijenjati)
const LadePunkte = () => (
  <p className="lade-punkte" aria-busy="true">
    <i />
    <i />
    <i />
  </p>
);

function adresseSetzen(l: Liga) {
  const pfad = l.info.pfad; // 44-04: i glavna igra na svojoj putanji (/de/)
  if (window.location.pathname !== pfad || window.location.search) window.history.pushState(null, "", pfad);
}

// 44-05: profil → igre igrača (zastavice) i jezik sučelja izabran na drugom uređaju (profil vrijedi; xx ostaje samo u pregledniku).
// Uspoređuje se sa spremljenim izborom u pregledniku – nakon jednog usklađivanja (ponovno učitavanje) su isti.
function useProfilSprachen() {
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    profilLaden()
      .then((p) => {
        if (!p) return;
        meineSpieleSetzen(p.spiele);
        // 90-11: tri igre igrača upisuju se u profil, da ih vidi i server (meine_spiele, Erfolgi).
        // 87-14e (Kresimir 15. 12. 2026): tri igre = kontinent, Interrail, zemlja (meineSpiele) – profil daje samo zemlju i izabranu IR igru;
        // kad se složene tri razlikuju od profila (nova igra kontinenta ili IR, stari proizvoljni izbor), profil se prepiše.
        const zadane = meineSpiele().map((s) => s.id);
        const spiele = zadane.length ? zadane : (p.spiele ?? []);
        if (zadane.length && JSON.stringify(zadane) !== JSON.stringify(p.spiele ?? []))
          sprachenEinstellen(p.ui_sprache ?? null, zadane)
            .then((r) => meineSpieleSetzen(r.spiele))
            .catch(() => {});
        const lokal = uiGespeichert();
        if (lokal === PSEUDO) return;
        const ui = p.ui_sprache ?? "";
        // 45-03c: izbor s javnih stranica (ili neuspjelo spremanje) – vrijedi preglednik, i ide u profil
        if (uiNeu()) {
          if (ui === lokal) return uiNeuMerken(false);
          sprachenEinstellen(lokal || null, spiele)
            .then(() => uiNeuMerken(false))
            .catch(() => {});
          return;
        }
        if (ui !== lokal) uiSpracheSetzen(ui);
      })
      .catch(() => {});
  }, []);
}

// Sprint 18 (L4): „online“ za Mitspieler – samo ako je igrač uključio; javlja se pri otvaranju, povratku u karticu i svake 4 min
function useOnlineMelden() {
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    const melden = () => {
      if (document.visibilityState === "visible") onlineMelden();
    };
    melden();
    const t = window.setInterval(melden, 4 * 60 * 1000);
    document.addEventListener("visibilitychange", melden);
    return () => {
      window.clearInterval(t);
      document.removeEventListener("visibilitychange", melden);
    };
  }, []);
}

// 105-11 (Kresimir 24. 12. 2026): otkaz ili povrat vidi se bez ponovnog učitavanja igre, ali bez stalnih upita: provjerava se samo 30 min nakon što
// pretplatnik otvori stranicu pretplate ili Paddleov portal (ABO_WACHE_EVENT) – pri povratku u karticu, 15 s poslije i svake 2 min – i prestaje
// čim se nešto promijeni (ABO_EVENT osvježi ekrane). Istek i promjene bez igrača vide se pri sljedećem otvaranju igre.
const WACHE_MS = 30 * 60 * 1000;
function useAboWache() {
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    let zadnje: string | null = null;
    let bis = 0;
    let iv = 0;
    let kasnije = 0;
    const kraj = () => {
      bis = 0;
      window.clearInterval(iv);
      window.clearTimeout(kasnije);
    };
    const provjeri = () => {
      if (!bis) return;
      if (Date.now() > bis) return kraj();
      if (document.visibilityState !== "visible") return;
      meinStatus()
        .then((st) => {
          if (!bis || !st) return; // bez veze ostaje zadnje poznato stanje
          const novo = JSON.stringify([st.premium, st.abo, st.probe, st.familie ?? null]);
          const promjena = zadnje !== null && zadnje !== novo;
          zadnje = novo;
          if (!promjena) return;
          kraj();
          window.dispatchEvent(new CustomEvent(ABO_EVENT));
        })
        .catch(() => {});
    };
    const start = () => {
      kraj();
      zadnje = null;
      bis = Date.now() + WACHE_MS;
      provjeri();
      iv = window.setInterval(provjeri, 2 * 60 * 1000);
    };
    const sichtbar = () => {
      if (!bis || document.visibilityState !== "visible") return;
      window.clearTimeout(kasnije);
      provjeri();
      kasnije = window.setTimeout(provjeri, 15 * 1000);
    };
    window.addEventListener(ABO_WACHE_EVENT, start);
    document.addEventListener("visibilitychange", sichtbar);
    return () => {
      kraj();
      window.removeEventListener(ABO_WACHE_EVENT, start);
      document.removeEventListener("visibilitychange", sichtbar);
    };
  }, []);
}

// Sprint 19c: „Du bist dran“ (duel) – broj na 👥 Freunde; pri otvaranju, povratku u karticu, svake 2 min i nakon radnje u duelu.
// Gost i baza bez Sprinta 19b: 0 bez greške.
// Sprint 37-05: isti način i za grupne izazove (oznaka na 👥 Freunde); bez migracije 37-05 → 0
function useDuellDran(abfrage: () => Promise<number> = duellDran): number {
  const [n, setN] = useState(0);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    const laden = () => {
      if (document.visibilityState === "visible")
        abfrage()
          .then((x) => setN(x ?? 0))
          .catch(() => setN(0));
    };
    laden();
    const t = window.setInterval(laden, 2 * 60 * 1000);
    document.addEventListener("visibilitychange", laden);
    window.addEventListener(DUELL_EVENT, laden);
    return () => {
      window.clearInterval(t);
      document.removeEventListener("visibilitychange", laden);
      window.removeEventListener(DUELL_EVENT, laden);
    };
  }, []);
  return n;
}

export default function Spiel({ startLiga }: { startLiga?: string }) {
  useOnlineMelden();
  useAboWache();
  useProfilSprachen();
  useLandFarben(); // 90-14: --land-a/b/c (naglasak u boji zemlje izabrane igre)
  const [liga, setLiga] = useState<string | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  // 106-05: novi igrač bez izabrane zemlje – samo izbor zemlje, bez ijedne igre (ziel = KO / IR igra iz poveznice)
  // 109-05: i na adresi zemlje (/hr/) – predlozena = ta zemlja, prva na popisu; račun gosta nastaje tek nakon izbora
  const [ulaz, setUlaz] = useState<{ ziel?: SpielInfo; predlozena?: SpielInfo } | null>(null);

  // 78-00h2: id null = igra iz adrese, "" = glavna igra (HAUPT) – oboje tek nakon popisa igara iz Workera
  const wechseln = useCallback(async (id: string | null, adresse: boolean) => {
    try {
      // 78-00h2: popis igara, pa usporedo izabrana igra i glavna igra (HAUPT) – obje prije prvog prikaza
      await igrenListeLaden();
      let ziel = id === null ? ligaAusUrl(window.location.pathname, window.location.search) : id || LIGEN[0]?.id || "";
      if (id === null) {
        // 106-05 (P3, P4a): „/“ nema igru, a KO / IR igra vrijedi samo igraču čija joj zemlja pripada – inače njegova nacionalna igra.
        // Tko još nema zemlju, najprije je bira; bez tog ekrana (stari igrač s praznim preglednikom, isključen u adminu) igra uređaja.
        const korijen = window.location.pathname.replace(BASIS, "").split("/").filter(Boolean).length === 0;
        const trazena = korijen ? undefined : ligaInfo(ziel);
        const mitLand = !!trazena && (trazena.razina ?? "nac") !== "nac";
        const nac = izabranaNac();
        if (!nac && willkommenOffen()) {
          const predlozena = korijen || mitLand ? igraUredjaja() : trazena;
          const jezik = predlozena?.sprache ?? "en-GB";
          await spracheBereit(jezik, predlozena?.sprachen);
          spracheSetzen(jezik, predlozena?.zeitzone);
          document.title = landTitel(korijen || mitLand ? undefined : trazena);
          return setUlaz({ ziel: mitLand ? trazena : undefined, predlozena });
        }
        if (korijen || mitLand) {
          const moja = nac ?? igraUredjaja() ?? LIGEN.find((s) => s.sprache === "en-GB" && (s.razina ?? "nac") === "nac" && !s.zu);
          if (moja && (korijen || !igraZaZemlju(trazena!, moja))) {
            ziel = moja.id;
            window.history.replaceState(null, "", `${moja.pfad}${window.location.search}${window.location.hash}`);
          }
        }
      }
      if (SERVER_AKTIV) rechtNachholen().catch(() => {});
      const [l] = await Promise.all([ligaLaden(ziel), igrenLaden()]);
      // 44-01: jezik sučelja i jezik igre prije prvog prikaza; 84-01: sučelje samo iz jezika igre; 16. 12.: KO / IR – jezici nacionalne igre igrača
      const su = sucheljeZa(l.info);
      await spracheBereit(su.sprache, su.sprachen);
      // 109-08: jezik zemlje već ovdje, prije gosta – rečenica uz provjeru robota i poruke inače su njemačke do ligaSetzen
      spracheSetzen(su.sprache, l.info.zeitzone);
      gastErlauben(); // 109-05: zemlja je poznata – gost smije nastati
      // 64-03d: nazivi i tekstovi kolodvora na jeziku sučelja; 16. 12.: jezik koji se stvarno pokazuje (izbor ili jezik nacionalne igre) –
      // prazan izbor („kao igra“) je na KO / IR ostavljao jezik karte (KO-EU: engleski)
      // Sprint 100-04 (23. 12. 2026): nazivi i dani usporedo; nazivi zadržavaju prikaz najviše 1 s (stignu li kasnije, upisuju se u iste
      // objekte kolodvora i vide se od sljedećeg crtanja)
      await Promise.all([
        Promise.race([ortsSpracheLaden(l, uiSprache() || su.sprache || ""), new Promise((ok) => setTimeout(ok, 1000))]),
        tageLaden(l.id, l.D).catch((e) => tageLadeFehlerMerken(l.D, text(e))), // 61-04 / 77-08: dani igre iz rasporeda (pitanja na jeziku igre)
      ]);
      ligaSetzen(l);
      startMerken(); // 44-04: „/“ sljedeći put vodi u ovu igru
      eigeneMerken(l.id); // 89: prva igra = zemlja igrača (zadane tri igre)
      igraMerken(l.id); // 77-08: igra u profil (jezik duela)
      // 16. 12. 2026: otvorena nacionalna igra je zemlja igrača – nova trojka (KO · IR · zemlja) odmah lokalno i u profil (duel, Erfolgi)
      const nove = meineGeaendert();
      if (nove) {
        meineSpieleSetzen(nove);
        if (SERVER_AKTIV) spieleSetzen(nove).catch(() => {});
      }
      document.title = landTitel(l.info); // 109-02
      setFehler(null);
      setUlaz(null);
      setLiga(l.id);
      if (adresse) adresseSetzen(l);
      window.scrollTo(0, 0);
    } catch (e) {
      setFehler(text(e));
    }
  }, []);

  useEffect(() => {
    // Paddle: poveznica za plaćanje ili promjenu kartice (?_ptxn=) – odmah, prije izbora zemlje i provjere robota (kupac može biti na novom uređaju)
    zahlungAusLink(() => window.dispatchEvent(new CustomEvent(ABO_EVENT)));
    wechseln(startLiga ?? null, false);
    // prekinuto spajanje računa (prijava na postojeći račun): ponoviti, pa učitati vožnje računa
    if (SERVER_AKTIV)
      zusammenfuehren()
        .then((r) => {
          if (!r) return;
          hinweisMerken(anmeldeHinweisTeile(r));
          window.location.reload();
        })
        .catch(() => {});
    const f = (e: Event) => wechseln((e as CustomEvent<string>).detail, true);
    // natrag/naprijed u pregledniku: liga iz adrese
    const zurueck = () => wechseln(null, false);
    window.addEventListener(LIGA_EVENT, f);
    window.addEventListener("popstate", zurueck);
    return () => {
      window.removeEventListener(LIGA_EVENT, f);
      window.removeEventListener("popstate", zurueck);
    };
  }, [wechseln, startLiga]);

  if (fehler)
    return (
      <main className="seite ohne-karte">
        <header className="kopf">
          <Marke />
        </header>
        <section className="karte-text">
          <p className="meldung">{fehler}</p>
          <button className="knopf" onClick={() => wechseln("", true)}>
            {t("spiel.zur_bundesliga")}
          </button>
        </section>
      </main>
    );
  if (!liga && ulaz)
    return (
      <main className="seite ohne-karte">
        <header className="kopf">
          <Marke />
        </header>
        <Willkommen ulaz ziel={ulaz.ziel} predlozena={ulaz.predlozena} />
      </main>
    );
  if (!liga)
    return (
      <main className="seite">
        <LadePunkte />
      </main>
    );
  // nova liga = nova igra (sve stanje dana, prikaz, spremljeni ključevi su po ligi)
  return <SpielAnsicht key={liga} />;
}

function SpielAnsicht() {
  const TESTMODUS = useTestmodus(); // Sprint 39: samo testeri
  useEffect(() => versionStarten(), []); // Sprint 40: automatsko osvježavanje na novu verziju
  const [tagNr, setTagNr] = useState<number | null>(null);
  useEffect(() => {
    const p = new URLSearchParams(window.location.search).get("tag");
    const n = p ? parseInt(p, 10) : NaN;
    const w = tagWunschNehmen(); // 37-13: dan iz Fahrtenbucha druge lige
    // Sprint 39: ?tag=N u budućnost samo u Testmodusu (nalaz 37-13); pri učitavanju Testmodus još nije poznat → ograniči na danas
    setTagNr(n >= 1 ? (TESTMODUS ? n : Math.min(n, heutigerTag())) : (w ?? startTag())); // startTag: vožnja prekinuta oko ponoći
    if (w != null && !(n >= 1)) window.history.replaceState(null, "", `${window.location.pathname}?tag=${w}`);
  }, []);
  // 37-13 (odluka Kresimira 27. 11. 2026): ponovna vožnja – drugi dan iste lige (Fahrtenbuch, „Zurück zu heute“)
  useEffect(() => {
    const f = (e: Event) => {
      const n = (e as CustomEvent<number>).detail;
      const heute = heutigerTag();
      window.history.replaceState(null, "", n === heute ? window.location.pathname : `${window.location.pathname}?tag=${n}`);
      setTagNr(n);
      setAnsicht("heute");
      setPfad([]);
      window.scrollTo(0, 0);
    };
    window.addEventListener(TAG_EVENT, f);
    return () => window.removeEventListener(TAG_EVENT, f);
  }, []);
  const [ansicht, setAnsicht] = useState<Ansicht>("heute");
  // Test 24. 11. 2026 (odluke Kresimira): put do podstranice („‹ Heute › Fahrgast“) – roditelj je stranica s koje je igrač došao
  const [pfad, setPfad] = useState<Ansicht[]>([]);
  const stand = useRef({ ansicht, pfad });
  stand.current = { ansicht, pfad };
  // Sprint 13: pozivnica u ligu (…/?einladung=KOD) otvara prikaz Ligen s karticom pozivnice
  const [einladung, setEinladung] = useState<string | null>(null);
  const [duellStart, setDuellStart] = useState<string | null>(null); // Sprint 28: duel iz poveznice
  const [duellLinkFehler, setDuellLinkFehler] = useState<string | null>(null);
  const [duellSuchen, setDuellSuchen] = useState(false); // varijanta C: „Duell starten“ s početne
  // 04e: stranice Workera (Reisen) vode natrag u igru s ?ansicht=karte|mehr|fahrgast|regeln|ligen
  useEffect(() => {
    const q = new URLSearchParams(window.location.search);
    // 96-11: promjena igre iz Statistike – Statistika ostaje otvorena (izabrana igra i kartica u Statistik.tsx)
    const a = statistikNachWechsel() ? "statistik" : q.get("ansicht");
    if (a && (ANSICHTEN as string[]).includes(a)) {
      setAnsicht(a as Ansicht);
      setPfad(standardPfad(a as Ansicht));
    }
    // Sprint 15 (A2): ?ansicht=fahrgast&bereich=abo skoči na odjeljak (npr. poveznica iz e-pošte o kraju probe)
    const b = q.get("bereich");
    if (a === "fahrgast" && b) bereichZeigen(b);
    // 90-05: stare poveznice na putni dnevnik (?ansicht=fahrgast&fahrt=…) – dnevnik je kartica Statistike
    if (a === "fahrgast" && q.get("fahrt")) statistikOeffnen("kalender");
    // Sprint 28 (E3): izazov u duel poveznicom (…/?duell=KOD) – preuzme duel i otvori ga u prikazu Ligen
    const dk = q.get("duell")?.toUpperCase().replace(/[^A-Z0-9]/g, "");
    if (dk && dk.length === 8) {
      setAnsicht("duell");
      duellLinkAnnehmen(dk)
        .then((id) => setDuellStart(id))
        .catch((err) => setDuellLinkFehler(err instanceof Error ? err.message : String(err)))
        .finally(() => {
          q.delete("duell");
          window.history.replaceState(null, "", `${window.location.pathname}${q.toString() ? `?${q}` : ""}`);
        });
    }
    const e = q.get("einladung")?.toUpperCase().replace(/[^A-Z0-9]/g, "");
    if (e && e.length === 6) {
      setEinladung(e);
      setAnsicht("ligen");
    }
    // Sprint 104: poziv u obitelj (…/?familie=KOD) – kod se pamti, Fahrgast › Abo pokazuje pozivnicu (Familie.tsx)
    const fk = q.get("familie")?.toUpperCase().replace(/[^A-Z0-9]/g, "");
    if (fk && fk.length === 8) {
      familieKodMerken(fk);
      q.delete("familie");
      window.history.replaceState(null, "", `${window.location.pathname}${q.toString() ? `?${q}` : ""}`);
      setTimeout(() => fahrgastOeffnen("abo"), 0);
    }
  }, []);
  const einladungFertig = () => {
    setEinladung(null);
    const q = new URLSearchParams(window.location.search);
    q.delete("einladung");
    window.history.replaceState(null, "", `${window.location.pathname}${q.toString() ? `?${q}` : ""}`);
  };
  const [fokus, setFokus] = useState(false); // dok je pitanje otvoreno, navigacija se skriva
  // 109-02: tekst o igri (#landseite, puni ga Worker) samo na Heute prije i nakon vožnje, i samo za zemlju s kojom je stranica otvorena
  const [mirno, setMirno] = useState(true);
  useEffect(() => {
    const el = document.getElementById("landseite");
    if (el) el.hidden = !(ansicht === "heute" && mirno && el.dataset.pfad === startPfad());
  }, [ansicht, mirno]);
  const duellDranZahl = useDuellDran();
  const gruppeDranZahl = useDuellDran(gruppeDran);
  // ikona računa u zaglavlju traži prikaz (npr. „mehr“)
  // Sprint 29 (D2): svaki prikaz ima adresu (?ansicht=…) i unos u povijesti – tipka „natrag“ vraća prethodni prikaz
  const ansichtSetzen = useCallback((a: Ansicht, ersetzen = false, neuPfad?: Ansicht[]) => {
    const { ansicht: jetzt, pfad: alt } = stand.current;
    // glavna stranica: bez puta; podstranica: put = dosadašnji put + stranica s koje se dolazi (bez ponavljanja)
    let p: Ansicht[] = [];
    if (neuPfad) p = neuPfad;
    else if (!OBEN.includes(a)) p = a === jetzt ? alt : strukturPfad(a, OBEN.includes(jetzt) ? jetzt : (alt[0] ?? "heute"));
    setAnsicht(a);
    setPfad(p);
    const q = new URLSearchParams(window.location.search);
    if (a === "heute") q.delete("ansicht");
    else q.set("ansicht", a);
    if (a !== "statistik") q.delete("tab"); // 106-15: kartica Statistika ne ostaje u adresi druge stranice
    const url = `${window.location.pathname}${q.toString() ? `?${q}` : ""}`;
    if (ersetzen) window.history.replaceState({ ansicht: a, pfad: p }, "", url);
    else if (url !== `${window.location.pathname}${window.location.search}`) window.history.pushState({ ansicht: a, pfad: p, app: true }, "", url);
    window.scrollTo(0, 0);
    versionBeiWechsel(); // Sprint 40: nova verzija pri promjeni prikaza (ako ništa nije u tijeku)
  }, []);
  // korak puta: 73-08 – put je struktura, ne povijest, pa se ide na tu stranicu (novi unos u povijesti), a ne n koraka natrag
  const pfadGehen = useCallback(
    (k: number) => {
      const { pfad: p } = stand.current;
      const ziel = p[k];
      if (!ziel) return;
      ansichtSetzen(ziel, false, p.slice(0, k));
    },
    [ansichtSetzen]
  );
  useEffect(() => {
    const zurueck = (ev: PopStateEvent) => {
      const a = new URLSearchParams(window.location.search).get("ansicht");
      const neu = a && (ANSICHTEN as string[]).includes(a) ? (a as Ansicht) : "heute";
      setAnsicht(neu);
      const st = ev.state as { pfad?: Ansicht[] } | null;
      setPfad(Array.isArray(st?.pfad) ? st.pfad : standardPfad(neu));
      window.scrollTo(0, 0);
      versionBeiWechsel();
    };
    window.addEventListener("popstate", zurueck);
    return () => window.removeEventListener("popstate", zurueck);
  }, []);
  // ikona računa u zaglavlju traži prikaz (npr. „mehr“)
  useEffect(() => {
    const f = (e: Event) => {
      setDuellStart(null);
      setDuellSuchen(false);
      ansichtSetzen((e as CustomEvent<Ansicht>).detail);
    };
    // varijanta C (25. 11. 2026): s početne u prikaz Duell – određeni duel ili odmah traženje protivnika
    const d = (e: Event) => {
      const o = (e as CustomEvent<DuellOeffnen>).detail ?? {};
      ansichtSetzen("duell");
      setDuellStart(o.id ?? null);
      setDuellSuchen(!!o.suchen && !o.id);
    };
    window.addEventListener(ANSICHT_EVENT, f);
    window.addEventListener(DUELL_OEFFNEN, d);
    return () => {
      window.removeEventListener(ANSICHT_EVENT, f);
      window.removeEventListener(DUELL_OEFFNEN, d);
    };
  }, [ansichtSetzen]);
  // navigacija: obični ulaz u prikaz (bez duela s početne); „Heute“ vraća na početnu i s Tagesbilanza (C2)
  const navSetzen = useCallback(
    (a: Ansicht) => {
      setDuellStart(null);
      setDuellSuchen(false);
      if (a === "heute") {
        // 22. 12. 2026: „Danas“ uvijek vodi na današnji dan – i nakon ponovne vožnje starijeg dana i kad je kartica otvorena od prije ponoći
        const q = new URLSearchParams(window.location.search);
        q.delete("tag");
        window.history.replaceState(window.history.state, "", `${window.location.pathname}${q.toString() ? `?${q}` : ""}`);
        setTagNr(heutigerTag());
        window.dispatchEvent(new Event(HEUTE_EVENT));
      }
      ansichtSetzen(a);
    },
    [ansichtSetzen]
  );
  if (tagNr == null)
    return (
      <main className="seite">
        <LadePunkte />
      </main>
    );
  const wechsleTag = (n: number) => {
    window.history.replaceState(null, "", `?tag=${n}`);
    setTagNr(n);
    setAnsicht("heute");
  };
  const schritte: PfadSchritt[] = pfad.map((a, k) => ({ text: t(PFAD_NAME[a]), gehe: () => pfadGehen(k) }));
  const nav = (
    <Navi
      // na podstranici svijetli glavna stranica s koje je igrač došao
      aktiv={OBEN.includes(ansicht) ? ansicht : (pfad[0] ?? ansicht)}
      setAktiv={navSetzen}
      // Test 24. 11. (Kresimir): i za vrijeme pitanja igrač smije otići (Heute, Freunde, Mehr …) – navigacija ostaje vidljiva;
      // na mobitelu se skriva samo dok je tipkovnica otvorena (CSS .seite.tippt)
      versteckt={false}
      marke={{ duell: duellDranZahl, ligen: gruppeDranZahl }}
    />
  );
  // račun, vodič i obavijesti – i kad dan nema vožnje (109-08 A3: bez njih se ondje nisu otvarali „?“ ni prijava)
  const dodaci = (
    <>
      <KontoHinweis />
      {/* Sprint 37-03: kartica igrača – otvara se s bilo kojeg imena */}
      <SpielerKarteHost />
      {/* Sprint 37-08: proslava novog Erfolga – najviše jedna dnevno */}
      <ProslavaHost />
      {/* Sprint 88: vodič kroz igru (novi igrač, ili ❓ „Kako se igra“) */}
      <VodicHost />
      {/* prvo pokretanje: zemlja i jezik (prije vodiča) */}
      <Willkommen />
      {/* 105-06: nova verzija uvjeta, najmanje 30 dana prije */}
      <BedingungenHinweis />
      {/* 105-07: uklonjen nadimak ili naziv lige */}
      <MassnahmenHinweis />
    </>
  );
  // za ovaj dan još nema plana ili plan nije valjan (Sprint 60: jedna trasa Von → cilj)
  const planFehler = tagFehler(D.tage[tagNr - 1]);
  // 109-08 (A3): dani se nisu učitali (provjera robota, mreža) – prava poruka i novi pokušaj, ne „Još nema voznog reda“
  const ladeFehler = D.tage.length ? null : tageLadeFehler(D);
  if (planFehler && ansicht === "heute")
    return (
      <PfadKontext.Provider value={schritte}>
      {dodaci}
      <main className="seite ohne-karte">
        <Kopf nav={nav} />
        <section className="karte-text">
          <h1 className="ansicht-titel">{fmtDatum(`${datumFuerTag(tagNr)}T12:00:00Z`, { weekday: "long", day: "numeric", month: "long", timeZone: "UTC" })}</h1>
          {ladeFehler ? (
            <>
              <p className="meldung">{ladeFehler}</p>
              <button className="knopf" onClick={() => window.location.reload()}>
                {t("fehler.neu_laden")}
              </button>
            </>
          ) : (
            <p>
              {D.tage[tagNr - 1]
                ? t("spiel.fahrplan_ungueltig", { fehler: planFehler })
                : t("spiel.kein_fahrplan")}{" "}
              {D.tage.length ? t("spiel.vorbereitet_tage", { n: D.tage.length }) : ""}
            </p>
          )}
          {TESTMODUS && D.tage.length > 0 && <TestTag tagNr={Math.min(Math.max(tagNr, 1), D.tage.length)} wechsleTag={wechsleTag} />}
        </section>
        <Fuss />
      </main>
      </PfadKontext.Provider>
    );
  // igra dana ostaje montirana (skrivena) dok su otvoreni drugi prikazi, da se stanje ne izgubi
  return (
    <PfadKontext.Provider value={schritte}>
      {dodaci}
      {/* 86-03: pozadina u bojama zemlje. 90-13 (O4): na svim prikazima (Freunde, Duel, Statistika, Postignuća, Lernen, ❓) – uvijek zemlja izabrane igre;
          bez nje samo velika karta (Karte – karta zemlje je ondje sadržaj). Mala karta s vožnjom samo na Heute dok vožnja traje (Pozadina mitFahrt). */}
      {ansicht !== "karte" && <Pozadina mitFahrt={ansicht === "heute"} />}
      <div hidden={ansicht !== "heute"}>
        {planFehler ? null : (
          <Partie
            key={tagNr}
            tagNr={tagNr}
            wechsleTag={wechsleTag}
            nav={nav}
            aktiv={ansicht === "heute"}
            meldePhase={(p) => {
              setFokus(p === "lesen" || p === "frage");
              setMirno(p === "start" || p === "ende");
            }}
          />
        )}
      </div>
      {ansicht === "ligen" && <LigenAnsicht nav={nav} einladung={einladung} einladungFertig={einladungFertig} />}
      {/* Sprint 29 (D1): Duell kao vlastiti prikaz */}
      {ansicht === "duell" && <LigenAnsicht nav={nav} modus="duell" duellStart={duellStart} duellLinkFehler={duellLinkFehler} duellSuchen={duellSuchen} />}
      {ansicht === "karte" && <KarteAnsicht nav={nav} />}
      {ansicht === "regeln" && <RegelnAnsicht nav={nav} />}
      {/* 26. 11. 2026: stara adresa ?ansicht=mehr vodi na Fahrgast (tamo su Test i „Sponsor werden“) */}
      {(ansicht === "fahrgast" || ansicht === "mehr") && <FahrgastAnsicht nav={nav} tagNr={tagNr} wechsleTag={wechsleTag} />}
      {ansicht === "erfolge" && <ErfolgeAnsicht nav={nav} />}
      {ansicht === "statistik" && <StatistikAnsicht nav={nav} />}
      {/* Sprint 52: mod učenja jezika (prototip) */}
      {ansicht === "lernen" && <LernenAnsicht nav={nav} />}
    </PfadKontext.Provider>
  );
}
