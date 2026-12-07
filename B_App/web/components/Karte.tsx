"use client";
import { useEffect, useId, useRef, useState } from "react";
// Sprint 12: karta AKTIVNE lige (lib/liga.ts, živa vrijednost – čita se pri iscrtavanju)
import { KARTE, type KarteDaten } from "@/lib/liga";
import type { Feld, KleinAufPfad, Netz, PfadPunkt } from "@/lib/typen";
import { linie, position, stationMap, stueck } from "@/lib/netz";

import { t } from "@/lib/texte";
export type Segment = { von: number; bis: number; farbe: string };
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
  gewaehlt?: { von: string; nach: string };
  ich?: string; // ikona vozila na položaju igrača (emoji); bez nje točka
  // Sprint 37-02: obris karte (npr. Freundesliga uvijek Njemačka); bez toga obris aktivne lige
  karte?: KarteDaten;
  // dopuna 37-02: boja polja (npr. statistika lige – boja člana koji je polje najčešće osvojio)
  feldFarben?: Record<string, string>;
  fuellen?: boolean; // ispuni okvir (izreže rubove) umjesto da cijela slika stane – za malu kartu iznad pitanja
  verdeckt?: boolean; // Sprint 60: trasa samo do vlaka (km) – ostatak trase i cilj skriveni do kraja vožnje
  // 69 (Kresimir 6. 12. 2026): blizak zum za „folgt“ – visina isječka u jedinicama karte, širina po stvarnom obliku okvira
  // (niska široka karta rezultata); vozilo, a kasnije logo partnera, mora se jasno vidjeti
  nah?: number;
};

const SEITE = 3 / 4;

