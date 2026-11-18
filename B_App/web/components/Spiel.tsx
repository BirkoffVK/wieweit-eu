"use client";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Karte, { type FelderZustand, type Kamera, type Segment, type Strecke } from "./Karte";
import ThemeSchalter from "./ThemeSchalter";
import type { Ergebnis, Frage, Modus, PfadPunkt, Regeln, Tag } from "@/lib/typen";
import { erkennen, indexBauen, normalisieren } from "@/lib/erkennen";
import { fahrzeugById, fahrzeugFuer, kleinAufPfad, ortBei, ortNahe, pfadAusIds, pfadFinden } from "@/lib/netz";
import {
  anteilDeutschland,
  eroberteIds,
  feldFolge,
  flaeche,
  moeglicheIds,
  wertung,
  type Eintritt,
} from "@/lib/felder";
import { ergebnisLoeschen, ergebnisSpeichern, ergebnisseLaden, heuteDatum } from "@/lib/speicher";
import {
  hinEndeBerechnen,
  hinFragen as hinFragenAus,
  rueckEndeBerechnen,
  rueckFenster as rueckFensterAus,
  rueckFragen as rueckFragenAus,
  rueckPfadAus as rueckPfadAusNetz,
  rueckRegeln,
  summe,
  testAntwort as testAntwortAus,
  hinPfad,
  type Ende,
} from "@/lib/fahrt";
import {
  SERVER_AKTIV,
  datumFuerTag,
  eingabeAus,
  neueId,
  serverAntwort,
  serverFahrt,
  serverHin,
  serverRueck,
  zusammenfuehren,
  type HinPaket,
  type RueckPaket,
  type ServerFahrt,
} from "@/lib/server";
import { D, DE_KM2, FM, ST, km2Text, kmText, prozText } from "@/lib/spieldaten";
import { tagFehler, zieleVon } from "@/lib/dreieck";
import Navi, { type Ansicht } from "./Navi";
import { FahrgastAnsicht } from "./Fahrgast";
import { Fuss, Marke, TestTag } from "./Teile";
import { KarteAnsicht, MehrAnsicht, StammtischAnsicht, StatistikAnsicht } from "./Ansichten";
import { ANSICHT_EVENT, KontoBox, KontoHinweis, KontoKnopf, anmeldeHinweis, hinweisMerken } from "./Konto";

const LEER = new Set<string>();
const REPLAY_SCHRITT_MS = 750; // trajanje jednog odgovora u Replayu
// Rückfahrt (odluka 17. 11.): pravilo čekanja u lib/fahrt.ts (isto kao na serveru, po Europe/Berlin)
const { sperreH: SPERRE_H, spaetH: SPERRE_SPAET_H, spaetestens: SPAETESTENS } = rueckRegeln(D.regeln);
const rueckFenster = (hinFertig: number) => rueckFensterAus(hinFertig, D.regeln);
// od kada se čeka kraće (npr. 19:30)
const HIN_SPAETESTENS = (() => {
  const [h, m] = SPAETESTENS.split(":").map(Number);
  const min = h * 60 + m - SPERRE_H * 60;
  return min > 0 ? `${String(Math.floor(min / 60)).padStart(2, "0")}:${String(min % 60).padStart(2, "0")}` : null;
})();
// Testmodus (prototip): kao odgovor se može upisati broj = km vozila (15, 30 … 175 ili skalirana vrijednost s karte), 0 = ništa.
// Prije puštanja online staviti na false.
const TESTMODUS = true;
// Dani su apsolutni i ne ponavljaju se (odluka 17. 11.): Tag 1 = 16. 11. 2026, broji se od lokalne ponoći.
const START_DATUM = new Date(2026, 10, 16);

type Phase = "start" | "lesen" | "frage" | "fahrt" | "karte" | "wende" | "ende";
type Gespeichert = {
  sig: string;
  von: string;
  nach: string;
  hin: Ergebnis[];
  rueck: Ergebnis[];
  hinEnde: Ende | null;
  rueckEnde: Ende | null;
  hinFertig?: number; // vrijeme završetka Hinfahrta (ms) – Rückfahrt tek rueckfahrt_sperre_h sati poslije
  phase: "wende" | "ende";
  // Supabase način (Sprint 02c)
  offiziell?: boolean; // službena vožnja dana je na serveru
  spass?: boolean; // ova runda se ne sprema („Nur zum Spaß“)
  offen?: Offen | null; // predaja koja još nije potvrđena (ponovni pokušaj istim request_id)
};
type Offen = { art: "hin"; paket: HinPaket } | { art: "rueck"; paket: RueckPaket };
// stanje spremanja na serveru: lokal = prototip bez servera; pruefe = traži se službena vožnja dana;
// bereit = nema je još; sendet; offiziell; anderes = drugi uređaj je bio brži; spass; offline; fehler
type Speicher = "lokal" | "pruefe" | "bereit" | "sendet" | "offiziell" | "anderes" | "spass" | "offline" | "fehler";

// v3: Tagesdreieck (Sprint 01) – stara stanja sa 6 stanica se ne učitavaju
const speicherKey = (tag: number) => `wieweit:de:v3:tag:${tag}`;

function heutigerTag(): number {
  const heute = new Date();
  heute.setHours(0, 0, 0, 0);
  return Math.round((heute.getTime() - START_DATUM.getTime()) / 86400000) + 1;
}
// pitanja vožnje (lib/fahrt.ts) s lokalnim pitanjima iz spiel.json
const hinFragen = (tag: Tag, pfad: PfadPunkt[]): Frage[] => hinFragenAus(tag, pfad, D.routenfragen);
const rueckFragen = (tag: Tag, rPfad: PfadPunkt[] | null, hinPfad: PfadPunkt[]): Frage[] => rueckFragenAus(tag, rPfad, hinPfad, D.routenfragen);
const signatur = (tag: Tag) =>
  [...tag.hin, ...tag.rueck].map((f) => `${f.id}:${f.anzahl_antworten ?? f.antworten.length}`).join("|") +
  Object.entries(tag.trassen)
    .map(([k, t]) => `${k}:${t.ids.length}`)
    .join() +
  JSON.stringify(tag.routenfrage.je_ort);

// par trokuta bez obzira na smjer
const paarKey = (a: string, b: string) => [a, b].sort().join("|");

// povratna trasa iz rezultata Hinfahrta (deterministična, pa se ne sprema)
const rueckPfadAus = (pfad: PfadPunkt[], von: string, hinEnde: Ende | null): PfadPunkt[] | null => rueckPfadAusNetz(D.netz, pfad, von, hinEnde);

// nova polja između dva km (za Fahrtenbuch i prikaz nakon odgovora)
function neueFelder(folge: Eintritt[], vonKm: number, bisKm: number, ausser: Set<string>): string[] {
  return folge.slice(1).filter((e) => e.km > vonKm + 1e-6 && e.km <= bisKm + 1e-6 && !ausser.has(e.id)).map((e) => e.id);
}

export default function Spiel() {
  const [tagNr, setTagNr] = useState<number | null>(null);
  useEffect(() => {
    const p = new URLSearchParams(window.location.search).get("tag");
    const n = p ? parseInt(p, 10) : NaN;
    setTagNr(n >= 1 ? n : heutigerTag());
    // prekinuto spajanje računa (prijava na postojeći račun): ponoviti, pa učitati vožnje računa
    if (SERVER_AKTIV)
      zusammenfuehren()
        .then((r) => {
          if (!r) return;
          hinweisMerken(anmeldeHinweis(r));
          window.location.reload();
        })
        .catch(() => {});
  }, []);
  const [ansicht, setAnsicht] = useState<Ansicht>("heute");
  const [fokus, setFokus] = useState(false); // dok je pitanje otvoreno, navigacija se skriva
  // ikona računa u zaglavlju traži prikaz (npr. „mehr“)
  useEffect(() => {
    const f = (e: Event) => {
      setAnsicht((e as CustomEvent<Ansicht>).detail);
      window.scrollTo(0, 0);
    };
    window.addEventListener(ANSICHT_EVENT, f);
    return () => window.removeEventListener(ANSICHT_EVENT, f);
  }, []);
  if (tagNr == null)
    return (
      <main className="seite">
        <p className="leise">Lädt …</p>
      </main>
    );
  const wechsleTag = (n: number) => {
    window.history.replaceState(null, "", `?tag=${n}`);
    setTagNr(n);
    setAnsicht("heute");
  };
  const nav = (
    <Navi
      aktiv={ansicht}
      setAktiv={(a) => {
        setAnsicht(a);
        window.scrollTo(0, 0);
      }}
      versteckt={fokus && ansicht === "heute"}
    />
  );
  // za ovaj dan još nema plana (prototip ima samo nekoliko dana) ili plan nije valjan Tagesdreieck
  const planFehler = tagFehler(D.tage[tagNr - 1]);
  if (planFehler)
    return (
      <main className="seite ohne-karte">
        <header className="kopf">
          <Marke />
        </header>
        <section className="karte-text">
          <h2 className="ansicht-titel">Tag {tagNr}</h2>
          <p>
            {D.tage[tagNr - 1] ? `Der Fahrplan für diesen Tag ist nicht gültig (${planFehler}).` : "Für diesen Tag gibt es noch keinen Fahrplan."} Im Prototyp sind
            die Tage 1–{D.tage.length} vorbereitet.
          </p>
          <TestTag tagNr={Math.min(Math.max(tagNr, 1), D.tage.length)} wechsleTag={wechsleTag} />
        </section>
        <Fuss />
      </main>
    );
  // igra dana ostaje montirana (skrivena) dok su otvoreni drugi prikazi, da se stanje ne izgubi
  return (
    <>
      <KontoHinweis />
      <div hidden={ansicht !== "heute"}>
        <Partie
          key={tagNr}
          tagNr={tagNr}
          wechsleTag={wechsleTag}
          nav={nav}
          aktiv={ansicht === "heute"}
          meldePhase={(p) => setFokus(p === "lesen" || p === "frage")}
        />
      </div>
      {ansicht === "karte" && <KarteAnsicht nav={nav} />}
      {ansicht === "statistik" && <StatistikAnsicht nav={nav} />}
      {ansicht === "stammtisch" && <StammtischAnsicht nav={nav} />}
      {ansicht === "mehr" && <MehrAnsicht nav={nav} tagNr={tagNr} wechsleTag={wechsleTag} />}
      {ansicht === "fahrgast" && <FahrgastAnsicht nav={nav} />}
    </>
  );
}


