"use client";
// Sprint 12 – kraj dana (iz starog Spiel.tsx): rezultat, Replay, usporedba, Fahrtenbuch dana s odgovorima, dijeljenje.
// Samo Hinfahrt (odluka Kresimira 20. 11. 2026).
import { useEffect, useRef, useState } from "react";
import { FahrzeugBild } from "../FahrzeugBild";
import type { FelderZustand, Kamera, Strecke } from "../Karte";
import Vergleich from "../Vergleich";
import { Fuss, TestTag } from "../Teile";
import { reisenUrl } from "../Navi";
import type { Ergebnis, Fahrzeug, Frage, Modus, PfadPunkt, Tag } from "@/lib/typen";
import { anteilDeutschland, flaeche, wertung, type Eintritt } from "@/lib/felder";
import { fahrzeugById, kleinAufPfad, ortBei } from "@/lib/netz";
import { kmFuer, type Ende } from "@/lib/fahrt";
import { ergebnisseLaden } from "@/lib/speicher";
import { SERVER_AKTIV, datumFuerTag } from "@/lib/server";
import { D, DE_KM2, FM, REGIO, ST, kmText, prozText } from "@/lib/spieldaten";
import { LIGA_EVENT, ligaInfo, ligaName, L } from "@/lib/liga";
import { ANSICHT_EVENT, KontoBox } from "../Konto";
import { useOffeneLigenHeute } from "../LigaWahl";
import { LEER, REPLAY_SCHRITT_MS, TAG_EVENT, heutigerTag, hinFragen, neueFelder, segmenteAus, useTestmodus, type Speicher } from "./allgemein";
import { Countdown, KartenRahmen, SpielKopf } from "./Teile";
import { AntwortListe } from "./Antworten";
import { BahnhofLink, BahnhofListe } from "../BahnhofLink";
import { FahrtPunkte } from "../Erfolge";
import { SPIEL_ID } from "@/lib/spieldaten";
import { SponsorFrei, SponsorFuer } from "../Sponsor";
import { useSponsoren } from "@/lib/sponsoren";
import { teilenMeldung, teilenOderKopieren } from "@/lib/teilen";
import { DuellStartenKnopf } from "./HeuteDuell";
import { Tipp } from "../Tipp";
import { statistikOeffnen } from "../Statistik";

import { t, tn, tx, fmtZahl, tId } from "@/lib/texte";
// Sprint 25: pitanje s nepriznatim upisima za koje igrač još nije izabrao kandidata (jedan po pitanju, do ponoći)
export const kannPruefen = (e: Ergebnis | undefined) => !!e?.kandidatur?.offen && e.kandidatur.nr == null && e.kandidatur.upisi.length > 0;

// Sprint 28 (C4, odluka Kresimira 24. 11. 2026): nakon vožnje sljedeći koraci, bez naslova.
// Odluka Kresimira 25. 11. 2026: ispod „Ergebnis teilen“ veliki žuti „Duell starten“ (isti gumb kao na C2),
// ispod njega „Freunde einladen“ i „Regio-Ligen“ po pola širine
function NochLust({ aktiv }: { aktiv: boolean }) {
  const offene = useOffeneLigenHeute(aktiv);
  const ansicht = (a: string, ziel?: string) => {
    window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: a }));
    window.setTimeout(() => (ziel ? document.getElementById(ziel)?.scrollIntoView({ block: "start" }) : window.scrollTo(0, 0)), 80);
  };
  return (
    <>
      <div className="zeile duell-zeile">
        <DuellStartenKnopf aktiv={aktiv} />
      </div>
      {/* 56-05a (odluka Kresimira 2. 12. 2026): ostale lige i „Pozovi“ u jednom redu čipova umjesto 4 velika gumba */}
      <div className="chips noch-lust-chips" role="group" aria-label={t("bilanz.regio_heute")}>
        {offene.length > 0 && <span className="leise klein">{t("bilanz.regio_heute")}</span>}
        {/* Sprint 37-05 (dopune, odluke Kresimira 26. 11. 2026): po gumb za svaku ligu koja je danas otvorena; odvežena ostaje kao
            „✓ …“ i otvara Tagesbilanz te lige; kad drugih otvorenih liga nema – samo „Freunde einladen“ (izbornik liga otpao 26. 11.) */}
        {offene.map(({ liga: s, fertig }) => (
          <button
            key={s.id}
            className={fertig ? "liga-erledigt" : ""}
            onClick={() => window.dispatchEvent(new CustomEvent(LIGA_EVENT, { detail: s.id }))}
          >
            {fertig ? t("bilanz.liga_erledigt", { liga: s.kurz || ligaName(s) }) : s.kurz || ligaName(s)}
          </button>
        ))}
        <button onClick={() => ansicht("ligen")}>{t("bilanz.freunde_einladen")}</button>
      </div>
    </>
  );
}

