// 96-02 (17. 12. 2026, Kresimir): obris Novog Zelanda bez subantarktičkih otoka (Auckland, Campbell, Antipodes, Snares, Bounty).
// Ulaz NZ_obris_original.json (obrisi_zemalja NZ), izlaz NZ_obris_kopno.json. Pravilo po prstenu: težište južnije od 47,5° S → van
// (Stewart Island ~47° S ostaje); jedinica bez prstenova otpada. Vrh i x ostaju, visina se skraćuje na novi jug.
import fs from "node:fs";
const o = JSON.parse(fs.readFileSync("NZ_obris_original.json", "utf8"));
const p = o.proj, C = Math.cos((p.lat0 * Math.PI) / 180);
const geo = ([x, y]) => [x / (C * p.k) + p.lon0, p.top - y / p.k];
const prsteni = (d) => d.split("M").filter(Boolean).map((s) => s.replace(/Z/g, "").split("L").map((t) => t.split(",").map(Number)));
const van = (r) => r.map(geo).reduce((a, q) => a + q[1], 0) / r.length < -47.5;
const put = (rs) => rs.map((r) => "M" + r.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join("L") + "Z").join("");
let maknuto = 0, latMin = 0;
const maknute = [];
const laender = o.laender
  .map((l) => {
    const ost = prsteni(l.d).filter((r) => (van(r) ? (maknuto++, false) : true));
    for (const r of ost) for (const q of r) latMin = Math.min(latMin, geo(q)[1]);
    if (!ost.length) maknute.push(l.name);
    return { ...l, d: put(ost) };
  })
  .filter((l) => l.d);
const h = Math.round((p.top - (latMin - 0.5)) * p.k);
const crte = (a) => (a ?? []).map((c) => ({ ...c, d: put(prsteni(c.d).filter((r) => r.some(([, y]) => y <= h))) })).filter((c) => c.d);
const novi = { ...o, h, laender, nachbarn: crte(o.nachbarn), seen: crte(o.seen) };
fs.writeFileSync("NZ_obris_kopno.json", JSON.stringify(novi));
console.log({ maknuto, maknute, latMin: latMin.toFixed(2), h: [o.h, h], kb: [JSON.stringify(o).length >> 10, JSON.stringify(novi).length >> 10], jedinice: [o.laender.length, laender.length] });
