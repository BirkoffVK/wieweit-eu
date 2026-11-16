"use client";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import daten from "@/data/spiel.json";
import Karte, { type Kamera, type Segment } from "./Karte";
import ThemeSchalter from "./ThemeSchalter";
import type { Ergebnis, Frage, Modus, PfadPunkt, Regeln, Spieldaten, Tag } from "@/lib/typen";
import { erkennen, indexBauen, normalisieren } from "@/lib/erkennen";
import {
  fahrzeugById,
  fahrzeugFuer,
  kleinAufPfad,
  naechsteStation,
  ortBei,
  ortNahe,
  pfadFinden,
  stationMap,
} from "@/lib/netz";

const D = daten as unknown as Spieldaten;
const ST = stationMap(D.netz);
const START_DATUM = Date.UTC(2026, 10, 16);

type Phase = "start" | "lesen" | "frage" | "fahrt" | "karte" | "wende" | "ende";
type Ende = { roh: number; station: string; km: number; radar?: boolean; meister?: boolean };
type Gespeichert = {
  sig: string;
  von: string;
  nach: string;
  hin: Ergebnis[];
  rueck: Ergebnis[];
  hinEnde: Ende | null;
  rueckEnde: Ende | null;
  phase: "wende" | "ende";
};

const kmText = (km: number) => `${Math.round(km).toLocaleString("de-DE")} km`;
const summe = (e: Ergebnis[]) => e.reduce((s, x) => s + (x?.km || 0), 0);
const speicherKey = (tag: number) => `wieweit:de:tag:${tag}`;

function heutigerTag(): number {
  const tage = Math.floor((Date.now() - START_DATUM) / 86400000);
  return (((tage % D.tage.length) + D.tage.length) % D.tage.length) + 1;
}
function hinFragen(tag: Tag, von: string): Frage[] {
  const f = [...tag.hin];
  const rf = tag.routenfrage.je_von[von];
  if (rf) f[tag.routenfrage.platz - 1] = rf;
  return f;
}
const signatur = (tag: Tag) =>
  [...tag.hin, ...tag.rueck, ...Object.values(tag.routenfrage.je_von)].map((f) => `${f.code ?? f.id}:${f.antworten.length}`).join("|") +
  tag.von.join() +
  tag.nach.join();

export default function Spiel() {
  const [tagNr, setTagNr] = useState<number | null>(null);
  useEffect(() => {
    const p = new URLSearchParams(window.location.search).get("tag");
    const n = p ? parseInt(p, 10) : NaN;
    setTagNr(n >= 1 && n <= D.tage.length ? n : heutigerTag());
  }, []);
  if (tagNr == null)
    return (
      <main className="seite">
        <p className="leise">Lädt …</p>
      </main>
    );
  return (
    <Partie
      key={tagNr}
      tagNr={tagNr}
      wechsleTag={(n) => {
        window.history.replaceState(null, "", `?tag=${n}`);
        setTagNr(n);
      }}
    />
  );
}

