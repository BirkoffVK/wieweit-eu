// Sprint 45-01a: datoteke koje admin dijeli s igrom, a preglednik ih traži po adresi (ne uvozom) – kopija iz ../web prije dev/build.
// Izvor ostaje u web/ (jedan izvor); ovdje su generirane kopije (.gitignore): font Poppins, logo, jezici sučelja osim ugrađenog de-DE.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { texteSync } from "../../web/scripts/texte-sync.mjs";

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

// 65-00a: novi ključevi iz koda → baza (ui_texte_sync) i zrcalo web/texte*/
await texteSync();

// 78-00d (sadržaj bez builda): tekstovi igre i admina više se ne kopiraju u public/daten – admin ih čita iz baze
// (ui_texte_sprache, admin_ui_texte, admin_ui_sprachen); stare kopije se brišu. texteSync gore samo registrira nove ključeve iz koda.
fs.rmSync(path.join(PUB, "daten", "texte"), { recursive: true, force: true });
fs.rmSync(path.join(PUB, "daten", "texte-admin"), { recursive: true, force: true });
console.log("admin-app: public/ pripremljen (font, logo; tekstovi iz baze)");

// 63-08: rezerva Kataloga (bestand.json iz content/katalog) ukinuta – Inhalte › Bestand čita bazu (admin_bestand). Stara verzija: _arhiva/kod_2026-12-05/.
