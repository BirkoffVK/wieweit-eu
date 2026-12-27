"use client";
// Sprint 12 – sitni dijelovi igre dana (iz starog Spiel.tsx): zaglavlje igre, karta s natpisom, legenda, brojač pitanja,
// odbrojavanje do sutra, stanje spremanja, tekst pitanja.
import { Tipp } from "../Tipp";
import { FahrzeugBild } from "../FahrzeugBild";
import { useEffect, useLayoutEffect, useRef, useState } from "react";
import Karte, { type FelderZustand, type Kamera, type Strecke } from "../Karte";
import SprachKnopf from "../SprachKnopf";
import { HilfeKnopf, KontoKnopf } from "../Konto";
import { Marke, SpielFlaggen } from "../Teile";
import type { Ergebnis, PfadPunkt, Regeln } from "@/lib/typen";
import { fahrzeugById, kleinAufPfad, letzteStation, ortNahe } from "@/lib/netz";
import { netzAusPfad } from "@/lib/tagNetz";
import { D, SPIEL_ID, ST } from "@/lib/spieldaten";
import { SponsorFrei, SponsorMarke } from "../Sponsor";
import { sponsorAm, useSponsoren } from "@/lib/sponsoren";
import type { Speicher } from "./allgemein";
import { SERVER_AKTIV, datumFuerTag, startseiteGesehen } from "@/lib/server";
import { heuteDatum } from "@/lib/speicher";

import { fmtDatum, t, tx, tId } from "@/lib/texte";
// zaglavlje igre dana: marka, navigacija, (km uživo), pomoć, račun, ton, jezik (45-03: umjesto teme). Izbor lige je od 26. 11. na Heute (LigaLeiste).
// liga = false usred vožnje (pitanja): na mobitelu samo logo bez natpisa.
export function SpielKopf({ nav, tagNr, extra, liga = true }: { nav: React.ReactNode; tagNr: number; extra?: React.ReactNode; liga?: boolean }) {
  return (
    // Sprint 26 (B6): usred vožnje (liga = false) na mobitelu samo logo bez natpisa
    <header className={liga ? "kopf" : "kopf fahrt"}>
      {/* Sprint 31 (G5): jedan h1 po prikazu – za čitač zaslona */}
      <h1 className="sr">{t("meta.seitenname")} · {fmtDatum(`${datumFuerTag(tagNr)}T12:00:00Z`, { day: "numeric", month: "long", timeZone: "UTC" })}</h1>
      <Marke />
      {nav}
      {/* 37-11b (odluka Kresimira 27. 11. 2026): bez „Tag N“ u zaglavlju – zbunjuje; zaglavlje isto na svim prikazima i na Workeru */}
      <div className="kopf-info">
        {/* 89: zemlje (igre) uvijek u zaglavlju, i usred vožnje */}
        <SpielFlaggen />
        {extra}
        <HilfeKnopf />
        <KontoKnopf />
        {/* 90-03: 🔊 samo u Putniku › Postavke */}
        <SprachKnopf />
      </div>
    </header>
  );
}

