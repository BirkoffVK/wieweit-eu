"use client";
import { useEffect, useId, useRef, useState } from "react";
// Sprint 12: karta AKTIVNE lige (lib/liga.ts, živa vrijednost – čita se pri iscrtavanju)
import { KARTE, type KarteDaten } from "@/lib/liga";
import type { Feld, KleinAufPfad, Netz, PfadPunkt } from "@/lib/typen";
import { linie, position, stationMap, stueck } from "@/lib/netz";

import { t } from "@/lib/texte";
// 23. 12. 2026: e = emoji vozila tog odgovora – na kraju dijela trase (mjesto gdje je vlak stao) znak vozila i naziv područja
export type Segment = { von: number; bis: number; farbe: string; e?: string };
// Test 24. 11. 2026: "dreieck" = kadar oko dnevnog trokuta (početna, mala karta 3 : 2)
export type Kamera = "folgt" | "ganz" | "dreieck";
export type Strecke = { pfad: PfadPunkt[]; segmente?: Segment[] };
// stanje polja na karti: osvojeno na Hin / Rück, moguće na trenutnoj trasi
export type FelderZustand = { hin?: Iterable<string>; moeglich?: Iterable<string>; frueher?: Iterable<string> };

type Props = {
  netz: Netz;
  felder?: Feld[];
  zustand?: FelderZustand;
  pfad: PfadPunkt[] | null; // trenutna trasa (položaj igrača, kamera)
  km?: number;
  strecken?: Strecke[]; // sve trase koje se crtaju (Hin, Rück); bez toga samo `pfad`
  segmente?: Segment[];
  klein?: KleinAufPfad[];
  kamera?: Kamera;
  dreieck?: PfadPunkt[][]; // ostali parovi dnevnog trokuta (svijetlo, ispod odabrane trase)
  vonIds?: string[];
  nachIds?: string[];
  // 23. 12. 2026 (Kresimir): kolodvori na kojima vlak staje (polazište, usputni gradovi, cilj) – točka i natpis; prolazni kolodvori
  // trase se ne prikazuju (trasa kroz njih ostaje). Bez popisa svi kolodvori trase kao dosad.
  halte?: string[];
  feldName?: (km: number) => string | undefined; // naziv kolodvora čije polje leži na km trase (mjesta zaustavljanja)
  gewaehlt?: { von: string; nach: string };
  ich?: string; // ikona vozila na položaju igrača (emoji); bez nje točka
  // Sprint 37-02: obris karte (npr. Freundesliga uvijek Njemačka); bez toga obris aktivne lige
  karte?: KarteDaten;
  // dopuna 37-02: boja polja (npr. statistika lige – boja člana koji je polje najčešće osvojio)
  feldFarben?: Record<string, string>;
  fuellen?: boolean; // ispuni okvir (izreže rubove) umjesto da cijela slika stane – za malu kartu iznad pitanja
  // 30. 12. 2026 (Kresimir; ukida skrivanje cilja iz Sprinta 60): tijekom vožnje cijela trasa dana blijedo siva sa svim svojim kolodvorima
  // i ciljem; prijeđeni dio (do km) preko nje u boji kao dosad
  restGrau?: boolean;
  // 69 (Kresimir 6. 12. 2026): blizak zum za „folgt“ – visina isječka u jedinicama karte, širina po stvarnom obliku okvira
  // (niska široka karta rezultata); vozilo, a kasnije logo partnera, mora se jasno vidjeti
  nah?: number;
  // 96-09 (Kresimir 17. 12. 2026): pan i zoom kad je karta „gotova“ (ne tijekom vožnje) – povlačenje (miš; na mobitelu vodoravno jednim prstom,
  // dva prsta pomak i zoom; okomito jednim prstom ostaje listanje stranice), kotačić, gumbi + / − / ⟲ početni pogled. Karta ostaje gdje ju je
  // igrač ostavio; `auto` (animirana karta, Replay): nakon 1 minute mirovanja vraća se početni kadar i animacija (onHand(false)).
  hand?: boolean;
  auto?: boolean;
  onHand?: (aktiv: boolean) => void;
};
const MIRUJE_MS = 60_000;

const SEITE = 3 / 4;

