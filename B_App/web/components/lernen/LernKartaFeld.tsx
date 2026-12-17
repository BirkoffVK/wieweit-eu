"use client";
// Sprint 94-05 (Kresimir 16. 12. 2026): karta Lernena u igri – objavljena karta jezika koji se uči (lern_karta_lesen), umjesto karte Njemačke
// s gradovima. Napredak: osvojene stanice (sve riječi savladane; Brojevi: zahlFertig) i prijeđeni dio linija u boji, ostalo blijedo;
// ime samo osvojene i sljedeće stanice (aktualna).
// 96-04 / 96-05 (Kresimir 17. 12. 2026): vlak 🚆 stoji na stanici koja se uči; pan i zoom (povlačenje / dva prsta, miš / kotačić, gumbi
// + / − / 🚆 moja stanica). Početni kadar: oko stanice na redu; u izborniku cijela mreža. Okvir fiksne visine (CSS .lern-karta-okvir).
import { useEffect, useMemo, useRef, useState } from "react";
import { BROJEVI, type LernKartaDaten, type Tocka } from "@/lib/lernKarta";
import { aktuelleStation, type LernDaten, type LernStand } from "@/lib/lernen";
import { t } from "@/lib/texte";
import { ZAHLEN_LINIE, ZAHLEN_STATIONEN } from "@/lib/zahlen";
import { LernKartaSvg, type KartaStanica } from "./LernKartaSvg";
import { istFertig, zahlFertig } from "./konstanten";

export type LernKartaIgra = { daten: LernKartaDaten; stanice: Record<string, [number, number, string | null]> };

const S_BLIZU = 1.1; // jedinica karte po pikselu oko stanice na redu (natpisi čitljivi i na mobitelu)
const S_MIN = 0.35; // najveće povećanje
type Pogled = { cx: number; cy: number; s: number }; // središte (jedinice karte) i jedinica po pikselu

