// Sprint 45-01a: datoteke koje admin dijeli s igrom, a preglednik ih traži po adresi (ne uvozom) – kopija iz ../web prije dev/build.
// Izvor ostaje u web/ (jedan izvor); ovdje su generirane kopije (.gitignore): font Poppins, logo, jezici sučelja osim ugrađenog de-DE.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HIER = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const WEB = path.resolve(HIER, "../web");
const PUB = path.join(HIER, "public");

const kopiraj = (von, nach) => {
  fs.mkdirSync(path.dirname(nach), { recursive: true });
  fs.copyFileSync(von, nach);
};

for (const f of fs.readdirSync(path.join(WEB, "public", "fonts")).filter((f) => f.endsWith(".woff2")))
  kopiraj(path.join(WEB, "public", "fonts", f), path.join(PUB, "fonts", f));
kopiraj(path.join(WEB, "public", "wieweit-logo.svg"), path.join(PUB, "wieweit-logo.svg"));

// jezici sučelja (44-01): web/lib/texte.ts ih učitava iz /daten/texte/<jezik>.json, popis u index.json
const sprachen = fs.readdirSync(path.join(WEB, "texte")).filter((f) => f.endsWith(".json") && f !== "de-DE.json");
for (const f of sprachen) kopiraj(path.join(WEB, "texte", f), path.join(PUB, "daten", "texte", f));
fs.mkdirSync(path.join(PUB, "daten", "texte"), { recursive: true });
fs.writeFileSync(path.join(PUB, "daten", "texte", "index.json"), JSON.stringify(["de-DE", ...sprachen.map((f) => f.slice(0, -5))]));
console.log(`admin-app: public/ pripremljen (font, logo, ${sprachen.length + 1} jezik/a sučelja)`);