function rahmen(cx: number, cy: number, w: number, K: KarteDaten = KARTE) {
  const h = w / SEITE;
  const x = Math.max(0, Math.min(K.w - w, cx - w / 2));
  const y = Math.max(0, Math.min(K.h - h, cy - h / 2));
  return `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
}

// 25. 12. 2026 (Kresimir): isječak u obliku okvira u koji stane cijela ruta, na svim kartama jednako; rub u px ekrana (mjesto za natpise),
// da i kratka ruta ispuni okvir. Bez mjere (prerender) pretpostavljen okvir 360 × 270.
const RUB_X = 56, RUB_Y = 64; // px (gore i dolje leže pločica mjesta i gumbi)
const MIN_RASPON = 45; // jedinica karte – vrlo kratka ruta ne zumira do nečitkog obrisa
function routenRahmen(punkte: { x: number; y: number }[], px: { w: number; h: number } | null) {
  const W = px?.w ?? 360, H = px?.h ?? 270;
  const xs = punkte.map((p) => p.x), ys = punkte.map((p) => p.y);
  const x1 = Math.min(...xs), x2 = Math.max(...xs), y1 = Math.min(...ys), y2 = Math.max(...ys);
  // rub najviše četvrtina okvira (niske karte rezultata)
  const jeUPx = Math.max(Math.max(x2 - x1, MIN_RASPON) / (W - 2 * Math.min(RUB_X, W / 4)), Math.max(y2 - y1, MIN_RASPON) / (H - 2 * Math.min(RUB_Y, H / 4)));
  const w = W * jeUPx, h = H * jeUPx;
  return { x: (x1 + x2 - w) / 2, y: (y1 + y2 - h) / 2, w, h };
}

// Netzplan: tarifne zone (polja), cijela mreža, odabrane trase, pređeni dio obojen po vozilu, igrač.
export default function Karte({
  netz,
  felder = [],
  zustand = {},
  pfad,
  km = 0,
  strecken,
  segmente = [],
  klein = [],
  kamera = "ganz",
  dreieck = [],
  vonIds = [],
  nachIds = [],
  halte,
  feldName,
  gewaehlt,
  fuellen = false,
  ich,
  karte,
  feldFarben,
  restGrau = false,
  nah,
  hand = false,
  auto = false,
  onHand,
}: Props) {
  const K = karte ?? KARTE;
  const clipId = "de-" + useId().replace(/:/g, "");
  // oblik okvira za blizak zum `nah` (ResizeObserver); kadar cijele rute i „Kamera prati“ koriste px
  const svgRef = useRef<SVGSVGElement>(null);
  const [seite, setSeite] = useState(3 / 2);
  // 72-02: veličina karte na ekranu u px – natpisi kolodvora imaju stalnu veličinu na ekranu, ne ovise o zumu
  const [px, setPx] = useState<{ w: number; h: number } | null>(null);
  useEffect(() => {
    const el = svgRef.current;
    if (!el || typeof ResizeObserver === "undefined") return;
    const ro = new ResizeObserver(([e]) => {
      const { width, height } = e.contentRect;
      if (!(width > 0 && height > 0)) return;
      setPx((alt) => (alt && Math.abs(alt.w - width) < 1 && Math.abs(alt.h - height) < 1 ? alt : { w: width, h: height }));
      if (kamera === "folgt" && nah) setSeite((alt) => (Math.abs(alt - width / height) > 0.02 ? width / height : alt));
    });
    ro.observe(el);
    return () => ro.disconnect();
  }, [kamera, nah]);
  const st = stationMap(netz);
  // 25. 12. 2026 (Kresimir): kadar uvijek prema CIJELOJ ruti dana (i dok je ostatak trase siv)
  const kadarPunkte = [...dreieck.flat(), ...(strecken ?? []).flatMap((l) => l.pfad), ...(pfad ?? []), ...[...vonIds, ...nachIds].map((id) => stationMap(netz)[id]).filter(Boolean)];
  const kadar = kadarPunkte.length ? routenRahmen(kadarPunkte, px) : null;
  // tijekom vožnje u boji samo prijeđeni dio (do položaja vlaka), ostatak crta .k-rest
  const schnitt = (p: PfadPunkt[]): PfadPunkt[] => {
    if (!restGrau || !p.length) return p;
    const vor = p.filter((q) => q.km <= km + 0.01);
    return [...vor, { ...vor[vor.length - 1], ...position(p, km), id: "", km }];
  };
  const linien: Strecke[] = (strecken ?? (pfad ? [{ pfad, segmente }] : [])).map((l) => ({ ...l, pfad: schnitt(l.pfad) }));
  dreieck = dreieck.map(schnitt);
  const pos = pfad ? position(pfad, km) : null;
  const naPfadu = new Set(linien.flatMap((l) => l.pfad.map((p) => p.id)));
  const zoom = kamera === "folgt" && pos;
  let s = zoom ? 0.6 : 1;
  const hin = new Set(zustand.hin ?? []);
  const moeglich = new Set(zustand.moeglich ?? []);
  const frueher = new Set(zustand.frueher ?? []);

  let viewBox: string;
  if (zoom && pos && nah) {
    // 69: isječak istog oblika kao okvir, visine `nah` – pravi blizak zum (vozilo veće)
    const h = nah, w = nah * seite;
    const x = Math.max(0, Math.min(K.w - w, pos.x - w / 2));
    const y = Math.max(0, Math.min(K.h - h, pos.y - h / 2));
    viewBox = `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
    s = 0.75;
  } else if (zoom && pos && kadar) {
    // 25. 12. 2026: „Kamera prati“ = pola kadra cijele rute oko vlaka (prije stalno 250 jedinica na svim kartama)
    const w = kadar.w / 2, h = kadar.h / 2;
    const x = Math.max(0, Math.min(K.w - w, pos.x - w / 2));
    const y = Math.max(0, Math.min(K.h - h, pos.y - h / 2));
    viewBox = `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
  } else if (kamera === "dreieck" && kadar) {
    const { x, y, w, h } = kadar;
    viewBox = `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
    // Sprint 102-04: debljina po širini karte (prije po rasponu svih kolodvora – mreža se više ne crta, raspon je isti kao karta)
    s = Math.max(0.6, Math.min(1, w / (K.w + 90)));
  } else if (!netz.orte.length) {
    // 102-04: „cijela karta“ bez mreže (statistika, liga) – okvir cijele karte
    viewBox = rahmen(K.w / 2, K.h / 2, Math.max(K.w, K.h * SEITE), K);
  } else {
    const xs = netz.orte.map((o) => o.x), ys = netz.orte.map((o) => o.y);
    const minX = Math.min(...xs) - 20, maxX = Math.max(...xs) + 70, minY = Math.min(...ys) - 25, maxY = Math.max(...ys) + 25;
    viewBox = rahmen((minX + maxX) / 2, (minY + maxY) / 2, Math.max(maxX - minX, (maxY - minY) * SEITE), K);
  }

  // ---------- 96-09: pan i zoom ----------
  const [rucno, setRucno] = useState<number[] | null>(null);
  if (hand && rucno) viewBox = rucno.map((n) => n.toFixed(1)).join(" ");
  const vbRef = useRef(viewBox);
  vbRef.current = viewBox;
  const mirujeRef = useRef<number | undefined>(undefined);
  const onHandRef = useRef(onHand);
  onHandRef.current = onHand;
  useEffect(() => () => window.clearTimeout(mirujeRef.current), []);
  const natrag = () => {
    window.clearTimeout(mirujeRef.current);
    setRucno(null);
    onHandRef.current?.(false);
  };
  const dirnuto = () => {
    onHandRef.current?.(true);
    window.clearTimeout(mirujeRef.current);
    if (auto) mirujeRef.current = window.setTimeout(natrag, MIRUJE_MS);
  };
  // jedinica karte po px i pomak slike u okviru (meet: cijela slika stane, slice: izrezana)
  const mjera = () => {
    const r = svgRef.current!.getBoundingClientRect();
    const [x, y, w, h] = vbRef.current.split(" ").map(Number);
    const k = fuellen ? Math.min(w / r.width, h / r.height) : Math.max(w / r.width, h / r.height);
    return { r, x, y, w, h, k, ox: (r.width - w / k) / 2, oy: (r.height - h / k) / 2 };
  };
  // zoom za faktor f (< 1 = bliže) oko točke okvira (px, py) i pomak (dx, dy) u px – jedan korak
  const pomak = (f: number, px: number | null, py: number | null, dx = 0, dy = 0) => {
    const m = mjera();
    const tx = px ?? m.r.width / 2;
    const ty = py ?? m.r.height / 2;
    const ux = m.x + (tx - m.ox) * m.k;
    const uy = m.y + (ty - m.oy) * m.k;
    const w = Math.min(K.w * 1.4, Math.max(60, m.w * f));
    const g = w / m.w;
    setRucno([ux - (tx - m.ox) * m.k * g - dx * m.k * g, uy - (ty - m.oy) * m.k * g - dy * m.k * g, w, m.h * g]);
    dirnuto();
  };
  const prsti = useRef(new Map<number, [number, number]>());
  const dolje = (e: React.PointerEvent<SVGSVGElement>) => {
    e.currentTarget.setPointerCapture(e.pointerId);
    prsti.current.set(e.pointerId, [e.clientX, e.clientY]);
  };
  const vuci = (e: React.PointerEvent<SVGSVGElement>) => {
    const m = prsti.current;
    const staro = m.get(e.pointerId);
    if (!staro) return;
    const novo: [number, number] = [e.clientX, e.clientY];
    const r = svgRef.current!.getBoundingClientRect();
    if (m.size === 1) pomak(1, null, null, novo[0] - staro[0], novo[1] - staro[1]);
    else if (m.size === 2) {
      const drugi = [...m.entries()].find(([id]) => id !== e.pointerId)![1];
      const d0 = Math.hypot(staro[0] - drugi[0], staro[1] - drugi[1]);
      const d1 = Math.hypot(novo[0] - drugi[0], novo[1] - drugi[1]);
      const sx = (novo[0] + drugi[0]) / 2 - r.left;
      const sy = (novo[1] + drugi[1]) / 2 - r.top;
      if (d0 > 0 && d1 > 0) pomak(d0 / d1, sx, sy, (novo[0] - staro[0]) / 2, (novo[1] - staro[1]) / 2);
    }
    m.set(e.pointerId, novo);
  };
  const gore = (e: React.PointerEvent<SVGSVGElement>) => prsti.current.delete(e.pointerId);
  const pomakRef = useRef(pomak);
  pomakRef.current = pomak;
  useEffect(() => {
    const el = svgRef.current;
    if (!el || !hand) return;
    const h = (e: WheelEvent) => {
      e.preventDefault();
      const r = el.getBoundingClientRect();
      pomakRef.current(Math.exp(e.deltaY * 0.0015), e.clientX - r.left, e.clientY - r.top);
    };
    el.addEventListener("wheel", h, { passive: false });
    return () => el.removeEventListener("wheel", h);
  }, [hand]);


  const erreicht = (id: string) => {
    if (hin.has(id)) return true;
    const p = pfad?.find((q) => q.id === id);
    return !!p && p.km <= km + 0.01;
  };
  // 2. 12. 2026 (Kresimir): kod bliskog zuma (kamera „folgt“) natpisi manji nego točke i crte – inače su ogromni i odrezani
  const ls = zoom ? 0.42 : s;
  const trasaIds = new Set([...(pfad ?? []), ...(strecken ?? []).flatMap((l) => l.pfad)].map((p) => p.id)); // cijela trasa, i dio koji još nije prijeđen
  const beschriften = new Set<string>([...vonIds, ...nachIds, ...naPfadu, ...(restGrau ? trasaIds : [])]);
  const links = (o: { x: number; y: number; id: string }) =>
    netz.orte.some((q) => q.id !== o.id && beschriften.has(q.id) && q.x > o.x && q.x - o.x < 90 && Math.abs(q.y - o.y) < 15);
  // 72-02: jedinica karte po px ekrana (preserveAspectRatio meet = manje mjerilo, slice = veće); bez mjere (prerender) stari izračun
  const [, , vbW, vbH] = viewBox.split(" ").map(Number);
  const proPx = px ? 1 / (fuellen ? Math.max(px.w / vbW, px.h / vbH) : Math.min(px.w / vbW, px.h / vbH)) : null;
  // 89 (Kresimir 12. 12. 2026: „u zoomu još debele linije“): linije u zoomu tanje od ostalog (krugovi i natpisi ostaju)
  // 96-13d (Kresimir 17. 12. 2026: „linije na karti su predebele … opet se pojavilo“): na velikim kartama (KO, IR) i u ručnom zoomu ista
  // širina u jedinicama karte je na ekranu deblja – najviše 0,8 px ekrana po jedinici (trasa ≤ 4 px, segment ≤ 4,4 px, kolosijek ≤ 2,4 px)
  const lw = Math.min(zoom ? s * 0.6 : s, proPx != null ? 0.8 * proPx : Infinity);
  // 23. 12. 2026 (Kresimir: „veličina točke prilagođena zoomu – karte uredne bez obzira na zoom“): točke u px ekrana (kao natpisi),
  // ne u jedinicama karte; bez mjere (prerender) stari izračun
  const haltSet = new Set(halte ?? [...naPfadu]);
  const istHalt = (id: string) => haltSet.has(id) || vonIds.includes(id) || nachIds.includes(id);
  const radius = (o: { id: string }) => {
    const gew = gewaehlt && (gewaehlt.von === o.id || gewaehlt.nach === o.id);
    const r = gew ? 9 : vonIds.includes(o.id) || nachIds.includes(o.id) ? 7.5 : naPfadu.has(o.id) || (restGrau && trasaIds.has(o.id)) ? 5 : 3.4; // 23. 12.: svi kolodvori trase jednako (prijeđeni puni, budući prazni)
    return proPx != null ? r * proPx : r * s;
  };
  // vozilo i točke manjih mjesta također u px ekrana (69: kod bliskog zuma „nah“ vozilo veće)
  const vozR = (ich ? (zoom && nah ? 22 : 15) : 11) * (proPx ?? s);
  // 23. 12. 2026 (Kresimir: „prolazni kolodvori se ne prikazuju“): od kolodvora trase samo oni na kojima vlak staje – trasa kroz ostale ostaje
  // 30. 12. 2026: tijekom vožnje (restGrau) svi kolodvori trase; natpis prolaznih samo kad ima mjesta
  const orteSichtbar = netz.orte.filter((o) => restGrau || !(trasaIds.has(o.id) || naPfadu.has(o.id)) || istHalt(o.id));
  const rub = (o: { id: string }, jak: boolean) => (proPx != null ? (jak ? 2 : 1.2) * proPx : (jak ? 3 : 1.5) * s);
  // 72-02: natpisi koji bi se preklopili se ne crtaju – redom važnosti: Von/Nach/odabrano, prijeđeni kolodvori, ostali na trasi, mala mjesta
  // 73-06: natpis ostaje unutar vidljivog dijela karte (na rubu ide na unutarnju stranu točke), ne leži na kružićima drugih
  // kolodvora ni na vozilu; uz lijevo / desno i iznad / ispod točke; kolodvori trase dobivaju natpis i kad ništa nije slobodno
  type Platz = { x: number; y: number; anker: "start" | "end" | "middle"; fs: number; sw: number };
  const plaetze = new Map<string, Platz>();
  // 23. 12. 2026 (Kresimir): mjesto gdje je vlak stao nakon svakog pitanja (kraj dijela trase u boji) – znak vozila tog odgovora i naziv
  // kolodvora čijem polju to mjesto pripada (isti naziv zaredom samo jednom); na trenutnom položaju stoji samo vozilo igrača
  const stopR = 9 * (proPx ?? s);
  const stops: { x: number; y: number; e?: string; farbe: string; name?: string; hier: boolean; key: string }[] = [];
  {
    let vorName: string | undefined;
    linien.forEach((l, li) =>
      (l.segmente ?? []).forEach((sg, si) => {
        const p = position(l.pfad, sg.bis);
        const hier = !!pos && Math.hypot(p.x - pos.x, p.y - pos.y) < 1e-6;
        const name = feldName?.(sg.bis);
        stops.push({ ...p, e: sg.e, farbe: sg.farbe, name: name !== vorName ? name : undefined, hier, key: `${li}-${si}` });
        vorName = name;
      })
    );
  }
  const stopPlaetze = new Map<string, Platz>();
  const kleinPlaetze = new Map<string, Platz>();
  {
    type Box = { x1: number; y1: number; x2: number; y2: number };
    const boxen: Box[] = [];
    const sperren: Box[] = []; // kružići kolodvora
    const [vbX, vbY] = viewBox.split(" ").map(Number);
    // vidljivi dio u jedinicama karte (meet pokazuje više od viewBoxa, slice manje)
    const sicht = px && proPx != null ? { w: px.w * proPx, h: px.h * proPx } : null;
    const rand = proPx != null ? 4 * proPx : 0;
    const vis = sicht
      ? { x1: vbX + (vbW - sicht.w) / 2 + rand, y1: vbY + (vbH - sicht.h) / 2 + rand, x2: vbX + (vbW + sicht.w) / 2 - rand, y2: vbY + (vbH + sicht.h) / 2 - rand }
      : null;
    const ueber = (b: Box, c: Box) => b.x1 < c.x2 && b.x2 > c.x1 && b.y1 < c.y2 && b.y2 > c.y1;
    const innen = (b: Box) => !vis || (b.x1 >= vis.x1 && b.x2 <= vis.x2 && b.y1 >= vis.y1 && b.y2 <= vis.y2);
    if (proPx != null) {
      for (const o of orteSichtbar) {
        const r = radius(o);
        sperren.push({ x1: o.x - r, y1: o.y - r, x2: o.x + r, y2: o.y + r });
      }
      for (const t of stops) if (!t.hier && t.e) sperren.push({ x1: t.x - stopR, y1: t.y - stopR, x2: t.x + stopR, y2: t.y + stopR });
      if (pos) {
        const r = vozR;
        boxen.push({ x1: pos.x - r, y1: pos.y - r, x2: pos.x + r, y2: pos.y + r }); // vozilo: kao natpis – nikad ispod njega
      }
    }
    const setzen = (x: number, y: number, r: number, text: string, fs: number, linksZuerst: boolean, muss = false): Platz | null => {
      const breite = text.length * fs * 0.6, abst = r + fs * 0.32;
      const seiten: ("l" | "r" | "o" | "u")[] = linksZuerst ? ["l", "r", "o", "u"] : ["r", "l", "o", "u"];
      const kandidat = (sd: "l" | "r" | "o" | "u") => {
        if (sd === "l" || sd === "r") {
          const x0 = sd === "l" ? x - abst - breite : x + abst;
          return { b: { x1: x0, y1: y - fs * 0.62, x2: x0 + breite, y2: y + fs * 0.42 }, p: { x: sd === "l" ? x - abst : x + abst, y: y + fs * 0.32, anker: (sd === "l" ? "end" : "start") as Platz["anker"] } };
        }
        const yb = sd === "o" ? y - r - fs * 0.25 : y + r + fs * 0.95; // osnovna linija teksta
        return { b: { x1: x - breite / 2, y1: yb - fs * 0.8, x2: x + breite / 2, y2: yb + fs * 0.2 }, p: { x, y: yb, anker: "middle" as const } };
      };
      const nehmen = (k: ReturnType<typeof kandidat>): Platz => {
        boxen.push(k.b);
        return { ...k.p, fs, sw: fs / 4 };
      };
      if (proPx == null) return nehmen(kandidat(seiten[0]));
      // 1. slobodno od natpisa, kružića i vozila; 2. slobodno od natpisa; 3. (kolodvor trase) bilo gdje unutar karte
      for (const pruefen of [(b: Box) => !boxen.some((c) => ueber(b, c)) && !sperren.some((c) => ueber(b, c)), (b: Box) => !boxen.some((c) => ueber(b, c))])
        for (const sd of seiten) {
          const k = kandidat(sd);
          if (innen(k.b) && pruefen(k.b)) return nehmen(k);
        }
      // 106-12 B: važan natpis malo dalje od točke, zatim i preko ruba – ali nikad preko drugog natpisa (prije se crtao svejedno)
      if (muss) {
        for (const dalje of [1.2, 2.4])
          for (const sd of ["o", "u"] as const) {
            const k = kandidat(sd);
            const d = (sd === "o" ? -1 : 1) * dalje * fs;
            const w = { b: { ...k.b, y1: k.b.y1 + d, y2: k.b.y2 + d }, p: { ...k.p, y: k.p.y + d } };
            if (innen(w.b) && !boxen.some((c) => ueber(w.b, c))) return nehmen(w);
          }
        const k = seiten.map(kandidat).find((k) => !boxen.some((c) => ueber(k.b, c)));
        if (k) return nehmen(k);
      }
      return null;
    };
    // 23. 12. 2026: kolodvori na kojima vlak staje prije prolaznih; prolazni samo kad ima mjesta (muss = false)
    const prio = (o: { id: string }) =>
      gewaehlt && (gewaehlt.von === o.id || gewaehlt.nach === o.id) ? 0 : vonIds.includes(o.id) || nachIds.includes(o.id) ? 1 : istHalt(o.id) ? (erreicht(o.id) ? 2 : 3) : erreicht(o.id) ? 4 : 5;
    const orte = orteSichtbar.filter((o) => beschriften.has(o.id)).sort((a, b) => prio(a) - prio(b));
    for (const o of orte) {
      const gew = prio(o) === 0;
      const fs = proPx != null ? (gew ? 15 : 12.5) * proPx : (gew ? 19 : 16) * ls;
      const hier = !!pos && Math.hypot(pos.x - o.x, pos.y - o.y) < vozR; // vozilo na kolodvoru: naziv pored vozila, ne ispod njega
      const p = setzen(o.x, o.y, hier ? vozR : radius(o), o.name, fs, links(o), prio(o) <= 3);
      if (p) plaetze.set(o.id, p);
    }
    // trenutno mjesto vlaka prvo; naziv koji već stoji uz kolodvor se ne ponavlja
    const napisani = new Set(orte.filter((o) => plaetze.has(o.id)).map((o) => o.name));
    for (const t of [...stops].sort((a, b) => Number(b.hier) - Number(a.hier))) {
      if (!t.name || napisani.has(t.name)) continue;
      napisani.add(t.name);
      const p = setzen(t.x, t.y, t.hier ? vozR : stopR, t.name, proPx != null ? 12.5 * proPx : 16 * ls, false, true);
      if (p) stopPlaetze.set(t.key, p);
    }
    if (zoom)
      for (const k of klein) {
        if (netz.orte.some((o) => Math.hypot(o.x - k.x, o.y - k.y) < 16)) continue;
        const fs = proPx != null ? 11 * proPx : 9.5;
        const p = setzen(k.x, k.y, 2.4, k.n, fs, false);
        if (p) kleinPlaetze.set(k.n + k.km, p);
      }
  }
  // 25. 12. 2026: jak zum (kratka ruta) – granice zemalja najviše 1,2 px ekrana; inače debljina iz CSS-a
  const granica = proPx != null && proPx < 1 ? { strokeWidth: 1.2 * proPx } : undefined;
  // obrub mogućih polja crta se zadnji, da ga susjedi ne prekriju
  const rang = (id: string) => (moeglich.has(id) && !hin.has(id) ? 2 : hin.has(id) ? 1 : 0);

  return (
    <>
    <svg
      ref={svgRef}
      className="karte"
      viewBox={viewBox}
      preserveAspectRatio={fuellen ? "xMidYMid slice" : "xMidYMid meet"}
      role="img"
      aria-label={t("karte.netzplan")}
      style={hand ? { touchAction: "pan-y", cursor: "grab" } : undefined}
      onPointerDown={hand ? dolje : undefined}
      onPointerMove={hand ? vuci : undefined}
      onPointerUp={hand ? gore : undefined}
      onPointerCancel={hand ? gore : undefined}
    >
      <defs>
        <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="4" result="b" />
          <feMerge>
            <feMergeNode in="b" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
        <clipPath id={clipId}>
          {K.laender.map((l) => (
            <path key={l.name} d={l.d} />
          ))}
        </clipPath>
      </defs>
      <rect x="0" y="0" width={K.w} height={K.h} className="k-meer" />
      {K.nachbarn.map((n) => (
        <path key={n.name} d={n.d} className="k-nachbar" style={granica} />
      ))}
      {K.laender.map((l) => (
        <path key={l.name} d={l.d} className="k-land" style={granica} />
      ))}
      {felder.length > 0 && (
        <g clipPath={`url(#${clipId})`}>
          {[...felder].sort((a, b) => rang(a.id) - rang(b.id)).map((f) => {
            const cls = [
              "k-feld",
              `z${f.f % 5}`,
              hin.has(f.id) ? "hin" : frueher.has(f.id) ? "frueher" : "",
              moeglich.has(f.id) && !hin.has(f.id) ? "moeglich" : "",
            ].join(" ");
            const farbe = feldFarben?.[f.id];
            const rubPolja = Math.min(1.6 * s, 1.8 * (proPx ?? Infinity)); // 25. 12.: kod kratkih ruta (jak zum) obrub ostaje tanak
            return <path key={f.id} d={f.d} className={cls} style={farbe ? { strokeWidth: rubPolja, fill: farbe, fillOpacity: 0.8 } : { strokeWidth: rubPolja }} />;
          })}
        </g>
      )}
      {K.seen.map((x) => (
        <path key={x.name} d={x.d} className="k-see" />
      ))}
      {restGrau && pfad && <path d={linie(pfad)} className="k-rest" style={{ strokeWidth: 5 * lw }} />}
      {!restGrau && netz.kanten.map(([a, b]) => (
        <line key={a + b} x1={st[a].x} y1={st[a].y} x2={st[b].x} y2={st[b].y} className="k-gleis" style={{ strokeWidth: 3 * lw }} />
      ))}
      {dreieck.map((p, k) => (
        <path key={"d" + k} d={linie(p)} className="k-dreieck" style={{ strokeWidth: 5 * lw }} />
      ))}
      {linien.map((l, k) => (
        <path key={"r" + k} d={linie(l.pfad)} className="k-route" style={{ strokeWidth: 5 * lw }} />
      ))}
      {linien.map((l, k) =>
        (l.segmente ?? []).map((g, i) => (
          <path
            key={k + "-" + i}
            d={stueck(l.pfad, g.von, g.bis)}
            className="k-seg"
            style={{ stroke: g.farbe, strokeWidth: 5.5 * lw }}
          />
        ))
      )}
      {zoom &&
        klein.map((k) => (
          <g key={k.n + k.km} className="k-klein">
            <circle cx={k.x} cy={k.y} r={2.4 * (proPx ?? 1)} />
            {(() => {
              const p = kleinPlaetze.get(k.n + k.km);
              return p ? (
                <text x={p.x} y={p.y} textAnchor={p.anker} style={{ fontSize: p.fs, strokeWidth: p.sw }}>
                  {k.n}
                </text>
              ) : null;
            })()}
          </g>
        ))}
      {orteSichtbar.map((o) => {
        const auf = naPfadu.has(o.id);
        const istVon = vonIds.includes(o.id), istNach = nachIds.includes(o.id);
        const gew = gewaehlt && (gewaehlt.von === o.id || gewaehlt.nach === o.id);
        const cls = ["k-st", auf ? "auf" : "", auf && erreicht(o.id) ? "erreicht" : "", restGrau && !auf ? "rest" : "", istVon ? "von" : "", istNach ? "nach" : "", gew ? "gew" : ""].join(" ");
        const r = radius(o);
        const p = plaetze.get(o.id);
        return (
          <g key={o.id} className={cls}>
            <circle cx={o.x} cy={o.y} r={r} style={{ strokeWidth: rub(o, auf || istVon || istNach) }} />
            {p && (
              <text x={p.x} y={p.y} textAnchor={p.anker} style={{ fontSize: p.fs, strokeWidth: p.sw }}>
                {o.name}
              </text>
            )}
          </g>
        );
      })}
      {stops.map((t) => (
        <g key={"h" + t.key}>
          {!t.hier && t.e && (
            <g className="k-halt">
              <circle cx={t.x} cy={t.y} r={stopR} style={{ stroke: t.farbe, strokeWidth: 2 * (proPx ?? s) }} />
              <text x={t.x} y={t.y} textAnchor="middle" dominantBaseline="central" style={{ fontSize: stopR * 1.15 }}>
                {t.e}
              </text>
            </g>
          )}
          {stopPlaetze.has(t.key) && (
            <g className="k-st">
              <text x={stopPlaetze.get(t.key)!.x} y={stopPlaetze.get(t.key)!.y} textAnchor={stopPlaetze.get(t.key)!.anker} style={{ fontSize: stopPlaetze.get(t.key)!.fs, strokeWidth: stopPlaetze.get(t.key)!.sw }}>
                {t.name}
              </text>
            </g>
          )}
        </g>
      ))}
      {pos && !ich && <circle cx={pos.x} cy={pos.y} r={vozR} className="k-ich" filter="url(#glow)" style={{ strokeWidth: 3 * (proPx ?? s) }} />}
      {pos && ich && (
        <g className="k-fahrzeug">
          <circle cx={pos.x} cy={pos.y} r={vozR} className="k-ich" filter="url(#glow)" style={{ strokeWidth: 3 * (proPx ?? s) }} />
          <text x={pos.x} y={pos.y} textAnchor="middle" dominantBaseline="central" style={{ fontSize: vozR * 1.13 }}>
            {ich}
          </text>
        </g>
      )}
    </svg>
    {hand && (
      <div className="k-zoom">
        <button type="button" aria-label={t("lernen.karta_plus")} onClick={() => pomak(1 / 1.5, null, null)}>
          +
        </button>
        <button type="button" aria-label={t("lernen.karta_minus")} onClick={() => pomak(1.5, null, null)}>
          −
        </button>
        {rucno && (
          <button type="button" aria-label={t("karte.pogled_reset")} onClick={natrag}>
            ⟲
          </button>
        )}
      </div>
    )}
    </>
  );
}
