// 16. 12. 2026 (Kresimir): nazivi kolodvora iz Wikidate za SVE karte i SVE jezike odjednom (isto pravilo kao korak 4 čarobnjaka Nova karta,
// KartaSadrzaj.tsx › KartaNazivi): upisuje se samo naziv koji se razlikuje od izvornog, najviše 80 znakova; sr = latinica.
// Postojeći naziv (ručno ispravljen ili ranije preuzet) se NE dira – puni se samo prazan `netz_texte.name`.
// Ulaz (read-only izvoz iz baze): karte.json, jezici.json, orte.json, postojeci.json. Izlaz: sql/nazivi_NN.sql (≤ 900 kB) + zbroj.txt.
// Wikidata: wbgetentities po 50 šifri, svi jezici u jednom upitu.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const D = dirname(fileURLToPath(import.meta.url));
const rows = (f) => { const d = JSON.parse(readFileSync(join(D, f), "utf8")); return Array.isArray(d) ? d : d.rows; };
const karte = rows("karte.json");
const uiVon = Object.fromEntries(rows("jezici.json").map((j) => [j.kod, j.ui_sprache ?? j.kod]));
const wiki = (kod) => String(uiVon[kod] ?? kod).split("-")[0].toLowerCase();
const orte = rows("orte.json");
const ima = new Set(rows("postojeci.json").map((r) => `${r.karta}|${r.ort}|${r.sprache}`));

const CYR = { а: "a", б: "b", в: "v", г: "g", д: "d", ђ: "đ", е: "e", ж: "ž", з: "z", и: "i", ј: "j", к: "k", л: "l", љ: "lj", м: "m", н: "n", њ: "nj", о: "o",
  п: "p", р: "r", с: "s", т: "t", ћ: "ć", у: "u", ф: "f", х: "h", ц: "c", ч: "č", џ: "dž", ш: "š" };
const latinica = (s) => s?.replace(/[Ѐ-ӿ]/g, (c) => { const l = CYR[c.toLowerCase()]; if (l === undefined) return c; return c === c.toLowerCase() ? l : l.charAt(0).toUpperCase() + l.slice(1); });
const isti = (a, b) => a.normalize("NFC").toLowerCase().trim() === b.normalize("NFC").toLowerCase().trim();
const q = (o) => (String(o.wikidata).match(/Q\d+/) ?? [null])[0];

// svi potrebni wiki jezici
const wikiJezici = new Set();
for (const k of karte) for (const j of k.jez ?? []) wikiJezici.add(wiki(j));
wikiJezici.add("sr-el");
const qids = [...new Set(orte.map(q).filter(Boolean))];

const cache = join(D, "labels.json");
let labels = existsSync(cache) ? JSON.parse(readFileSync(cache, "utf8")) : {};
const fali = qids.filter((x) => !labels[x]);
console.log(`šifri ${qids.length}, u predmemoriji ${qids.length - fali.length}, jezika ${wikiJezici.size}`);
for (let i = 0; i < fali.length; i += 50) {
  const g = fali.slice(i, i + 50);
  const u = `https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels&languages=${[...wikiJezici].join("|")}&ids=${g.join("|")}`;
  let r;
  for (let p = 0; p < 4; p++) {
    r = await fetch(u, { headers: { "User-Agent": "wieweit-dev/0.1 (https://wieweit.com)" } });
    if (r.ok) break;
    await new Promise((s) => setTimeout(s, 3000 * (p + 1)));
  }
  if (!r.ok) throw new Error(`wikidata ${r.status}`);
  const d = await r.json();
  for (const [x, e] of Object.entries(d.entities ?? {})) labels[x] = Object.fromEntries(Object.entries(e.labels ?? {}).map(([l, v]) => [l, v.value]));
  for (const x of g) labels[x] ??= {};
  writeFileSync(cache, JSON.stringify(labels));
  process.stdout.write(`\r${Math.min(i + 50, fali.length)} / ${fali.length}`);
  await new Promise((s) => setTimeout(s, 300));
}
console.log();

const esc = (s) => s.replace(/'/g, "''");
const zapisi = [];
const zbroj = {};
const poKarti = Object.groupBy(orte, (o) => o.karta);
for (const k of karte) {
  for (const j of k.jez ?? []) {
    const wl = wiki(j);
    let n = 0;
    for (const o of poKarti[k.kod] ?? []) {
      if (ima.has(`${k.kod}|${o.id}|${j}`)) continue;
      const L = labels[q(o)] ?? {};
      // čišćenje: dodatak za razlikovanje („Albany (Australia)“, „Newman, Western Australia“) ne pripada nazivu; oznaka postaje/metroa van
      let naziv = wl === "sr" ? L["sr-el"] ?? latinica(L.sr) : L[wl];
      if (naziv) naziv = naziv.replace(/\s*\(.*$/, "").replace(/,.*$/, "").trim();
      if (naziv && /bahnhof|station|stanica|gare |stazione|вокзал/i.test(naziv) && !/bahnhof|station|stanica|gare |stazione|вокзал/i.test(o.name)) naziv = "";
      if (!naziv || isti(naziv, o.name) || naziv.length > 80) continue;
      zapisi.push(`('${esc(k.kod)}','${esc(o.id)}','${esc(j)}','${esc(naziv.trim())}')`);
      n++;
    }
    if (n) (zbroj[k.kod] ??= {})[j] = n;
  }
}

mkdirSync(join(D, "sql"), { recursive: true });
const glava = "insert into public.netz_texte as x (karta, ort, sprache, name, geaendert)\nselect v.karta, v.ort, v.sprache, v.name, now() from (values\n";
const rep = "\n) v(karta, ort, sprache, name)\njoin public.netz_orte o on o.karta = v.karta and o.id = v.ort\n" +
  "on conflict (karta, ort, sprache) do update set name = excluded.name, geaendert = now() where coalesce(x.name, '') = '';\n";
let dio = [], vel = 0, br = 0;
const pisi = () => { if (!dio.length) return; br++; writeFileSync(join(D, "sql", `nazivi_${String(br).padStart(2, "0")}.sql`), glava + dio.join(",\n") + rep); dio = []; vel = 0; };
for (const z of zapisi) { if (vel + z.length > 900_000) pisi(); dio.push(z); vel += z.length + 2; }
pisi();

const txt = Object.entries(zbroj).map(([k, v]) => `${k}: ${Object.values(v).reduce((a, b) => a + b, 0)} (${Object.entries(v).map(([j, n]) => `${j} ${n}`).join(", ")})`).join("\n");
writeFileSync(join(D, "zbroj.txt"), `ukupno ${zapisi.length} naziva, ${br} SQL datoteka\n${txt}\n`);
console.log(`ukupno ${zapisi.length} naziva, ${br} SQL datoteka`);
