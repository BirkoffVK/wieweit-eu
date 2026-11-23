"use client";
// Sprint 12 – igra dana (iz starog Spiel.tsx): Tagesdreieck → pitanja → vožnja → Tagesbilanz.
// Samo Hinfahrt (odluka Kresimira 20. 11. 2026). Podaci aktivne lige (lib/spieldaten.ts) čitaju se pri iscrtavanju.
// Supabase način (02c, 03d, 04a): prepoznavanje na serveru, službena vožnja dana, osvježavanje, kandidatura.
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Karte, { type FelderZustand, type Kamera, type Strecke } from "../Karte";
import { Fuss, TestTag } from "../Teile";
import { ANSICHT_EVENT } from "../Konto";
import type { Ergebnis, Frage } from "@/lib/typen";
import { erkennen, indexBauen } from "@/lib/erkennen";
import { fahrzeugById, kleinAufPfad, ortBei, pfadAusIds, pfadFinden } from "@/lib/netz";
import { eroberteIds, feldFolge, flaeche, moeglicheIds, wertung } from "@/lib/felder";
import { ergebnisLoeschen, ergebnisSpeichern, ergebnisseLaden, heuteDatum } from "@/lib/speicher";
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
import { D, FM, SPEICHER_PREFIX, SPIEL_ID, ST, km2Text, kmText, prozText } from "@/lib/spieldaten";
import { zieleVon } from "@/lib/dreieck";
import {
  LEER,
  TESTMODUS,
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
import { FragenZaehler, FrageText, KartenRahmen, Legende, SpeicherHinweis, SpielKopf, StadtKarte } from "./Teile";
import Tagesbilanz from "./Tagesbilanz";
import { SponsorFuer } from "../Sponsor";
import { fahrzeugKlang, klang, klangVorladen } from "@/lib/klang";
import { BahnhofLink } from "../BahnhofLink";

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
  const tag = D.tage[tagNr - 1];
  const R = D.regeln;

  // Tagesdreieck: korak 1 polazište, korak 2 jedno od dva odredišta; `gewaehlt` = što je igrač stvarno izabrao
  const [sel, setSel] = useState({ von: tag.stationen[0], nach: zieleVon(tag, tag.stationen[0])[0] });
  const [gewaehlt, setGewaehlt] = useState({ von: false, nach: false });
  const [phase, setPhase] = useState<Phase>("start");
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
  // 04e: kratke upute na Heute samo dok igrač nema nijednu vožnju (odluka Kresimira 19. 11. 2026), zatim samo „?“
  const [neu] = useState(() => Object.keys(ergebnisseLaden()).length === 0);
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
      }
    });
  }

  // službena vožnja sa servera postaje stanje igre (i na drugom uređaju)
  function uebernehmen(f: ServerFahrt, s: Speicher) {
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
      posVor.current = pos;
      setPosZiel(Math.min(L, pos + plus));
      setVorschlag(null);
      setMeldung(null);
      setEingabe("");
      setKamera("folgt");
      setPhase("fahrt");
      fahrzeugKlang(fz ? fz.id : null); // Sprint 24: zvuk vozila ili „Signalstörung“
    },
    [frage, R, faktor, i, pos, L, pfad, klein]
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
    const von = posAnim,
      bis = posZiel;
    const dauer = Math.min(2400, 500 + (Math.abs(bis - von) * 12) / Math.max(0.5, faktor));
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

  function weiter() {
    if (i + 1 < fragen.length) return frageStarten(i + 1);
    const e = hinEndeBerechnen(summe(erg), { netz: D.netz, pfad, folge: hinFolge, FM, R, von: sel.von });
    const p = e.radar ? 0 : e.km;
    setHinEnde(e);
    setPos(p);
    setPosAnim(p);
    setPhase("ende");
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
  const nichtGefundenText = (t: string) =>
    SERVER_AKTIV && heute && !zust.current.spass
      ? `„${t}“ ist nicht auf der Liste. Nach der Fahrt kannst du eine Antwort zur Prüfung einreichen.`
      : `„${t}“ ist nicht auf der Liste.`;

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
      if (lauf.current.phase !== "frage" || lauf.current.i !== jetzt.i) return;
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
      const idx = testAntwortAus(frage, zahl, faktor, R);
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
    setErg([]);
    setHinEnde(null);
    setPos(0);
    setPosAnim(0);
    setI(0);
    setPhase("start");
  }

  // ---------- karta: trasa, dionice po vozilu, polja ----------
  const live = phase === "fahrt" || phase === "karte" ? { idx: i, pos: posAnim } : null;
  const strecken: Strecke[] = [{ pfad, segmente: segmenteAus(erg, i, L, R, live) }];
  if (phase === "ende") strecken[0] = { pfad, segmente: segmenteAus(erg, erg.length, L, R, null) };
  const zustand: FelderZustand = hinEnde
    ? { hin: hinEnde.ids }
    : { hin: eroberteIds(hinFolge, posAnim), moeglich: moeglicheIds(hinFolge) };
  const liveWertung = !hinEnde ? wertung(hinFolge, posAnim, FM) : null;
  const hier = ortBei(pfad, klein, posAnim);
  // ikona na karti: vozilo koje upravo vozi, inače zadnje korišteno
  const ich = fahrzeugById((phase === "fahrt" || phase === "karte" ? erg[i] : erg[i - 1])?.fahrzeug, R)?.emoji ?? "🚆";
  const rest = Math.max(0, (deadline - jetzt) / 1000);

  const kopf = (
    <SpielKopf
      nav={nav}
      tagNr={tagNr}
      liga={phase === "start" || phase === "ende"}
      extra={phase !== "start" && liveWertung ? <span className="km">{`${km2Text(liveWertung.km2)} · ${prozText(liveWertung.proz)}`}</span> : null}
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
    const moeglich = flaeche(moeglicheIds(hinFolge), FM);
    const bereit = gewaehlt.von && gewaehlt.nach;
    return (
      <main className="seite">
        {kopf}
        <section className="fahrkarte dreieck-wahl">
          <div className="fk-kopf">
            <span>Tagesdreieck · Tag {tagNr}</span>
            <span className="leise">Eine Fahrt pro Tag</span>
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
                {/* Sprint 16 (O6): gumbi biraju stanicu, poveznice na stranice kolodvora su ovdje (prije Abfahrt, ne usred vožnje) */}
                <BahnhofLink id={sel.von} name={ST[sel.von].name} /> → <BahnhofLink id={sel.nach} name={ST[sel.nach].name} />
              </div>
              <b>{kmText(L)}</b>
              {trasse?.ueber.length ? <> über {trasse.ueber.map((u) => ST[u].name).join(", ")}</> : null} · {pfad.length - 2} Zwischenhalte ·{" "}
              <b>{hinFolge.length} Felder</b> · {km2Text(moeglich)}
            </div>
          )}
        </section>
        {/* Sprint 15 (C1, prijedlog Claude, potvrdio Kresimir 20. 11. 2026): gumb Abfahrt odmah ispod Tagesdreiecka, prije karte –
            na mobitelu vidljiv bez pomicanja; na ≥ 900 px karta je lijevo, desno kartica → gumb → ostalo */}
        <section className="abfahrt-block">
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
          {neu && (
            <p>
              {fragen.length} Fragen – je <b>seltener</b> deine Antwort, desto weiter Richtung {bereit ? ST[sel.nach].name : "Ziel"}. Jedes Feld, in das dein Zug
              einfährt, gehört dir.{" "}
              <button className="link-knopf" onClick={() => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "regeln" }))}>
                Mehr: So funktioniert&apos;s
              </button>
            </p>
          )}
          <Legende R={R} faktor={faktor} datum={datumFuerTag(tagNr)} />
          {TESTMODUS && <TestTag tagNr={tagNr} wechsleTag={wechsleTag} />}
        </section>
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
      <main className="seite">
        {kopf}
        <div className="fortschritt" aria-hidden>
          <div style={{ width: `${Math.min(100, Math.max(0, anteil * 100))}%` }} />
        </div>
        <p className="wo">
          <span className="etikett">Selten gewinnt</span>
          {SERVER_AKTIV && spass && <span className="etikett hell">Nur zum Spaß</span>}
          in {hier}
          {frage.code && <span className="etikett hell">Frage zu {frage.ort}</span>}
          {TESTMODUS && !frage.code && frage.schwierigkeit && <span className="etikett hell">Test: {frage.schwierigkeit}</span>}
        </p>
        <div className={tippt ? "karte-rahmen mini-karte klein" : "karte-rahmen mini-karte"}>
          <Karte netz={D.netz} felder={D.felder} zustand={zustand} pfad={pfad} km={posAnim} strecken={strecken} klein={klein} kamera="folgt" fuellen ich={ich} />
        </div>
        <section className="frage-box">
          <FragenZaehler i={i} n={fragen.length} erg={erg} />
          <FrageText text={frage.frage} />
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
    return (
      <main className="seite">
        {kopf}
        <section className="fahrt-kopf">
          <FragenZaehler i={i} n={fragen.length} erg={erg} fertig />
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
          {/* Sprint 23: sponzor vozila toga dana (vozilo ostaje neutralno) */}
          {fz && e?.antwort != null && frage.antworten[e.antwort] ? <SponsorFuer spiel={SPIEL_ID} fahrzeug={fz.id} datum={datumFuerTag(tagNr)} /> : null}
          {e?.korrigiert && e.eingabe && e.antwort != null && frage.antworten[e.antwort] && (
            <p className="korrektur">
              ✓ Gezählt als <b>{frage.antworten[e.antwort].n}</b> – du hast „{e.eingabe}“ geschrieben.
            </p>
          )}
          {TESTMODUS && e?.erkennung && <p className="leise klein">Test · Erkennung: {e.erkennung}</p>}
        </section>
        <KartenRahmen
          pfad={pfad}
          strecken={strecken}
          zustand={zustand}
          km={posAnim}
          klein={klein}
          kamera={kamera}
          setKamera={setKamera}
          hier={hier}
          schild={`${kmText(posAnim)} ab ${ST[sel.von].name}`}
          reichweite={phase === "karte" && i + 1 < fragen.length ? { faktor, ziel: L } : null}
          ich={ich}
        />
        {phase === "karte" && (
          <section className="karte-text">
            {neuJetzt.map((id) => (
              <StadtKarte key={id} id={id} name={ST[id].name} />
            ))}
            {!neuJetzt.length && <p className="leise">Noch {kmText(L - pos)} bis {ST[sel.nach].name}.</p>}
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
            {pos >= L && <p className="ziel-text">Ziel erreicht! Alle Felder der Strecke gehören dir.</p>}
            <button className="knopf haupt" onClick={weiter}>
              {zuende ? "Zur Tagesbilanz" : "Nächste Frage"}
            </button>
          </section>
        )}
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
      kandidat={kandidat}
    />
  );
}