export function KartenRahmen(props: {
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
  // Test 24. 11. 2026 (odluka Kresimira): ista mala karta kao kod pitanja (bez prekidača kamere; Wegweiser crta pozivatelj ispod karte)
  mini?: boolean;
  klasse?: string; // dodatna klasa okvira (npr. bilanz-karte: na mobitelu niža karta)
  verdeckt?: boolean; // Sprint 60: tijekom vožnje trasa samo do vlaka (cilj na kraju)
  halte?: string[]; // 23. 12. 2026: kolodvori koji se prikazuju (polazište, cilj)
  folge?: { id: string; km: number }[]; // polja duž trase – naziv područja na mjestima zaustavljanja
  nah?: number; // 69: blizak zum za „folgt“ (visina isječka u jedinicama karte, oblik kao okvir) – vozilo / logo partnera vidljivi
  hand?: boolean; // 96-09: pan i zoom (samo kad vožnja nije u tijeku)
  auto?: boolean;
  onHand?: (aktiv: boolean) => void;
}) {
  const { pfad, strecken, zustand, km, klein, kamera, setKamera, hier, schild, reichweite, ich, extra, mini, klasse, verdeckt, halte, folge, nah, hand, auto, onHand } = props;
  // 106-12: zadnji dostignuti kolodvor (prije kolodvor polja – mogao je biti onaj do kojeg vlak još nije stigao)
  const feldName = folge ? (km: number) => letzteStation(pfad, km).name : undefined;
  return (
    <div className={["karte-rahmen", mini ? "mini-karte" : "", klasse ?? ""].join(" ").trim()}>
      {/* 56-02 (odluka Kresimira 2. 12. 2026): „cijela trasa“ = kadar zumiran na trasu (kao dnevni trokut), ne cijela Njemačka */}
      <Karte
        // Sprint 102-04 (Kresimir 23. 12. 2026): od mreže samo trasa dana – tijekom vožnje do vlaka (cilj na kraju), poslije cijela
        netz={netzAusPfad(verdeckt ? [pfad] : [pfad, ...(strecken ?? []).map((s) => s.pfad)], verdeckt ? km ?? 0 : Infinity)}
        felder={D.felder}
        zustand={zustand}
        pfad={pfad}
        km={km}
        strecken={strecken}
        klein={klein}
        kamera={mini || kamera === "ganz" ? "dreieck" : kamera}
        dreieck={(strecken ?? []).map((s) => s.pfad)}
        ich={ich}
        fuellen={mini}
        verdeckt={verdeckt}
        halte={halte}
        feldName={feldName}
        nah={nah}
        hand={hand}
        auto={auto}
        onHand={onHand}
      />
      {extra}
      <div className="k-ortsschild">
        <b>{hier}</b>
        <span>{schild}</span>
      </div>
      {reichweite && !mini && <Wegweiser pfad={pfad} klein={klein} km={km} reichweite={reichweite} />}
      {setKamera && !mini && (
        <div className="k-kamera">
          <button className={kamera === "folgt" ? "an" : ""} onClick={() => setKamera("folgt")}>
            {t("karte.kamera_folgt")}
          </button>
          <button className={kamera === "ganz" ? "an" : ""} onClick={() => setKamera("ganz")}>
            {t("karte.ganze_strecke")}
          </button>
        </div>
      )}
    </div>
  );
}

// Sprint 26 (B2, odluka Kresimira 24. 11. 2026): „Mit der nächsten Antwort“ zatvoren po zadanom – karta ostaje vidljiva
export function Wegweiser({ pfad, klein, km, reichweite }: { pfad: PfadPunkt[]; klein: ReturnType<typeof kleinAufPfad>; km: number; reichweite: { faktor: number; ziel: number } }) {
  const [offen, setOffen] = useState(false);
  // 72-02: Escape zatvara panel
  useEffect(() => {
    if (!offen) return;
    const taste = (e: KeyboardEvent) => e.key === "Escape" && setOffen(false);
    window.addEventListener("keydown", taste);
    return () => window.removeEventListener("keydown", taste);
  }, [offen]);
  if (!offen)
    return (
      <button className="k-wegweiser zu" onClick={() => setOffen(true)} aria-expanded={false}>
        {t("karte.wie_weit_komme_ich")}
      </button>
    );
  return (
    <button className="k-wegweiser" onClick={() => setOffen(false)} aria-expanded={true} aria-label={t("allgemein.schliessen")}>
      <small>{t("karte.naechste_antwort")}</small>
      {[...D.regeln.fahrzeuge, D.regeln.jackpot].reverse().map((f) => {
        const plus = f.km * reichweite.faktor;
        const ziel = Math.min(reichweite.ziel, km + plus);
        return (
          <div key={f.id}>
            <span>
              <FahrzeugBild f={f} groesse={22} titel={false} /> {ortNahe(pfad, klein, ziel)}
            </span>
            <b>{Math.round(plus)}</b>
          </div>
        );
      })}
    </button>
  );
}

