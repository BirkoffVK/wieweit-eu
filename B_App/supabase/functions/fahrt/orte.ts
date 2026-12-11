// Sprint 79-01 (Kresimir 10. 12. 2026: „ja radim sam“): kandidati za kolodvore nove karte – GeoNames cities5000 (sva mjesta ≥ 5.000 st.).
// GeoNames ne dopušta poziv iz preglednika (nema CORS), zato ide preko Edgea. Datoteka (~6 MB zip) se raspakira ovdje i drži u memoriji
// funkcije dok traje instanca; vraćaju se samo mjesta tražene zemlje. Dijelovi grada (PPLX) i povijesna / napuštena mjesta izostavljeni.

const IZVOR = "https://download.geonames.org/export/dump/cities5000.zip";
const BEZ = new Set(["PPLX", "PPLH", "PPLQ", "PPLW", "PPLCH"]);

export type Kandidat = { gn: string; name: string; lat: number; lon: number; einwohner: number; fc: string; admin1: string };

let redci: string[] | null = null;
let ucitano = 0;

// jedna datoteka iz zip arhive (deflate) – središnji direktorij → lokalno zaglavlje → deflate-raw
export async function izZipa(buf: Uint8Array, ime: string): Promise<string> {
  const dv = new DataView(buf.buffer, buf.byteOffset, buf.byteLength);
  let eocd = -1;
  for (let i = buf.length - 22; i >= Math.max(0, buf.length - 65557); i--) {
    if (dv.getUint32(i, true) === 0x06054b50) {
      eocd = i;
      break;
    }
  }
  if (eocd < 0) throw new Error("zip_eocd");
  const n = dv.getUint16(eocd + 10, true);
  let p = dv.getUint32(eocd + 16, true);
  for (let i = 0; i < n; i++) {
    if (dv.getUint32(p, true) !== 0x02014b50) throw new Error("zip_cd");
    const metoda = dv.getUint16(p + 10, true);
    const velicina = dv.getUint32(p + 20, true);
    const dIme = dv.getUint16(p + 28, true), dExtra = dv.getUint16(p + 30, true), dKom = dv.getUint16(p + 32, true);
    const lokalno = dv.getUint32(p + 42, true);
    const naziv = new TextDecoder().decode(buf.subarray(p + 46, p + 46 + dIme));
    if (naziv === ime) {
      const start = lokalno + 30 + dv.getUint16(lokalno + 26, true) + dv.getUint16(lokalno + 28, true);
      const dio = buf.subarray(start, start + velicina);
      if (metoda === 0) return new TextDecoder().decode(dio);
      if (metoda !== 8) throw new Error("zip_metoda");
      const tok = new Blob([dio]).stream().pipeThrough(new DecompressionStream("deflate-raw"));
      return await new Response(tok).text();
    }
    p += 46 + dIme + dExtra + dKom;
  }
  throw new Error("zip_datoteka");
}

async function sviRedci(): Promise<string[]> {
  if (redci && Date.now() - ucitano < 6 * 3600_000) return redci;
  const r = await fetch(IZVOR, { headers: { "User-Agent": "wieweit-admin/1.0 (https://wieweit.com)" } });
  if (!r.ok) throw new Error(`geonames_${r.status}`);
  const tekst = await izZipa(new Uint8Array(await r.arrayBuffer()), "cities5000.txt");
  redci = tekst.split("\n");
  ucitano = Date.now();
  return redci;
}

// stupci GeoNames: 0 id, 1 naziv, 4 lat, 5 lon, 7 šifra vrste, 8 zemlja, 10 admin1, 14 stanovnici
export async function orteKandidaten(land: string): Promise<Kandidat[]> {
  const out: Kandidat[] = [];
  const tab = `\t${land}\t`;
  for (const z of await sviRedci()) {
    if (!z.includes(tab)) continue;
    const s = z.split("\t");
    if (s[8] !== land || BEZ.has(s[7])) continue;
    const einwohner = Number(s[14]) || 0;
    if (einwohner < 5000) continue;
    out.push({ gn: s[0], name: s[1], lat: Number(s[4]), lon: Number(s[5]), einwohner, fc: s[7], admin1: s[10] });
  }
  return out.sort((a, b) => b.einwohner - a.einwohner);
}
