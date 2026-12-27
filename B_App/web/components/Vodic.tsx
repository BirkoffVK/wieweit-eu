"use client";
// Sprint 88 (Kresimir 13. 12. 2026: „vodič kroz igru na pravim ekranima“) → 88-07 (14. 12.): sustav čarobnjaka.
// Svaki čarobnjak: nekoliko koraka, jedan istaknuti element (data-vodic="<id>") + jedna kratka rečenica + „Dalje“ / „Preskoči“.
// Pokreće se sam pri prvom ulasku u svoju funkciju (kad je prvi element vidljiv), jednom; kraj (i „Preskoči“) uvijek pokazuje ❓,
// gdje se svaki čarobnjak može ponovno pokrenuti (RegelnAnsicht). Admin samo uključuje / isključuje (tablica carobnjaci).
// Sloj ne prima klik (igrač i dalje tipka i igra) – samo oblačić ima gumbe. Stanje: lib/carobnjaci.ts (preglednik + profil).
import { useEffect, useState } from "react";
import { createPortal } from "react-dom";
import { D } from "@/lib/liga";
import { ergebnisseLaden } from "@/lib/speicher";
import { t, type TextKey } from "@/lib/texte";
import { sitzungGast } from "@/lib/server";
import {
  CAROBNJAK_EVENT, aktivan, aktivanSetzen, carobnjaciLaden, carobnjakNeu, otvoren, oznaciVidjen, ukljucen,
  vidjen, zadnjiPokazan, type CarobnjakId, type Stanje,
} from "@/lib/carobnjaci";
import type { Ansicht } from "./Navi";

type Korak = { id: string; text: TextKey; neobavezno?: boolean };
type Carobnjak = { id: CarobnjakId; ansicht?: Ansicht; koraci: Korak[]; uvjet?: () => boolean };

const HILFE: Korak = { id: "hilfe", text: "vodic.hilfe" };
// redoslijed = redoslijed na popisu u ❓; willkommen i lernen su vlastiti ekrani (Willkommen.tsx, LernenUvod.tsx)
export const CAROBNJACI: Carobnjak[] = [
  {
    id: "igra",
    ansicht: "heute",
    koraci: [
      { id: "karten", text: "vodic.k1" },
      { id: "abfahrt", text: "vodic.k2" },
      { id: "antwort", text: "vodic.k3" },
      { id: "fahrzeug", text: "vodic.k4" },
      { id: "ergebnis", text: "vodic.k5" },
      { id: "naechste", text: "vodic.k6", neobavezno: true }, // nema ga kad su sve vožnje odvožene
      { id: "duell", text: "vodic.k7" },
      { id: "putnik", text: "vodic.k8" },
    ],
  },
  {
    id: "duel",
    ansicht: "duell",
    koraci: [
      { id: "duel-start", text: "vodic.duel1" },
      { id: "duel-profil", text: "vodic.duel2", neobavezno: true },
      { id: "duel-liste", text: "vodic.duel3", neobavezno: true },
    ],
  },
  {
    id: "weiche",
    ansicht: "duell",
    koraci: [
      { id: "weiche-wahl", text: "vodic.weiche1" },
      { id: "weiche-bereiche", text: "vodic.weiche2", neobavezno: true },
    ],
  },
  { id: "lernen", ansicht: "lernen", koraci: [] },
  {
    id: "freunde",
    ansicht: "ligen",
    koraci: [
      { id: "freunde-gruenden", text: "vodic.freunde1" },
      { id: "freunde-tabs", text: "vodic.freunde2", neobavezno: true },
    ],
  },
  {
    id: "napredak",
    ansicht: "fahrgast",
    // 106-15: redom kojim su na stranici – prvo „Meine Spiele“ (tamo vodi i „Deine Spiele wählen“)
    koraci: [
      { id: "moje-igre", text: "vodic.napredak2" },
      { id: "napredak", text: "vodic.napredak1", neobavezno: true },
    ],
  },
  { id: "statistika", ansicht: "statistik", koraci: [{ id: "st-tabs", text: "vodic.statistika1" }] },
  {
    id: "igre",
    ansicht: "heute",
    // tek kad igrač ima više igara
    uvjet: () => document.querySelectorAll('[data-vodic="igre-znakovi"] button').length > 1,
    koraci: [
      { id: "igre-znakovi", text: "vodic.igre1" },
      { id: "igre-dodaj", text: "vodic.igre2", neobavezno: true },
    ],
  },
  {
    id: "odgovor",
    ansicht: "heute",
    koraci: [
      { id: "odgovor-hinweis", text: "vodic.odgovor1" },
      { id: "odgovor-buch", text: "vodic.odgovor2", neobavezno: true },
    ],
  },
  // gost: tek od drugog dana (ne odmah iza prve vožnje)
  { id: "racun", ansicht: "heute", uvjet: () => Object.keys(ergebnisseLaden()).length >= 2, koraci: [{ id: "racun", text: "vodic.racun1" }] },
];
// 106-15 (P6): oblačić kod ❓ samo jednom u pregledniku; odluka vrijedi za cijelo otvaranje igre (dok je oblačić na zaslonu, ostaje)
let hilfeJos: boolean | null = null;
const mitHilfe = () => (hilfeJos ??= !vidjen("hilfe"));
const koraciVon = (id: CarobnjakId): Korak[] => [...(CAROBNJACI.find((c) => c.id === id)?.koraci ?? []), ...(mitHilfe() ? [HILFE] : [])];
// 106-15 (P6): najviše jedan čarobnjak sam po otvaranju igre – sljedeći pri sljedećem otvaranju
let samJednom = false;