function Partie({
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
  const tag = D.tage[tagNr - 1];
  const R = D.regeln;

  // Tagesdreieck: korak 1 polazište, korak 2 jedno od dva odredišta; `gewaehlt` = što je igrač stvarno izabrao
  const [sel, setSel] = useState({ von: tag.stationen[0], nach: zieleVon(tag, tag.stationen[0])[0] });
  const [gewaehlt, setGewaehlt] = useState({ von: false, nach: false });
  const [phase, setPhase] = useState<Phase>("start");
  const [modus, setModus] = useState<Modus>("hin");
  const [i, setI] = useState(0);
  const [erg, setErg] = useState<{ hin: Ergebnis[]; rueck: Ergebnis[] }>({ hin: [], rueck: [] });
  const [pos, setPos] = useState(0); // km duž trenutne trase (Hin ili Rück) od njezina početka
  const [posAnim, setPosAnim] = useState(0);
  const [posZiel, setPosZiel] = useState(0);
  const [hinEnde, setHinEnde] = useState<Ende | null>(null);
  const [rueckEnde, setRueckEnde] = useState<Ende | null>(null);
  const [hinFertig, setHinFertig] = useState(0);
  const [jetzt, setJetzt] = useState(() => Date.now());
  const [deadline, setDeadline] = useState(0);
  const [eingabe, setEingabe] = useState("");
  const [meldung, setMeldung] = useState<string | null>(null);
  const [vorschlag, setVorschlag] = useState<number | null>(null);
  const [testInfo, setTestInfo] = useState<string | null>(null); // Testmodus: zašto je unos prihvaćen/odbijen
  const [kamera, setKamera] = useState<Kamera>("folgt");
  const [tippt, setTippt] = useState(false); // polje za unos u fokusu (na mobitelu: tipkovnica otvorena)
  const posVor = useRef(0);
  // ---------- Supabase (Sprint 02c) ----------
  const heute = tagNr === heutigerTag();
  const datum = datumFuerTag(tagNr);
  const [speicher, setSpeicher] = useState<Speicher>(SERVER_AKTIV ? "pruefe" : "lokal");
  const [stand, setStand] = useState<number | null>(null); // 03d: zadnje dohvaćanje službene vožnje („Stand“)
  const [nbNeu, setNbNeu] = useState<string | null>(null); // 03d: preračun koji igrač još nije potvrdio
  const [serverMeldung, setServerMeldung] = useState<string | null>(null);
  const [offiziell, setOffiziell] = useState(false);
  const [spass, setSpass] = useState(false);
  const [offen, setOffen] = useState<Offen | null>(null);
  const [prueft, setPrueft] = useState(false); // čeka se prepoznavanje sa servera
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
  const rueckStart = useRef(0);
  const eingabeRef = useRef<HTMLInputElement>(null);

  // Hinfahrt: put Von → Nach
  // Hinfahrt: krivudava trasa iz plana (usputni gradovi), ne najkraći put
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
  // Rückfahrt: drugi put od Endstation natrag do Von
  const rPfad = useMemo(() => rueckPfadAus(pfad, sel.von, hinEnde), [pfad, sel.von, hinEnde]);
  // polja koja se na Rücku ne računaju ponovno = osvojena na Hinu, OSIM Von-polja:
  // povratak u Von-polje (Streckenmeister) donosi ga još jednom kao bonus (odluka 17. 11.)
  const hinSet = useMemo(() => new Set((hinEnde?.ids ?? []).filter((id) => id !== sel.von)), [hinEnde, sel.von]);
  const rFolge = useMemo(() => (rPfad ? feldFolge(D.netz, rPfad) : []), [rPfad]);
  const rKlein = useMemo(() => (rPfad ? kleinAufPfad(rPfad, D.klein) : []), [rPfad]);
  const rL = rPfad ? rPfad[rPfad.length - 1].km : 0;
  const rFaktor = rL / R.ziel_km;

  const rueck = modus === "rueck";
  const aPfad = rueck && rPfad ? rPfad : pfad;
  const aL = rueck ? rL : L;
  const aFaktor = rueck ? rFaktor : faktor;
  const aKlein = rueck ? rKlein : klein;
  const aFolge = rueck ? rFolge : hinFolge;
  const aAusser = rueck ? hinSet : LEER;

  const fragen = modus === "hin" ? hinFragen(tag, pfad) : rueckFragen(tag, rPfad, pfad);
  const frage: Frage | undefined = fragen[i];
  const index = useMemo(() => (frage ? indexBauen(frage) : null), [frage]);
  const liste = modus === "hin" ? erg.hin : erg.rueck;
  const ergebnis = liste[i];

  function speichern(g: Omit<Gespeichert, "sig" | "offiziell" | "spass" | "offen">) {
    try {
      const { offiziell: o, spass: sp, offen: of } = zust.current;
      localStorage.setItem(speicherKey(tagNr), JSON.stringify({ ...g, offiziell: o, spass: sp, offen: of, sig: signatur(tag) }));
    } catch {}
  }

  // trajni rezultat dana (dnevni %, km², osvojena polja)
  function ergebnisMerken(h: Ende, r: Ende | null, von = sel.von, nach = sel.nach) {
    if (zust.current.spass) return; // „Nur zum Spaß“ ne mijenja povijest
    const km2 = h.km2 + (r?.km2 ?? 0);
    const moeglich = h.moeglich + (r?.moeglich ?? 0);
    ergebnisSpeichern({
      tag: tagNr,
      datum: heuteDatum(),
      von,
      nach,
      hin: { km2: h.km2, moeglich: h.moeglich, proz: h.proz, endstation: h.station, ...(h.radar ? { radar: true } : {}) },
      rueck: r
        ? { km2: r.km2, moeglich: r.moeglich, proz: r.proz, endstation: r.station, meister: !!r.meister, ...(r.radar ? { radar: true } : {}) }
        : null,
      km2,
      moeglich,
      proz: moeglich ? (100 * km2) / moeglich : 0,
      felder: [...new Set([...h.ids, ...(r?.ids ?? [])])],
    });
  }

  // spremljeno stanje dana
  useEffect(() => {
    try {
      const roh = localStorage.getItem(speicherKey(tagNr));
      if (!roh) return;
      const g = JSON.parse(roh) as Gespeichert;
      if (g.sig !== signatur(tag) || !tag.stationen.includes(g.von) || !zieleVon(tag, g.von).includes(g.nach)) {
        localStorage.removeItem(speicherKey(tagNr));
        return;
      }
      setSel({ von: g.von, nach: g.nach });
      setGewaehlt({ von: true, nach: true });
      setErg({ hin: g.hin, rueck: g.rueck });
      setHinEnde(g.hinEnde);
      setRueckEnde(g.rueckEnde);
      setHinFertig(g.hinFertig ?? 0); // stari zapisi bez vremena: odmah otključano
      offiziellSetzen(!!g.offiziell);
      spassSetzen(!!g.spass);
      offenSetzen(g.offen ?? null);
      const p = g.rueckEnde ? g.rueckEnde.km : g.phase === "wende" ? 0 : g.hinEnde ? g.hinEnde.km : 0;
      setPos(p);
      setPosAnim(p);
      setModus(g.phase === "ende" && g.rueckEnde ? "rueck" : "hin");
      setPhase(g.phase);
    } catch {}
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tagNr]);

  // trenutno stanje igre za asinkrone odgovore servera (da kasni odgovor ne prekine novu fazu)
  const lauf = useRef({ phase, i, modus });
  lauf.current = { phase, i, modus };

  // rješenja sa servera upisuju se u pitanja igre (za „deine Antworten“ i Tagesbilanz)
  function fuellen(fragenIgre: Frage[], voll: Frage[] | undefined) {
    fragenIgre.forEach((f, k) => {
      if (voll?.[k] && voll[k].id === f.id) f.antworten = voll[k].antworten;
    });
  }

  // službena vožnja sa servera postaje stanje igre (i na drugom uređaju)
  function uebernehmen(f: ServerFahrt, s: Speicher) {
    const hp = hinPfad(D.netz, tag, f.von, f.nach);
    fuellen(hinFragen(tag, hp), f.hin.fragen);
    if (f.rueck) fuellen(rueckFragen(tag, rueckPfadAusNetz(D.netz, hp, f.von, f.hin.ende), hp), f.rueck.fragen);
    offiziellSetzen(true);
    spassSetzen(false);
    offenSetzen(null);
    setSpeicher(s);
    setServerMeldung(null);
    // igrač je u međuvremenu krenuo dalje (npr. Rückfahrt): ne prekidati ga
    if (lauf.current.phase !== "start" && lauf.current.phase !== "wende" && lauf.current.phase !== "ende") return;
    const erg2 = { hin: f.hin.erg, rueck: f.rueck?.erg ?? [] };
    const mitRueck = !f.hin.ende.radar && f.hin.ende.station !== f.von;
    const ph: "wende" | "ende" = f.rueck || !mitRueck ? "ende" : "wende";
    setSel({ von: f.von, nach: f.nach });
    setGewaehlt({ von: true, nach: true });
    setErg(erg2);
    setHinEnde(f.hin.ende);
    setRueckEnde(f.rueck?.ende ?? null);
    setHinFertig(f.hin_fertig);
    const p = f.rueck ? f.rueck.ende.km : ph === "wende" ? 0 : f.hin.ende.km;
    setPos(p);
    setPosAnim(p);
    setModus(f.rueck ? "rueck" : "hin");
    setPhase(ph);
    speichern({ von: f.von, nach: f.nach, hin: erg2.hin, rueck: erg2.rueck, hinEnde: f.hin.ende, rueckEnde: f.rueck?.ende ?? null, hinFertig: f.hin_fertig, phase: ph });
    ergebnisMerken(f.hin.ende, f.rueck?.ende ?? null, f.von, f.nach);
  }

  // 03d: nakon dohvaćanja službene vožnje – vrijeme „Stand“ i obavijest o preračunu (jednom po preračunu)
  const nbKey = `wieweit:de:nachberechnet:${datum}`;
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

  // predaja službene vožnje; ponovni pokušaj šalje isti paket (isti request_id → bez duplikata)
  async function einreichen(o: Offen) {
    offenSetzen(o);
    setSpeicher("sendet");
    setServerMeldung(null);
    try {
      const r = o.art === "hin" ? await serverHin(o.paket) : await serverRueck(o.paket);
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
          if (o?.art === "rueck" && r.fahrt.status === "hin_completed") return einreichen(o);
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
  // i svakih 5 min dok je vidljiva – samo na ekranu rezultata (wende/ende), nikad usred vožnje ni u „Nur zum Spaß“
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    let aus = false;
    const osvjezi = async () => {
      if (document.visibilityState !== "visible") return;
      if (!zust.current.offiziell || zust.current.spass || zust.current.offen) return;
      const ph = lauf.current.phase;
      if (ph !== "wende" && ph !== "ende") return;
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
      const fz = idx == null ? null : fahrzeugFuer(frage.antworten[idx], R);
      const plus = fz ? fz.km * aFaktor : R.fehlversuch_km;
      const bei = ortBei(aPfad, aKlein, pos);
      const setze = (alt: Ergebnis[]) => {
        const neu = [...alt];
        const e = neu[i] || { antwort: null, fahrzeug: null, km: 0, versuche: [] };
        neu[i] = { ...e, antwort: idx, fahrzeug: fz ? fz.id : null, km: plus, bei, zeit: new Date().toISOString(), ...info };
        return neu;
      };
      setErg((alt) => (rueck ? { ...alt, rueck: setze(alt.rueck) } : { ...alt, hin: setze(alt.hin) }));
      posVor.current = pos;
      setPosZiel(Math.min(aL, pos + plus));
      setVorschlag(null);
      setMeldung(null);
      setEingabe("");
      setKamera("folgt");
      setPhase("fahrt");
    },
    [frage, R, aFaktor, i, pos, rueck, aL, aPfad, aKlein]
  );

  useEffect(() => {
    if (phase === "lesen" && jetzt >= deadline) {
      setPhase("frage");
      setDeadline(Date.now() + R.zeit_pro_frage_s * 1000);
      setJetzt(Date.now());
    } else if (phase === "frage" && jetzt >= deadline && deadline > 0) abschliessen(null);
  }, [jetzt, deadline, phase, R.zeit_pro_frage_s, abschliessen]);

  useEffect(() => {
    if (phase === "frage") eingabeRef.current?.focus();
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
    const von = posAnim, bis = posZiel;
    const dauer = Math.min(2400, 500 + (Math.abs(bis - von) * 12) / Math.max(0.5, aFaktor));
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
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [phase, aktiv]);

  // polja osvojena ovim odgovorom
  const neuJetzt = phase === "fahrt" || phase === "karte" ? neueFelder(aFolge, posVor.current, posZiel, aAusser) : [];

  function frageStarten(n: number) {
    setI(n);
    setTestInfo(null);
    setPhase("lesen");
    setDeadline(Date.now() + R.lesezeit_s * 1000);
    setJetzt(Date.now());
  }

  function weiter() {
    if (i + 1 < fragen.length) return frageStarten(i + 1);
    if (!rueck) {
      const roh = summe(erg.hin);
      const e = hinEndeBerechnen(roh, { netz: D.netz, pfad, folge: hinFolge, FM, R, von: sel.von });
      if (e.radar) {
        setHinEnde(e);
        setPos(0);
        setPosAnim(0);
        setPhase("ende");
        speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: [], hinEnde: e, rueckEnde: null, phase: "ende" });
        ergebnisMerken(e, null);
        hinEinreichen(); // i „geblitzt“ se sprema u povijest
        return;
      }
      const stop = e.km;
      // tko nije izašao iz polaznog polja, nema Rückfahrt
      const mitRueck = e.station !== sel.von;
      const fertig = Date.now();
      setHinFertig(fertig);
      setHinEnde(e);
      setPos(mitRueck ? 0 : stop);
      setPosAnim(mitRueck ? 0 : stop);
      setPhase(mitRueck ? "wende" : "ende");
      speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: [], hinEnde: e, rueckEnde: null, hinFertig: fertig, phase: mitRueck ? "wende" : "ende" });
      ergebnisMerken(e, null);
      hinEinreichen();
      return;
    }
    if (!hinEnde || !rPfad) return;
    const roh = summe(erg.rueck);
    const e = rueckEndeBerechnen(roh, { netz: D.netz, rPfad, rFolge, FM, R, von: sel.von, hinEnde, hinSet });
    setRueckEnde(e);
    setPos(e.km);
    setPosAnim(e.km);
    setPhase("ende");
    speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: erg.rueck, hinEnde, rueckEnde: e, hinFertig, phase: "ende" });
    ergebnisMerken(hinEnde, e);
    if (SERVER_AKTIV && !zust.current.spass)
      einreichen({
        art: "rueck",
        paket: { datum, request_id: neueId(), gestartet: rueckStart.current ? new Date(rueckStart.current).toISOString() : null, antworten: erg.rueck.map(eingabeAus) },
      });
    else if (SERVER_AKTIV) setSpeicher("spass");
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
        antworten: erg.hin.map(eingabeAus),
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

  function rueckStarten() {
    rueckStart.current = Date.now();
    setModus("rueck");
    setPos(0);
    setPosAnim(0);
    setKamera("folgt");
    frageStarten(0);
  }

  // Testmodus: Rückfahrt odmah otključati (pomakne vrijeme kraja Hinfahrta unatrag)
  function sofortFreischalten() {
    if (!hinEnde) return;
    const t = Date.now() - SPERRE_H * 3600000 - 60000;
    setHinFertig(t);
    speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: [], hinEnde, rueckEnde: null, hinFertig: t, phase: "wende" });
  }

  // Rückfahrt više nije moguća (nakon 23:30): dan završava samo s Hinfahrtom
  function tagAbschliessen() {
    if (!hinEnde) return;
    setPos(hinEnde.km);
    setPosAnim(hinEnde.km);
    setPhase("ende");
    speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: [], hinEnde, rueckEnde: null, hinFertig, phase: "ende" });
  }

  // 03d: službena vožnja – neprepoznat upis ide na provjeru (odluka Kresimira 18. 11. 2026); „Nur zum Spaß“ ne
  const nichtGefundenText = (t: string) =>
    SERVER_AKTIV && heute && !zust.current.spass
      ? `„${t}“ ist nicht auf der Liste. Wird geprüft – wenn die Antwort stimmt, wird deine Fahrt nachberechnet.`
      : `„${t}“ ist nicht auf der Liste.`;

  function versuchMerken(text: string) {
    const setze = (alt: Ergebnis[]) => {
      const neu = [...alt];
      const e = neu[i] || { antwort: null, fahrzeug: null, km: 0, versuche: [] };
      neu[i] = { ...e, versuche: [...e.versuche, { text, grund: "nicht auf der Liste", zeit: new Date().toISOString() }] };
      return neu;
    };
    setErg((alt) => (rueck ? { ...alt, rueck: setze(alt.rueck) } : { ...alt, hin: setze(alt.hin) }));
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
        richtung: modus,
        von: sel.von,
        nach: sel.nach,
        position: i + 1,
        frage_id: f.id,
        eingabe: text,
        ...(ja ? { ja: true } : {}),
        hin_ende: rueck ? hinEnde : null,
      });
      // u međuvremenu je isteklo vrijeme ili je pitanje zamijenjeno
      if (lauf.current.phase !== "frage" || lauf.current.i !== jetzt.i || lauf.current.modus !== jetzt.modus) return;
      setTestInfo(r.grund ?? null);
      if (r.typ === "treffer") {
        f.antworten[r.idx] = r.antwort;
        abschliessen(r.idx, { eingabe: text, korrigiert: r.korrigiert, erkennung: r.grund, ...(ja ? { ja: true } : {}) });
      } else if (r.typ === "vorschlag") {
        setVorschlagName(r.name);
        setVorschlag(r.idx);
      } else if (r.typ === "mehrdeutig") setMeldung(`Mehrdeutig: ${r.namen.join(" oder ")}? Bitte genauer.`);
      else {
        versuchMerken(text);
        setMeldung(nichtGefundenText(text));
        setEingabe("");
      }
    } catch (e) {
      if (lauf.current.phase === "frage") setMeldung(e instanceof Error ? e.message : "Keine Verbindung zum Server");
    } finally {
      setPrueft(false);
    }
  }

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
      const idx = testAntwortAus(frage, zahl, aFaktor, R);
      if (idx != null) return abschliessen(idx);
    }
    const r = erkennen(text, index);
    setTestInfo(r.grund);
    if (r.typ === "treffer") abschliessen(r.idx, { eingabe: text, korrigiert: r.korrigiert, erkennung: r.grund });
    else if (r.typ === "vorschlag") setVorschlag(r.idx);
    else if (r.typ === "mehrdeutig") setMeldung(`Mehrdeutig: ${r.idxs.map((x) => frage.antworten[x].n).join(" oder ")}? Bitte genauer.`);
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
    if (ja) abschliessen(vorschlag, { eingabe: eingabe.trim(), korrigiert: true, erkennung: `Meinst du – ja (${testInfo ?? ""})`, ja: true });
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
    setErg({ hin: [], rueck: [] });
    setHinEnde(null);
    setRueckEnde(null);
    setHinFertig(0);
    setPos(0);
    setPosAnim(0);
    setModus("hin");
    setI(0);
    setPhase("start");
  }

  // ---------- karta: trase, dionice po vozilu, polja ----------
  const live = phase === "fahrt" || phase === "karte" ? { idx: i, pos: posAnim } : null;
  const hinSeg = segmenteAus(erg.hin, rueck ? erg.hin.length : i, L, R, rueck ? null : live);
  const rSeg = rPfad && rueck ? segmenteAus(erg.rueck, i, rL, R, live) : rPfad && rueckEnde ? segmenteAus(erg.rueck, erg.rueck.length, rL, R, null) : [];
  const strecken: Strecke[] = [{ pfad, segmente: hinSeg }];
  if (rPfad) strecken.push({ pfad: rPfad, segmente: rSeg, rueck: true });
  const imHin = !hinEnde;
  const imRueck = !!hinEnde && !rueckEnde && rueck;
  const zustand: FelderZustand = {
    hin: imHin ? eroberteIds(hinFolge, posAnim) : hinEnde!.ids,
    rueck: imRueck ? eroberteIds(rFolge, posAnim, hinSet) : rueckEnde?.ids ?? [],
    moeglich: imHin ? moeglicheIds(hinFolge) : phase === "wende" || imRueck ? moeglicheIds(rFolge, hinSet) : [],
  };
  const liveWertung = imHin ? wertung(hinFolge, posAnim, FM) : imRueck ? wertung(rFolge, posAnim, FM, hinSet) : null;
  const hier = ortBei(aPfad, aKlein, posAnim);
  // ikona na karti: vozilo koje upravo vozi, inače zadnje korišteno
  const ich = fahrzeugById((phase === "fahrt" || phase === "karte" ? liste[i] : liste[i - 1])?.fahrzeug, R)?.emoji ?? "🚆";
  const rest = Math.max(0, (deadline - jetzt) / 1000);
  const tagKm2 = (hinEnde?.km2 ?? 0) + (rueckEnde?.km2 ?? 0);

  const kopf = (
    <header className="kopf">
      <Marke />
      {nav}
      <div className="kopf-info">
        <span>Tag {tagNr}</span>
        {phase !== "start" && (
          <span className="km">
            {liveWertung ? `${rueck ? "↩ " : ""}${km2Text(liveWertung.km2)} · ${prozText(liveWertung.proz)}` : km2Text(tagKm2)}
          </span>
        )}
        <KontoKnopf />
        <ThemeSchalter />
      </div>
    </header>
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
  // Rückfahrt tek kad je Hinfahrt spremljena (inače server ne bi znao za koju vožnju)
  const rueckGesperrt = SERVER_AKTIV && (speicher === "sendet" || speicher === "fehler" || speicher === "pruefe" || (speicher === "offline" && !!offen));

  // ---------- Start: Tagesdreieck ----------
  if (phase === "start") {
    const moeglich = flaeche(moeglicheIds(hinFolge), FM);
    const bereit = gewaehlt.von && gewaehlt.nach;
    return (
      <main className="seite">
        {kopf}
        <section className="fahrkarte dreieck-wahl">
          <div className="fk-kopf">
            <span>Tagesdreieck · Tag {tagNr}</span>
            <span className="leise">Hin- und Rückfahrt</span>
          </div>
          <div className="dw-schritt" id="dw-von-titel">
            <span className="dw-nr">1</span> Woher fährst du?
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
            <span className="dw-nr">2</span> Wohin?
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
            ) : (
              <p className="leise klein dw-hinweis">Wähle zuerst deinen Startbahnhof – die anderen beiden sind deine möglichen Ziele.</p>
            )}
          </div>
          {bereit && (
            <div className="fk-info">
              <div className="dw-richtung">
                {ST[sel.von].name} → {ST[sel.nach].name}
              </div>
              <b>{kmText(L)}</b>
              {trasse?.ueber.length ? <> über {trasse.ueber.map((u) => ST[u].name).join(", ")}</> : null} · {pfad.length - 2} Zwischenhalte ·{" "}
              <b>{hinFolge.length} Felder</b> · {km2Text(moeglich)}
            </div>
          )}
        </section>
        <div className="karte-rahmen">
          <Karte
            netz={D.netz}
            felder={D.felder}
            zustand={bereit ? { moeglich: moeglicheIds(hinFolge) } : {}}
            pfad={bereit ? pfad : null}
            km={0}
            kamera="ganz"
            dreieck={dreieckPfade.filter((d) => !bereit || d.key !== paarKey(sel.von, sel.nach)).map((d) => d.pfad)}
            vonIds={tag.stationen}
            nachIds={gewaehlt.von ? zieleVon(tag, sel.von) : []}
            gewaehlt={gewaehlt.von ? { von: sel.von, nach: gewaehlt.nach ? sel.nach : "" } : undefined}
          />
        </div>
        <section className="karte-text">
          <p>
            <b>Hinfahrt:</b> 8 Fragen – je <b>seltener</b> deine Antwort, desto weiter Richtung {bereit ? ST[sel.nach].name : "Ziel"}. Jedes Feld, in das dein Zug
            einfährt, gehört dir.
            <br />
            <b>Rückfahrt</b> ({SPERRE_H} h später, abends früher; Start bis {SPAETESTENS} Uhr): 8 neue Fragen auf einem <b>anderen Weg</b> zurück nach {bereit ? ST[sel.von].name : "Hause"} – wieder gilt: je seltener, desto weiter.
            Wer zurück ins Startfeld kommt, wird Streckenmeister 🏅 – das Startfeld zählt dann doppelt.
          </p>
          <Legende R={R} faktor={faktor} />
          {SERVER_AKTIV && offiziell && (
            <p className="speicher-hinweis spass">🎈 Deine offizielle Fahrt für heute ist gespeichert – jede weitere Runde ist nur zum Spaß.</p>
          )}
          {SERVER_AKTIV && !heute && <p className="speicher-hinweis spass">🎈 Offiziell zählt nur der heutige Tag – dieser Tag nur zum Spaß.</p>}
          {SERVER_AKTIV && speicher === "offline" && <p className="speicher-hinweis fehler">⚠️ Keine Verbindung zum Server – du kannst trotzdem fahren.</p>}
          <button className="knopf haupt gross" onClick={hinStarten} disabled={!bereit || speicher === "pruefe"}>
            {speicher === "pruefe"
              ? "Verbinde …"
              : bereit
                ? `Abfahrt in ${ST[sel.von].name}`
                : gewaehlt.von
                  ? "Wähle dein Ziel"
                  : "Wähle deinen Startbahnhof"}
          </button>
          <details className="regeln-box">
            <summary>Regeln</summary>
            <ul className="regeln">
              <li>
                Pro Frage {R.zeit_pro_frage_s} Sekunden, davor {R.lesezeit_s} Sekunden zum Lesen. Raten so oft du willst.
              </li>
              <li>Der Text unter der Frage sagt, was zählt.</li>
              <li>Die Karte ist in Felder (Tarifzonen) geteilt. Dein Startfeld zählt sofort, jedes weitere, sobald dein Zug hineinfährt.</li>
              <li>
                Die Rückfahrt kannst du {SPERRE_H} Stunden nach dem Ende der Hinfahrt starten
                {HIN_SPAETESTENS ? ` – wer die Hinfahrt nach ${HIN_SPAETESTENS} Uhr beendet, wartet nur ${SPERRE_SPAET_H} Stunde` : ""}. Start bis
                spätestens {SPAETESTENS} Uhr.
              </li>
              <li>Gewertet wird die eroberte Fläche in km² – und in Prozent der Fläche, die auf deiner Strecke möglich war.</li>
              <li>Zwei Antworten pro Frage sind Raketen 🚀.</li>
              <li>Wer zu viel schafft, wird geblitzt 📸.</li>
              <li>Endstation ist das Feld, in dem dein Zug hält – dort beginnt die Rückfahrt.</li>
            </ul>
          </details>
          <TestTag tagNr={tagNr} wechsleTag={wechsleTag} />
        </section>
        <Fuss />
      </main>
    );
  }

  // ---------- Pitanje ----------
  if ((phase === "lesen" || phase === "frage") && frage) {
    const lesen = phase === "lesen";
    const gesamt = lesen ? R.lesezeit_s : R.zeit_pro_frage_s;
    const anteil = posAnim / Math.max(1, aL);
    return (
      <main className="seite">
        {kopf}
        <div className={rueck ? "fortschritt rueck" : "fortschritt"} aria-hidden>
          <div style={{ width: `${Math.min(100, Math.max(0, anteil * 100))}%` }} />
        </div>
        <p className="wo">
          <span className={rueck ? "etikett rueck" : "etikett"}>{rueck ? "Rückfahrt · selten gewinnt" : "Hinfahrt · selten gewinnt"}</span>
          {SERVER_AKTIV && spass && <span className="etikett hell">Nur zum Spaß</span>}
          in {hier}
          {frage.code && <span className="etikett hell">Frage zu {frage.ort}</span>}
          {TESTMODUS && !frage.code && frage.schwierigkeit && <span className="etikett hell">Test: {frage.schwierigkeit}</span>}
        </p>
        <div className={tippt ? "karte-rahmen mini-karte klein" : "karte-rahmen mini-karte"}>
          <Karte netz={D.netz} felder={D.felder} zustand={zustand} pfad={aPfad} km={posAnim} strecken={strecken} klein={aKlein} kamera="folgt" fuellen ich={ich} />
        </div>
        <section className="frage-box">
          <FragenZaehler i={i} n={fragen.length} erg={liste} rueck={rueck} />
          <h2>{frage.frage}</h2>
          {frage.grenzen && <p className="grenzen">{frage.grenzen}</p>}
          {TESTMODUS && (
            <p className="leise klein">
              Test: {[...R.fahrzeuge, R.jackpot].map((f) => `${f.km} ${f.emoji}`).join(" · ")} · 0 = nichts
            </p>
          )}
          <div className={lesen ? "uhr lesen" : rest < 8 ? "uhr knapp" : "uhr"}>
            <div style={{ width: `${(rest / gesamt) * 100}%` }} />
            <span>{lesen ? `Gleich geht's los … ${Math.ceil(rest)}` : `${Math.ceil(rest)} s`}</span>
          </div>
          {vorschlag != null ? (
            <div className="vorschlag" onKeyDown={(e) => e.key === "Escape" && vorschlagAntwort(false)}>
              <p>
                Meinst du <b>{vorschlagName ?? frage.antworten[vorschlag]?.n}</b>?
              </p>
              <div className="zeile">
                <button className="knopf haupt" autoFocus onClick={() => vorschlagAntwort(true)}>
                  Ja
                </button>
                <button className="knopf" onClick={() => vorschlagAntwort(false)}>
                  Nein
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
                onBlur={() => setTippt(false)}
                disabled={lesen}
                placeholder={lesen ? "Lies die Frage …" : "Deine Antwort"}
                autoComplete="off"
                autoCorrect="off"
                autoCapitalize="off"
                spellCheck={false}
                enterKeyHint="send"
              />
              <button className="knopf haupt" disabled={lesen || !eingabe.trim() || prueft}>
                {prueft ? "…" : "Senden"}
              </button>
            </form>
          )}
          {meldung && <p className="meldung">{meldung}</p>}
          {TESTMODUS && testInfo && <p className="leise klein">Test · Erkennung: {testInfo}</p>}
          {ergebnis?.versuche?.length ? <p className="versuche">Abgelehnt: {ergebnis.versuche.map((v) => v.text).join(", ")}</p> : null}
        </section>
      </main>
    );
  }

  // ---------- Vožnja ----------
  if ((phase === "fahrt" || phase === "karte") && frage) {
    const e = ergebnis;
    const fz = fahrzeugById(e?.fahrzeug, R);
    const zuende = i + 1 >= fragen.length;
    const neuKm2 = flaeche(neuJetzt, FM);
    const zielName = rueck ? ST[sel.von].name : ST[sel.nach].name;
    return (
      <main className="seite">
        {kopf}
        <section className="fahrt-kopf">
          <FragenZaehler i={i} n={fragen.length} erg={liste} rueck={rueck} fertig />
          {fz && e?.antwort != null && frage.antworten[e.antwort] ? (
            <p className={fz.id === R.jackpot.id ? "jackpot" : ""}>
              <span className="emoji">{fz.emoji}</span> <b>{frage.antworten[e.antwort].n}</b> · {fz.name} · <span className="plus">+{kmText(e.km)}</span>
              {" · "}
              <span className="plus">{neuJetzt.length ? `+${km2Text(neuKm2)}` : "kein neues Feld"}</span>
            </p>
          ) : (
            <p>
              <span className="emoji">⚠️</span> Signalstörung – der Zug steht.
            </p>
          )}
          {e?.korrigiert && e.eingabe && e.antwort != null && frage.antworten[e.antwort] && (
            <p className="korrektur">
              ✓ Gezählt als <b>{frage.antworten[e.antwort].n}</b> – du hast „{e.eingabe}“ geschrieben.
            </p>
          )}
          {TESTMODUS && e?.erkennung && <p className="leise klein">Test · Erkennung: {e.erkennung}</p>}
        </section>
        <KartenRahmen
          pfad={aPfad}
          strecken={strecken}
          zustand={zustand}
          km={posAnim}
          klein={aKlein}
          kamera={kamera}
          setKamera={setKamera}
          hier={hier}
          schild={rueck ? `${kmText(posAnim)} Rückfahrt` : `${kmText(posAnim)} ab ${ST[sel.von].name}`}
          reichweite={phase === "karte" && i + 1 < fragen.length ? { faktor: aFaktor, ziel: aL } : null}
          ich={ich}
        />
        {phase === "karte" && (
          <section className="karte-text">
            {neuJetzt.map((id) => (
              <StadtKarte key={id} id={id} name={ST[id].name} />
            ))}
            {!neuJetzt.length && <p className="leise">Noch {kmText(aL - pos)} bis {zielName}.</p>}
            {liveWertung && (
              <p className="flaeche-zeile">
                <span>
                  Erobert: <b>{km2Text(liveWertung.km2)}</b>
                </span>
                <span>
                  <b>{prozText(liveWertung.proz)}</b> von {km2Text(liveWertung.moeglich)}
                </span>
              </p>
            )}
            {!rueck && pos >= L && <p className="ziel-text">Ziel erreicht! Alle Felder der Strecke gehören dir.</p>}
            {rueck && pos >= rL && <p className="ziel-text">Zurück in {ST[sel.von].name}! 🏅</p>}
            <button className="knopf haupt" onClick={weiter}>
              {zuende ? (rueck ? "Zur Tagesbilanz" : "Aussteigen") : "Nächste Frage"}
            </button>
          </section>
        )}
      </main>
    );
  }

  // ---------- Okretanje: kraj Hinfahrta ----------
  if (phase === "wende" && hinEnde && rPfad) {
    const station = ST[hinEnde.station];
    const ueber = rPfad.slice(1, -1).map((p) => p.name);
    const rMoeglich = moeglicheIds(rFolge, hinSet);
    return (
      <main className="seite">
        {kopf}
        <KartenRahmen
          pfad={rPfad}
          strecken={strecken}
          zustand={zustand}
          km={0}
          klein={rKlein}
          kamera="ganz"
          hier={station.name}
          schild="Endstation"
          reichweite={{ faktor: rFaktor, ziel: rL }}
          ich="🚉"
        />
        <section className="karte-text">
          <div className="ergebnis-schild">
            <span className="leise">
              Hinfahrt · {ST[sel.von].name} → {ST[sel.nach].name}
            </span>
            <strong>{prozText(hinEnde.proz)}</strong>
            <span>
              {km2Text(hinEnde.km2)} von {km2Text(hinEnde.moeglich)} erobert · {hinEnde.ids.length} {hinEnde.ids.length === 1 ? "Feld" : "Felder"}
            </span>
            <span>
              Endstation: <b>{station.name}</b>
              {hinEnde.station === sel.nach ? " – Ziel erreicht!" : ""}
            </span>
          </div>
          <StadtKarte id={station.id} name={station.name} />
          <p>
            Zurück geht&apos;s auf einem <b>anderen Weg</b>: {kmText(rL)}
            {ueber.length ? ` über ${ueber.slice(0, 3).join(", ")}${ueber.length > 3 ? " …" : ""}` : ""} nach {ST[sel.von].name}. Dort warten{" "}
            <b>{rMoeglich.length} neue Felder</b> ({km2Text(flaeche(rMoeglich, FM))}). Wieder gilt: je <b>seltener</b> die Antwort, desto weiter.
          </p>
          {hinweis}
          {rueckGesperrt ? (
            <p className="leise">Die Rückfahrt startet, sobald deine Hinfahrt gespeichert ist.</p>
          ) : (
            <RueckSperre fenster={TESTMODUS ? { ab: 0, bis: Infinity } : rueckFenster(hinFertig)} starten={rueckStarten} abschliessen={tagAbschliessen} />
          )}
          {TESTMODUS && <p className="leise klein">Testmodus: Rückfahrt ohne Wartezeit.</p>}
          <Auswertung titel="Hinfahrt · deine Antworten" fragen={hinFragen(tag, pfad)} erg={erg.hin} faktor={faktor} />
          <TestTag tagNr={tagNr} wechsleTag={wechsleTag} freischalten={TESTMODUS ? undefined : sofortFreischalten} zuruecksetzen={nochmal} />
        </section>
        <Fuss />
      </main>
    );
  }

  // ---------- Kraj dana ----------
  return (
    <Tagesbilanz
      tagNr={tagNr}
      tag={tag}
      von={sel.von}
      nach={sel.nach}
      pfad={pfad}
      rPfad={rPfad}
      hinFolge={hinFolge}
      rFolge={rFolge}
      erg={erg}
      hinEnde={hinEnde}
      rueckEnde={rueckEnde}
      strecken={strecken}
      zustand={zustand}
      klein={klein}
      rKlein={rKlein}
      nochmal={nochmal}
      wechsleTag={wechsleTag}
      nav={nav}
      aktiv={aktiv}
      hinweis={hinweis}
    />
  );
}

