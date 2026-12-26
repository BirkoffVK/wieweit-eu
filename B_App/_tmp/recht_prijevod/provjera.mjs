// Provjera strukture prijevoda pravnih stranica prema en/ (točka A2 plana izdanja, 24. 12. 2026).
// Pokretanje iz B_App:  node _tmp/recht_prijevod/provjera.mjs [jezik …]   (bez jezika = sve mape osim en)
//   --brojevi  ispiši i razlike u brojevima (ručni pregled)      --json  zapiši provjera.json
// Uspoređuje redak po redak: vrstu retka (naslov i razina, popis, numerirani popis, tablica i broj ćelija, tekst, prazno),
// broj **, poveznice (adrese), oznake [[…]], nepromjenjive nizove i brojeve.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const OVDJE = path.dirname(fileURLToPath(import.meta.url));
const IZVOR = path.resolve(OVDJE, "../../../A_Doku/AA_Strategija/Pravne-stranice");
const DATOTEKE = ["01_Legal-notice.md", "02_Terms-of-use.md", "03_Privacy-policy.md", "04_Refund-policy.md", "05_Pricing.md"];
export const JEZICI =
  "az-AZ bg-BG ca-ES cs-CZ da-DK el-GR es-ES et-EE fi-FI fr-FR ga-IE hu-HU hy-AM is-IS it-IT ka-GE la-VA lb-LU lt-LT lv-LV mk-MK mt-MT nb-NO nl-NL pl-PL pt-BR pt-PT ro-RO ru-RU sk-SK sl-SI sq-AL sr-RS sv-SE tr-TR uk-UA".split(" ");

// nizovi koji se ne prevode (točka 3 zadatka); provjerava se samo u retku u kojem ih ima engleski
const STALNO = [
  "Kresimir Gotovac", "dabrory.games", "Martin-Luther-King-Straße 31", "73037 Göppingen", "+49 163 7287284", "kontakt@wieweit.com",
  "USt-IdNr.", "DE464323445", "WieWeit?", "wieweit.com", "Solo", "Family", "Paddle", "Paddle.com Market Limited, 30 Old Bailey, London EC4M 7AU",
  "Paddle.com", "paddle.net", "Supabase", "Cloudflare", "Scaleway", "Zoho", "Google", "Apple", "Natural Earth", "GeoNames", "CC BY 4.0",
  "Wikimedia Commons", "TDDDG", "SERNAC", "Profeco", "Superintendencia de Industria y Comercio (SIC)", "ARCO",
  "Commission d'accès à l'information", "Department of Consumer Affairs", "Consumer Information Center, 1625 North Market Blvd., Suite N 112, Sacramento, CA 95834",
  "(800) 952-5210", "Consumer Guarantees Act 1993", "Australian Consumer Law", "Landesbeauftragte", "für den Datenschutz und die Informationsfreiheit",
  "baden-wuerttemberg.datenschutz.de", "Office of the Privacy Commissioner of Canada", "Privacy Commissioner", "Do Not Track", "Québec", "✓", "IP",
];

const citaj = (mapa, f) => {
  const p = path.join(IZVOR, mapa, f);
  if (!fs.existsSync(p)) return null;
  const sirovo = fs.readFileSync(p, "utf8");
  return { sirovo, redci: sirovo.replace(/^\uFEFF/, "").replace(/\r\n/g, "\n").replace(/\n$/, "").split("\n") };
};
const celije = (r) => r.replace(/^\|/, "").replace(/\|\s*$/, "").split("|").length;
function vrsta(r) {
  if (r.trim() === "") return "prazno";
  let m;
  if ((m = /^(#{1,6}) \S/.exec(r))) return "naslov" + m[1].length;
  if (/^\|[\s:|-]+\|\s*$/.test(r) && r.includes("-")) return "tablica-crta:" + celije(r);
  if (r.startsWith("|")) return "tablica:" + celije(r);
  if (/^- \S/.test(r)) return "popis";
  if ((m = /^(\d+)\. \S/.exec(r))) return "broj" + m[1];
  return "tekst";
}
const poveznice = (r) => [...r.matchAll(/\]\(([^)\s]+)\)/g)].map((m) => m[1]);
const oznake = (r) => [...r.matchAll(/\[\[[^\]]*\]\]/g)].map((m) => m[0]);
const podebljano = (r) => (r.match(/\*\*/g) ?? []).length;
// brojevi: i druge znamenke (npr. arapske) svode se na ASCII; adrese poveznica se preskaču
const brojevi = (r) =>
  (r.replace(/\]\([^)]*\)/g, "]").normalize("NFKD").match(/\d+/g) ?? []).sort((a, b) => a - b || a.localeCompare(b));