/** ❓ i Postavke: čarobnjak ispočetka i prijelaz na njegov ekran */
export function carobnjakStarten(id: CarobnjakId, ansichtSetzen: (a: Ansicht) => void) {
  carobnjakNeu(id);
  const a = CAROBNJACI.find((c) => c.id === id)?.ansicht;
  if (a) ansichtSetzen(a);
}
/** stari poziv (Postavke): prva vožnja ispočetka */
export const vodicNeu = () => carobnjakNeu("igra");
/** popis za ❓: uključeni čarobnjaci koji imaju što pokazati – duel i Skretnica traže račun, „racun“ je samo za gosta */
export const carobnjaciPopis = () => CAROBNJACI.filter((c) => ukljucen(c.id) && (sitzungGast() ? c.id !== "weiche" && c.id !== "duel" : c.id !== "racun"));

const vidljiv = (el: Element | null): el is HTMLElement => !!el && el instanceof HTMLElement && el.getClientRects().length > 0;
const finde = (id: string) => {
  const el = document.querySelector(`[data-vodic="${id}"]`);
  return vidljiv(el) ? el : null;
};

/** koji se čarobnjak sam pokreće: prvi otvoren čiji je prvi element vidljiv (prva vožnja tek nakon dobrodošlice, ostali tek nakon prve vožnje) */
function sljedeci(): Stanje {
  if (samJednom || otvoren("willkommen")) return null;
  for (const c of CAROBNJACI) {
    if (!c.koraci.length || !otvoren(c.id)) continue;
    if (c.id !== "igra" && otvoren("igra")) continue;
    if (c.uvjet && !c.uvjet()) continue;
    if (finde(c.koraci[0].id)) return { id: c.id, k: 0 };
  }
  return null;
}