function Partie({ tagNr, wechsleTag }: { tagNr: number; wechsleTag: (n: number) => void }) {
  const tag = D.tage[tagNr - 1];
  const R = D.regeln;

  const [sel, setSel] = useState({ von: tag.von[0], nach: tag.nach[0] });
  const [phase, setPhase] = useState<Phase>("start");
  const [modus, setModus] = useState<Modus>("hin");
  const [i, setI] = useState(0);
  const [erg, setErg] = useState<{ hin: Ergebnis[]; rueck: Ergebnis[] }>({ hin: [], rueck: [] });
  const [pos, setPos] = useState(0); // km duž puta od polazne stanice
  const [posAnim, setPosAnim] = useState(0);
  const [posZiel, setPosZiel] = useState(0);
  const [hinEnde, setHinEnde] = useState<Ende | null>(null);
  const [rueckEnde, setRueckEnde] = useState<Ende | null>(null);
  const [jetzt, setJetzt] = useState(() => Date.now());
  const [deadline, setDeadline] = useState(0);
  const [eingabe, setEingabe] = useState("");
  const [meldung, setMeldung] = useState<string | null>(null);
  const [vorschlag, setVorschlag] = useState<number | null>(null);
  const [kamera, setKamera] = useState<Kamera>("folgt");
  const posVor = useRef(0);
  const eingabeRef = useRef<HTMLInputElement>(null);

  const pfad = useMemo(() => pfadFinden(D.netz, sel.von, sel.nach), [sel]);
  const L = pfad[pfad.length - 1].km;
  const faktor = L / R.ziel_km;
  const klein = useMemo(() => kleinAufPfad(pfad, D.klein), [pfad]);
  const fragen = modus === "hin" ? hinFragen(tag, sel.von) : tag.rueck;
  const frage: Frage | undefined = fragen[i];
  const index = useMemo(() => (frage ? indexBauen(frage) : null), [frage]);
  const liste = modus === "hin" ? erg.hin : erg.rueck;
  const ergebnis = liste[i];
  const rueck = modus === "rueck";

  function speichern(g: Omit<Gespeichert, "sig">) {
    try {
      localStorage.setItem(speicherKey(tagNr), JSON.stringify({ ...g, sig: signatur(tag) }));
    } catch {}
  }

  // spremljeno stanje dana
  useEffect(() => {
    try {
      const roh = localStorage.getItem(speicherKey(tagNr));
      if (!roh) return;
      const g = JSON.parse(roh) as Gespeichert;
      if (g.sig !== signatur(tag)) {
        localStorage.removeItem(speicherKey(tagNr));
        return;
      }
      setSel({ von: g.von, nach: g.nach });
      setErg({ hin: g.hin, rueck: g.rueck });
      setHinEnde(g.hinEnde);
      setRueckEnde(g.rueckEnde);
      const p = g.rueckEnde ? g.rueckEnde.km : g.hinEnde ? g.hinEnde.km : 0;
      setPos(p);
      setPosAnim(p);
      setModus(g.phase === "ende" && g.rueckEnde ? "rueck" : "hin");
      setPhase(g.phase);
    } catch {}
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tagNr]);

  useEffect(() => {
    if (phase !== "lesen" && phase !== "frage") return;
    const t = setInterval(() => setJetzt(Date.now()), 100);
    return () => clearInterval(t);
  }, [phase]);

  const abschliessen = useCallback(
    (idx: number | null) => {
      if (!frage) return;
      const fz = idx == null ? null : fahrzeugFuer(frage.antworten[idx], R, rueck);
      const plus = fz ? fz.km * faktor : R.fehlversuch_km;
      const bei = ortBei(pfad, klein, pos, rueck);
      const setze = (alt: Ergebnis[]) => {
        const neu = [...alt];
        const e = neu[i] || { antwort: null, fahrzeug: null, km: 0, versuche: [] };
        neu[i] = { ...e, antwort: idx, fahrzeug: fz ? fz.id : null, km: plus, bei };
        return neu;
      };
      setErg((alt) => (rueck ? { ...alt, rueck: setze(alt.rueck) } : { ...alt, hin: setze(alt.hin) }));
      posVor.current = pos;
      setPosZiel(rueck ? Math.max(0, pos - plus) : Math.min(L, pos + plus));
      setVorschlag(null);
      setMeldung(null);
      setEingabe("");
      setKamera("folgt");
      setPhase("fahrt");
    },
    [frage, R, faktor, i, pos, rueck, L, pfad, klein]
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
    const von = posAnim, bis = posZiel;
    const dauer = Math.min(2400, 500 + Math.abs(bis - von) * 12 / Math.max(0.5, faktor));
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
  }, [phase]);

  const vorbei: PfadPunkt[] =
    phase === "karte"
      ? rueck
        ? pfad.filter((p) => p.km < posVor.current && p.km >= pos).reverse()
        : pfad.filter((p) => p.km > posVor.current && p.km <= pos)
      : [];

  function frageStarten(n: number) {
    setI(n);
    setPhase("lesen");
    setDeadline(Date.now() + R.lesezeit_s * 1000);
    setJetzt(Date.now());
  }

  function weiter() {
    if (i + 1 < fragen.length) return frageStarten(i + 1);
    if (!rueck) {
      const roh = summe(erg.hin);
      if (roh > R.radar_ab_km * faktor) {
        const e: Ende = { roh, station: sel.von, km: 0, radar: true };
        setHinEnde(e);
        setPos(0);
        setPosAnim(0);
        setPhase("ende");
        speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: [], hinEnde: e, rueckEnde: null, phase: "ende" });
        return;
      }
      const station = roh >= L ? pfad[pfad.length - 1] : naechsteStation(pfad, roh);
      const e: Ende = { roh, station: station.id, km: station.km };
      setHinEnde(e);
      setPos(station.km);
      setPosAnim(station.km);
      setPhase("wende");
      speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: [], hinEnde: e, rueckEnde: null, phase: "wende" });
      return;
    }
    const roh = summe(erg.rueck);
    const start = hinEnde!.km;
    const meister = roh >= start;
    const station = meister ? pfad[0] : naechsteStation(pfad, Math.max(0, start - roh));
    const e: Ende = { roh, station: station.id, km: station.km, meister };
    setRueckEnde(e);
    setPos(station.km);
    setPosAnim(station.km);
    setPhase("ende");
    speichern({ von: sel.von, nach: sel.nach, hin: erg.hin, rueck: erg.rueck, hinEnde, rueckEnde: e, phase: "ende" });
  }

  function rueckStarten() {
    setModus("rueck");
    setKamera("folgt");
    frageStarten(0);
  }

  function versuchMerken(text: string) {
    const setze = (alt: Ergebnis[]) => {
      const neu = [...alt];
      const e = neu[i] || { antwort: null, fahrzeug: null, km: 0, versuche: [] };
      neu[i] = { ...e, versuche: [...e.versuche, { text, grund: "nicht auf der Liste" }] };
      return neu;
    };
    setErg((alt) => (rueck ? { ...alt, rueck: setze(alt.rueck) } : { ...alt, hin: setze(alt.hin) }));
  }

  function senden(ev: React.FormEvent) {
    ev.preventDefault();
    if (!index || !frage || vorschlag != null) return;
    const text = eingabe.trim();
    if (!text) return;
    const r = erkennen(text, index);
    if (r.typ === "treffer") abschliessen(r.idx);
    else if (r.typ === "vorschlag") setVorschlag(r.idx);
    else if (r.typ === "mehrdeutig") setMeldung(`Mehrdeutig: ${r.idxs.map((x) => frage.antworten[x].n).join(" oder ")}? Bitte genauer.`);
    else {
      versuchMerken(text);
      setMeldung(`„${text}“ ist nicht auf der Liste.`);
      setEingabe("");
    }
  }

  function vorschlagAntwort(ja: boolean) {
    if (vorschlag == null) return;
    if (ja) abschliessen(vorschlag);
    else {
      versuchMerken(eingabe.trim());
      setMeldung(`„${eingabe.trim()}“ ist nicht auf der Liste.`);
      setEingabe("");
      setVorschlag(null);
    }
  }

  function nochmal() {
    try {
      localStorage.removeItem(speicherKey(tagNr));
    } catch {}
    setErg({ hin: [], rueck: [] });
    setHinEnde(null);
    setRueckEnde(null);
    setPos(0);
    setPosAnim(0);
    setModus("hin");
    setI(0);
    setPhase("start");
  }

  const segmente = segmenteAus(erg, R, L, hinEnde, phase === "fahrt" || phase === "karte" ? { modus, idx: i, pos: posAnim } : null);
  const hier = ortBei(pfad, klein, posAnim, rueck);
  const rest = Math.max(0, (deadline - jetzt) / 1000);

  const kopf = (
    <header className="kopf">
      <div className="marke">
        Wie weit<span className="gelb">?</span>
      </div>
      <div className="kopf-info">
        <span>Tag {tagNr}</span>
        {phase !== "start" && (
          <span className="km">
            {rueck ? "↩ " : ""}
            {kmText(rueck ? (hinEnde?.km ?? 0) - posAnim : posAnim)}
          </span>
        )}
        <ThemeSchalter />
      </div>
    </header>
  );

  // ---------- Start: Fahrkarte ----------
  if (phase === "start") {
    return (
      <main className="seite">
        {kopf}
        <section className="fahrkarte">
          <div className="fk-kopf">
            <span>Fahrkarte · Tag {tagNr}</span>
            <span className="leise">Hin- und Rückfahrt</span>
          </div>
          <label className="fk-feld">
            <span>Von</span>
            <select value={sel.von} onChange={(e) => setSel({ ...sel, von: e.target.value })}>
              {tag.von.map((v) => (
                <option key={v} value={v}>
                  {ST[v].name}
                </option>
              ))}
            </select>
          </label>
          <label className="fk-feld">
            <span>Nach</span>
            <select value={sel.nach} onChange={(e) => setSel({ ...sel, nach: e.target.value })}>
              {tag.nach.map((n) => (
                <option key={n} value={n}>
                  {ST[n].name}
                </option>
              ))}
            </select>
          </label>
          <div className="fk-info">
            <b>{kmText(L)}</b> · {pfad.length - 2} Zwischenhalte
          </div>
        </section>
        <div className="karte-rahmen">
          <Karte netz={D.netz} pfad={pfad} km={0} kamera="ganz" vonIds={tag.von} nachIds={tag.nach} gewaehlt={sel} />
        </div>
        <section className="karte-text">
          <p>
            <b>Hinfahrt:</b> 8 Fragen – je <b>seltener</b> deine Antwort, desto weiter Richtung {ST[sel.nach].name}.
            <br />
            <b>Rückfahrt:</b> 8 neue Fragen – je <b>häufiger</b> deine Antwort, desto schneller zurück nach {ST[sel.von].name}. Wer es schafft,
            wird Streckenmeister 🏅.
          </p>
          <Legende R={R} faktor={faktor} />
          <button className="knopf haupt gross" onClick={() => frageStarten(0)}>
            Abfahrt in {ST[sel.von].name}
          </button>
          <details className="regeln-box">
            <summary>Regeln</summary>
            <ul className="regeln">
              <li>
                Pro Frage {R.zeit_pro_frage_s} Sekunden, davor {R.lesezeit_s} Sekunden zum Lesen. Raten so oft du willst.
              </li>
              <li>Der Text unter der Frage sagt, was zählt.</li>
              <li>Auf der Hinfahrt sind zwei Antworten pro Frage Raketen 🚀.</li>
              <li>Wer auf der Hinfahrt zu viel schafft, wird geblitzt 📸.</li>
              <li>Du steigst am Bahnhof aus, der deinem Ergebnis am nächsten liegt – dort beginnt die Rückfahrt.</li>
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
    const anteil = rueck ? 1 - posAnim / Math.max(1, hinEnde?.km ?? 1) : posAnim / L;
    return (
      <main className="seite">
        {kopf}
        <div className={rueck ? "fortschritt rueck" : "fortschritt"} aria-hidden>
          <div style={{ width: `${Math.min(100, Math.max(0, anteil * 100))}%` }} />
        </div>
        <p className="wo">
          <span className={rueck ? "etikett rueck" : "etikett"}>{rueck ? "Rückfahrt · häufig gewinnt" : "Hinfahrt · selten gewinnt"}</span>
          Frage {i + 1}/{fragen.length} · in {hier}
          {frage.code && <span className="etikett hell">Frage zu {frage.ort}</span>}
        </p>
        <section className="frage-box">
          <h2>{frage.frage}</h2>
          {frage.grenzen && <p className="grenzen">{frage.grenzen}</p>}
          <div className={lesen ? "uhr lesen" : rest < 8 ? "uhr knapp" : "uhr"}>
            <div style={{ width: `${(rest / gesamt) * 100}%` }} />
            <span>{lesen ? `Gleich geht's los … ${Math.ceil(rest)}` : `${Math.ceil(rest)} s`}</span>
          </div>
          {vorschlag != null ? (
            <div className="vorschlag" onKeyDown={(e) => e.key === "Escape" && vorschlagAntwort(false)}>
              <p>
                Meinst du <b>{frage.antworten[vorschlag].n}</b>?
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
                disabled={lesen}
                placeholder={lesen ? "Lies die Frage …" : "Deine Antwort"}
                autoComplete="off"
                autoCorrect="off"
                autoCapitalize="off"
                spellCheck={false}
                enterKeyHint="send"
              />
              <button className="knopf haupt" disabled={lesen || !eingabe.trim()}>
                Senden
              </button>
            </form>
          )}
          {meldung && <p className="meldung">{meldung}</p>}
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
    return (
      <main className="seite">
        {kopf}
        <section className="fahrt-kopf">
          {fz && e?.antwort != null && frage.antworten[e.antwort] ? (
            <p className={fz.id === R.jackpot.id ? "jackpot" : ""}>
              <span className="emoji">{fz.emoji}</span> <b>{frage.antworten[e.antwort].n}</b> · {fz.name} ·{" "}
              <span className="plus">
                {rueck ? "−" : "+"}
                {kmText(e.km)}
              </span>
            </p>
          ) : (
            <p>
              <span className="emoji">⚠️</span> Signalstörung – der Zug steht.
            </p>
          )}
        </section>
        <KartenRahmen
          pfad={pfad}
          km={posAnim}
          segmente={segmente}
          klein={klein}
          kamera={kamera}
          setKamera={setKamera}
          hier={hier}
          rueck={rueck}
          gesamt={rueck ? (hinEnde?.km ?? 0) - posAnim : posAnim}
          von={ST[sel.von].name}
          reichweite={phase === "karte" && i + 1 < fragen.length ? { faktor, ziel: rueck ? 0 : L } : null}
        />
        {phase === "karte" && (
          <section className="karte-text">
            {vorbei.map((p) => (
              <StadtKarte key={p.id} id={p.id} name={p.name} />
            ))}
            {!vorbei.length && (
              <p className="leise">
                {rueck ? `Noch ${kmText(pos)} bis ${ST[sel.von].name}.` : `Noch ${kmText(L - pos)} bis ${ST[sel.nach].name}.`}
              </p>
            )}
            {!rueck && pos >= L && <p className="ziel-text">Ziel erreicht! Alles darüber hinaus zählt trotzdem.</p>}
            {rueck && pos <= 0 && <p className="ziel-text">Zurück in {ST[sel.von].name}! 🏅</p>}
            <button className="knopf haupt" onClick={weiter}>
              {zuende ? (rueck ? "Zur Tagesbilanz" : "Aussteigen") : "Nächste Frage"}
            </button>
          </section>
        )}
      </main>
    );
  }

  // ---------- Okretanje: kraj Hinfahrta ----------
  if (phase === "wende" && hinEnde) {
    const station = ST[hinEnde.station];
    return (
      <main className="seite">
        {kopf}
        <KartenRahmen
          pfad={pfad}
          km={hinEnde.km}
          segmente={segmente}
          klein={klein}
          kamera="ganz"
          hier={station.name}
          rueck={true}
          gesamt={hinEnde.km}
          von={ST[sel.von].name}
          reichweite={{ faktor, ziel: 0 }}
        />
        <section className="karte-text">
          <div className="ergebnis-schild">
            <span className="leise">
              Hinfahrt · {ST[sel.von].name} → {kmText(hinEnde.roh)}
            </span>
            <strong>Endstation: {station.name}</strong>
            <span>
              {hinEnde.station === sel.nach
                ? `Ziel erreicht${hinEnde.roh > L ? ` – sogar ${kmText(hinEnde.roh - L)} darüber hinaus` : ""}!`
                : `Du steigst am nächstgelegenen Bahnhof aus (${kmText(hinEnde.km)} ab ${ST[sel.von].name}).`}
            </span>
          </div>
          <StadtKarte id={station.id} name={station.name} />
          <p>
            Jetzt geht&apos;s zurück: <b>{kmText(hinEnde.km)}</b> bis {ST[sel.von].name}. Auf der Rückfahrt bringt dich die <b>häufigste</b> Antwort am
            weitesten.
          </p>
          <button className="knopf haupt gross" onClick={rueckStarten}>
            Rückfahrt antreten ↩
          </button>
          <TestTag tagNr={tagNr} wechsleTag={wechsleTag} />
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
      erg={erg}
      hinEnde={hinEnde}
      rueckEnde={rueckEnde}
      segmente={segmente}
      klein={klein}
      nochmal={nochmal}
      wechsleTag={wechsleTag}
    />
  );
}

function segmenteAus(
  erg: { hin: Ergebnis[]; rueck: Ergebnis[] },
  R: Regeln,
  L: number,
  hinEnde: Ende | null,
  live: { modus: Modus; idx: number; pos: number } | null
): Segment[] {
  const out: Segment[] = [];
  let km = 0;
  const nHin = live?.modus === "hin" ? live.idx : erg.hin.length;
  for (let k = 0; k < nHin; k++) {
    const e = erg.hin[k];
    const f = fahrzeugById(e?.fahrzeug, R);
    const bis = Math.min(L, km + (e?.km || 0));
    if (f && bis > km) out.push({ von: km, bis, farbe: f.farbe });
    km = bis;
  }
  if (live?.modus === "hin") {
    const f = fahrzeugById(erg.hin[live.idx]?.fahrzeug, R);
    if (f && live.pos > km) out.push({ von: km, bis: live.pos, farbe: f.farbe });
    return out;
  }
  if (!hinEnde || hinEnde.radar) return out;
  let r = hinEnde.km;
  const nR = live?.modus === "rueck" ? live.idx : erg.rueck.length;
  for (let k = 0; k < nR; k++) {
    const e = erg.rueck[k];
    const f = fahrzeugById(e?.fahrzeug, R);
    const bis = Math.max(0, r - (e?.km || 0));
    if (f && bis < r) out.push({ von: bis, bis: r, farbe: f.farbe, rueck: true });
    r = bis;
  }
  if (live?.modus === "rueck") {
    const f = fahrzeugById(erg.rueck[live.idx]?.fahrzeug, R);
    if (f && live.pos < r) out.push({ von: live.pos, bis: r, farbe: f.farbe, rueck: true });
  }
  return out;
}

function KartenRahmen(props: {
  pfad: PfadPunkt[];
  km: number;
  segmente: Segment[];
  klein: ReturnType<typeof kleinAufPfad>;
  kamera: Kamera;
  setKamera?: (k: Kamera) => void;
  hier: string;
  rueck: boolean;
  gesamt: number;
  von: string;
  reichweite?: { faktor: number; ziel: number } | null;
}) {
  const { pfad, km, segmente, klein, kamera, setKamera, hier, rueck, gesamt, von, reichweite } = props;
  return (
    <div className="karte-rahmen">
      <Karte netz={D.netz} pfad={pfad} km={km} segmente={segmente} klein={klein} kamera={kamera} />
      <div className="k-ortsschild">
        <b>{hier}</b>
        <span>
          {rueck ? `${kmText(Math.max(0, gesamt))} Rückfahrt` : `${kmText(Math.max(0, gesamt))} ab ${von}`}
        </span>
      </div>
      {reichweite && (
        <div className="k-wegweiser">
          <small>Mit der nächsten Antwort</small>
          {[...D.regeln.fahrzeuge, ...(rueck ? [] : [D.regeln.jackpot])].reverse().map((f) => {
            const plus = f.km * reichweite.faktor;
            const ziel = rueck ? Math.max(reichweite.ziel, km - plus) : Math.min(reichweite.ziel, km + plus);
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

// ---------- Reisebericht ----------
const SAETZE = [
  "In {ort} stieg ich ein – im Gepäck: {a}.",
  "Hinter {ort} sprach mich jemand auf {a} an.",
  "Bei {ort} dachte ich nur noch an {a}.",
  "Kurz vor {ort} kam eine Durchsage: {a}.",
  "In {ort} kaufte ich mir {a} – sicher ist sicher.",
  "Der Schaffner in {ort} schwärmte von {a}.",
  "Zwischen {ort} und dem nächsten Halt: {a}, so weit das Auge reicht.",
  "In {ort} stand plötzlich {a} im Gang.",
];
function reisebericht(
  fragenHin: Frage[],
  fragenRueck: Frage[],
  erg: { hin: Ergebnis[]; rueck: Ergebnis[] },
  hinEnde: Ende | null,
  rueckEnde: Ende | null,
  von: string
): string[] {
  const zeilen: string[] = [];
  const satz = (f: Frage, e: Ergebnis | undefined, k: number) => {
    if (!e || e.antwort == null || !f.antworten[e.antwort]) return `In ${e?.bei ?? "irgendwo"}: Signalstörung. Nichts ging mehr.`;
    return SAETZE[k % SAETZE.length].replace("{ort}", e.bei ?? "unterwegs").replace("{a}", f.antworten[e.antwort].n);
  };
  fragenHin.forEach((f, k) => zeilen.push(satz(f, erg.hin[k], k)));
  if (hinEnde?.radar) {
    zeilen.push("Dann blitzte es. Zu schnell – zurück auf Start.");
    return zeilen;
  }
  if (hinEnde) zeilen.push(`In ${ST[hinEnde.station].name} stieg ich aus und kaufte eine Rückfahrkarte.`);
  fragenRueck.forEach((f, k) => {
    if (erg.rueck[k]) zeilen.push(satz(f, erg.rueck[k], k + 3));
  });
  if (rueckEnde)
    zeilen.push(rueckEnde.meister ? `Und dann: ${ST[von].name}! Zurück am Start – Streckenmeister.` : `In ${ST[rueckEnde.station].name} war für heute Endstation.`);
  return zeilen;
}

function Tagesbilanz(props: {
  tagNr: number;
  tag: Tag;
  von: string;
  nach: string;
  pfad: PfadPunkt[];
  erg: { hin: Ergebnis[]; rueck: Ergebnis[] };
  hinEnde: Ende | null;
  rueckEnde: Ende | null;
  segmente: Segment[];
  klein: ReturnType<typeof kleinAufPfad>;
  nochmal: () => void;
  wechsleTag: (n: number) => void;
}) {
  const { tagNr, tag, von, nach, pfad, erg, hinEnde, rueckEnde, segmente, klein, nochmal, wechsleTag } = props;
  const R = D.regeln;
  const [kamera, setKamera] = useState<Kamera>("ganz");
  const [kopiert, setKopiert] = useState(false);
  const [abgKopiert, setAbgKopiert] = useState(false);
  const fragenHin = hinFragen(tag, von);
  const faktor = pfad[pfad.length - 1].km / R.ziel_km;
  const emojis = (e: Ergebnis[], n: number) => Array.from({ length: n }, (_, k) => fahrzeugById(e[k]?.fahrzeug, R)?.emoji ?? "⚠️").join("");
  const hinKm = hinEnde?.radar ? 0 : hinEnde?.roh ?? 0;
  const rueckKm = rueckEnde?.roh ?? 0;
  const meister = !!rueckEnde?.meister;
  const bericht = reisebericht(fragenHin, tag.rueck, erg, hinEnde, rueckEnde, von);
  const teilen = [
    `Wie weit? · Tag ${tagNr}`,
    `🚆 ${ST[von].name} → ${ST[nach].name}`,
    hinEnde?.radar ? `Hin: 📸 geblitzt ${emojis(erg.hin, 8)}` : `Hin: ${kmText(hinKm)} bis ${ST[hinEnde?.station ?? von].name} ${emojis(erg.hin, 8)}`,
    rueckEnde ? `Rück: ${kmText(rueckKm)} bis ${ST[rueckEnde.station].name} ${emojis(erg.rueck, 8)}` : "",
    meister ? "🏅 Streckenmeister" : "",
    "wieweit.com",
  ]
    .filter(Boolean)
    .join("\n");
  const abgelehnt = [
    ...fragenHin.map((f, k) => ({ f, v: erg.hin[k]?.versuche ?? [] })),
    ...tag.rueck.map((f, k) => ({ f, v: erg.rueck[k]?.versuche ?? [] })),
  ]
    .filter((x) => x.v.length)
    .map((x) => `${x.f.code ?? x.f.id} (${x.f.frage}): ${x.v.map((v) => v.text).join(", ")}`);

  // Fahrtenbuch: nakon svakog odgovora mjesto do kojeg se stiglo i kojim vozilom
  const L = pfad[pfad.length - 1].km;
  type Zeile = { nr: number; emoji: string; fahrzeug: string; ort: string; km: number; antwort: string; rueck: boolean };
  const buch: Zeile[] = [];
  let pos = 0;
  fragenHin.forEach((f, k) => {
    const e = erg.hin[k];
    pos = Math.min(L, pos + (e?.km || 0));
    const fz = fahrzeugById(e?.fahrzeug, R);
    buch.push({ nr: k + 1, emoji: fz?.emoji ?? "⚠️", fahrzeug: fz?.name ?? "Signalstörung", ort: ortBei(pfad, klein, pos), km: e?.km || 0, antwort: e?.antwort != null ? f.antworten[e.antwort]?.n ?? "–" : "–", rueck: false });
  });
  let rpos = hinEnde?.km ?? 0;
  if (rueckEnde)
    tag.rueck.forEach((f, k) => {
      const e = erg.rueck[k];
      rpos = Math.max(0, rpos - (e?.km || 0));
      const fz = fahrzeugById(e?.fahrzeug, R);
      buch.push({ nr: k + 1, emoji: fz?.emoji ?? "⚠️", fahrzeug: fz?.name ?? "Signalstörung", ort: ortBei(pfad, klein, rpos, true), km: e?.km || 0, antwort: e?.antwort != null ? f.antworten[e.antwort]?.n ?? "–" : "–", rueck: true });
    });

  async function teilenKlick() {
    try {
      if (navigator.share) await navigator.share({ text: teilen });
      else {
        await navigator.clipboard.writeText(teilen);
        setKopiert(true);
      }
    } catch {}
  }

  return (
    <main className="seite">
      <header className="kopf">
        <div className="marke">
          Wie weit<span className="gelb">?</span>
        </div>
        <div className="kopf-info">
          <span>Tag {tagNr}</span>
          <ThemeSchalter />
        </div>
      </header>
      <KartenRahmen
        pfad={pfad}
        km={rueckEnde?.km ?? hinEnde?.km ?? 0}
        segmente={segmente}
        klein={klein}
        kamera={kamera}
        setKamera={setKamera}
        hier={ST[rueckEnde?.station ?? hinEnde?.station ?? von].name}
        rueck={!!rueckEnde}
        gesamt={hinKm + rueckKm}
        von={ST[von].name}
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
          <strong>{kmText(hinKm + rueckKm)}</strong>
          {hinEnde?.radar ? (
            <span>📸 Auf der Hinfahrt geblitzt – mehr als {kmText(R.radar_ab_km * (pfad[pfad.length - 1].km / R.ziel_km))} geht ehrlich kaum.</span>
          ) : (
            <span>
              Hin {kmText(hinKm)} bis {ST[hinEnde?.station ?? von].name}
              {rueckEnde ? ` · Rück ${kmText(rueckKm)} bis ${ST[rueckEnde.station].name}` : ""}
            </span>
          )}
          {meister && <span className="meister-titel">🏅 Streckenmeister {ST[von].name}–{ST[hinEnde!.station].name}</span>}
        </div>

        <h3 className="abstand">Fahrtenbuch</h3>
        <ol className="fahrtenbuch">
          <li className="fb-start">
            <span className="fb-emoji">🚉</span>
            <span className="fb-ort">{ST[von].name}</span>
            <span className="fb-info">Abfahrt</span>
          </li>
          {buch.flatMap((z, k) => [
            ...(z.rueck && k > 0 && !buch[k - 1].rueck
              ? [
                  <li key={"w" + k} className="fb-wende">
                    ↩ Endstation {ST[hinEnde?.station ?? von].name} · Rückfahrt
                  </li>,
                ]
              : []),
            <li key={k} className={z.rueck ? "rueck" : ""}>
              <span className="fb-emoji" title={z.fahrzeug}>
                {z.emoji}
              </span>
              <span className="fb-ort">{z.ort}</span>
              <span className="fb-km">{z.km ? `${z.rueck ? "−" : "+"}${Math.round(z.km)} km` : "0 km"}</span>
              <span className="fb-info">
                {z.rueck ? "R" : "H"}
                {z.nr} · {z.fahrzeug} · {z.antwort}
              </span>
            </li>,
          ])}
        </ol>

        <h3 className="abstand">Reisebericht</h3>
        <div className="reisebericht">
          {bericht.map((z, k) => (
            <p key={k}>{z}</p>
          ))}
          <p className="leise klein">Später: Abstimmung über den besten Reisebericht des Tages.</p>
        </div>

        <pre className="teilen">{teilen}</pre>
        <div className="zeile">
          <button className="knopf haupt" onClick={teilenKlick}>
            {kopiert ? "Kopiert ✓" : "Ergebnis teilen"}
          </button>
        </div>
        {abgelehnt.length > 0 && (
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
        <Auswertung titel="Hinfahrt · selten gewinnt" fragen={fragenHin} erg={erg.hin} rueck={false} faktor={faktor} />
        {rueckEnde && <Auswertung titel="Rückfahrt · häufig gewinnt" fragen={tag.rueck} erg={erg.rueck} rueck faktor={faktor} />}
        <TestTag tagNr={tagNr} wechsleTag={wechsleTag} zuruecksetzen={nochmal} />
      </section>
      <Fuss />
    </main>
  );
}

function Auswertung({ titel, fragen, erg, rueck, faktor }: { titel: string; fragen: Frage[]; erg: Ergebnis[]; rueck: boolean; faktor: number }) {
  return (
    <>
      <h3 className="abstand">{titel}</h3>
      <p className="leise klein">Tippe auf eine Frage für alle gültigen Antworten und ihre Kilometer.</p>
      <ol className="auswertung">
        {fragen.map((f, k) => (
          <FrageAuswertung key={f.id + k} f={f} e={erg[k]} rueck={rueck} faktor={faktor} />
        ))}
      </ol>
    </>
  );
}

function FrageAuswertung({ f, e, rueck, faktor }: { f: Frage; e: Ergebnis | undefined; rueck: boolean; faktor: number }) {
  const R = D.regeln;
  const [suche, setSuche] = useState("");
  const fz = fahrzeugById(e?.fahrzeug, R);
  const zeilen = f.antworten
    .map((a, idx) => ({ a, idx, f: fahrzeugFuer(a, R, rueck) }))
    .sort((x, y) => x.f.km - y.f.km || (rueck ? y.a.s - x.a.s : x.a.s - y.a.s));
  const q = normalisieren(suche);
  const sichtbar = q ? zeilen.filter((z) => [z.a.n, ...z.a.a].some((t) => normalisieren(t).includes(q))) : zeilen;
  return (
    <li>
      <details>
        <summary>
          <span className="emoji">{fz?.emoji ?? "⚠️"}</span>
          <span className="frage-kurz">{f.frage}</span>
          <span className="antwort-kurz">
            {e?.antwort != null && f.antworten[e.antwort] ? `${f.antworten[e.antwort].n} · ${rueck ? "−" : "+"}${Math.round(e.km)} km` : "–"}
          </span>
        </summary>
        <div className="details">
          {e?.versuche?.length ? <p className="leise">Abgelehnt: {e.versuche.map((v) => v.text).join(", ")}</p> : null}
          <input className="suche" placeholder={`Suche in ${f.antworten.length} Antworten`} value={suche} onChange={(ev) => setSuche(ev.target.value)} />
          <ul className="alle-antworten">
            {sichtbar.map((z) => (
              <li key={z.idx} className={z.idx === e?.antwort ? "deine" : ""}>
                <span className="aa-emoji">{z.f.emoji}</span>
                <span className="aa-name">{z.a.n}</span>
                <span className="aa-km">
                  {rueck ? "−" : "+"}
                  {Math.round(z.f.km * faktor)}
                </span>
              </li>
            ))}
          </ul>
        </div>
      </details>
    </li>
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

function TestTag({ tagNr, wechsleTag, zuruecksetzen }: { tagNr: number; wechsleTag: (n: number) => void; zuruecksetzen?: () => void }) {
  return (
    <div className="test-tag">
      <span>Testmodus · Tag</span>
      <select value={tagNr} onChange={(e) => wechsleTag(parseInt(e.target.value, 10))}>
        {D.tage.map((t) => (
          <option key={t.tag} value={t.tag}>
            {t.tag}
          </option>
        ))}
      </select>
      {zuruecksetzen && (
        <button className="test-reset" onClick={zuruecksetzen}>
          Tag zurücksetzen
        </button>
      )}
    </div>
  );
}

function Fuss() {
  return (
    <footer className="fuss">
      <img src="/dabrory-logo.svg" alt="" width={22} height={27} />
      <span>Ein Spiel von dabrory.games · Prototyp</span>
      <span className="quellen">Karte: Natural Earth · Orte: GeoNames (CC BY 4.0)</span>
    </footer>
  );
}
