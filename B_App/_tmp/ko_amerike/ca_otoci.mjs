// 96-02 (17. 12. 2026, Kresimir A6): obris Kanade bez arktičkih otoka (Arktičko otočje, Baffin, King William).
// Ulaz CA_obris_original.json (obrisi_zemalja CA), izlaz CA_obris_kopno.json + SQL u supabase/migrations/.
// Pravilo po prstenu (težište): lat > 68,5 ili (lat > 65,5 i lon > -90) ili (lat > 61 i lon > -68, otočići uz Baffin) → van. Kopno Nunavuta (67,4 / -95) ostaje.
import fs from "node:fs";
const o = JSON.parse(fs.readFileSync("CA_obris_original.json", "utf8"));
const p = o.proj, C = Math.cos((p.lat0 * Math.PI) / 180);
const geo = ([x, y]) => [x / (C * p.k) + p.lon0, p.top - y / p.k];
const prsteni = (d) => d.split("M").filter(Boolean).map((s) => s.replace(/Z/g, "").split("L").map((t) => t.split(",").map(Number)));
const van = (r) => {
  const g = r.map(geo), lon = g.reduce((a, q) => a + q[0], 0) / g.length, lat = g.reduce((a, q) => a + q[1], 0) / g.length;
  return lat > 68.5 || (lat > 65.5 && lon > -90) || (lat > 61 && lon > -68);
};
let maknuto = 0, latMax = -90;
const laender = o.laender.map((l) => {
  const ost = prsteni(l.d).filter((r) => (van(r) ? (maknuto++, false) : true));
  for (const r of ost) for (const q of r) latMax = Math.max(latMax, geo(q)[1]);
  return { ...l, ost };
});
const topNovi = Math.round((latMax + 0.5) * 1000) / 1000, dy = (p.top - topNovi) * p.k;
const pomak = (rs) => rs.map((r) => r.map(([x, y]) => [x, y - dy])).filter((r) => r.some(([, y]) => y >= 0));
const put = (rs) => rs.map((r) => "M" + r.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join("L") + "Z").join("");
const crte = (a) => (a ?? []).map((c) => ({ ...c, d: put(pomak(prsteni(c.d))) })).filter((c) => c.d);
const novi = {
  ...o,
  h: Math.round(o.h - dy),
  proj: { ...p, top: topNovi },
  laender: laender.map(({ ost, ...l }) => ({ ...l, d: put(pomak(ost)) })).filter((l) => l.d),
  nachbarn: crte(o.nachbarn),
  seen: crte(o.seen),
};
fs.writeFileSync("CA_obris_kopno.json", JSON.stringify(novi));
console.log({ maknuto, latMax: latMax.toFixed(2), topNovi, h: [o.h, novi.h], kb: [JSON.stringify(o).length >> 10, JSON.stringify(novi).length >> 10], jedinice: novi.laender.length });
