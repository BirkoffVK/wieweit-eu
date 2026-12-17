// Sprint 94-03 (Kresimir 16. 12. 2026): crtež karte Lernena (shema iz lib/lernKarta.ts) – isti u adminu (pregled, imena) i u igri (94-05/06).
// Tarifne zone = prstenovi s oznakom, linije u boji teme, Brojevi kao osmerokut; osvojena stanica = puna u boji linije, aktualna = veća s obrubom.
// Bez teksta sučelja (oznake zona su A1 … B2).
// 94-02b: zone su pravokutni prstenovi; natpis stanice na vodoravnom dijelu linije ide ukoso (-40°), da se susjedni ne preklapaju.
// 94-05 (Kresimir 16. 12.): linija se crta po SEGMENTIMA (dio između dviju stanica) – s napretkom (osvojeno) prijeđeni dio debeo i u boji,
// ostatak tanak i blijed; imena = „napredak“: samo osvojene i aktualna (sljedeća) stanica, ostale samo točka. Admin: sve pune, sva imena.
// 94-06 / 96-04: vlak (🚆, kao u Vožnji) na stanici koja se uči – položaj daje LernKartaFeld. 96-05: `ausfuellen` = SVG ispunja okvir (pan i zoom).
import { linijaBoja, type LernKartaDaten, type Tocka } from "../../lib/lernKarta"; // relativno: komponentu uvozi i admin (@/ je ondje admin)

export type KartaStanica = { x: number; y: number; linie: string; ime?: string | null };

const kljuc = (x: number, y: number) => `${Math.round(x)}|${Math.round(y)}`;

export function LernKartaSvg({
  daten,
  stanice,
  osvojeno,
  aktualna,
  imena = "sve",
  viewBox,
  className,
  oznaka,
  zug,
  ausfuellen,
}: {
  daten: LernKartaDaten;
  stanice: Record<string, KartaStanica>;
  /** osvojene stanice – bez toga (admin) sve linije pune */
  osvojeno?: Set<string>;
  aktualna?: string | null;
  /** „sve“ = svako ime; „napredak“ = samo osvojene i aktualna stanica */
  imena?: "sve" | "napredak";
  /** isječak karte (x y w h) – inače cijela karta */
  viewBox?: [number, number, number, number];
  className?: string;
  oznaka?: string;
  /** 94-06: položaj vlaka (tijekom učenja) */
  zug?: Tocka | null;
  /** 96-05: visina 100 % okvira (pan i zoom) umjesto visine po omjeru */
  ausfuellen?: boolean;
}) {
  const [cx, cy] = daten.centar;
  const prstenovi = [...daten.zonen].reverse();
  const veliko = (t: string) => (t ? t.charAt(0).toLocaleUpperCase() + t.slice(1) : t);
  // smjer linije kod stanice: najbliža stanica iste linije – vodoravno → natpis ukoso
  const lista = Object.entries(stanice);
  const ukoso = (id: string, s: KartaStanica) => {
    let n: KartaStanica | null = null;
    let dn = Infinity;
    for (const [jd, t] of lista) {
      if (jd === id || t.linie !== s.linie) continue;
      const d = (t.x - s.x) ** 2 + (t.y - s.y) ** 2;
      if (d < dn) (dn = d), (n = t);
    }
    return !!n && Math.abs(n.x - s.x) > 2 * Math.abs(n.y - s.y);
  };
  // točke linija koje su „prijeđene“: središte, polazište linije i osvojene stanice (po položaju)
  const prijedeno = new Set<string>();
  if (osvojeno) for (const id of osvojeno) if (stanice[id]) prijedeno.add(kljuc(stanice[id].x, stanice[id].y));
  const segmenti = (punkte: Tocka[], zatvoreno?: boolean) => {
    const p = zatvoreno ? [...punkte, punkte[0]] : punkte;
    return p.slice(1).map((b, i) => {
      const a = p[i];
      // linija: 0 = središte, 1 = polazište linije (uvijek „prijeđeni“); Brojevi: samo osvojene stanice
      const ok = (t: Tocka, j: number) => (!zatvoreno && j <= 1) || prijedeno.has(kljuc(t[0], t[1]));
      return { a, b, puno: !osvojeno || (ok(a, i) && ok(b, i + 1)) };
    });
  };
  return (
    <svg
      className={className ?? "lern-karta"}
      viewBox={(viewBox ?? [0, 0, daten.w, daten.h]).join(" ")}
      role="img"
      aria-label={oznaka}
      style={{ width: "100%", height: ausfuellen ? "100%" : "auto", display: "block", touchAction: ausfuellen ? "none" : undefined }}
    >
      {prstenovi.map((z, i) => (
        <g key={z.zone}>
          <rect x={cx - z.rx} y={cy - z.ry} width={2 * z.rx} height={2 * z.ry} rx={Math.min(z.rx, z.ry) * 0.18} fill="currentColor" fillOpacity={0.035 + i * 0.025} stroke="currentColor" strokeOpacity={0.18} />
          <text x={cx - z.rx + 12} y={cy - z.ry + 26} fontSize={20} fontWeight={700} fill="currentColor" fillOpacity={0.45}>
            {z.zone}
          </text>
        </g>
      ))}
      {daten.linije.map((l) => (
        <g key={l.id} stroke={linijaBoja(l.id)} strokeLinecap="round">
          {segmenti(l.punkte, l.zatvoreno).map((s, i) => (
            <line key={i} x1={s.a[0]} y1={s.a[1]} x2={s.b[0]} y2={s.b[1]} strokeWidth={s.puno ? 8 : 3.5} strokeOpacity={s.puno ? 1 : 0.35} />
          ))}
        </g>
      ))}
      {/* 94-02c: zajednička točka svih linija – preko njihovih početaka */}
      <circle cx={cx} cy={cy} r={daten.r0} fill="var(--flaeche, #fff)" stroke="currentColor" strokeOpacity={0.6} strokeWidth={4} />
      {Object.entries(stanice).map(([id, s]) => {
        const auf = osvojeno?.has(id);
        const akt = id === aktualna;
        const boja = linijaBoja(s.linie);
        const ime = imena === "sve" || auf || akt ? veliko(s.ime ?? "") : "";
        const blijedo = !!osvojeno && !auf && !akt;
        return (
          <g key={id} opacity={blijedo ? 0.55 : 1}>
            <circle cx={s.x} cy={s.y} r={akt ? 10 : blijedo ? 4 : 6} fill={auf ? boja : "var(--flaeche, #fff)"} stroke={akt ? "currentColor" : boja} strokeWidth={akt ? 4 : 3} />
            {ime && (
              <text
                x={s.x + 11}
                y={s.y + 5}
                transform={ukoso(id, s) ? `rotate(-40 ${s.x} ${s.y})` : undefined}
                fontSize={12}
                fill="currentColor"
                fontWeight={akt ? 700 : 400}
                stroke="var(--flaeche, #fff)"
                strokeWidth={4}
                paintOrder="stroke"
              >
                {ime}
              </text>
            )}
          </g>
        );
      })}
      {zug && (
        <g className="k-fahrzeug" style={{ transform: `translate(${zug[0]}px, ${zug[1]}px)`, transition: "transform 0.7s ease-in-out" }}>
          <circle r={15} className="k-ich" strokeWidth={3} />
          <text textAnchor="middle" dominantBaseline="central" fontSize={17}>
            🚆
          </text>
        </g>
      )}
    </svg>
  );
}