export function StadtKarte({ id, name }: { id: string; name: string }) {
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

// Sprint 23: s datumom se uz vozilo prikazuje sponzor toga dana; ispod legende „Dein Logo hier?“ za slobodna mjesta
// Sprint 27 (A5): ohneFrei = bez „Dein Logo hier?“ (početni zaslon); logotipi zakupljenih sponzora ostaju
// gross (37-11, odluka Kresimira 27. 11. 2026): početna – velika vozila 2 × 4 s nazivom i km (prodano vozilo: logo, ime partnera, „Anzeige“)
export function Legende({ R, faktor, datum, ohneFrei = false, gross = false }: { R: Regeln; faktor: number; datum?: string; ohneFrei?: boolean; gross?: boolean }) {
  const sp = useSponsoren(datum ? SPIEL_ID : null);
  const alle = [...R.fahrzeuge, R.jackpot];
  return (
    <>
    <div className={gross ? "legende gross" : "legende"}>
      {alle.map((f) => {
        const b = datum ? sponsorAm(sp, f.id, datum) : null;
        return (
          <div key={f.id} className="leg-item">
            {/* 27. 11. 2026 (odluka Kresimira): bez retka „+km“ ispod vozila (na mobitelu nepotreban red) –
                naziv i km samo kao tooltip / čitač zaslona */}
            <span
              className="leg-emoji leg-bild"
              title={`${tId("fahrzeug.", f.id, f.name)} · ${t("einheit.plus_km", { n: Math.round(f.km * faktor) })}`}
            >
              <FahrzeugBild f={f} groesse={gross ? 60 : 44} titel={false} spiel={datum ? SPIEL_ID : null} datum={datum} />
            </span>
            {gross ? (
              <>
                {b ? <SponsorMarke b={b} kurz /> : <span className="leg-name">{tId("fahrzeug.", f.id, f.name)}</span>}
                <span className="leg-km">{t("einheit.plus_km", { n: Math.round(f.km * faktor) })}</span>
              </>
            ) : (
              <>
                <span className="sr">
                  {tId("fahrzeug.", f.id, f.name)}, {t("einheit.plus_km", { n: Math.round(f.km * faktor) })}
                </span>
                {b && <SponsorMarke b={b} kurz />}
              </>
            )}
          </div>
        );
      })}
      <div className="leg-pfeil">
        <span>{t("legende.haeufig")}</span>
        <Tipp text={t("tipp.legende")} label={t("tipp.legende_label")} />
        <span>{t("legende.selten")}</span>
      </div>
    </div>
    {datum && !ohneFrei && <SponsorFrei d={sp} fahrzeuge={alle.map((f) => f.id)} datum={datum} />}
    </>
  );
}

// broj pitanja i točke napretka (vozilo po odgovoru)
// Test 24. 11. 2026: rechts = npr. mali gumb „Nächste Frage“ u istom retku (kao „Preskoči“ kod dokle.eu)
export function FragenZaehler({ i, n, erg, fertig, rechts }: { i: number; n: number; erg: Ergebnis[]; fertig?: boolean; rechts?: React.ReactNode }) {
  const R = D.regeln;
  return (
    <div className="zaehler">
      <span className="zaehler-nr">
        {tx("zaehler.frage", { i: <b key="i">{i + 1}</b>, n })}
      </span>
      <span className="zaehler-rechts">
        {rechts}
        <span className="zaehler-punkte" aria-hidden>
          {Array.from({ length: n }, (_, k) => {
            const f = k < i || (fertig && k === i) ? fahrzeugById(erg[k]?.fahrzeug, R) : null;
            // 72-01: preskočeno / bez odgovora (Signalstörung) drukčije od budućeg pitanja
            const cls = k < i || (fertig && k === i) ? (f ? "erledigt" : "erledigt ohne") : k === i ? "jetzt" : "";
            return <span key={k} className={cls} style={f ? { background: f.farbe, borderColor: f.farbe } : undefined} />;
          })}
        </span>
      </span>
    </div>
  );
}

export function Countdown() {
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
      {t("countdown.neue_fahrkarten", { h: Math.floor(min / 60), m: min % 60 })}
    </span>
  );
}

