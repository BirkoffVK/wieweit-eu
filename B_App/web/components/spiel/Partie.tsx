"use client";
// Sprint 12 – igra dana (iz starog Spiel.tsx): Tagesdreieck → pitanja → vožnja → Tagesbilanz.
// Samo Hinfahrt (odluka Kresimira 20. 11. 2026). Podaci aktivne lige (lib/spieldaten.ts) čitaju se pri iscrtavanju.
// Supabase način (02c, 03d, 04a): prepoznavanje na serveru, službena vožnja dana, osvježavanje, kandidatura.
import { EnterTaste } from "../ui/EnterTaste";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { FahrzeugBild } from "../FahrzeugBild";
import Karte, { type FelderZustand, type Kamera, type Strecke } from "../Karte";
import { Fuss, TestTag } from "../Teile";
import { SperreHinweis, useSperre } from "../Sperre";
import type { Ergebnis, Frage } from "@/lib/typen";
import { erkennen, indexBauen, normalisieren } from "@/lib/erkennen";
import { fahrzeugById, kleinAufPfad, ortBei, pfadAusIds, pfadFinden } from "@/lib/netz";
import { eroberteIds, feldFolge, moeglicheIds } from "@/lib/felder";
import { ergebnisLoeschen, ergebnisSpeichern, heuteDatum } from "@/lib/speicher";
import { hinEndeBerechnen, hinPfad, kmFuer, summe, testAntwort as testAntwortAus, type Ende } from "@/lib/fahrt";
import {
  SERVER_AKTIV,
  datumFuerTag,
  eingabeAus,
  neueId,
  serverAntwort,
  serverFahrt,
  serverHin,
  serverKandidat,
  type ServerFahrt,
} from "@/lib/server";
import { D, FM, SPEICHER_PREFIX, SPIEL_ID, ST, kmText } from "@/lib/spieldaten";
import { zieleVon } from "@/lib/dreieck";
import {
  LEER,
  TAG_EVENT,
  useTestmodus,
  hinFragen,
  heutigerTag,
  neueFelder,
  paarKey,
  segmenteAus,
  signatur,
  speicherKey,
  type Gespeichert,
  type Offen,
  type Phase,
  type Speicher,
} from "./allgemein";
import { FragenZaehler, FrageText, KartenRahmen, Legende, SpeicherHinweis, SpielKopf, StadtKarte, StartZaehler, Wegweiser } from "./Teile";
import { LigaLeiste } from "../LigaWahl";
import Tagesbilanz from "./Tagesbilanz";
import { DuellLeiste } from "./HeuteDuell";
import { SponsorFuer } from "../Sponsor";
import { fahrzeugKlang, klang, klangVorladen } from "@/lib/klang";
import { BahnhofLink } from "../BahnhofLink";
import { Tipp } from "../Tipp"; // Sprint 27 (A3) ⓘ, od 25. 11. 2026 zajednička komponenta

import { t, tx, fmtZahl } from "@/lib/texte";
import { useVersionSperre } from "@/lib/version";
const INTRO_KEY = "wieweit:intro:gesehen";

// Sprint 27 (A1, odluka Kresimira 24. 11. 2026): uvod u 3 koraka s primjerom; pravilo 1.7 – po jedna kratka rečenica
function Einfuehrung({ fertig }: { fertig: () => void }) {
  return (
    <section className="kasten betont einfuehrung" aria-labelledby="einf-titel">
      <h2 id="einf-titel">{t("intro.titel")}</h2>
      <ol>
        <li>
          <span aria-hidden>❓</span> {t("intro.p1")}
        </li>
        <li>
          <span aria-hidden>🚀</span> {t("intro.p2")}
        </li>
        <li>
          <span aria-hidden>🗺️</span> {t("intro.p3")}
        </li>
      </ol>
      <button className="knopf haupt gross" onClick={fertig}>
        {t("intro.los")}
      </button>
    </section>
  );
}

// Sprint 27 (B5, odluka Kresimira 24. 11. 2026): rijetkost odgovora riječju (45-P4: rijetkost s popisa, rezultat konačan odmah)
// Test 24. 11. 2026: „0,4 % der Fahrgäste“ (udio današnjih vožnji s tim odgovorom)
function anteilText(x: number): string {
  const p = x * 100;
  if (p > 0 && p < 0.1) return t("fahrt.anteil_unter");
  return t("fahrt.anteil", { n: fmtZahl(p, { maximumFractionDigits: p < 10 ? 1 : 0 }) });
}

function seltenWort(a: { s: number } | undefined, jackpot: boolean): string {
  if (jackpot) return t("selten.rakete");
  const s = a?.s ?? 0;
  return s >= 0.8 ? t("selten.sehr_selten") : s >= 0.55 ? t("selten.selten") : s >= 0.3 ? t("selten.mittel") : t("selten.haeufig");
}

