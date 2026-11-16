"use client";
import karte from "@/data/karte_de.json";
import type { KleinAufPfad, Netz, PfadPunkt } from "@/lib/typen";
import { linie, position, stationMap, stueck } from "@/lib/netz";

export type Segment = { von: number; bis: number; farbe: string; rueck?: boolean };
export type Kamera = "folgt" | "ganz";

type Props = {
  netz: Netz;
  pfad: PfadPunkt[] | null;
  km?: number;
  segmente?: Segment[];
  klein?: KleinAufPfad[];
  kamera?: Kamera;
  vonIds?: string[];
  nachIds?: string[];
  gewaehlt?: { von: string; nach: string };
};

const SEITE = 3 / 4;

function rahmen(cx: number, cy: number, w: number) {
  const h = w / SEITE;
  const x = Math.max(0, Math.min(karte.w - w, cx - w / 2));
  const y = Math.max(0, Math.min(karte.h - h, cy - h / 2));
  return `${x.toFixed(1)} ${y.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}`;
}

// Netzplan: cijela mreža, odabrani put, pređeni dio obojen po vozilu, igrač.
export default function Karte({ netz, pfad, km = 0, segmente = [], klein = [], kamera = "ganz", vonIds = [], nachIds = [], gewaehlt }: Props) {
  const st = stationMap(netz);
  const pos = pfad ? position(pfad, km) : null;
  const naPfadu = new Set(pfad?.map((p) => p.id) ?? []);
  const zoom = kamera === "folgt" && pos;
  const s = zoom ? 0.6 : 1;

  let viewBox: string;
  if (zoom && pos) viewBox = rahmen(pos.x, pos.y, 250);
  else {
    const xs = netz.orte.map((o) => o.x), ys = netz.orte.map((o) => o.y);
    const minX = Math.min(...xs) - 20, maxX = Math.max(...xs) + 70, minY = Math.min(...ys) - 25, maxY = Math.max(...ys) + 25;
    viewBox = rahmen((minX + maxX) / 2, (minY + maxY) / 2, Math.max(maxX - minX, (maxY - minY) * SEITE));
  }

  const beschriften = new Set<string>([...naPfadu, ...vonIds, ...nachIds]);
  const links = (o: { x: number; y: number; id: string }) =>
    netz.orte.some((q) => q.id !== o.id && beschriften.has(q.id) && q.x > o.x && q.x - o.x < 90 && Math.abs(q.y - o.y) < 15);

  return (
    <svg className="karte" viewBox={viewBox} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Netzplan">
      <defs>
        <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="4" result="b" />
          <feMerge>
            <feMergeNode in="b" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
      </defs>
      <rect x="0" y="0" width={karte.w} height={karte.h} className="k-meer" />
      {karte.nachbarn.map((n) => (
        <path key={n.name} d={n.d} className="k-nachbar" />
      ))}
      {karte.laender.map((l) => (
        <path key={l.name} d={l.d} className="k-land" />
      ))}
      {karte.seen.map((x) => (
        <path key={x.name} d={x.d} className="k-see" />
      ))}
      {netz.kanten.map(([a, b]) => (
        <line key={a + b} x1={st[a].x} y1={st[a].y} x2={st[b].x} y2={st[b].y} className="k-gleis" style={{ strokeWidth: 3 * s }} />
      ))}
      {pfad && <path d={linie(pfad)} className="k-route" style={{ strokeWidth: 8 * s }} />}
      {pfad &&
        segmente.map((g, i) => (
          <path
            key={i}
            d={stueck(pfad, g.von, g.bis)}
            className="k-seg"
            style={{ stroke: g.farbe, strokeWidth: (g.rueck ? 4 : 9) * s }}
          />
        ))}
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
        const erreicht = auf && pfad && (pfad.find((p) => p.id === o.id)?.km ?? Infinity) <= km + 0.01;
        const cls = ["k-st", auf ? "auf" : "", erreicht ? "erreicht" : "", istVon ? "von" : "", istNach ? "nach" : "", gew ? "gew" : ""].join(" ");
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
      {pos && <circle cx={pos.x} cy={pos.y} r={11 * s} className="k-ich" filter="url(#glow)" style={{ strokeWidth: 3 * s }} />}
    </svg>
  );
}