// stanje spremanja službene vožnje (Supabase način, Sprint 02c)
export function SpeicherHinweis({
  s,
  meldung,
  wiederholen,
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
    // Sprint 25 (tekst, pravilo 1.7): uspjeh je očekivano stanje – riječi samo kad nije spremljeno; bez „Stand“
    pruefe: t("speicher.pruefe"),
    sendet: t("speicher.sendet"),
    anderes: t("speicher.anderes"),
    spass: t("speicher.spass"),
    offline: t("speicher.offline"),
    fehler: t("speicher.fehler"),
  };
  if (!text[s] && !(nb && nbOk)) return null;
  const art = s === "offiziell" ? "ok" : s === "fehler" || s === "offline" ? "fehler" : s === "spass" || s === "anderes" ? "spass" : "";
  return (
    <>
      {nb && nbOk && (
        <div className="speicher-hinweis ok">
          <span>{t("speicher.nachberechnet")}</span>
          <button className="knopf" onClick={nbOk}>
            {t("allgemein.ok")}
          </button>
        </div>
      )}
      {text[s] && (
      <div className={`speicher-hinweis ${art}`}>
        <span>
          {text[s]}
          {meldung && (s === "fehler" || s === "offline") ? ` ${meldung}` : ""}
        </span>
        {wiederholen && (
          <button className="knopf" onClick={wiederholen}>
            {t("speicher.erneut_senden")}
          </button>
        )}
      </div>
      )}
    </>
  );
}

// Tekst pitanja u polju stalne visine (zahtjev Kresimira 20. 11. 2026): dugačka pitanja se smanjuju dok ne stanu,
// pa se raspored ekrana ne pomiče od pitanja do pitanja. Od 1,35 rem (kao h2) do najmanje 13 px.
export function FrageText({ text }: { text: string }) {
  const ref = useRef<HTMLHeadingElement>(null);
  useLayoutEffect(() => {
    const el = ref.current;
    if (!el) return;
    const passen = () => {
      const max = parseFloat(getComputedStyle(document.documentElement).fontSize || "16") * 1.35;
      let px = Math.round(max);
      el.style.fontSize = `${px}px`;
      while (el.scrollHeight > el.clientHeight + 1 && px > 13) {
        px -= 1;
        el.style.fontSize = `${px}px`;
      }
    };
    passen();
    window.addEventListener("resize", passen);
    return () => window.removeEventListener("resize", passen);
  }, [text]);
  return (
    <h2 ref={ref} className="frage-text">
      {text}
    </h2>
  );
}

// Sprint 37-09 (odluke Kresimira 26. 11. 2026): prikaz naslovnice za partnere – jednom po igraču, danu i ligi (baza broji),
// uz vrstu uređaja (samo „mobil“ / „desktop“, ništa osobno). Samo za pravi današnji dan (ne za dan iz Testmodusa).
export function StartZaehler({ aktiv }: { aktiv: boolean }) {
  useEffect(() => {
    if (!aktiv || !SERVER_AKTIV) return;
    const k = `wieweit:start:${SPIEL_ID}:${heuteDatum()}`;
    try {
      if (localStorage.getItem(k)) return;
    } catch {}
    const mobil = window.matchMedia("(max-width: 899px), (pointer: coarse)").matches;
    startseiteGesehen(SPIEL_ID, mobil ? "mobil" : "desktop")
      .then(() => {
        try {
          localStorage.setItem(k, "1");
        } catch {}
      })
      .catch(() => {});
  }, [aktiv]);
  return null;
}