export function VodicHost() {
  const [s, setS] = useState<Stanje>(null);
  const [rect, setRect] = useState<DOMRect | null>(null);
  useEffect(() => {
    const f = () => setS(aktivan());
    f();
    window.addEventListener(CAROBNJAK_EVENT, f);
    void carobnjaciLaden();
    return () => window.removeEventListener(CAROBNJAK_EVENT, f);
  }, []);
  // element trenutnog koraka: traži se dok se ne pojavi (igrač ide svojim tempom); neobavezan korak bez elementa preskače se čim je sljedeći vidljiv.
  // Bez aktivnog čarobnjaka: provjera treba li se neki sam pokrenuti.
  useEffect(() => {
    let zuletzt = "";
    const tick = () => {
      if (!s) {
        setRect(null);
        const n = sljedeci();
        if (n) aktivanSetzen(n);
        return;
      }
      samJednom = true;
      const koraci = koraciVon(s.id);
      if (!ukljucen(s.id) || !koraci.length) return aktivanSetzen(null);
      const korak = koraci[Math.min(s.k, koraci.length - 1)];
      let el = finde(korak.id);
      if (!el && korak.neobavezno && s.k + 1 < koraci.length && finde(koraci[s.k + 1].id)) return aktivanSetzen({ id: s.id, k: s.k + 1 });
      if (!el) return setRect(null);
      if (zuletzt !== korak.id) {
        zuletzt = korak.id;
        // 106-15: cijeli element na zaslonu (i zaglavlje, kad je korak u njemu); viši od zaslona – od vrha
        const visok = el.getBoundingClientRect().height > window.innerHeight * 0.6;
        if (korak.id === "hilfe") window.scrollTo({ top: 0, behavior: "smooth" });
        else el.scrollIntoView({ block: visok ? "start" : "center", behavior: "smooth" });
        if (s.k >= koraci.length - 1) zadnjiPokazan(s, korak.id === "hilfe");
        el = finde(korak.id) ?? el;
      }
      const r = el.getBoundingClientRect();
      setRect((alt) => (alt && alt.x === r.x && alt.y === r.y && alt.width === r.width && alt.height === r.height ? alt : r));
    };
    tick();
    const id = window.setInterval(tick, 400);
    window.addEventListener("resize", tick);
    window.addEventListener("scroll", tick, true);
    return () => {
      window.clearInterval(id);
      window.removeEventListener("resize", tick);
      window.removeEventListener("scroll", tick, true);
    };
  }, [s]);
  if (!s || !rect) return null;
  const koraci = koraciVon(s.id);
  const k = Math.min(s.k, koraci.length - 1);
  const korak = koraci[k];
  const zadnji = k === koraci.length - 1;
  // 106-15: brojač broji samo korake koji se stvarno pokazuju (neobavezan bez elementa se preskače)
  const brojani = koraci.filter((x, i) => i === k || !x.neobavezno || finde(x.id));
  const zavrsi = () => {
    oznaciVidjen(s.id);
    if (korak.id === "hilfe") hilfeJos = false;
    aktivanSetzen(null);
  };
  // „Preskoči“: čarobnjak je viđen, ali ❓ se ipak pokaže
  const preskoci = () => {
    oznaciVidjen(s.id);
    aktivanSetzen(mitHilfe() ? { id: s.id, k: koraci.length - 1 } : null);
  };
  const rand = 6;
  const unten = rect.top < window.innerHeight / 2; // oblačić ispod elementa u gornjoj polovici ekrana, inače iznad
  return createPortal(
    <div className="vodic" aria-live="polite">
      <div
        className="vodic-fokus"
        style={{ left: rect.left - rand, top: rect.top - rand, width: rect.width + 2 * rand, height: rect.height + 2 * rand }}
      />
      <div
        className="vodic-blase"
        role="note"
        style={unten ? { top: Math.min(rect.bottom + 14, window.innerHeight - 140) } : { bottom: Math.min(window.innerHeight - rect.top + 14, window.innerHeight - 140) }}
      >
        <p className="vodic-text">{t(korak.text, { n: D.regeln?.fragen_pro_tag ?? 6 })}</p>
        <div className="vodic-zeile">
          {brojani.length > 1 && <span className="leise klein">{t("vodic.schritt", { i: brojani.indexOf(korak) + 1, n: brojani.length })}</span>}
          {!zadnji && (
            <button type="button" className="link-knopf klein" onClick={preskoci}>
              {t("vodic.preskoci")}
            </button>
          )}
          <button type="button" className="knopf klein haupt" onClick={() => (zadnji ? zavrsi() : aktivanSetzen({ id: s.id, k: k + 1 }))}>
            {t(zadnji ? "vodic.fertig" : "vodic.dalje")}
          </button>
        </div>
      </div>
    </div>,
    document.body
  );
}
