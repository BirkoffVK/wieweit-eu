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
// 45-03j: tekstovi admina (admin.*) odvojeni od igre – web/texte-admin/<jezik>.json; izbor jezika u zaglavlju = samo ovi jezici
const ADMIN_TEXTE = path.join(WEB, "texte-admin");
const adminSprachen = fs.readdirSync(ADMIN_TEXTE).filter((f) => f.endsWith(".json") && f !== "de-DE.json");
for (const f of adminSprachen) kopiraj(path.join(ADMIN_TEXTE, f), path.join(PUB, "daten", "texte-admin", f));
fs.mkdirSync(path.join(PUB, "daten", "texte-admin"), { recursive: true });
fs.writeFileSync(path.join(PUB, "daten", "texte-admin", "index.json"), JSON.stringify(["de-DE", ...adminSprachen.map((f) => f.slice(0, -5))]));
console.log(`admin-app: public/ pripremljen (font, logo, ${sprachen.length + 1} jezik/a igre, ${adminSprachen.length + 1} jezik/a admina)`);

// 45-02d: rezerva Kataloga za Inhalte › Bestand. Pitanja žive u content/katalog (YAML), ne u bazi → sažetak se slaže ovdje, pri pokretanju
// i buildu admina (isti modul kao plan i build igre: web/scripts/katalog.mjs). Greška ovdje ne smije zaustaviti admin – zapisuje se u datoteku.
const BESTAND = path.join(PUB, "daten", "bestand.json");
try {
  const { katalogLaden } = await import("../../web/scripts/katalog.mjs");
  const { spieleLaden, hauptVon } = await import("../../web/scripts/spiele.mjs");
  const CONTENT = path.resolve(HIER, "../content");
  const { spiele } = spieleLaden(CONTENT);
  const aus = {};
  for (const sp of spiele) {
    const k = sp.art === "regio" ? katalogLaden(CONTENT, sp.regio, hauptVon(spiele, sp)?.id ?? "de") : katalogLaden(CONTENT, null, sp.id);
    const zaehlen = (liste, f) => liste.reduce((o, x) => ((o[f(x)] = (o[f(x)] ?? 0) + 1), o), {});
    const je_stufe = zaehlen(k.bereit, (x) => x.k.schwierigkeit ?? "mittel");
    aus[sp.id] = {
      gesamt: k.alle.length,
      status: zaehlen(k.alle, (x) => String(x.k.status ?? "ohne")),
      reserve: k.bereit.length, // status bereit + freigabe (objavljena pitanja gube freigabe)
      je_bereich: zaehlen(k.bereit, (x) => x.k.bereich ?? "ohne"),
      je_stufe,
      // glavna igra: po vožnji 4 laka, 2 srednja, 1 teško iz Kataloga; Regio: 6 pitanja – gruba procjena
      reicht_tage: sp.art === "regio" ? Math.floor(k.bereit.length / 6) : Math.min(Math.floor((je_stufe.leicht ?? 0) / 4), Math.floor((je_stufe.mittel ?? 0) / 2), je_stufe.schwer ?? 0),
    };
  }
  fs.writeFileSync(BESTAND, JSON.stringify({ stand: new Date().toISOString(), spiele: aus }));
  console.log(`admin-app: bestand.json (${Object.keys(aus).length} igara, rezerva ${Object.values(aus).map((x) => x.reserve).join(" / ")})`);
} catch (e) {
  fs.writeFileSync(BESTAND, JSON.stringify({ stand: new Date().toISOString(), fehler: String(e?.message ?? e), spiele: {} }));
  console.warn("admin-app: bestand.json nije složen –", e?.message ?? e);
}