const isto = (a, b) => a.length === b.length && a.every((x, i) => x === b[i]);

function usporedi(jezik) {
  const struktura = [], brojke = [], napomene = [];
  for (const f of DATOTEKE) {
    const en = citaj("en", f), pr = citaj(jezik, f);
    if (!pr) { struktura.push(`${f}: datoteke nema`); continue; }
    if (pr.sirovo.includes("\uFFFD")) struktura.push(`${f}: znak U+FFFD (pokvareno kodiranje)`);
    if (!pr.sirovo.endsWith("\n")) napomene.push(`${f}: nema završnog novog retka`);
    if (pr.redci.length !== en.redci.length) struktura.push(`${f}: redaka ${pr.redci.length}, u en ${en.redci.length}`);
    const n = Math.min(pr.redci.length, en.redci.length);
    for (let i = 0; i < n; i++) {
      const a = en.redci[i], b = pr.redci[i], gdje = `${f}:${i + 1}`;
      if (vrsta(a) !== vrsta(b)) struktura.push(`${gdje}: vrsta retka ${vrsta(b)}, u en ${vrsta(a)}`);
      if (b !== b.trimEnd()) napomene.push(`${gdje}: razmak na kraju retka`);
      if (podebljano(a) !== podebljano(b)) struktura.push(`${gdje}: ** ${podebljano(b)}, u en ${podebljano(a)}`);
      if (!isto(poveznice(a), poveznice(b))) struktura.push(`${gdje}: poveznice [${poveznice(b)}], u en [${poveznice(a)}]`);
      if (!isto(oznake(a), oznake(b))) struktura.push(`${gdje}: oznake [${oznake(b)}], u en [${oznake(a)}]`);
      for (const s of STALNO) if (a.includes(s) && !b.includes(s)) struktura.push(`${gdje}: nedostaje nepromjenjivi niz „${s}“`);
      if (!isto(brojevi(a), brojevi(b))) brojke.push(`${gdje}: brojevi [${brojevi(b)}], u en [${brojevi(a)}]`);
      if (a === b && a.length > 60 && /[a-z]{4,} [a-z]{3,} [a-z]{3,}/.test(a) && !/^\|?[-| ]*$/.test(a)) napomene.push(`${gdje}: redak jednak engleskom`);
      if (/[“”„"«»]/.test(a) === false && /\bTODO\b|\?\?\?|\[\.\.\.\]|…\s*$/.test(b)) napomene.push(`${gdje}: moguć nedovršen tekst`);
    }
  }
  return { jezik, struktura, brojke, napomene };
}

const arg = process.argv.slice(2);
const zast = new Set(arg.filter((a) => a.startsWith("--")));
let jezici = arg.filter((a) => !a.startsWith("--"));
if (!jezici.length) jezici = fs.readdirSync(IZVOR).filter((d) => fs.statSync(path.join(IZVOR, d)).isDirectory() && d !== "en" && !d.startsWith("_"));
const sve = jezici.map(usporedi);
let s = 0, b = 0;
for (const r of sve) {
  s += r.struktura.length; b += r.brojke.length;
  console.log(`${r.jezik}: struktura ${r.struktura.length}, brojevi ${r.brojke.length}, napomene ${r.napomene.length}`);
  for (const x of r.struktura) console.log("  S " + x);
  if (zast.has("--brojevi")) for (const x of r.brojke) console.log("  B " + x);
  if (zast.has("--napomene")) for (const x of r.napomene) console.log("  N " + x);
}
const nema = JEZICI.filter((j) => !fs.existsSync(path.join(IZVOR, j)));
console.log(`\nUkupno: ${sve.length} mapa, razlika u strukturi ${s}, razlika u brojevima ${b}` + (nema.length ? `; mape još nema: ${nema.join(" ")}` : "; svih 36 mapa postoji"));
if (zast.has("--json")) fs.writeFileSync(path.join(OVDJE, "provjera.json"), JSON.stringify(sve, null, 1));
process.exitCode = s ? 1 : 0;
