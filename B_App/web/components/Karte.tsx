"use client";
import { useId } from "react";
// Sprint 12: karta AKTIVNE lige (lib/liga.ts, živa vrijednost – čita se pri iscrtavanju)
import { KARTE } from "@/lib/liga";
import type { Feld, KleinAufPfad, Netz, PfadPunkt } from "@/lib/typen";
import { linie, position, stationMap, stueck } from "@/lib/netz";

export type Segment = { von: number; bis: number; farbe: string; rueck?: boolean };
export type Kamera = "folgt" | "ganz";
export type Strecke = { pfad: PfadPunkt[]; segmente?: Segment[]; rueck?: boolean };
// stanje polja na karti: osvojeno na Hin / Rück, moguće na trenutnoj trasi
export type FelderZustand = { hin?: Iterable<string>; rueck?: Iterable<string>; moeglich?: Iterable<string>; frueher?: Iterable<string> };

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
  fuellen?: boolean; // ispuni okvir (izreže rubove) umjesto da cijela slika stane – za malu kartu iznad pitanja
};

const SEITE = 3 / 4;

function rahmen(cx: number, cy: number, w: number) {
  const h = w / SEITE;
  const x = Math.max(0, Math.min(KARTE.w - w, cx - w / 2));
  const y = Math.max(0, Math.min(KARTE.h - h, cy - h / 2));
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
}: Props) {
  const clipId = "de-" + useId().replace(/:/g, "");
  const st = stationMap(netz);
  const linien: Strecke[] = strecken ?? (pfad ? [{ pfad, segmente }] : []);
  const pos = pfad ? position(pfad, km) : null;
  const naPfadu = new Set(linien.flatMap((l) => l.pfad.map((p) => p.id)));
  const zoom = kamera === "folgt" && pos;
  const s = zoom ? 0.6 : 1;
  const hin = new Set(zustand.hin ?? []);
  const rueck = new Set(zustand.rueck ?? []);
  const moeglich = new Set(zustand.moeglich ?? []);
  const frueher = new Set(zustand.frueher ?? []);

  let viewBox: string;
  if (zoom && pos) viewBox = rahmen(pos.x, pos.y, 250);
  else {
    const xs = netz.orte.map((o) => o.x), ys = netz.orte.map((o) => o.y);
    const minX = Math.min(...xs) - 20, maxX = Math.max(...xs) + 70, minY = Math.min(...ys) - 25, maxY = Math.max(...ys) + 25;
    viewBox = rahmen((minX + maxX) / 2, (minY + maxY) / 2, Math.max(maxX - minX, (maxY - minY) * SEITE));
  }

  const beschriften = new Set<string>([...vonIds, ...nachIds, ...naPfadu]);
  const links = (o: { x: number; y: number; id: string }) =>
    netz.orte.some((q) => q.id !== o.id && beschriften.has(q.id) && q.x > o.x && q.x - o.x < 90 && Math.abs(q.y - o.y) < 15);
  // obrub mogućih polja crta se zadnji, da ga susjedi ne prekriju
  const rang = (id: string) => (moeglich.has(id) && !hin.has(id) && !rueck.has(id) ? 2 : hin.has(id) || rueck.has(id) ? 1 : 0);
  const erreicht = (id: string) => {
    if (hin.has(id) || rueck.has(id)) return true;
    const p = pfad?.find((q) => q.id === id);
    return !!p && p.km <= km + 0.01;
  };

  return (
    <svg className="karte" viewBox={viewBox} preserveAspectRatio={fuellen ? "xMidYMid slice" : "xMidYMid meet"} role="img" aria-label="Netzplan">
      <defs>
        <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="4" result="b" />
          <feMerge>
            <feMergeNode in="b" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
        <clipPath id={clipId}>
          {KARTE.laender.map((l) => (
            <path key={l.name} d={l.d} />
          ))}
        </clipPath>
      </defs>
      <rect x="0" y="0" width={KARTE.w} height={KARTE.h} className="k-meer" />
      {KARTE.nachbarn.map((n) => (
        <path key={n.name} d={n.d} className="k-nachbar" />
      ))}
      {KARTE.laender.map((l) => (
        <path key={l.name} d={l.d} className="k-land" />
      ))}
      {felder.length > 0 && (
        <g clipPath={`url(#${clipId})`}>
          {[...felder].sort((a, b) => rang(a.id) - rang(b.id)).map((f) => {
            const cls = [
              "k-feld",
              `z${f.f % 5}`,
              hin.has(f.id) ? "hin" : rueck.has(f.id) ? "rueck" : frueher.has(f.id) ? "frueher" : "",
              moeglich.has(f.id) && !hin.has(f.id) && !rueck.has(f.id) ? "moeglich" : "",
            ].join(" ");
            return <path key={f.id} d={f.d} className={cls} style={{ strokeWidth: 1.6 * s }} />;
          })}
        </g>
      )}
      {KARTE.seen.map((x) => (
        <path key={x.name} d={x.d} className="k-see" />
      ))}
      {netz.kanten.map(([a, b]) => (
        <line key={a + b} x1={st[a].x} y1={st[a].y} x2={st[b].x} y2={st[b].y} className="k-gleis" style={{ strokeWidth: 3 * s }} />
      ))}
      {dreieck.map((p, k) => (
        <path key={"d" + k} d={linie(p)} className="k-dreieck" style={{ strokeWidth: 5 * s }} />
      ))}
      {linien.map((l, k) => (
        <path key={"r" + k} d={linie(l.pfad)} className={l.rueck ? "k-route rueck" : "k-route"} style={{ strokeWidth: (l.rueck ? 6 : 8) * s }} />
      ))}
      {linien.map((l, k) =>
        (l.segmente ?? []).map((g, i) => (
          <path
            key={k + "-" + i}
            d={stueck(l.pfad, g.von, g.bis)}
            className="k-seg"
            style={{ stroke: g.farbe, strokeWidth: (g.rueck || l.rueck ? 6 : 9) * s }}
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
                x={l ? o.x - (r + 5 * s) : o.x + r + 5 * s}
                y={o.y + 5 * s}
                textAnchor={l ? "end" : "start"}
                style={{ fontSize: (gew ? 19 : 16) * s, strokeWidth: 4 * s }}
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