function rahmen(cx: number, cy: number, w: number, K: KarteDaten = KARTE) {
  const h = w / SEITE;
  const x = Math.max(0, Math.min(K.w - w, cx - w / 2));
  const y = Math.max(0, Math.min(K.h - h, cy - h / 2));
  return `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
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
  gewaehlt,
  fuellen = false,
  ich,
  karte,
  feldFarben,
  verdeckt = false,
  nah,
}: Props) {
  const K = karte ?? KARTE;
  const clipId = "de-" + useId().replace(/:/g, "");
  // Test 24. 11. 2026 (Kresimir): kadar „dreieck“ (cijela trasa) prema stvarnom obliku okvira – na računalu je okvir
  // uspravan, na mobitelu širok; mjeri se veličina karte (ResizeObserver)
  const svgRef = useRef<SVGSVGElement>(null);
  const [seite, setSeite] = useState(3 / 2);
  useEffect(() => {
    const el = svgRef.current;
    if (!el || (kamera !== "dreieck" && !(kamera === "folgt" && nah)) || typeof ResizeObserver === "undefined") return;
    const ro = new ResizeObserver(([e]) => {
      const { width, height } = e.contentRect;
      if (width > 0 && height > 0) setSeite((alt) => (Math.abs(alt - width / height) > 0.02 ? width / height : alt));
    });
    ro.observe(el);
    return () => ro.disconnect();
  }, [kamera, nah]);
  const st = stationMap(netz);
  // Sprint 60: skrivena trasa – samo prijeđeni dio (do položaja vlaka)
  const schnitt = (p: PfadPunkt[]): PfadPunkt[] => {
    if (!verdeckt || !p.length) return p;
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
  // točke dnevnog trokuta: sve tri trase, odabrana trasa i istaknute stanice
  const dreieckPunkte =
    kamera === "dreieck"
      ? [...dreieck.flat(), ...linien.flatMap((l) => l.pfad), ...[...vonIds, ...nachIds].map((id) => st[id]).filter(Boolean)]
      : [];
  if (zoom && pos && nah) {
    // 69: isječak istog oblika kao okvir, visine `nah` – pravi blizak zum (vozilo veće)
    const h = nah, w = nah * seite;
    const x = Math.max(0, Math.min(K.w - w, pos.x - w / 2));
    const y = Math.max(0, Math.min(K.h - h, pos.y - h / 2));
    viewBox = `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
    s = 0.75;
  } else if (zoom && pos) viewBox = rahmen(pos.x, pos.y, 250, K);
  else if (dreieckPunkte.length) {
    // Test 24. 11. 2026 (zahtjev Kresimira): cijeli trokut u kadru, okvir 3 : 2 (desno mjesto za imena)
    const xs = dreieckPunkte.map((p) => p.x), ys = dreieckPunkte.map((p) => p.y);
    let minX = Math.min(...xs) - 25, minY = Math.min(...ys) - 22;
    let w = Math.max(...xs) + 80 - minX, h = Math.max(...ys) + 22 - minY;
    const A = seite;
    if (w / h < A) {
      minX -= (h * A - w) / 2;
      w = h * A;
    } else {
      minY -= (w / A - h) / 2;
      h = w / A;
    }
    viewBox = `${minX.toFixed(1)} ${minY.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
    const alleX = netz.orte.map((o) => o.x);
    s = Math.max(0.6, Math.min(1, w / (Math.max(...alleX) - Math.min(...alleX) + 90)));
  } else {
    const xs = netz.orte.map((o) => o.x), ys = netz.orte.map((o) => o.y);
    const minX = Math.min(...xs) - 20, maxX = Math.max(...xs) + 70, minY = Math.min(...ys) - 25, maxY = Math.max(...ys) + 25;
    viewBox = rahmen((minX + maxX) / 2, (minY + maxY) / 2, Math.max(maxX - minX, (maxY - minY) * SEITE), K);
  }

  // 2. 12. 2026 (Kresimir): kod bliskog zuma (kamera „folgt“) natpisi manji nego točke i crte – inače su ogromni i odrezani
  const ls = zoom ? 0.42 : s;
  const beschriften = new Set<string>([...vonIds, ...nachIds, ...naPfadu]);
  const links = (o: { x: number; y: number; id: string }) =>
    netz.orte.some((q) => q.id !== o.id && beschriften.has(q.id) && q.x > o.x && q.x - o.x < 90 && Math.abs(q.y - o.y) < 15);
  // obrub mogućih polja crta se zadnji, da ga susjedi ne prekriju
  const rang = (id: string) => (moeglich.has(id) && !hin.has(id) ? 2 : hin.has(id) ? 1 : 0);
  const erreicht = (id: string) => {
    if (hin.has(id)) return true;
    const p = pfad?.find((q) => q.id === id);
    return !!p && p.km <= km + 0.01;
  };

  return (
    <svg ref={svgRef} className="karte" viewBox={viewBox} preserveAspectRatio={fuellen ? "xMidYMid slice" : "xMidYMid meet"} role="img" aria-label={t("karte.netzplan")}>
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
        <path key={n.name} d={n.d} className="k-nachbar" />
      ))}
      {K.laender.map((l) => (
        <path key={l.name} d={l.d} className="k-land" />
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
            return <path key={f.id} d={f.d} className={cls} style={farbe ? { strokeWidth: 1.6 * s, fill: farbe, fillOpacity: 0.8 } : { strokeWidth: 1.6 * s }} />;
          })}
        </g>
      )}
      {K.seen.map((x) => (
        <path key={x.name} d={x.d} className="k-see" />
      ))}
      {netz.kanten.map(([a, b]) => (
        <line key={a + b} x1={st[a].x} y1={st[a].y} x2={st[b].x} y2={st[b].y} className="k-gleis" style={{ strokeWidth: 3 * s }} />
      ))}
      {dreieck.map((p, k) => (
        <path key={"d" + k} d={linie(p)} className="k-dreieck" style={{ strokeWidth: 5 * s }} />
      ))}
      {linien.map((l, k) => (
        <path key={"r" + k} d={linie(l.pfad)} className="k-route" style={{ strokeWidth: 8 * s }} />
      ))}
      {linien.map((l, k) =>
        (l.segmente ?? []).map((g, i) => (
          <path
            key={k + "-" + i}
            d={stueck(l.pfad, g.von, g.bis)}
            className="k-seg"
            style={{ stroke: g.farbe, strokeWidth: 9 * s }}
          />
        ))
      )}
      {zoom &&
        klein.map((k) => (
          <g key={k.n + k.km} className="k-klein">
            <circle cx={k.x} cy={k.y} r={2.4} />
            {!netz.orte.some((o) => Math.hypot(o.x - k.x, o.y - k.y) < 16) && (
              <text x={k.x + 5} y={k.y + 3.2} style={{ fontSize: 9.5 }}>
                {k.n}
              </text>
            )}
          </g>
        ))}
      {netz.orte.map((o) => {
        const auf = naPfadu.has(o.id);
        const istVon = vonIds.includes(o.id), istNach = nachIds.includes(o.id);
        const gew = gewaehlt && (gewaehlt.von === o.id || gewaehlt.nach === o.id);
        const cls = ["k-st", auf ? "auf" : "", auf && erreicht(o.id) ? "erreicht" : "", istVon ? "von" : "", istNach ? "nach" : "", gew ? "gew" : ""].join(" ");
        const r = (gew ? 9 : istVon || istNach ? 7.5 : auf ? 6 : 3.4) * s;
        const l = links(o);
        return (
          <g key={o.id} className={cls}>
            <circle cx={o.x} cy={o.y} r={r} style={{ strokeWidth: (auf || istVon || istNach ? 3 : 1.5) * s }} />
            {beschriften.has(o.id) && (
              <text
                x={l ? o.x - (r + 5 * ls) : o.x + r + 5 * ls}
                y={o.y + 5 * ls}
                textAnchor={l ? "end" : "start"}
                style={{ fontSize: (gew ? 19 : 16) * ls, strokeWidth: 4 * ls }}
              >
                {o.name}
              </text>
            )}
          </g>
        );
      })}
      {pos && !ich && <circle cx={pos.x} cy={pos.y} r={11 * s} className="k-ich" filter="url(#glow)" style={{ strokeWidth: 3 * s }} />}
      {pos && ich && (
        <g className="k-fahrzeug">
          <circle cx={pos.x} cy={pos.y} r={15 * s} className="k-ich" filter="url(#glow)" style={{ strokeWidth: 3 * s }} />
          <text x={pos.x} y={pos.y} textAnchor="middle" dominantBaseline="central" style={{ fontSize: 17 * s }}>
            {ich}
          </text>
        </g>
      )}
    </svg>
  );
}
