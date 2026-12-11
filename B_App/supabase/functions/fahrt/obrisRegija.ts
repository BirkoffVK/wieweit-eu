// Sprint 81-10 (Kresimir 11. 12. 2026): pokrajina mjesta iz obrisa karte (karte.obris.laender) – za zavičaj igrača kad GeoNames nema pokrajinu
// (Srbija: poštanski brojevi bez okruga; BiH: samo popis naselja). Isto pravilo kao admin-app/lib/mreza.ts pokrajine(): točka u području
// obrisa, obalna / granična točka tik izvan obrisa → najbliže područje do 15 km. Bez ovisnosti (provjerljivo i izvan Denoa).
type T = [number, number];
export type ObrisRegije = { proj: { lon0: number; lat0: number; top: number; k: number }; laender: { d: string; iso?: string; name?: string }[] };

const KM_PO_STUPNJU = 111.2;

// "M1,2L3,4Z M…" → prstenovi (isti zapis kao obris u bazi)
function ringe(d: string): T[][] {
  return d
    .split(/[Mm]/)
    .map((s) => s.replace(/[Zz]/g, "").trim())
    .filter(Boolean)
    .map((s) => s.split("L").map((p) => p.trim().split(",").map(Number) as T))
    .filter((r) => r.length >= 3);
}
function innen(p: T, ring: T[]): boolean {
  let ja = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [xi, yi] = ring[i], [xj, yj] = ring[j];
    if (yi > p[1] !== yj > p[1] && p[0] < ((xj - xi) * (p[1] - yi)) / (yj - yi) + xi) ja = !ja;
  }
  return ja;
}

/** Područja obrisa kao pokrajine zavičaja: kod = dio oznake iza „RS-“; kad oznake nisu jedinstvene (BiH: više puta „BA-BIH“) ili ih nema,
 *  redni broj područja (01, 02 …) za sva područja karte. naziv = naziv područja. */
export function obrisRegije(obris: ObrisRegije) {
  const C = Math.cos((obris.proj.lat0 * Math.PI) / 180);
  const P = (lon: number, lat: number): T => [(lon - obris.proj.lon0) * C * obris.proj.k, (obris.proj.top - lat) * obris.proj.k];
  const oznake = obris.laender.map((l) => (l.iso ?? "").split("-").pop() ?? "");
  const jedinstvene = oznake.every((x) => x) && new Set(oznake).size === oznake.length;
  const reg = obris.laender.map((l, i) => {
    const r = ringe(l.d);
    // okvir područja: točka izvan njega se ne provjerava (BiH: ~21.000 naselja – Edge ima ograničeno procesorsko vrijeme)
    const xs = r.flat().map((q) => q[0]), ys = r.flat().map((q) => q[1]);
    return {
      kod: jedinstvene ? oznake[i] : String(i + 1).padStart(2, "0"),
      naziv: l.name || l.iso || String(i + 1),
      r,
      box: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)],
    };
  });
  const regionen = Object.fromEntries(reg.map((x) => [x.kod, x.naziv]));
  const fuer = (lon: number, lat: number): string | null => {
    const p = P(lon, lat);
    for (const x of reg) {
      if (p[0] < x.box[0] || p[0] > x.box[2] || p[1] < x.box[1] || p[1] > x.box[3]) continue;
      let u = false;
      for (const r of x.r) if (innen(p, r)) u = !u;
      if (u) return x.kod;
    }
    let best: string | null = null;
    let dmin = (15 / KM_PO_STUPNJU) * obris.proj.k;
    for (const x of reg)
      for (const r of x.r)
        for (const q of r) {
          const d = Math.hypot(q[0] - p[0], q[1] - p[1]);
          if (d < dmin) (dmin = d), (best = x.kod);
        }
    return best; // null = izvan karte
  };
  return { regionen, fuer };
}
