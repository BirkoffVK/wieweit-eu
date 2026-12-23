// provjera izlaza agenata: potpunost, isti id, pravo pismo, bez zagrada / komentara; ispis sumnjivih
// ispravke Sonnet pregleda (gNN_..._pregled.json: [{jezik, id, naziv}]) imaju prednost pred izlazom Haikua
import fs from "node:fs";
const dir = process.argv[2] + "/zadaci";
const PISMO = { bg: "cyr", mk: "cyr", ru: "cyr", uk: "cyr", el: "grc", ka: "geo", hy: "arm" };
const RE = {
  cyr: /^[Ѐ-ӿ\s\-'’.ʼ/]+$/u,
  grc: /^[Ͱ-Ͽἀ-῿\s\-'’.]+$/u,
  geo: /^[Ⴀ-ჿ\s\-'’.]+$/u,
  arm: /^[԰-֏\s\-'’.]+$/u,
  lat: /^[A-ʯḀ-ỿ\s\-'’.ʼ/]+$/u,
};
const RUCNO = { "ka|mellie_a": "მელიეჰა", "mk|saint_leu": "Сен Ле" };
// slova azbuke svakog ćiriličnog jezika (velika i mala) – Sonnet je u makedonskom našao ы, я, ё, щ, ъ
const AZBUKA = {
  mk: "абвгдѓежзѕијклљмнњопрстќуфхцчџш",
  bg: "абвгдежзийклмнопрстуфхцчшщъьюя",
  ru: "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
  uk: "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя",
};
const tudaSlova = (l, n) => {
  const a = AZBUKA[l];
  if (!a) return "";
  return [...new Set([...n.toLowerCase()].filter((c) => /[Ѐ-ӿ]/.test(c) && !a.includes(c)))].join("");
};
const sve = {};
const los = [];
let ispravki = 0;
for (const f of fs.readdirSync(dir).filter((f) => /^g\d\d_[a-z_]+\.json$/.test(f) && !f.includes("izlaz") && !f.includes("pregled"))) {
  const ul = JSON.parse(fs.readFileSync(`${dir}/${f}`, "utf8"));
  const izf = `${dir}/${f.replace(".json", "_izlaz.json")}`;
  if (!fs.existsSync(izf)) { console.log(f, "– još nema izlaza"); continue; }
  const iz = JSON.parse(fs.readFileSync(izf, "utf8"));
  const m = new Map(iz.map((x) => [`${x.jezik}|${x.id}`, x.naziv]));
  const pf = `${dir}/${f.replace(".json", "_pregled.json")}`;
  if (fs.existsSync(pf)) for (const x of JSON.parse(fs.readFileSync(pf, "utf8"))) if (m.has(`${x.jezik}|${x.id}`) && x.naziv) (m.set(`${x.jezik}|${x.id}`, x.naziv), ispravki++);
  for (const [k, v] of Object.entries(RUCNO)) if (m.has(k) || ul.some((u) => `${u.jezik}|${u.id}` === k)) m.set(k, v);
  let ok = 0, fali = 0, krivo = 0;
  for (const u of ul) {
    const n = (m.get(`${u.jezik}|${u.id}`) ?? "").trim();
    if (!n) { fali++; los.push([f, u.jezik, u.id, u.izvorni, "FALI"]); continue; }
    if (!RE[PISMO[u.jezik] ?? "lat"].test(n) || /[()[\],;:]/.test(n) || n.length > 60) { krivo++; los.push([f, u.jezik, u.id, u.izvorni, n]); continue; }
    const tuda = tudaSlova(u.jezik, n);
    if (tuda) { krivo++; los.push([f, u.jezik, u.id, u.izvorni, n, "slova: " + tuda]); continue; }
    (sve[u.jezik] ??= {})[u.id] = n;
    ok++;
  }
  console.log(f, "ulaz", ul.length, "ok", ok, "fali", fali, "krivo", krivo);
}
fs.writeFileSync(process.argv[2] + "/agenti_nazivi.json", JSON.stringify(sve));
fs.writeFileSync(process.argv[2] + "/agenti_los.json", JSON.stringify(los));
console.log("ukupno dobrih:", Object.values(sve).reduce((a, x) => a + Object.keys(x).length, 0), "loših:", los.length, "ispravki pregleda:", ispravki);