// dionice po vozilu duž jedne trase; live = odgovor koji se upravo vozi
function segmenteAus(e: Ergebnis[], n: number, Lmax: number, R: Regeln, live: { idx: number; pos: number } | null): Segment[] {
  const out: Segment[] = [];
  let km = 0;
  const m = live ? live.idx : n;
  for (let k = 0; k < m; k++) {
    const f = fahrzeugById(e[k]?.fahrzeug, R);
    const bis = Math.min(Lmax, km + (e[k]?.km || 0));
    if (f && bis > km) out.push({ von: km, bis, farbe: f.farbe });
    km = bis;
  }
  if (live) {
    const f = fahrzeugById(e[live.idx]?.fahrzeug, R);
    if (f && live.pos > km) out.push({ von: km, bis: live.pos, farbe: f.farbe });
  }
  return out;
}

function KartenRahmen(props: {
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

function StadtKarte({ id, name }: { id: string; name: string }) {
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

function Legende({ R, faktor }: { R: Regeln; faktor: number }) {
  return (
    <div className="legende">
      {[...R.fahrzeuge, R.jackpot].map((f) => (
        <div key={f.id} className="leg-item">
          <span className="leg-emoji" style={{ borderColor: f.farbe }}>
            {f.emoji}
          </span>
          <span className="leg-name">{f.name}</span>
          <span className="leg-km">+{Math.round(f.km * faktor)}</span>
        </div>
      ))}
      <div className="leg-pfeil">
        <span>Hinfahrt: häufige Antwort</span>
        <span>seltene Antwort →</span>
      </div>
    </div>
  );
}

function Tagesbilanz(props: {
  tagNr: number;
  tag: Tag;
  von: string;
  nach: string;
  pfad: PfadPunkt[];
  rPfad: PfadPunkt[] | null;
  hinFolge: Eintritt[];
  rFolge: Eintritt[];
  erg: { hin: Ergebnis[]; rueck: Ergebnis[] };
  hinEnde: Ende | null;
  rueckEnde: Ende | null;
  strecken: Strecke[];
  zustand: FelderZustand;
  klein: ReturnType<typeof kleinAufPfad>;
  rKlein: ReturnType<typeof kleinAufPfad>;
  nochmal: () => void;
  wechsleTag: (n: number) => void;
  nav: React.ReactNode;
  aktiv: boolean;
  hinweis?: React.ReactNode; // stanje spremanja na serveru
}) {
  const { tagNr, tag, von, nach, pfad, rPfad, hinFolge, rFolge, erg, hinEnde, rueckEnde, strecken, zustand, klein, rKlein, nochmal, wechsleTag, nav, aktiv, hinweis } = props;
  const R = D.regeln;
  const [kamera, setKamera] = useState<Kamera>("ganz");
  const [kopiert, setKopiert] = useState(false);
  const [abgKopiert, setAbgKopiert] = useState(false);
  // ukupno osvojeno kroz sve spremljene dane (karta koja se puni)
  const [frueher, setFrueher] = useState<{ ids: string[]; tage: number }>({ ids: [], tage: 0 });
  useEffect(() => {
    const alle = Object.values(ergebnisseLaden());
    setFrueher({ ids: alle.flatMap((e) => (e.tag === tagNr ? [] : e.felder)), tage: alle.length });
  }, [tagNr, hinEnde, rueckEnde]);

  const fragenHin = hinFragen(tag, pfad);
  const L = pfad[pfad.length - 1].km;
  const faktor = L / R.ziel_km;
  const rL = rPfad ? rPfad[rPfad.length - 1].km : 0;
  const rFaktor = rL / R.ziel_km;
  const hinSet = new Set((hinEnde?.ids ?? []).filter((id) => id !== von)); // Von-polje na Rücku = bonus za Meistera
  const emojis = (e: Ergebnis[], n: number) => Array.from({ length: n }, (_, k) => fahrzeugById(e[k]?.fahrzeug, R)?.emoji ?? "⚠️").join("");
  const meister = !!rueckEnde?.meister;
  const tagKm2 = (hinEnde?.km2 ?? 0) + (rueckEnde?.km2 ?? 0);
  const tagMoeglich = (hinEnde?.moeglich ?? 0) + (rueckEnde?.moeglich ?? 0);
  const tagProz = tagMoeglich ? (100 * tagKm2) / tagMoeglich : 0;
  const tagFelder = [...new Set([...(hinEnde?.ids ?? []), ...(rueckEnde?.ids ?? [])])];
  const gesamt = anteilDeutschland([...frueher.ids, ...tagFelder], FM, DE_KM2);
  const fragenRueck = rueckFragen(tag, rPfad, pfad);
  const hinZeile = hinEnde?.radar
    ? `Hin: 📸 geblitzt ${emojis(erg.hin, 8)}`
    : `Hin: ${prozText(hinEnde?.proz ?? 0)} · ${km2Text(hinEnde?.km2 ?? 0)} bis ${ST[hinEnde?.station ?? von].name} ${emojis(erg.hin, 8)}`;
  const rueckZeile = !rueckEnde
    ? ""
    : rueckEnde.radar
      ? `Rück: 📸 geblitzt ${emojis(erg.rueck, 8)}`
      : `Rück: ${prozText(rueckEnde.proz)} · ${km2Text(rueckEnde.km2)} bis ${ST[rueckEnde.station].name} ${emojis(erg.rueck, 8)}`;
  const teilen = [
    `Wie weit? · Tag ${tagNr}`,
    `🚆 ${ST[von].name} → ${ST[nach].name}`,
    hinZeile,
    rueckZeile,
    `🗺️ ${prozText(tagProz)} · ${km2Text(tagKm2)} erobert`,
    meister ? "🏅 Streckenmeister" : "",
    "wieweit.com",
  ]
    .filter(Boolean)
    .join("\n");
  const abgelehnt = [
    ...fragenHin.map((f, k) => ({ f, v: erg.hin[k]?.versuche ?? [] })),
    ...fragenRueck.map((f, k) => ({ f, v: erg.rueck[k]?.versuche ?? [] })),
  ]
    .filter((x) => x.v.length)
    .map((x) => `${x.f.code ?? x.f.id} (${x.f.frage}): ${x.v.map((v) => v.text).join(", ")}`);

  // Fahrtenbuch: nakon svakog odgovora mjesto do kojeg se stiglo, vozilo, km i nova polja (km²)
  // (jedna lista s odgovorima: svaki redak se otvara i pokazuje pitanje i sve valjane odgovore)
  type Zeile = { nr: number; emoji: string; fahrzeug: string; ort: string; km: number; km2: number | null; antwort: string; rueck: boolean; f: Frage; e: Ergebnis | undefined; faktor: number };
  const buch: Zeile[] = [];
  const zeilen = (fragen: Frage[], e: Ergebnis[], p: PfadPunkt[], kl: typeof klein, folge: Eintritt[], Lmax: number, ausser: Set<string>, r: boolean, radar: boolean) => {
    let pos = 0;
    fragen.forEach((f, k) => {
      const x = e[k];
      const neu = Math.min(Lmax, pos + (x?.km || 0));
      const fz = fahrzeugById(x?.fahrzeug, R);
      buch.push({
        nr: k + 1,
        emoji: fz?.emoji ?? "⚠️",
        fahrzeug: fz?.name ?? "Signalstörung",
        ort: ortBei(p, kl, neu),
        km: x?.km || 0,
        km2: radar ? null : flaeche(neueFelder(folge, pos, neu, ausser), FM),
        antwort: x?.antwort != null ? f.antworten[x.antwort]?.n ?? "–" : "–",
        rueck: r,
        f,
        e: x,
        faktor: Lmax / R.ziel_km,
      });
      pos = neu;
    });
  };
  zeilen(fragenHin, erg.hin, pfad, klein, hinFolge, L, LEER, false, !!hinEnde?.radar);
  if (rueckEnde && rPfad) zeilen(fragenRueck, erg.rueck, rPfad, rKlein, rFolge, rL, hinSet, true, !!rueckEnde.radar);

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
  const zuletzt = rueckEnde && rPfad ? { p: rPfad, km: rueckEnde.km, kl: rKlein } : { p: pfad, km: hinEnde?.km ?? 0, kl: klein };

  // ---------- Replay: ubrzano ponavljanje cijelog dana (Hin + Rück) ----------
  type Schritt = { rueck: boolean; von: number; bis: number; idx: number; emoji: string };
  const schritte: Schritt[] = [];
  {
    let a = 0;
    fragenHin.forEach((_, k) => {
      const e = erg.hin[k];
      const b = Math.min(L, a + (e?.km || 0));
      schritte.push({ rueck: false, von: a, bis: b, idx: k, emoji: fahrzeugById(e?.fahrzeug, R)?.emoji ?? "⚠️" });
      a = b;
    });
    if (rueckEnde && rPfad) {
      a = 0;
      fragenRueck.forEach((_, k) => {
        const e = erg.rueck[k];
        const b = Math.min(rL, a + (e?.km || 0));
        schritte.push({ rueck: true, von: a, bis: b, idx: k, emoji: fahrzeugById(e?.fahrzeug, R)?.emoji ?? "⚠️" });
        a = b;
      });
    }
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
    pfad: zuletzt.p,
    km: zuletzt.km,
    klein: zuletzt.kl,
    strecken,
    zustand: { ...zustand, frueher: frueher.ids } as FelderZustand,
    hier: ST[rueckEnde?.station ?? hinEnde?.station ?? von].name,
    schild: `${km2Text(tagKm2)} erobert`,
    ich: undefined as string | undefined,
  };
  if (replayAn && schritte.length) {
    const k = Math.max(0, Math.min(schritte.length - 1, Math.floor(replayT / REPLAY_SCHRITT_MS)));
    const p = Math.max(0, Math.min(1, (replayT - k * REPLAY_SCHRITT_MS) / (REPLAY_SCHRITT_MS * 0.85)));
    const s = schritte[k];
    const km = s.von + (s.bis - s.von) * (1 - Math.pow(1 - p, 3));
    if (!s.rueck) {
      const w = wertung(hinFolge, km, FM);
      karteProps = {
        pfad,
        km,
        klein,
        strecken: [{ pfad, segmente: segmenteAus(erg.hin, 0, L, R, { idx: s.idx, pos: km }) }],
        zustand: { hin: w.ids, frueher: frueher.ids },
        hier: ortBei(pfad, klein, km),
        schild: `Replay · Hin ${s.idx + 1}/8 · ${km2Text(w.km2)}`,
        ich: s.emoji,
      };
    } else if (rPfad) {
      const w = wertung(rFolge, km, FM, hinSet);
      karteProps = {
        pfad: rPfad,
        km,
        klein: rKlein,
        strecken: [
          { pfad, segmente: segmenteAus(erg.hin, erg.hin.length, L, R, null) },
          { pfad: rPfad, segmente: segmenteAus(erg.rueck, 0, rL, R, { idx: s.idx, pos: km }), rueck: true },
        ],
        zustand: { hin: hinEnde?.ids ?? [], rueck: w.ids, frueher: frueher.ids },
        hier: ortBei(rPfad, rKlein, km),
        schild: `Replay · Rück ${s.idx + 1}/8 · ${km2Text((hinEnde?.km2 ?? 0) + w.km2)}`,
        ich: s.emoji,
      };
    }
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
      <header className="kopf">
        <Marke />
        {nav}
        <div className="kopf-info">
          <span>Tag {tagNr}</span>
          <ThemeSchalter />
        </div>
      </header>
      <KartenRahmen
        pfad={karteProps.pfad}
        strecken={karteProps.strecken}
        zustand={karteProps.zustand}
        km={karteProps.km}
        klein={karteProps.klein}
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
        <div className={meister ? "ergebnis-schild meister" : "ergebnis-schild"}>
          <span className="leise">
            {ST[von].name} ⇄ {ST[nach].name}
          </span>
          <strong>{prozText(tagProz)}</strong>
          <span>
            <b>{km2Text(tagKm2)}</b> von {km2Text(tagMoeglich)} erobert · {tagFelder.length} {tagFelder.length === 1 ? "Feld" : "Felder"}
          </span>
          {hinEnde?.radar ? (
            <span>📸 Auf der Hinfahrt geblitzt – mehr als {kmText(R.radar_ab_km * faktor)} geht ehrlich kaum.</span>
          ) : (
            <span>
              Hin {prozText(hinEnde?.proz ?? 0)} · {km2Text(hinEnde?.km2 ?? 0)} bis {ST[hinEnde?.station ?? von].name}
            </span>
          )}
          {rueckEnde &&
            (rueckEnde.radar ? (
              <span>📸 Auf der Rückfahrt geblitzt – mehr als {kmText(R.radar_ab_km * rFaktor)} geht ehrlich kaum.</span>
            ) : (
              <span>
                Rück {prozText(rueckEnde.proz)} · {km2Text(rueckEnde.km2)} bis {ST[rueckEnde.station].name}
              </span>
            ))}
          {!rueckEnde && hinEnde && !hinEnde.radar && (
            <span>
              {hinEnde.station === von
                ? "Der Zug ist nicht aus dem Startfeld herausgekommen – heute keine Rückfahrt."
                : `Heute keine Rückfahrt mehr – Start war nur bis ${SPAETESTENS} Uhr möglich.`}
            </span>
          )}
          {meister && (
            <span className="meister-titel">
              🏅 Streckenmeister {ST[von].name}–{ST[hinEnde!.station].name} · Startfeld doppelt: +{km2Text(FM[von]?.a ?? 0)}
            </span>
          )}
        </div>
        {hinweis}
        <KontoBox kompakt />
        <p className="gesamt-de">
          Deine Karte: <b>{gesamt.n}</b> von {D.felder.length} Feldern · <b>{gesamt.proz.toLocaleString("de-DE", { maximumFractionDigits: 1 })} %</b>{" "}
          Deutschlands erobert ({frueher.tage} {frueher.tage === 1 ? "Tag" : "Tage"})
        </p>

        <details className="strecke-heute">
          <summary>Entdecke deine heutige Strecke</summary>
          <p>
            Tagesdreieck: <b>{tag.stationen.map((x) => ST[x].name).join(" · ")}</b>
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
                      {t?.ueber.length ? ` über ${t.ueber.map((u) => ST[u].name).join(", ")}` : ""}
                      {deine ? " · deine Strecke" : ""}
                    </li>
                  );
                })
            )}
          </ul>
          <p>
            Durchfahren auf der Hinfahrt:{" "}
            {pfad
              .filter((p) => p.km <= (hinEnde?.radar ? 0 : hinEnde?.km ?? 0) + 0.01)
              .map((p) => p.name)
              .join(" → ")}
            {rueckEnde && rPfad && !rueckEnde.radar && (
              <>
                <br />
                Durchfahren auf der Rückfahrt:{" "}
                {rPfad
                  .filter((p) => p.km <= rueckEnde.km + 0.01)
                  .map((p) => p.name)
                  .join(" → ")}
              </>
            )}
          </p>
          <p className="leise klein">Bald: die Seite „Reisen“ mit allen Fahrten des Tages.</p>
        </details>

        <h3 className="abstand">Fahrtenbuch</h3>
        <p className="leise klein">Tippe auf einen Halt für die Frage und alle gültigen Antworten mit ihren Kilometern.</p>
        <ol className="fahrtenbuch">
          <li className="fb-start">
            <span className="fb-emoji">🚉</span>
            <span className="fb-ort">{ST[von].name}</span>
            <span className="fb-km">{!hinEnde?.radar && startKm2 ? <small>+{km2Text(startKm2)}</small> : null}</span>
            <span className="fb-info">Abfahrt · Startfeld zählt</span>
          </li>
          {buch.flatMap((z, k) => [
            ...(z.rueck && k > 0 && !buch[k - 1].rueck
              ? [
                  <li key={"w" + k} className="fb-wende">
                    ↩ Endstation {ST[hinEnde?.station ?? von].name} · Rückfahrt auf anderem Weg
                  </li>,
                ]
              : []),
            <li key={k} className={z.rueck ? "fb-frage rueck" : "fb-frage"}>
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
                    {z.rueck ? "R" : "H"}
                    {z.nr} · {z.fahrzeug} · <b>{z.antwort}</b>
                    {z.e?.pruefung?.some((p) => p.status === "offen") ? <span title="Antwort wird geprüft"> · ⏳</span> : null}
                  </span>
                  <span className="fb-frage-text">{z.f.frage}</span>
                </summary>
                <AntwortListe f={z.f} e={z.e} faktor={z.faktor} />
              </details>
            </li>,
          ])}
        </ol>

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
        <TestTag tagNr={tagNr} wechsleTag={wechsleTag} zuruecksetzen={nochmal} />
      </section>
      <Fuss />
    </main>
  );
}