export default function Partie({
  tagNr,
  wechsleTag,
  nav,
  aktiv,
  meldePhase,
}: {
  tagNr: number;
  wechsleTag: (n: number) => void;
  nav: React.ReactNode;
  aktiv: boolean; // igra je vidljiva (nije otvoren drugi prikaz)
  meldePhase: (p: Phase) => void;
}) {
  const TESTMODUS = useTestmodus(); // Sprint 39: samo testeri
  const tag = D.tage[tagNr - 1];
  const R = D.regeln;

  // Tagesdreieck: korak 1 polazište, korak 2 jedno od dva odredišta; `gewaehlt` = što je igrač stvarno izabrao
  const [sel, setSel] = useState({ von: tag.stationen[0], nach: zieleVon(tag, tag.stationen[0])[0] });
  const [gewaehlt, setGewaehlt] = useState({ von: false, nach: false });
  const [phase, setPhase] = useState<Phase>("start");
  // Sprint 58 (odluka Kresimira 2. 12. 2026): vožnja upravo završena → Tagesbilanz otvara Fahrtenbuch i pomiče se na njega
  const [frisch, setFrisch] = useState(false);
  useEffect(() => setFrisch(false), [tagNr]);
  useVersionSperre(phase === "lesen" || phase === "frage" || phase === "fahrt" || phase === "karte"); // Sprint 40: ne usred vožnje
  // Odluka Kresimira 26. 11. 2026: C2 uklonjen – poslije današnje vožnje početna je uvijek Tagesbilanz
  const [i, setI] = useState(0);
  const [erg, setErg] = useState<Ergebnis[]>([]);
  const [pos, setPos] = useState(0); // km duž trase od početka
  const [posAnim, setPosAnim] = useState(0);
  const [posZiel, setPosZiel] = useState(0);
  const [hinEnde, setHinEnde] = useState<Ende | null>(null);
  const [jetzt, setJetzt] = useState(() => Date.now());
  const [deadline, setDeadline] = useState(0);
  const [eingabe, setEingabe] = useState("");
  const [meldung, setMeldung] = useState<string | null>(null);
  const [vorschlag, setVorschlag] = useState<number | null>(null);
  const [testInfo, setTestInfo] = useState<string | null>(null); // Testmodus: zašto je unos prihvaćen/odbijen
  const [kamera, setKamera] = useState<Kamera>("folgt");
  // Sprint 27 (A1): uvod pri prvom dolasku (jednom po pregledniku)
  const [introGesehen, setIntroGesehen] = useState(true); // nakon učitavanja (bez neslaganja s prerenderom)
  useEffect(() => {
    try {
      if (!localStorage.getItem(INTRO_KEY)) setIntroGesehen(false);
    } catch {}
  }, []);
  const introFertig = () => {
    try {
      localStorage.setItem(INTRO_KEY, "1");
    } catch {}
    setIntroGesehen(true);
  };
  const [tippt, setTippt] = useState(false); // polje za unos u fokusu (na mobitelu: tipkovnica otvorena)
  // Test 24. 11. 2026 (Kresimir, Android): kad se otvori tipkovnica, karta i redak „wo“ nestanu, a preglednik zadrži stari
  // pomak – pitanje i polje odu iznad vidljivog dijela. Zato se tada stranica vrati na vrh (pitanje + polje ostaju vidljivi),
  // i još jednom kad tipkovnica promijeni visinu prozora (visualViewport) – samo na dodirnim zaslonima
  // Test 1. 12. 2026 (tablet u landscapeu): isto i na širim dodirnim zaslonima – tipkovnica tamo zauzme pola visine
  useEffect(() => {
    if (!tippt || !window.matchMedia("(pointer: coarse)").matches) return;
    const nachOben = () => window.scrollTo({ top: 0, behavior: "auto" });
    const raf = requestAnimationFrame(nachOben);
    const t = window.setTimeout(nachOben, 350);
    const vv = window.visualViewport;
    vv?.addEventListener("resize", nachOben);
    return () => {
      cancelAnimationFrame(raf);
      window.clearTimeout(t);
      vv?.removeEventListener("resize", nachOben);
    };
  }, [tippt]);
  const posVor = useRef(0);
  // Test 24. 11. 2026 (odluke Kresimira): bez međuzaslona – nakon odgovora odmah sljedeće pitanje; vozilo vozi na maloj karti
  // za vrijeme čitanja, a ispod karte stoji obavijest o prethodnom odgovoru (rezultat + novi kolodvori)
  const [anim, setAnim] = useState<{ idx: number; bis: number; nr: number } | null>(null);
  const [hinweisAlt, setHinweisAlt] = useState<{ i: number; neu: string[]; ziel: boolean } | null>(null);
  const posAnimRef = useRef(0);
  const weiterRef = useRef<() => void>(() => {});
  // ---------- Supabase (Sprint 02c) ----------
  const heute = tagNr === heutigerTag();
  const datum = datumFuerTag(tagNr);
  const sperre = useSperre(); // 45-02c2c: vlastita blokada (tvrda zaključava službenu vožnju)
  const [speicher, setSpeicher] = useState<Speicher>(SERVER_AKTIV ? "pruefe" : "lokal");
  const [stand, setStand] = useState<number | null>(null); // 03d: zadnje dohvaćanje službene vožnje („Stand“)
  const [nbNeu, setNbNeu] = useState<string | null>(null); // 03d: preračun koji igrač još nije potvrdio
  const [serverMeldung, setServerMeldung] = useState<string | null>(null);
  const [offiziell, setOffiziell] = useState(false);
  // 04e: kratke upute na Heute samo dok igrač nema nijednu vožnju (odluka Kresimira 19. 11. 2026), zatim samo „?“
  const [spass, setSpass] = useState(false);
  const [offen, setOffen] = useState<Offen | null>(null);
  const [prueft, setPrueft] = useState(false); // čeka se prepoznavanje sa servera
  // Test 24. 11. 2026 (odluke Kresimira): udio igrača koji su danas dali isti odgovor (sa servera, po pitanju)
  const [anteile, setAnteile] = useState<Record<number, number>>({});
  // i pregled upisa kao kod dokle.eu: ispod polja „→ Kölner Dom“ kad se upis prizna kao alias ili s ispravkom
  const [vorschau, setVorschau] = useState<string | null>(null);
  // Test 24. 11. 2026 (transparentnost): rezultat pri dolasku i je li dan zatvoren (sa servera)
  const [startInfo, setStartInfo] = useState<{ start: ServerFahrt["hin_start"]; endgueltig: boolean } | null>(null);
  const [vorschlagName, setVorschlagName] = useState<string | null>(null);
  // refovi: vrijednosti koje trebaju asinkroni pozivi i speichern bez zastarjelog stanja
  const zust = useRef({ offiziell: false, spass: false, offen: null as Offen | null });
  const offiziellSetzen = (v: boolean) => ((zust.current.offiziell = v), setOffiziell(v));
  const spassSetzen = (v: boolean) => ((zust.current.spass = v), setSpass(v));
  // predaja koja čeka sprema se odmah i u localStorage (ponovni pokušaj nakon ponovnog učitavanja)
  const offenSetzen = (v: Offen | null) => {
    zust.current.offen = v;
    setOffen(v);
    try {
      const roh = localStorage.getItem(speicherKey(tagNr));
      if (roh) localStorage.setItem(speicherKey(tagNr), JSON.stringify({ ...JSON.parse(roh), offen: v }));
    } catch {}
  };
  const hinStart = useRef(0);
  const eingabeRef = useRef<HTMLInputElement>(null);

  // krivudava trasa iz plana (usputni gradovi), ne najkraći put
  const trasse = tag.trassen[`${sel.von}>${sel.nach}`];
  const pfad = useMemo(() => (trasse ? pfadAusIds(D.netz, trasse.ids) : pfadFinden(D.netz, sel.von, sel.nach)), [trasse, sel]);
  // tri para dnevnog trokuta (za kartu na početku)
  const dreieckPfade = useMemo(
    () =>
      [0, 1, 2].flatMap((x) =>
        [0, 1, 2]
          .filter((y) => y > x)
          .map((y) => {
            const [v, n] = [tag.stationen[x], tag.stationen[y]];
            const t = tag.trassen[`${v}>${n}`];
            return { key: paarKey(v, n), pfad: t ? pfadAusIds(D.netz, t.ids) : pfadFinden(D.netz, v, n) };
          })
      ),
    [tag]
  );
  const L = pfad[pfad.length - 1].km;
  const faktor = L / R.ziel_km;
  const klein = useMemo(() => kleinAufPfad(pfad, D.klein), [pfad]);
  const hinFolge = useMemo(() => feldFolge(D.netz, pfad), [pfad]);

  const fragen = hinFragen(tag, pfad);
  const frage: Frage | undefined = fragen[i];
  const index = useMemo(() => (frage ? indexBauen(frage) : null), [frage]);
  const ergebnis = erg[i];

  function speichern(g: Omit<Gespeichert, "sig" | "offiziell" | "spass" | "offen">) {
    try {
      const { offiziell: o, spass: sp, offen: of } = zust.current;
      localStorage.setItem(speicherKey(tagNr), JSON.stringify({ ...g, offiziell: o, spass: sp, offen: of, sig: signatur(tag) }));
    } catch {}
  }

  // trajni rezultat dana (dnevni %, km², osvojena polja)
  function ergebnisMerken(h: Ende, von = sel.von, nach = sel.nach) {
    if (zust.current.spass) return; // „Nur zum Spaß“ ne mijenja povijest
    ergebnisSpeichern({
      tag: tagNr,
      datum: heuteDatum(),
      von,
      nach,
      hin: { km2: h.km2, moeglich: h.moeglich, proz: h.proz, endstation: h.station, ...(h.radar ? { radar: true } : {}) },
      rueck: null,
      km2: h.km2,
      moeglich: h.moeglich,
      proz: h.moeglich ? (100 * h.km2) / h.moeglich : 0,
      felder: [...new Set(h.ids)],
    });
  }

  // spremljeno stanje dana (stari zapisi s Rückfahrtom/„wende“ čitaju se kao završen dan)
  useEffect(() => {
    try {
      const roh = localStorage.getItem(speicherKey(tagNr));
      if (!roh) return;
      const g = JSON.parse(roh) as Gespeichert;
      if (g.sig !== signatur(tag) || !tag.stationen.includes(g.von) || !zieleVon(tag, g.von).includes(g.nach) || !g.hinEnde) {
        localStorage.removeItem(speicherKey(tagNr));
        return;
      }
      setSel({ von: g.von, nach: g.nach });
      setGewaehlt({ von: true, nach: true });
      setErg(g.hin);
      setHinEnde(g.hinEnde);
      offiziellSetzen(!!g.offiziell);
      spassSetzen(!!g.spass);
      offenSetzen(g.offen?.art === "hin" ? g.offen : null);
      const p = g.hinEnde.radar ? 0 : g.hinEnde.km;
      setPos(p);
      setPosAnim(p);
      setPhase("ende");
    } catch {}
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tagNr]);

  // trenutno stanje igre za asinkrone odgovore servera (da kasni odgovor ne prekine novu fazu)
  const lauf = useRef({ phase, i });
  lauf.current = { phase, i };

  // rješenja sa servera upisuju se u pitanja igre (za „deine Antworten“ i Tagesbilanz)
  function fuellen(fragenIgre: Frage[], voll: Frage[] | undefined) {
    fragenIgre.forEach((f, k) => {
      if (voll?.[k] && voll[k].id === f.id) {
        f.antworten = voll[k].antworten;
        f.nur_eigene = voll[k].nur_eigene; // 04b: do zatvaranja dana samo vlastiti odgovor
        if (voll[k].anzahl_antworten) f.anzahl_antworten = voll[k].anzahl_antworten;
        f.bestes = voll[k].bestes;
      }
    });
  }

  // službena vožnja sa servera postaje stanje igre (i na drugom uređaju)
  function uebernehmen(f: ServerFahrt, s: Speicher) {
    setStartInfo({ start: f.hin_start ?? null, endgueltig: !!f.endgueltig }); // Test 24. 11. 2026: prije/poslije preračuna
    const hp = hinPfad(D.netz, tag, f.von, f.nach);
    fuellen(hinFragen(tag, hp), f.hin.fragen);
    offiziellSetzen(true);
    spassSetzen(false);
    offenSetzen(null);
    setSpeicher(s);
    setServerMeldung(null);
    // igrač je u međuvremenu krenuo dalje: ne prekidati ga
    if (lauf.current.phase !== "start" && lauf.current.phase !== "ende") return;
    setSel({ von: f.von, nach: f.nach });
    setGewaehlt({ von: true, nach: true });
    setErg(f.hin.erg);
    setHinEnde(f.hin.ende);
    const p = f.hin.ende.radar ? 0 : f.hin.ende.km;
    setPos(p);
    setPosAnim(p);
    setPhase("ende");
    speichern({ von: f.von, nach: f.nach, hin: f.hin.erg, hinEnde: f.hin.ende, phase: "ende" });
    ergebnisMerken(f.hin.ende, f.von, f.nach);
  }

  // 03d: nakon dohvaćanja službene vožnje – vrijeme „Stand“ i obavijest o preračunu (jednom po preračunu)
  const nbKey = `${SPEICHER_PREFIX}nachberechnet:${datum}`;
  function nachDemLaden(f: ServerFahrt) {
    setStand(Date.now());
    let gesehen: string | null = null;
    try {
      gesehen = localStorage.getItem(nbKey);
    } catch {}
    setNbNeu(f.nachberechnet && f.nachberechnet !== gesehen ? f.nachberechnet : null);
  }
  function nbGesehen() {
    try {
      if (nbNeu) localStorage.setItem(nbKey, nbNeu);
    } catch {}
    setNbNeu(null);
  }

  // 04a: kandidat za popis (jedan po pitanju, do kraja dana igre) – server vraća osvježenu vožnju
  async function kandidatEinreichen(_richtung: "hin" | "rueck", position: number, nr: number) {
    const r = await serverKandidat({ datum, richtung: "hin", position, nr });
    uebernehmen(r.fahrt, "offiziell");
    nachDemLaden(r.fahrt);
  }
  const kandidat = SERVER_AKTIV && offiziell && !spass ? kandidatEinreichen : undefined;

  // predaja službene vožnje; ponovni pokušaj šalje isti paket (isti request_id → bez duplikata)
  async function einreichen(o: Offen) {
    offenSetzen(o);
    setSpeicher("sendet");
    setServerMeldung(null);
    try {
      const r = await serverHin(o.paket);
      uebernehmen(r.fahrt, r.status === "other_device" || r.status === "already_completed" ? "anderes" : "offiziell");
      nachDemLaden(r.fahrt);
    } catch (e) {
      setSpeicher("fehler");
      setServerMeldung(e instanceof Error ? e.message : String(e));
    }
  }

  // pri otvaranju dana: postoji li već službena vožnja (s ovog ili drugog uređaja)? čeka li predaja?
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    let aus = false;
    (async () => {
      try {
        const r = await serverFahrt(datum);
        if (aus) return;
        const o = zust.current.offen;
        if (r.fahrt) {
          uebernehmen(r.fahrt, "offiziell");
          nachDemLaden(r.fahrt);
        } else if (o?.art === "hin") einreichen(o);
        else setSpeicher(zust.current.spass ? "spass" : "bereit");
      } catch (e) {
        if (aus) return;
        setSpeicher(zust.current.offen ? "fehler" : "offline");
        setServerMeldung(e instanceof Error ? e.message : String(e));
      }
    })();
    return () => {
      aus = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tagNr]);

  // 03d: osvježavanje službene vožnje (bez Realtimea, odluka Kresimira 18. 11. 2026): kad se igra vrati u prvi plan
  // i svakih 5 min dok je vidljiva – samo na ekranu rezultata, nikad usred vožnje ni u „Nur zum Spaß“
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    let aus = false;
    const osvjezi = async () => {
      if (document.visibilityState !== "visible") return;
      if (!zust.current.offiziell || zust.current.spass || zust.current.offen) return;
      if (lauf.current.phase !== "ende") return;
      try {
        const r = await serverFahrt(datum);
        if (aus || !r.fahrt) return;
        uebernehmen(r.fahrt, "offiziell");
        nachDemLaden(r.fahrt);
      } catch {
        // bez veze: ostaje zadnje stanje („Stand“ pokazuje koliko je staro)
      }
    };
    const t = setInterval(osvjezi, 5 * 60000);
    document.addEventListener("visibilitychange", osvjezi);
    return () => {
      aus = true;
      clearInterval(t);
      document.removeEventListener("visibilitychange", osvjezi);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tagNr]);

  useEffect(() => {
    meldePhase(phase);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [phase]);

  useEffect(() => {
    if (phase !== "lesen" && phase !== "frage") return;
    const t = setInterval(() => setJetzt(Date.now()), 100);
    return () => clearInterval(t);
  }, [phase]);

  const abschliessen = useCallback(
    (idx: number | null, info?: { eingabe?: string; korrigiert?: boolean; erkennung?: string; ja?: boolean }) => {
      if (!frage) return;
      const k = kmFuer(idx == null ? null : frage.antworten[idx], R, faktor);
      const fz = k.fahrzeug ? fahrzeugById(k.fahrzeug, R) : null;
      const plus = k.km;
      const bei = ortBei(pfad, klein, pos);
      setErg((alt) => {
        const neu = [...alt];
        const e = neu[i] || { antwort: null, fahrzeug: null, km: 0, versuche: [] };
        neu[i] = { ...e, antwort: idx, fahrzeug: fz ? fz.id : null, km: plus, bei, zeit: new Date().toISOString(), ...info };
        return neu;
      });
      const neuPos = Math.min(L, pos + plus);
      posVor.current = pos;
      setPosZiel(neuPos);
      setVorschlag(null);
      setMeldung(null);
      setEingabe("");
      setKamera("folgt");
      fahrzeugKlang(fz ? fz.id : null); // Sprint 24: zvuk vozila ili „Signalstörung“
      // Test 24. 11. 2026 (odluka Kresimira, po uzoru na dokle.eu): nakon odgovora velika karta s vožnjom i zvukom, ispod
      // kartica rezultata i „Nächste Frage“ – sljedeće pitanje tek na dodir (prijašnji tok „odmah sljedeće pitanje“ je vraćen)
      void neuPos;
      setAnim(null);
      setPhase("fahrt");
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [frage, R, faktor, i, pos, L, pfad, klein, fragen.length, hinFolge]
  );

  // vožnja na maloj karti za vrijeme sljedećeg pitanja (neovisno o fazi)
  posAnimRef.current = posAnim;
  useEffect(() => {
    if (!anim) return;
    const ruhig = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!aktiv || ruhig) {
      setPosAnim(anim.bis);
      setAnim(null);
      return;
    }
    const von = posAnimRef.current,
      bis = anim.bis;
    const dauer = Math.min(2400, 500 + (Math.abs(bis - von) * 12) / Math.max(0.5, faktor));
    const t0 = performance.now();
    let raf = 0;
    const schritt = (t: number) => {
      const p = Math.min(1, (t - t0) / dauer);
      const e = 1 - Math.pow(1 - p, 3);
      setPosAnim(von + (bis - von) * e);
      if (p < 1) raf = requestAnimationFrame(schritt);
      else setAnim(null);
    };
    raf = requestAnimationFrame(schritt);
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [anim?.nr, aktiv]);

  useEffect(() => {
    if (phase === "lesen" && jetzt >= deadline) {
      setPhase("frage");
      setDeadline(Date.now() + R.zeit_pro_frage_s * 1000);
      setJetzt(Date.now());
    } else if (phase === "frage" && jetzt >= deadline && deadline > 0) abschliessen(null);
  }, [jetzt, deadline, phase, R.zeit_pro_frage_s, abschliessen]);

  // Sprint 26 (A4, odluka Kresimira 24. 11. 2026): polje otvoreno već za vrijeme čitanja; 30 s kreće nakon 5 s
  useEffect(() => {
    if (phase === "lesen" || phase === "frage") eingabeRef.current?.focus();
  }, [phase, vorschlag]);

  // vožnja
  useEffect(() => {
    if (phase !== "fahrt") return;
    if (!aktiv) {
      // igra skrivena (drugi prikaz): vožnju odmah dovrši
      setPosAnim(posZiel);
      setPos(posZiel);
      setPhase("karte");
      return;
    }
    let weg = 0;
    const von = posAnim,
      bis = posZiel;
    // Sprint 31: „smanji pokrete“ → bez animacije vožnje
    const ruhig = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const dauer = ruhig ? 1 : Math.min(2400, 500 + (Math.abs(bis - von) * 12) / Math.max(0.5, faktor));
    const t0 = performance.now();
    let raf = 0;
    const schritt = (t: number) => {
      const p = Math.min(1, (t - t0) / dauer);
      const e = 1 - Math.pow(1 - p, 3);
      setPosAnim(von + (bis - von) * e);
      if (p < 1) raf = requestAnimationFrame(schritt);
      else {
        setPos(bis);
        setPhase("karte");
      }
    };
    raf = requestAnimationFrame(schritt);
    return () => {
      cancelAnimationFrame(raf);
      window.clearTimeout(weg);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [phase, aktiv]);

  // polja osvojena ovim odgovorom
  const neuJetzt = phase === "fahrt" || phase === "karte" ? neueFelder(hinFolge, posVor.current, posZiel, LEER) : [];

  function frageStarten(n: number) {
    if (n === 0)
      klangVorladen(["zu_fuss", "fahrrad", "bus", "auto", "zug", "schnellzug", "flugzeug", "rakete", "signal", "ziel", "radar", "erfolg"]);
    setI(n);
    setTestInfo(null);
    setPhase("lesen");
    setDeadline(Date.now() + R.lesezeit_s * 1000);
    setJetzt(Date.now());
  }

  // Sprint 26 (B4): za vrijeme animacije vožnje dodir odmah dovrši vožnju i ide dalje
  function weiterJetzt() {
    if (phase === "fahrt") {
      setPosAnim(posZiel);
      setPos(posZiel);
    }
    weiter();
  }

  weiterRef.current = weiter;
  function weiter() {
    if (i + 1 < fragen.length) return frageStarten(i + 1);
    const e = hinEndeBerechnen(summe(erg), { netz: D.netz, pfad, folge: hinFolge, FM, R, von: sel.von });
    const p = e.radar ? 0 : e.km;
    setHinEnde(e);
    setPos(p);
    setPosAnim(p);
    setPhase("ende");
    setFrisch(true);
    if (e.radar) klang("radar");
    else if (e.station === sel.nach) klang("ziel"); // Sprint 24: stigao na cilj
    speichern({ von: sel.von, nach: sel.nach, hin: erg, hinEnde: e, phase: "ende" });
    ergebnisMerken(e);
    hinEinreichen(); // i „geblitzt“ se sprema u povijest
  }

  function hinEinreichen() {
    if (!SERVER_AKTIV) return;
    if (zust.current.spass) return setSpeicher("spass");
    einreichen({
      art: "hin",
      paket: {
        datum,
        von: sel.von,
        nach: sel.nach,
        request_id: neueId(),
        gestartet: hinStart.current ? new Date(hinStart.current).toISOString() : null,
        antworten: erg.map(eingabeAus),
      },
    });
  }

  // Abfahrt: nakon službene vožnje dana (ili za drugi dan od današnjeg) runda je samo za zabavu
  function hinStarten() {
    if (SERVER_AKTIV) {
      const sp = zust.current.offiziell || !heute;
      spassSetzen(sp);
      setSpeicher(sp ? "spass" : "bereit");
    }
    hinStart.current = Date.now();
    frageStarten(0);
  }

  // 04a: službena vožnja – nakon vožnje igrač kandidira jedan nepriznati upis po pitanju (odluka Kresimira 19. 11. 2026);
  // „Nur zum Spaß“ ne
  const nichtGefundenText = (txt: string) =>
    SERVER_AKTIV && heute && !zust.current.spass
      ? t("fahrt.zaehlt_nicht", { text: txt })
      : t("fahrt.zaehlt_nicht", { text: txt });

  function versuchMerken(text: string) {
    setErg((alt) => {
      const neu = [...alt];
      const e = neu[i] || { antwort: null, fahrzeug: null, km: 0, versuche: [] };
      neu[i] = { ...e, versuche: [...e.versuche, { text, grund: "nicht auf der Liste", zeit: new Date().toISOString() }] };
      return neu;
    });
  }

  // Supabase način: prepoznaje server; pogodak donosi odgovor (ime, rijetkost) koji se upiše u pitanje
  async function sendenServer(text: string, ja: boolean) {
    if (!frage) return;
    const f = frage;
    const jetzt = { ...lauf.current };
    setPrueft(true);
    try {
      const r = await serverAntwort({
        datum,
        richtung: "hin",
        von: sel.von,
        nach: sel.nach,
        position: i + 1,
        frage_id: f.id,
        eingabe: text,
        ...(ja ? { ja: true } : {}),
        hin_ende: null,
      });
      // u međuvremenu je isteklo vrijeme ili je pitanje zamijenjeno
      // Sprint 26 (A4): odgovor smije stići i za vrijeme čitanja
      if ((lauf.current.phase !== "frage" && lauf.current.phase !== "lesen") || lauf.current.i !== jetzt.i) return;
      setTestInfo(r.grund ?? null);
      if (r.typ === "treffer") {
        f.antworten[r.idx] = r.antwort;
        if (typeof r.anteil === "number") setAnteile((a) => ({ ...a, [jetzt.i]: r.anteil! }));
        abschliessen(r.idx, { eingabe: text, korrigiert: r.korrigiert, erkennung: r.grund, ...(ja ? { ja: true } : {}) });
      } else if (r.typ === "vorschlag") {
        setVorschlagName(r.name);
        setVorschlag(r.idx);
      } else if (r.typ === "mehrdeutig") setMeldung(t("fahrt.mehrdeutig", { liste: r.namen.join(t("fahrt.oder")) }));
      else {
        versuchMerken(text);
        setMeldung(nichtGefundenText(text));
        setEingabe("");
      }
    } catch (e) {
      if (lauf.current.phase === "frage") setMeldung(e instanceof Error ? e.message : t("fehler.keine_verbindung"));
    } finally {
      setPrueft(false);
    }
  }

  // pregled upisa: ~0,4 s nakon zadnjeg slova pita server (isto prepoznavanje kao „Senden“, ništa se ne sprema)
  useEffect(() => {
    setVorschau(null);
    const text = eingabe.trim();
    if (!frage || (phase !== "lesen" && phase !== "frage") || vorschlag != null || text.length < 2 || (TESTMODUS && /^\d+$/.test(text))) return;
    const f = frage;
    const zeigen = (name: string, korrigiert: boolean) => {
      if (eingabeRef.current?.value.trim() !== text) return;
      if (korrigiert || normalisieren(name) !== normalisieren(text)) setVorschau(`→ ${name}`);
    };
    const t = window.setTimeout(() => {
      if (SERVER_AKTIV) {
        serverAntwort({ datum, richtung: "hin", von: sel.von, nach: sel.nach, position: i + 1, frage_id: f.id, eingabe: text, hin_ende: null })
          .then((r) => r.typ === "treffer" && zeigen(r.name, r.korrigiert))
          .catch(() => {});
      } else if (index) {
        const r = erkennen(text, index);
        if (r.typ === "treffer") zeigen(f.antworten[r.idx].n, r.korrigiert);
      }
    }, 400);
    return () => window.clearTimeout(t);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [eingabe, phase, i, vorschlag]);

  function senden(ev: React.FormEvent) {
    ev.preventDefault();
    if (!frage || vorschlag != null || prueft) return;
    const text = eingabe.trim();
    if (!text) return;
    if (SERVER_AKTIV) {
      if (TESTMODUS && text === "0") return abschliessen(null, { eingabe: "0" }); // Testmodus: 0 = ništa
      return void sendenServer(text, false);
    }
    if (!index) return;
    if (TESTMODUS && /^\d+$/.test(text)) {
      const zahl = parseInt(text, 10);
      if (zahl === 0) return abschliessen(null);
      const idx = testAntwortAus(frage, zahl, faktor, R);
      if (idx != null) return abschliessen(idx);
    }
    const r = erkennen(text, index);
    setTestInfo(r.grund);
    if (r.typ === "treffer") abschliessen(r.idx, { eingabe: text, korrigiert: r.korrigiert, erkennung: r.grund });
    else if (r.typ === "vorschlag") setVorschlag(r.idx);
    else if (r.typ === "mehrdeutig") setMeldung(t("fahrt.mehrdeutig", { liste: r.idxs.map((x) => frage.antworten[x].n).join(t("fahrt.oder")) }));
    else {
      versuchMerken(text);
      setMeldung(nichtGefundenText(text));
      setEingabe("");
    }
  }

  function vorschlagAntwort(ja: boolean) {
    if (vorschlag == null) return;
    if (SERVER_AKTIV) {
      if (ja) {
        setVorschlag(null);
        setVorschlagName(null);
        return void sendenServer(eingabe.trim(), true);
      }
      setVorschlagName(null);
    }
    if (ja) abschliessen(vorschlag, { eingabe: eingabe.trim(), korrigiert: true, erkennung: `Meinst du – ja (${testInfo ?? ""})` /* texte:ignore – interna bilješka prepoznavanja */, ja: true });
    else {
      versuchMerken(eingabe.trim());
      setMeldung(nichtGefundenText(eingabe.trim()));
      setEingabe("");
      setVorschlag(null);
    }
  }

  function nochmal() {
    try {
      localStorage.removeItem(speicherKey(tagNr));
    } catch {}
    // Supabase: službena vožnja dana ostaje (sljedeća runda je „Nur zum Spaß“), povijest se ne briše
    if (!zust.current.offiziell) ergebnisLoeschen(tagNr);
    if (SERVER_AKTIV) setSpeicher(zust.current.offiziell ? "offiziell" : "bereit");
    setErg([]);
    setHinEnde(null);
    setPos(0);
    setPosAnim(0);
    setI(0);
    setPhase("start");
  }

  // ---------- karta: trasa, dionice po vozilu, polja ----------
  const live = phase === "fahrt" || phase === "karte" ? { idx: i, pos: posAnim } : anim ? { idx: anim.idx, pos: posAnim } : null;
  const strecken: Strecke[] = [{ pfad, segmente: segmenteAus(erg, i, L, R, live) }];
  if (phase === "ende") strecken[0] = { pfad, segmente: segmenteAus(erg, erg.length, L, R, null) };
  const zustand: FelderZustand = hinEnde
    ? { hin: hinEnde.ids }
    : { hin: eroberteIds(hinFolge, posAnim), moeglich: moeglicheIds(hinFolge) };
  const hier = ortBei(pfad, klein, posAnim);
  // ikona na karti: vozilo koje upravo vozi, inače zadnje korišteno
  const ich = fahrzeugById((phase === "fahrt" || phase === "karte" ? erg[i] : erg[i - 1])?.fahrzeug, R)?.emoji ?? "🚆";
  const rest = Math.max(0, (deadline - jetzt) / 1000);

  const kopf = (
    <SpielKopf
      nav={nav}
      tagNr={tagNr}
      liga={phase === "start" || phase === "ende"}
      // Sprint 27 (odluka Kresimira 24. 11. 2026): tijekom vožnje bez rezultata u zaglavlju – rezultat tek u Tagesbilanzu
    />
  );

  // stanje spremanja na serveru (Supabase način); u lokalnom načinu ništa
  const hinweis = SERVER_AKTIV ? (
    <SpeicherHinweis
      s={speicher}
      meldung={serverMeldung}
      wiederholen={offen && (speicher === "fehler" || speicher === "offline") ? () => einreichen(offen) : undefined}
      stand={stand}
      nb={!!nbNeu}
      nbOk={nbGesehen}
    />
  ) : null;

  // ---------- Start: Tagesdreieck ----------
  if (phase === "start") {
    const bereit = gewaehlt.von && gewaehlt.nach;
    return (
      // 37-11 (odluka Kresimira 27. 11. 2026): početna „čisto i jednako svugdje“ – jedan stupac i na računalu, bez stalne karte lijevo
      <main className="seite ohne-karte start-seite">
        {kopf}
        {/* Sprint 27 (A1, odluka Kresimira 24. 11. 2026): pri prvom dolasku uvod u 3 koraka */}
        {!introGesehen && <Einfuehrung fertig={introFertig} />}
        {/* odluka Kresimira 26. 11. 2026 (18:48): izbor lige ovdje (samo danas otvorene), ne u zaglavlju */}
        <LigaLeiste />
        <section className="fahrkarte dreieck-wahl">
          <div className="fk-kopf">
            <span>
              {t("start.tagesdreieck_tag", { n: tagNr })} <Tipp text={t("start.dreieck_info")} label={t("start.dreieck_info_label")} />
            </span>
            <span className="leise">
              {t("start.eine_fahrt")}
              <Tipp text={t("tipp.eine_fahrt")} label={t("tipp.was_ist", { name: t("start.eine_fahrt") })} />
            </span>
          </div>
          {/* Sprint 25 (tekst, pravilo 1.7): jedina rečenica pravila, iznad izbora */}
          <p className="fk-regel">{t("start.regel")}</p>
          <div className="dw-schritt" id="dw-von-titel">
            <span className="dw-nr">1</span> {t("start.woher")}
          </div>
          <div className="dw-reihe" role="radiogroup" aria-labelledby="dw-von-titel">
            {tag.stationen.map((v) => {
              const an = gewaehlt.von && sel.von === v;
              return (
                <button
                  key={v}
                  type="button"
                  role="radio"
                  aria-checked={an}
                  className={an ? "dw-bhf an" : "dw-bhf"}
                  onClick={() => {
                    // novo polazište: cilj se bira ponovno (ostaje samo ako je i dalje jedan od dva cilja)
                    const ziele = zieleVon(tag, v);
                    const bleibt = gewaehlt.nach && ziele.includes(sel.nach) && sel.von !== v;
                    setSel({ von: v, nach: bleibt ? sel.nach : ziele[0] });
                    setGewaehlt({ von: true, nach: bleibt });
                  }}
                >
                  <span className="dw-punkt" aria-hidden="true" />
                  {ST[v].name}
                </button>
              );
            })}
          </div>
          <div className={gewaehlt.von ? "dw-schritt" : "dw-schritt aus"} id="dw-nach-titel">
            <span className="dw-nr">2</span> {t("start.wohin")}
          </div>
          <div className="dw-reihe zwei" role="radiogroup" aria-labelledby="dw-nach-titel">
            {gewaehlt.von ? (
              zieleVon(tag, sel.von).map((n) => {
                const an = gewaehlt.nach && sel.nach === n;
                return (
                  <button
                    key={n}
                    type="button"
                    role="radio"
                    aria-checked={an}
                    className={an ? "dw-bhf ziel an" : "dw-bhf ziel"}
                    onClick={() => {
                      setSel({ von: sel.von, nach: n });
                      setGewaehlt({ von: true, nach: true });
                    }}
                  >
                    <span className="dw-punkt" aria-hidden="true" />
                    {ST[n].name}
                    <small>{kmText(tag.trassen[`${sel.von}>${n}`]?.km ?? 0)}</small>
                  </button>
                );
              })
            ) : null}
          </div>
          {bereit && (
            <div className="fk-info">
              <div className="dw-richtung">
                {/* Sprint 16 (O6): gumbi biraju stanicu, poveznice na stranice kolodvora su ovdje (prije Abfahrt, ne usred vožnje) */}
                <BahnhofLink id={sel.von} name={ST[sel.von].name} /> → <BahnhofLink id={sel.nach} name={ST[sel.nach].name} />
              </div>
              <b>{kmText(L)}</b>
              {trasse?.ueber.length ? <> {t("bilanz.ueber")} {trasse.ueber.map((u) => ST[u].name).join(", ")}</> : null} · {t("start.zwischenhalte", { n: pfad.length - 2 })} ·{" "}
              <b>{t("start.n_felder", { n: hinFolge.length })}</b> <Tipp text={t("start.felder_info")} label={t("start.felder_info_label")} />
            </div>
          )}
        </section>
        {/* 37-11 (odluka Kresimira 27. 11. 2026): karta tek nakon izbora polazišta, mala – pomaže izabrati odredište */}
        {gewaehlt.von && (
          <div className="karte-rahmen start-karte">
            <Karte
              netz={D.netz}
              felder={D.felder}
              zustand={bereit ? { moeglich: moeglicheIds(hinFolge) } : {}}
              pfad={bereit ? pfad : null}
              km={0}
              kamera="dreieck"
              dreieck={dreieckPfade.filter((d) => !bereit || d.key !== paarKey(sel.von, sel.nach)).map((d) => d.pfad)}
              vonIds={tag.stationen}
              nachIds={zieleVon(tag, sel.von)}
              gewaehlt={{ von: sel.von, nach: gewaehlt.nach ? sel.nach : "" }}
            />
          </div>
        )}
        {/* Sprint 15 (C1, prijedlog Claude, potvrdio Kresimir 20. 11. 2026): gumb Abfahrt odmah ispod Tagesdreiecka, prije karte –
            na mobitelu vidljiv bez pomicanja; na ≥ 900 px karta je lijevo, desno kartica → gumb → ostalo */}
        <section className="abfahrt-block">
          {SERVER_AKTIV && offiziell && (
            <p className="speicher-hinweis spass">{t("start.schon_gefahren")}</p>
          )}
          {!heute && (
            <p className="speicher-hinweis spass">
              {t("start.nur_spass_heute")}{" "}
              {/* 37-13: natrag na današnji dan */}
              <button className="link-knopf" onClick={() => window.dispatchEvent(new CustomEvent(TAG_EVENT, { detail: heutigerTag() }))}>
                {t("spiel.zu_heute")}
              </button>
            </p>
          )}
          {SERVER_AKTIV && speicher === "offline" && <p className="speicher-hinweis fehler">{t("start.offline")}</p>}
          {/* 45-02c2c: blokada – poruka s razlogom i rokom; tvrda zaključava službenu vožnju (runda „nur zum Spaß“ ostaje) */}
          <SperreHinweis sperre={sperre} />
          <button
            className="knopf haupt gross"
            onClick={hinStarten}
            disabled={!bereit || speicher === "pruefe" || (SERVER_AKTIV && sperre?.stufe === "hart" && heute && !offiziell)}
          >
            {speicher === "pruefe"
              ? t("start.verbinde")
              : bereit
                ? t("start.abfahrt_in", { ort: ST[sel.von].name })
                : gewaehlt.von
                  ? t("start.waehle_ziel")
                  : t("start.waehle_start")}
          </button>
        </section>
        {/* 37-11 (odluka Kresimira 27. 11. 2026): vozila velika, 2 × 4, s nazivom i km (prodano vozilo = logo partnera) */}
        <section className="start-fahrzeuge">
          <Legende R={R} faktor={faktor} datum={datumFuerTag(tagNr)} ohneFrei gross />
        </section>
        {/* Varijanta C1 (odluka Kresimira 25. 11. 2026): prije vožnje vožnja dominira, Duell kao traka ispod */}
        <DuellLeiste aktiv={aktiv} />
        <StartZaehler aktiv={heute} />
        {TESTMODUS && (
          <section className="karte-text">
            <TestTag tagNr={tagNr} wechsleTag={wechsleTag} />
          </section>
        )}
        <Fuss />
      </main>
    );
  }

  // ---------- Pitanje ----------
  if ((phase === "lesen" || phase === "frage") && frage) {
    const lesen = phase === "lesen";
    const gesamt = lesen ? R.lesezeit_s : R.zeit_pro_frage_s;
    const anteil = posAnim / Math.max(1, L);
    return (
      // Sprint 26 (B3/MOB-04): dok igrač tipka (tipkovnica otvorena), pitanje i polje su glavni – karta i redak „Selten gewinnt“ se skrivaju
      <main className={tippt ? "seite tippt" : "seite"}>
        {kopf}
        <div className="fortschritt" aria-hidden>
          <div style={{ width: `${Math.min(100, Math.max(0, anteil * 100))}%` }} />
        </div>
        <p className="wo">
          <span className="etikett">{t("frage.selten_gewinnt")}</span>
          {SERVER_AKTIV && spass && <span className="etikett hell">{t("frage.nur_spass")}</span>}
          {t("frage.in_ort", { ort: hier })}
          {frage.code && <span className="etikett hell">{t("frage.frage_zu", { ort: frage.ort })}</span>}
          {TESTMODUS && !frage.code && frage.schwierigkeit && <span className="etikett hell">{t("test.schwierigkeit", { s: frage.schwierigkeit })}</span>}
        </p>
        <div className={tippt ? "karte-rahmen mini-karte klein" : "karte-rahmen mini-karte"}>
          <Karte netz={D.netz} felder={D.felder} zustand={zustand} pfad={pfad} km={posAnim} strecken={strecken} klein={klein} kamera="folgt" fuellen ich={ich} />
        </div>
        <section className="frage-box">
          {/* Test 24. 11. 2026 (Kresimir, po uzoru na dokle.eu): „Nächste Frage“ mali gumb gore uz brojač, jedan */}
          <FragenZaehler
            i={i}
            n={fragen.length}
            erg={erg}
            rechts={
              vorschlag == null ? (
                <button type="button" className="knopf-pille" disabled={prueft} onClick={() => abschliessen(null)}>
                  {t("frage.naechste")}
                </button>
              ) : null
            }
          />
          <FrageText text={frage.frage} />
          {frage.grenzen && <p className="grenzen">{frage.grenzen}</p>}
          {TESTMODUS && (
            <p className="leise klein test-zeile">
              {t("test.fahrzeuge", { liste: [...R.fahrzeuge, R.jackpot].map((f) => `${f.km} ${f.emoji}`).join(" · ") })}
            </p>
          )}
          <div className={lesen ? "uhr lesen" : rest < 8 ? "uhr knapp" : "uhr"}>
            <div style={{ width: `${lesen ? 100 : (rest / gesamt) * 100}%` }} />
            <span>{t("einheit.sekunden", { n: lesen ? R.zeit_pro_frage_s : Math.ceil(rest) })}</span>
          </div>
          {vorschlag != null ? (
            <div className="vorschlag" onKeyDown={(e) => e.key === "Escape" && vorschlagAntwort(false)}>
              <p>
                {tx("frage.meinst_du", { name: <b key="n">{vorschlagName ?? frage.antworten[vorschlag]?.n}</b> })}
              </p>
              <div className="zeile">
                <button className="knopf haupt" autoFocus onClick={() => vorschlagAntwort(true)}>
                  {t("allgemein.ja")}
                </button>
                <button className="knopf" onClick={() => vorschlagAntwort(false)}>
                  {t("allgemein.nein")}
                </button>
              </div>
            </div>
          ) : (
            <form onSubmit={senden} className="eingabe">
              <input
                ref={eingabeRef}
                value={eingabe}
                onChange={(e) => {
                  setEingabe(e.target.value);
                  setMeldung(null);
                }}
                onFocus={() => setTippt(true)}
                // Sprint 26 (B3): s odgodom – inače bi se karta pojavila između dodira i klika na „Senden“ i pomaknula gumb
                onBlur={() => window.setTimeout(() => document.activeElement !== eingabeRef.current && setTippt(false), 300)}
                placeholder={t("frage.deine_antwort")}
                autoComplete="off"
                autoCorrect="off"
                autoCapitalize="off"
                spellCheck={false}
                enterKeyHint="send"
              />
              <button className="knopf haupt" disabled={!eingabe.trim() || prueft}>
                {prueft ? "…" : t("antwort.senden")}
              </button>
            </form>
          )}
          {vorschau && !meldung && <p className="vorschau">{vorschau}</p>}
          {meldung && <p className="meldung">{meldung}</p>}
          {TESTMODUS && testInfo && <p className="leise klein">{t("test.erkennung", { info: testInfo })}</p>}
          {ergebnis?.versuche?.length ? <p className="versuche">{t("antwort.abgelehnt", { liste: ergebnis.versuche.map((v) => v.text).join(", ") })}</p> : null}
          {/* „Nächste Frage“ (odustajanje = Signalstörung) je gore uz brojač; do kraja vremena može se i dalje upisivati */}
        </section>
      </main>
    );
  }

  // ---------- Vožnja ----------
  if ((phase === "fahrt" || phase === "karte") && frage) {
    const e = ergebnis;
    const fz = fahrzeugById(e?.fahrzeug, R);
    const zuende = i + 1 >= fragen.length;
    return (
      <main className="seite fahrt-seite">
        {kopf}
        {/* Test 24. 11. 2026 (odluka Kresimira, po uzoru na dokle.eu): velika karta s vožnjom, ispod kartica rezultata */}
        <KartenRahmen
          pfad={pfad}
          strecken={strecken}
          zustand={zustand}
          km={posAnim}
          klein={klein}
          kamera={kamera}
          setKamera={setKamera}
          hier={hier}
          // Sprint 27 (A3): na karti koliko je još do cilja
          schild={posAnim >= L ? t("fahrt.ziel_erreicht_schild") : t("fahrt.noch_bis", { km: kmText(Math.max(0, L - posAnim)), ort: ST[sel.nach].name })}
          reichweite={phase === "karte" && i + 1 < fragen.length ? { faktor, ziel: L } : null}
          ich={ich}
        />
        {/* Sprint 31: rezultat odgovora najavljen čitaču zaslona */}
        <section className="fahrt-kopf frage-box" aria-live="polite">
          <FragenZaehler i={i} n={fragen.length} erg={erg} fertig />
          <p className="fahrt-frage">{frage.frage}</p>
          {fz && e?.antwort != null && frage.antworten[e.antwort] ? (
            <p className={fz.id === R.jackpot.id ? "jackpot" : ""}>
              {/* Test 24. 11. 2026 (odluka Kresimira, kao dokle.eu): udio igrača s istim odgovorom danas; dok ga server nema –
                  riječ rijetkosti (Sprint 27 B5); Rakete ostaje „Rakete“ */}
              <span className="emoji">
                <FahrzeugBild f={fz} groesse={44} spiel={SPIEL_ID} datum={datumFuerTag(tagNr)} />
              </span>{" "}
              <b>{frage.antworten[e.antwort].n}</b> ·{" "}
              <span className="selten-wort">
                {fz.id !== R.jackpot.id && anteile[i] != null ? anteilText(anteile[i]) : seltenWort(frage.antworten[e.antwort], fz.id === R.jackpot.id)}
              </span>{" "}
              · <span className="plus">+{kmText(e.km)}</span>
            </p>
          ) : (
            <p>
              <span className="emoji">⚠️</span> {t("fahrt.signalstoerung")}
            </p>
          )}
          {/* Sprint 23: sponzor vozila toga dana (vozilo ostaje neutralno) */}
          {fz && e?.antwort != null && frage.antworten[e.antwort] ? <SponsorFuer spiel={SPIEL_ID} fahrzeug={fz.id} datum={datumFuerTag(tagNr)} /> : null}
          {TESTMODUS && e?.erkennung && <p className="leise klein">{t("test.erkennung", { info: e.erkennung })}</p>}
          {/* Test 24. 11. 2026 (odluka Kresimira): gumb u kartici, na istom mjestu kao nakon krivog upisa (ne više u traci dolje);
              odmah vidljiv, dodir za vrijeme animacije preskače vožnju; ispod njega ništa ne gura gumb */}
          <button className="knopf haupt gross" onClick={weiterJetzt}>
            {zuende ? t("fahrt.zur_tagesbilanz") : t("frage.naechste")}
          </button>
          <EnterTaste onEnter={weiterJetzt} />
          {/* Test 24. 11. 2026 (Kresimir): na mobitelu umjesto kartica gradova jedan redak (bez skrolanja) */}
          {phase === "karte" && (neuJetzt.length > 0 || pos >= L) && (
            <p className="fahrt-neu leise klein">
              {neuJetzt.length > 0 ? t("fahrt.neu", { liste: neuJetzt.map((id) => ST[id].name).join(" · ") }) : ""}
              {neuJetzt.length > 0 && pos >= L ? " · " : ""}
              {pos >= L ? t("fahrt.ziel_erreicht") : ""}
            </p>
          )}
          {phase === "karte" && (neuJetzt.length > 0 || pos >= L) && (
            <div className="karte-text">
              {neuJetzt.map((id) => (
                <StadtKarte key={id} id={id} name={ST[id].name} />
              ))}
              {pos >= L && <p className="ziel-text">{t("fahrt.ziel_erreicht")}</p>}
            </div>
          )}
        </section>
      </main>
    );
  }

  // Varijanta C2 (Duell gore, vožnja u jednom retku) UKLONJENA – odluka Kresimira 26. 11. 2026: nakon vožnje početna je
  // Tagesbilanz (gumb „Duell starten“ je ondje); prije vožnje ostaje C1 (vožnja + traka Duell)

  // ---------- Kraj dana ----------
  return (
    <Tagesbilanz
      tagNr={tagNr}
      tag={tag}
      von={sel.von}
      nach={sel.nach}
      pfad={pfad}
      hinFolge={hinFolge}
      erg={erg}
      hinEnde={hinEnde}
      strecken={strecken}
      zustand={zustand}
      klein={klein}
      nochmal={nochmal}
      wechsleTag={wechsleTag}
      nav={nav}
      aktiv={aktiv}
      hinweis={hinweis}
      speicher={speicher}
      kandidat={kandidat}
      start={startInfo}
      frisch={frisch}
    />
  );
}

// Test 24. 11. 2026 (odluke Kresimira): obavijest o prethodnom odgovoru ispod karte – jedan redak rezultata, sponzor vozila,
// kartice novih kolodvora i „Ziel erreicht!“; čitač zaslona je najavljuje
function AntwortHinweis({ f, e, neu, ziel, datum }: { f: Frage; e: Ergebnis | undefined; neu: string[]; ziel: boolean; datum: string }) {
  const R = D.regeln;
  const fz = fahrzeugById(e?.fahrzeug, R);
  const a = e?.antwort != null ? f.antworten[e.antwort] : undefined;
  const jackpot = fz?.id === R.jackpot.id;
  return (
    <section className="antwort-hinweis" aria-live="polite">
      {fz && a ? (
        <p className={jackpot ? "jackpot" : ""}>
          <span className="emoji">
            <FahrzeugBild f={fz} groesse={44} spiel={SPIEL_ID} datum={datum} />
          </span>{" "}
          <b>{a.n}</b> · <span className="selten-wort">{seltenWort(a, jackpot)}</span> · <span className="plus">+{kmText(e!.km)}</span>
        </p>
      ) : (
        <p>
          <span className="emoji">⚠️</span> {t("fahrt.signalstoerung")}
        </p>
      )}
      {fz && a ? <SponsorFuer spiel={SPIEL_ID} fahrzeug={fz.id} datum={datum} /> : null}
      {neu.map((id) => (
        <StadtKarte key={id} id={id} name={ST[id].name} />
      ))}
      {ziel && <p className="ziel-text">{t("fahrt.ziel_erreicht")}</p>}
    </section>
  );
}