// Test 24. 11. 2026 (Kresimir): reci rezultata nikad se ne lome – ako redak ne stane, slova se smanjuju (do 10 px)
function useEinZeilig(ref: React.RefObject<HTMLElement | null>) {
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const anpassen = () => {
      for (const z of Array.from(el.children) as HTMLElement[]) {
        z.style.fontSize = "";
        let px = parseFloat(getComputedStyle(z).fontSize);
        while (z.scrollWidth > z.clientWidth + 0.5 && px > 10) {
          px -= 0.5;
          z.style.fontSize = `${px}px`;
        }
      }
    };
    anpassen();
    const ro = new ResizeObserver(anpassen);
    ro.observe(el.parentElement ?? el);
    return () => ro.disconnect();
  });
}

export default function Tagesbilanz(props: {
  tagNr: number;
  tag: Tag;
  von: string;
  nach: string;
  pfad: PfadPunkt[];
  hinFolge: Eintritt[];
  erg: Ergebnis[];
  hinEnde: Ende | null;
  strecken: Strecke[];
  zustand: FelderZustand;
  klein: ReturnType<typeof kleinAufPfad>;
  nochmal: () => void;
  wechsleTag: (n: number) => void;
  nav: React.ReactNode;
  aktiv: boolean;
  hinweis?: React.ReactNode; // stanje spremanja na serveru
  speicher?: Speicher; // Sprint 25 (C1/C2/M2): Bahnpunkte i usporedba tek kad je vožnja spremljena
  kandidat?: (richtung: Modus, position: number, nr: number) => Promise<void>; // 04a
  // Test 24. 11. 2026 (odluka Kresimira, transparentnost): rezultat pri dolasku i je li dan zatvoren
  start?: { start: { km: number | null; proz: number | null; station: string | null; radar: boolean } | null | undefined; endgueltig: boolean } | null;
  frisch?: boolean; // Sprint 58: vožnja je upravo završena (ne pri ponovnom otvaranju)
}) {
  const TESTMODUS = useTestmodus(); // Sprint 39: samo testeri
  const { tagNr, tag, von, nach, pfad, hinFolge, erg, hinEnde, strecken, zustand, klein, nochmal, wechsleTag, nav, aktiv, hinweis } = props;
  const R = D.regeln;
  const [kamera, setKamera] = useState<Kamera>("ganz");
  const esRef = useRef<HTMLDivElement>(null);
  // Sprint 58 (odluka Kresimira 2. 12. 2026): odmah nakon vožnje Fahrtenbuch otvoren i u vidu; inače (povratak, stari dan) zatvoren kao prije
  const buchRef = useRef<HTMLDetailsElement>(null);
  useEffect(() => {
    if (!props.frisch || !buchRef.current) return;
    const el = buchRef.current;
    el.open = true;
    const tm = window.setTimeout(() => {
      const ruhig = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      el.scrollIntoView({ behavior: ruhig ? "auto" : "smooth", block: "start" });
      el.querySelector("summary")?.focus({ preventScroll: true });
    }, 150);
    return () => window.clearTimeout(tm);
  }, [props.frisch]);
  useEinZeilig(esRef);
  const [kopiert, setKopiert] = useState<string | null>(null);
  const [abgKopiert, setAbgKopiert] = useState(false);
  // Sprint 31: „smanji pokrete“ → bez Replaya
  const [ruhig, setRuhig] = useState(false);
  useEffect(() => setRuhig(window.matchMedia("(prefers-reduced-motion: reduce)").matches), []);
  const sponsoren = useSponsoren(SPIEL_ID); // Sprint 23
  const fahrtDatum = datumFuerTag(tagNr);
  // ukupno osvojeno kroz sve spremljene dane lige (karta koja se puni)
  const [frueher, setFrueher] = useState<{ ids: string[]; tage: number }>({ ids: [], tage: 0 });
  useEffect(() => {
    const alle = Object.values(ergebnisseLaden());
    setFrueher({ ids: alle.flatMap((e) => (e.tag === tagNr ? [] : e.felder)), tage: alle.length });
  }, [tagNr, hinEnde]);

  const fragen = hinFragen(tag, pfad);
  const L_km = pfad[pfad.length - 1].km;
  const faktor = L_km / R.ziel_km;
  const emojis = (e: Ergebnis[], n: number) => Array.from({ length: n }, (_, k) => fahrzeugById(e[k]?.fahrzeug, R)?.emoji ?? "⚠️").join("");
  const tagProz = hinEnde?.proz ?? 0;
  const tagFelder = hinEnde?.ids ?? [];
  const gesamt = anteilDeutschland([...frueher.ids, ...tagFelder], FM, DE_KM2);
  const ligaZeile = REGIO ? t("teilen.liga_zeile_regio", { liga: ligaName(L.info), n: tagNr }) : t("teilen.liga_zeile", { n: tagNr });
  const teilen = [
    ligaZeile,
    `🚆 ${ST[von].name} → ${ST[nach].name}`,
    hinEnde?.radar
      ? t("teilen.geblitzt", { emojis: emojis(erg, fragen.length) })
      : t("teilen.km_bis", { km: kmText(hinEnde?.km ?? 0), ort: ST[hinEnde?.station ?? von].name, emojis: emojis(erg, fragen.length) }),
    t("teilen.erobert", { proz: prozText(tagProz) }), // Sprint 27: bez km²
    "wieweit.com",
  ].join("\n");
  const abgelehnt = fragen
    .map((f, k) => ({ f, v: erg[k]?.versuche ?? [] }))
    .filter((x) => x.v.length)
    .map((x) => `${x.f.code ?? x.f.id} (${x.f.frage}): ${x.v.map((v) => v.text).join(", ")}`);

  // Fahrtenbuch: nakon svakog odgovora mjesto do kojeg se stiglo, vozilo, km i nova polja (km²)
  type Zeile = { nr: number; emoji: string; fz: Fahrzeug | null; fahrzeug: string; fzId: string | null; ort: string; km: number; max: number; km2: number | null; antwort: string; f: Frage; e: Ergebnis | undefined };
  const buch: Zeile[] = [];
  const maxKm = (f: Frage) => {
    const liste = f.antworten.filter(Boolean);
    const kand = f.bestes ? [...liste, { n: "", a: [], s: f.bestes.s }, ...(f.bestes.j ? [{ n: "", a: [], s: 1, j: 1 }] : [])] : liste;
    return kand.reduce((m, a) => Math.max(m, kmFuer(a, R, faktor).km), 0);
  };
  {
    let pos = 0;
    const radar = !!hinEnde?.radar;
    fragen.forEach((f, k) => {
      const x = erg[k];
      const neu = Math.min(L_km, pos + (x?.km || 0));
      const fz = fahrzeugById(x?.fahrzeug, R);
      buch.push({
        nr: k + 1,
        emoji: fz?.emoji ?? "⚠️",
        fz,
        fahrzeug: fz ? tId("fahrzeug.", fz.id, fz.name) : t("fahrzeug.signalstoerung"),
        fzId: fz?.id ?? null,
        ort: ortBei(pfad, klein, neu),
        km: x?.km || 0,
        // Test 24. 11. 2026 (zahtjev Kresimira): najviše mogućih km na tom pitanju (najrjeđi odgovor, Rakete uključena)
        // 2. 12. 2026 (Kresimir: uvijek oba broja): do ponoći popis ima samo igračev odgovor (nur_eigene) – najjači odgovor šalje server u `bestes`
        max: maxKm(f),
        km2: radar ? null : flaeche(neueFelder(hinFolge, pos, neu, LEER), FM),
        antwort: x?.antwort != null ? f.antworten[x.antwort]?.n ?? "–" : "–",
        f,
        e: x,
      });
      pos = neu;
    });
  }

  async function teilenKlick() {
    const m = teilenMeldung(await teilenOderKopieren({ text: teilen }), t("allgemein.kopiert"));
    if (m) setKopiert(m);
  }


  // ---------- Replay: ubrzano ponavljanje vožnje ----------
  type Schritt = { von: number; bis: number; idx: number; emoji: string };
  const schritte: Schritt[] = [];
  {
    let a = 0;
    fragen.forEach((_, k) => {
      const e = erg[k];
      const b = Math.min(L_km, a + (e?.km || 0));
      schritte.push({ von: a, bis: b, idx: k, emoji: fahrzeugById(e?.fahrzeug, R)?.emoji ?? "⚠️" });
      a = b;
    });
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
    km: hinEnde?.radar ? 0 : hinEnde?.km ?? 0,
    strecken,
    zustand: { ...zustand, frueher: frueher.ids } as FelderZustand,
    hier: ST[hinEnde?.station ?? von].name,
    schild: t("bilanz.erobert", { proz: prozText(tagProz) }),
    ich: undefined as string | undefined,
  };
  if (replayAn && schritte.length) {
    const k = Math.max(0, Math.min(schritte.length - 1, Math.floor(replayT / REPLAY_SCHRITT_MS)));
    const p = Math.max(0, Math.min(1, (replayT - k * REPLAY_SCHRITT_MS) / (REPLAY_SCHRITT_MS * 0.85)));
    const s = schritte[k];
    const km = s.von + (s.bis - s.von) * (1 - Math.pow(1 - p, 3));
    const w = wertung(hinFolge, km, FM);
    karteProps = {
      km,
      strecken: [{ pfad, segmente: segmenteAus(erg, 0, L_km, R, { idx: s.idx, pos: km }) }],
      zustand: { hin: w.ids, frueher: frueher.ids },
      hier: ortBei(pfad, klein, km),
      schild: t("bilanz.replay_schild", { i: s.idx + 1, n: schritte.length }),
      ich: s.emoji,
    };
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
      {replayAn ? t("bilanz.stopp") : t("bilanz.replay")}
    </button>
  );

  return (
    <main className="seite bilanz-seite">
      <SpielKopf nav={nav} tagNr={tagNr} />
      <KartenRahmen
        pfad={pfad}
        strecken={karteProps.strecken}
        zustand={karteProps.zustand}
        km={karteProps.km}
        klein={klein}
        // Test 24. 11. 2026 (odluka Kresimira): „Ganze Strecke“ = kadar oko trase dana (ne cijela Njemačka); na mobitelu karta
        // upola niža (bilanz-karte), da se rezultat i „Ergebnis teilen“ vide bez skrolanja
        kamera={replayAn ? "folgt" : kamera === "ganz" ? "dreieck" : kamera}
        setKamera={replayAn ? undefined : setKamera}
        hier={karteProps.hier}
        schild={karteProps.schild}
        ich={karteProps.ich}
        extra={schritte.length && !ruhig ? replayKnopf : null}
        klasse="bilanz-karte"
      />
      <section className="karte-text">
        {/* 56-05a (odluka Kresimira 2. 12. 2026): partneri odmah ispod karte – važni su (doseg, Sprint 37-09) */}
        <SponsorFrei d={sponsoren} fahrzeuge={buch.filter((z) => z.e?.antwort != null).map((z) => z.fzId)} datum={fahrtDatum} />
        {/* Odluke Kresimira 26. 11. 2026: naziv lige (5 Regio liga + Bundesliga, kao i karta) i odbrojavanje; riječ „Tagesbilanz“ otpada */}
        <div className="ende-kopf">
          {/* odluka Kresimira 26. 11. 2026 (19:13): na Tagesbilanzu bez reda tipki liga – ostale lige su gumbi dolje („… fahren“ / „✓ …“) */}
          <h2 className="bilanz-liga">{ligaName(ligaInfo(SPIEL_ID))}</h2>
          <Countdown />
        </div>
        {/* Test 24. 11. 2026 (Kresimir): smjer lijevo, postotak desno u istom retku; ispod „618 / 750 km bis Magdeburg“
            (dosegnuto / duljina trase); polja sitno ispod (km² samo u detaljima, Sprint 27) */}
        {/* Test 24. 11. 2026 (Kresimir): lijevo „Schleswig → Goslar · 336 km“, „208 km bis Uelzen · vorläufig“ i polja;
            desno veliki postotak, okomito u sredini; reci gušće (ništa se ne dodiruje) */}
        <div className="ergebnis-schild es-grid">
          {(() => {
            // 45-P4 (odluka Kresimira 29. 11. 2026): rezultat je konačan čim je vožnja odigrana – oznaka „vorläufig“ je uklonjena;
            // promijeniti ga može samo naknadno priznat vlastiti odgovor (tada „Bei Ankunft … → endgültig …“ niže)
            const st = props.start?.start;
            const geaendert =
              SERVER_AKTIV && props.start?.endgueltig && st && hinEnde && props.speicher !== "spass" &&
              (Math.round(st.km ?? 0) !== Math.round(hinEnde.km) || Math.round(st.proz ?? 0) !== Math.round(hinEnde.proz));
            return (
              <div className="es-links" ref={esRef}>
                <span className="leise">
                  <BahnhofLink id={von} name={ST[von].name} /> → <BahnhofLink id={nach} name={ST[nach].name} /> · {kmText(L_km)}
                </span>
                {hinEnde?.radar ? (
                  <span>{t("bilanz.geblitzt", { km: kmText(R.radar_ab_km * faktor) })}</span>
                ) : (
                  <span>
                    {tx("bilanz.km_bis", { km: kmText(hinEnde?.km ?? 0), ort: <BahnhofLink key="o" id={hinEnde?.station ?? von} name={ST[hinEnde?.station ?? von].name} /> })}
                    {hinEnde?.station === nach ? t("bilanz.ziel_erreicht") : ""}
                  </span>
                )}
                <span className="leise klein">
                  {tn("bilanz.felder_erobert", tagFelder.length)}
                  <Tipp text={t("start.felder_info")} label={t("start.felder_info_label")} />
                </span>
                {/* nakon preračuna (priznat vlastiti odgovor): oba stanja */}
                {geaendert && st && hinEnde ? (
                  <span className="leise klein">
                    {t("bilanz.bei_ankunft", { km1: kmText(st.km ?? 0), p1: prozText(st.proz ?? 0), km2: kmText(hinEnde.km), p2: prozText(hinEnde.proz) })}
                  </span>
                ) : null}
              </div>
            );
          })()}
          <div className="es-rechts">
            <strong className="es-proz">
              {prozText(tagProz)}
              <Tipp text={t("tipp.prozent")} label={t("tipp.prozent_label")} />
            </strong>
            {/* 56-05a (odluka Kresimira 2. 12. 2026): „Podijeli“ kao mali gumb u kartici rezultata – jedina žuta radnja je duel */}
            <button className="knopf klein es-teilen" onClick={teilenKlick}>
              {kopiert ?? t("bilanz.ergebnis_teilen")}
            </button>
          </div>
        </div>
        {hinweis}
        {/* 56-05a (odluka Kresimira 2. 12. 2026, umjesto rasporeda iz Sprinta 28): rezultat (s Podijeli) → Pokreni duel → red čipova liga →
            Fahrtenbuch → „Više o danu“ (Bahnpunkte, usporedba, pruga, karta zemlje, ponovna vožnja, statistika) zatvoreno */}
        <NochLust aktiv={aktiv} />
        {/* Sprint 25 (M3): samo gost vidi gumb „Fahrten sichern“; prijavljeni ništa */}
        <KontoBox kompakt />
        {tagNr !== heutigerTag() && (
          <div className="bilanz-nochmal">
            <button className="knopf" onClick={() => window.dispatchEvent(new CustomEvent(TAG_EVENT, { detail: heutigerTag() }))}>
              {t("spiel.zu_heute")}
            </button>
          </div>
        )}
        {/* Test 24. 11. 2026 (zahtjev Kresimira): Fahrtenbuch se može zatvoriti i otvoriti; od 25. 11. pri učitavanju uvijek zatvoren */}
        {/* Test 24. 11. 2026 (Kresimir): isti izgled kao „Entdecke deine heutige Strecke“ */}
        <details className="strecke-heute fb-buch" ref={buchRef}>
        <summary>{t("bilanz.fahrtenbuch")}</summary>
        {/* Sprint 25 (zahtjev Kresimira 24. 11. 2026): vidljivo gdje se nepriznati odgovor može poslati na provjeru – po pitanju samo jedan */}
        {(() => {
          const n = props.kandidat ? buch.filter((z) => kannPruefen(z.e)).length : 0;
          return n ? (
            <p className="kandidat-hinweis">
              {tx(n === 1 ? "bilanz.kandidat_hinweis_1" : "bilanz.kandidat_hinweis", { n, eine: <b key="e">{t("bilanz.eine")}</b> })}
            </p>
          ) : null;
        })()}
        <p className="leise klein">
          {fragen.some((f) => f.nur_eigene)
            ? t("bilanz.tippe_halt_mitternacht")
            : t("bilanz.tippe_halt")}
          <Tipp text={t("tipp.fahrtenbuch_km")} label={t("tipp.fahrtenbuch_km_label")} />
        </p>
        <ol className="fahrtenbuch">
          <li className="fb-start">
            <span className="fb-emoji">🚉</span>
            <span className="fb-ort">
              <BahnhofLink id={von} name={ST[von].name} />
            </span>
            <span className="fb-km" />
            <span className="fb-info">{t("bilanz.abfahrt_startfeld")}</span>
          </li>
          {buch.map((z, k) => (
            <li key={k} className="fb-frage">
              <details>
                <summary>
                  <span className="fb-emoji" title={z.fahrzeug}>
                    {z.fz ? <FahrzeugBild f={z.fz} groesse={40} titel={false} spiel={SPIEL_ID} datum={fahrtDatum} /> : z.emoji}
                  </span>
                  {/* Sprint 28 (J1): redak = vozilo · odgovor · km; ispod sitno mjesto i pitanje u jednom redu */}
                  <span className="fb-ort fb-antwort">
                    {z.antwort}
                    {z.e?.pruefung?.some((p) => p.status === "offen") ? <span title={t("bilanz.antwort_wird_geprueft")}> · ⏳</span> : null}
                    {props.kandidat && kannPruefen(z.e) ? <span className="kandidat-marke">{t("bilanz.marke_pruefen")}</span> : null}
                    {z.e?.antwort != null && <SponsorFuer spiel={SPIEL_ID} fahrzeug={z.fzId} datum={fahrtDatum} kurz />}
                  </span>
                  <span className="fb-km" title={t("bilanz.km_titel")}>
                    {/* pitanje s odgovorima tek od ponoći (nur_eigene): najveći broj još nije poznat – samo km */}
                    {z.km ? `+${Math.round(z.km)}` : "0"}
                    {z.max > 0 ? ` / ${Math.round(z.max)}` : ""} {t("einheit.km_kurz")}
                    {/* Test 24. 11. 2026: km pri dolasku, kad ih je preračun promijenio */}
                    {z.e?.km_start != null && <small>{t("fahrtenbuch.vorher", { n: Math.round(z.e.km_start) })}</small>}
                  </span>
                  <span className="fb-info fb-eine-zeile">
                    {z.ort} · {z.f.frage}
                  </span>
                </summary>
                <AntwortListe
                  f={z.f}
                  e={z.e}
                  faktor={faktor}
                  einreichen={props.kandidat ? (nr) => props.kandidat!("hin", z.nr, nr) : undefined}
                />
              </details>
            </li>
          ))}
        </ol>
        </details>
        <details className="strecke-heute mehr-zum-tag">
        <summary>{t("bilanz.mehr_zum_tag")}</summary>
        {/* Sprint 20 / 25: Bahnpunkte i usporedba tek kad server potvrdi vožnju (key = novo učitavanje) */}
        {props.speicher !== "sendet" && props.speicher !== "pruefe" && (
          <>
            <FahrtPunkte key={`bp|${props.speicher}`} spiel={SPIEL_ID} datum={datumFuerTag(tagNr)} />
            <Vergleich key={`vg|${props.speicher}`} datum={datumFuerTag(tagNr)} hin={hinEnde} rueck={null} />
          </>
        )}
        <details className="strecke-heute">
          <summary>{t("bilanz.entdecke_strecke")}</summary>
          <p>
            {t("bilanz.tagesdreieck")}{" "}
            <b>
              <BahnhofListe ids={tag.stationen} name={(x) => ST[x].name} trenner=" · " />
            </b>
          </p>
          <ul>
            {[0, 1, 2].flatMap((x) =>
              [0, 1, 2]
                .filter((y) => y > x)
                .map((y) => {
                  const [a, b] = [tag.stationen[x], tag.stationen[y]];
                  const tr = tag.trassen[`${a}>${b}`];
                  const deine = (a === von && b === nach) || (a === nach && b === von);
                  return (
                    <li key={a + b}>
                      {ST[a].name} – {ST[b].name}: {kmText(tr?.km ?? 0)}
                      {tr?.ueber.length ? (
                        <>
                          {` ${t("bilanz.ueber")} `}
                          <BahnhofListe ids={tr.ueber} name={(u) => ST[u].name} trenner=", " />
                        </>
                      ) : null}
                      {deine ? t("bilanz.deine_strecke") : ""}
                    </li>
                  );
                })
            )}
          </ul>
          <p>
            {t("bilanz.durchfahren")}{" "}
            <BahnhofListe
              ids={pfad.filter((p) => p.km <= (hinEnde?.radar ? 0 : hinEnde?.km ?? 0) + 0.01).map((p) => p.id)}
              name={(id) => ST[id]?.name ?? id}
              trenner=" → "
            />
          </p>
          <p className="leise klein">
            {tx("bilanz.alle_fahrten_reisen", { link: <a key="r" href={reisenUrl()}>{t("navi.reisen")}</a> })}
          </p>
        </details>

        <p className="gesamt-de">
          {tx("bilanz.deine_karte", { n: <b key="n">{gesamt.n}</b>, von: D.felder.length, proz: <b key="p">{t("allgemein.prozent", { n: fmtZahl(gesamt.proz, { maximumFractionDigits: 1 }) })}</b> })}{" "}
          {REGIO ? tn("bilanz.region_erobert", frueher.tage, { region: D.spiel?.kurz ?? "" }) : tn("bilanz.land_erobert", frueher.tage)}
        </p>

        {/* 37-13 (odluka Kresimira 27. 11. 2026): ponovna vožnja istog dana – samo za zabavu (bez zapisa); „natrag na danas“ je gore */}
        <div className="bilanz-nochmal">
          <button className="knopf" onClick={nochmal}>
            {t("bilanz.nochmal")}
          </button>
        </div>
        {/* Kresimir 27. 11. 2026: poveznica na stranicu Statistik (liga ove vožnje) */}
        {SERVER_AKTIV && (
          <p className="bilanz-statistik">
            <button className="link-knopf" onClick={() => statistikOeffnen(undefined, SPIEL_ID)}>
              {t("bilanz.statistik_link")} ›
            </button>
          </p>
        )}
        </details>


        {!SERVER_AKTIV && abgelehnt.length > 0 && (
          <button
            className="knopf"
            onClick={async () => {
              try {
                await navigator.clipboard.writeText(`${t("bilanz.abgelehnt_kopf", { n: tagNr })}\n${abgelehnt.join("\n")}`);
                setAbgKopiert(true);
              } catch {}
            }}
          >
            {abgKopiert ? t("bilanz.abgelehnt_kopiert") : t("bilanz.abgelehnt_kopieren", { n: abgelehnt.length })}
          </button>
        )}

        {TESTMODUS && <TestTag tagNr={tagNr} wechsleTag={wechsleTag} zuruecksetzen={nochmal} />}
      </section>
      <Fuss />
    </main>
  );
}