function Auswertung({ titel, fragen, erg, faktor }: { titel: string; fragen: Frage[]; erg: Ergebnis[]; faktor: number }) {
  return (
    <>
      <h3 className="abstand">{titel}</h3>
      <p className="leise klein">Tippe auf eine Frage für alle gültigen Antworten und ihre Kilometer.</p>
      <ol className="auswertung">
        {fragen.map((f, k) => (
          <FrageAuswertung key={f.id + k} f={f} e={erg[k]} faktor={faktor} />
        ))}
      </ol>
    </>
  );
}

function FrageAuswertung({ f, e, faktor }: { f: Frage; e: Ergebnis | undefined; faktor: number }) {
  const fz = fahrzeugById(e?.fahrzeug, D.regeln);
  return (
    <li>
      <details>
        <summary>
          <span className="emoji">{fz?.emoji ?? "⚠️"}</span>
          <span className="frage-kurz">{f.frage}</span>
          <span className="antwort-kurz">{e?.antwort != null && f.antworten[e.antwort] ? `${f.antworten[e.antwort].n} · +${Math.round(e.km)} km` : "–"}</span>
        </summary>
        <AntwortListe f={f} e={e} faktor={faktor} />
      </details>
    </li>
  );
}

// svi valjani odgovori jednog pitanja (vozilo, km na ovoj trasi), igračev označen; pretraga
function AntwortListe({ f, e, faktor }: { f: Frage; e: Ergebnis | undefined; faktor: number }) {
  const R = D.regeln;
  const [suche, setSuche] = useState("");
  const zeilen = f.antworten.flatMap((a, idx) => (a ? [{ a, idx, f: fahrzeugFuer(a, R) }] : [])).sort((x, y) => x.f.km - y.f.km || x.a.s - y.a.s);
  const q = normalisieren(suche);
  const sichtbar = q ? zeilen.filter((z) => [z.a.n, ...z.a.a].some((t) => normalisieren(t).includes(q))) : zeilen;
  return (
        <div className="details">
          {e?.pruefung?.length ? (
            <ul className="pruefung">
              {e.pruefung.map((p, k) => (
                <li key={k} className={p.status}>
                  „{p.text}“ –{" "}
                  {p.status === "offen" ? "⏳ wird geprüft" : p.status === "anerkannt" ? `✓ anerkannt${p.als && p.als !== p.text ? ` als ${p.als}` : ""}` : "✗ nicht anerkannt"}
                </li>
              ))}
            </ul>
          ) : e?.versuche?.length ? (
            <p className="leise">Abgelehnt: {e.versuche.map((v) => v.text).join(", ")}</p>
          ) : null}
          <input className="suche" placeholder={`Suche in ${zeilen.length} Antworten`} value={suche} onChange={(ev) => setSuche(ev.target.value)} />
          <ul className="alle-antworten">
            {sichtbar.map((z) => (
              <li key={z.idx} className={z.idx === e?.antwort ? "deine" : ""}>
                <span className="aa-emoji">{z.f.emoji}</span>
                <span className="aa-name">{z.a.n}</span>
                <span className="aa-km">+{Math.round(z.f.km * faktor)}</span>
              </li>
            ))}
          </ul>
        </div>
  );
}