export function LernKartaFeld({
  karta,
  daten,
  stand,
  linie,
  cijela = false,
  oznaka,
}: {
  karta: LernKartaIgra;
  daten: LernDaten;
  stand: LernStand;
  linie: string;
  /** izbornik linija: početni kadar cijela mreža */
  cijela?: boolean;
  oznaka?: string;
}) {
  const stanice = useMemo(
    () =>
      Object.fromEntries(
        Object.entries(karta.stanice).map(([id, [x, y, ime]]): [string, KartaStanica] => [
          id,
          { x: Number(x), y: Number(y), linie: id.startsWith(`${ZAHLEN_LINIE}-`) ? BROJEVI : id.split("-")[0], ime },
        ])
      ),
    [karta]
  );
  const osvojeno = useMemo(() => new Set(Object.keys(stanice).filter((id) => istFertig(daten, stand, id))), [stanice, daten, stand]);
  const aktualna =
    linie === ZAHLEN_LINIE
      ? (ZAHLEN_STATIONEN.find((s) => !zahlFertig(stand, s.id))?.id ?? null)
      : (aktuelleStation(daten, stand, linie)?.id ?? null);
  const zug: Tocka | null = aktualna && stanice[aktualna] ? [stanice[aktualna].x, stanice[aktualna].y] : null;

  // ---------- pan i zoom ----------
  const okvir = useRef<HTMLDivElement>(null);
  const [px, setPx] = useState<[number, number] | null>(null); // veličina okvira u pikselima
  useEffect(() => {
    const el = okvir.current;
    if (!el) return;
    const ro = new ResizeObserver(() => setPx([el.clientWidth, el.clientHeight]));
    ro.observe(el);
    setPx([el.clientWidth, el.clientHeight]);
    return () => ro.disconnect();
  }, []);
  const sMax = px ? Math.max(karta.daten.w / px[0], karta.daten.h / px[1]) * 1.05 : 4;
  const sredina: Pogled = { cx: karta.daten.w / 2, cy: karta.daten.h / 2, s: sMax };
  const naStanici = (): Pogled => (zug ? { cx: zug[0], cy: zug[1], s: Math.min(S_BLIZU, sMax) } : sredina);
  const [pogled, setPogled] = useState<Pogled | null>(null);
  // početni kadar kad je okvir izmjeren i pri promjeni linije / izbornika
  const kljuc = `${cijela ? "*" : linie}|${px ? "1" : "0"}`;
  const zadnjiKljuc = useRef("");
  useEffect(() => {
    if (!px || zadnjiKljuc.current === kljuc) return;
    zadnjiKljuc.current = kljuc;
    setPogled(cijela ? sredina : naStanici());
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [kljuc]);
  const ogranici = (p: Pogled): Pogled => {
    const s = Math.min(sMax, Math.max(S_MIN, p.s));
    return { s, cx: Math.min(karta.daten.w, Math.max(0, p.cx)), cy: Math.min(karta.daten.h, Math.max(0, p.cy)) };
  };
  // zoom oko točke okvira (piksel ox, oy) za faktor f (< 1 = bliže)
  const zoom = (f: number, ox?: number, oy?: number) =>
    setPogled((p) => {
      if (!p || !px) return p;
      const x = ox ?? px[0] / 2;
      const y = oy ?? px[1] / 2;
      const ux = p.cx + (x - px[0] / 2) * p.s; // točka karte ispod pokazivača ostaje na mjestu
      const uy = p.cy + (y - px[1] / 2) * p.s;
      const s = Math.min(sMax, Math.max(S_MIN, p.s * f));
      return ogranici({ s, cx: ux - (x - px[0] / 2) * s, cy: uy - (y - px[1] / 2) * s });
    });
  // kotačić (ne pasivno – stranica se ne smije pomicati dok se zumira)
  useEffect(() => {
    const el = okvir.current;
    if (!el) return;
    const h = (e: WheelEvent) => {
      e.preventDefault();
      const r = el.getBoundingClientRect();
      zoom(Math.exp(e.deltaY * 0.0015), e.clientX - r.left, e.clientY - r.top);
    };
    el.addEventListener("wheel", h, { passive: false });
    return () => el.removeEventListener("wheel", h);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [px, sMax]);
  // povlačenje (jedan pokazivač) i dva prsta (zoom)
  const prsti = useRef(new Map<number, [number, number]>());
  const dolje = (e: React.PointerEvent) => {
    if ((e.target as HTMLElement).closest("button")) return;
    e.currentTarget.setPointerCapture(e.pointerId);
    prsti.current.set(e.pointerId, [e.clientX, e.clientY]);
  };
  const pomak = (e: React.PointerEvent) => {
    const m = prsti.current;
    const staro = m.get(e.pointerId);
    if (!staro) return;
    const novo: [number, number] = [e.clientX, e.clientY];
    if (m.size === 1) {
      setPogled((p) => (p ? ogranici({ ...p, cx: p.cx - (novo[0] - staro[0]) * p.s, cy: p.cy - (novo[1] - staro[1]) * p.s }) : p));
    } else if (m.size === 2) {
      const drugi = [...m.entries()].find(([id]) => id !== e.pointerId)![1];
      const d0 = Math.hypot(staro[0] - drugi[0], staro[1] - drugi[1]);
      const d1 = Math.hypot(novo[0] - drugi[0], novo[1] - drugi[1]);
      const r = okvir.current!.getBoundingClientRect();
      if (d0 > 0 && d1 > 0) zoom(d0 / d1, (novo[0] + drugi[0]) / 2 - r.left, (novo[1] + drugi[1]) / 2 - r.top);
    }
    m.set(e.pointerId, novo);
  };
  const gore = (e: React.PointerEvent) => prsti.current.delete(e.pointerId);

  const p = pogled && px ? pogled : null;
  const viewBox: [number, number, number, number] | undefined = p && px ? [p.cx - (px[0] / 2) * p.s, p.cy - (px[1] / 2) * p.s, px[0] * p.s, px[1] * p.s] : undefined;
  return (
    <div ref={okvir} className="lern-karta-okvir" onPointerDown={dolje} onPointerMove={pomak} onPointerUp={gore} onPointerCancel={gore}>
      {viewBox && (
        <LernKartaSvg daten={karta.daten} stanice={stanice} osvojeno={osvojeno} aktualna={aktualna} imena="napredak" viewBox={viewBox} oznaka={oznaka} zug={zug} ausfuellen />
      )}
      <div className="lern-karta-knopfe">
        <button type="button" className="knopf-pille" aria-label={t("lernen.karta_plus")} onClick={() => zoom(1 / 1.5)}>
          +
        </button>
        <button type="button" className="knopf-pille" aria-label={t("lernen.karta_minus")} onClick={() => zoom(1.5)}>
          −
        </button>
        <button type="button" className="knopf-pille" aria-label={t("lernen.karta_moja")} onClick={() => setPogled(naStanici())}>
          🚆
        </button>
      </div>
    </div>
  );
}