// broj pitanja i točke napretka (vozilo po odgovoru)
function FragenZaehler({ i, n, erg, rueck, fertig }: { i: number; n: number; erg: Ergebnis[]; rueck: boolean; fertig?: boolean }) {
  const R = D.regeln;
  return (
    <div className={rueck ? "zaehler rueck" : "zaehler"}>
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

// Rückfahrt zaključan do `bis`; odbrojavanje i gumb
// Rückfahrt: zaključan do fenster.ab, pokretanje moguće do fenster.bis (23:30); poslije toga samo završetak dana
function RueckSperre({ fenster, starten, abschliessen }: { fenster: { ab: number; bis: number }; starten: () => void; abschliessen: () => void }) {
  const [jetzt, setJetzt] = useState(() => Date.now());
  useEffect(() => {
    const t = setInterval(() => setJetzt(Date.now()), 15000);
    return () => clearInterval(t);
  }, []);
  const uhr = (t: number) => new Date(t).toLocaleTimeString("de-DE", { hour: "2-digit", minute: "2-digit" });
  if (fenster.ab >= fenster.bis || jetzt >= fenster.bis)
    return (
      <div className="rueck-sperre">
        <p>🌙 Heute ist keine Rückfahrt mehr möglich – starten konnte man sie nur bis {SPAETESTENS} Uhr.</p>
        <button className="knopf haupt gross" onClick={abschliessen}>
          Zur Tagesbilanz
        </button>
      </div>
    );
  const offen = jetzt >= fenster.ab;
  const min = Math.max(0, Math.ceil((fenster.ab - jetzt) / 60000));
  return (
    <div className="rueck-sperre">
      {!offen ? (
        <p>
          🔒 Die Rückfahrt startet um <b>{uhr(fenster.ab)} Uhr</b> – noch {Math.floor(min / 60)} h {min % 60} min. Bis dahin: schau dir die Antworten an.
          {Number.isFinite(fenster.bis) ? ` Start möglich bis ${uhr(fenster.bis)} Uhr.` : ""}
        </p>
      ) : (
        Number.isFinite(fenster.bis) && <p>Start möglich bis {uhr(fenster.bis)} Uhr.</p>
      )}
      <button className="knopf haupt gross" disabled={!offen} onClick={starten}>
        {offen ? "Rückfahrt antreten ↩" : `Rückfahrt ab ${uhr(fenster.ab)} Uhr`}
      </button>
    </div>
  );
}

function Countdown() {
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
function SpeicherHinweis({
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
