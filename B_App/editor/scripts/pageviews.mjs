// Sprint 09b – posjećenost Wikipedije za svaki odgovor u bazi pitanja (content/katalog). 44-08: jezik igre (--spiel; de → de.wikipedia.org).
// Odluka Kresimira 19. 11. 2026: posjećenost povlači editor; fer i provjerljivo (svatko može provjeriti na Wikipediji).
//
// Pokretanje (iz B_App/editor, treba internet – radi na Kresimirovom PC-u):
//   npm run pageviews                         ← svi odgovori kojima posjećenost još nije s Wikipedije
//   npm run pageviews -- --frage 01.01.01     ← samo jedno pitanje (ili --gruppe 01, --untergruppe 01.02)
//     s filtrom izvješće ide u content/katalog/pageviews-izvjesce-<filtar>.md (npr. …-07.md)
//   npm run pageviews -- --alle               ← ponovno i za već povučene (npr. jednom godišnje)
//   npm run pageviews -- --neu-aufloesen      ← ponovno traži članak i za odgovore koji ga već imaju
//   npm run pageviews -- --trocken            ← ništa se ne zapisuje u YAML (cache se ipak puni)
//
// Postupak po odgovoru:
//   1. članak: polje `artikel` ako postoji (ručno upisano u editoru ili od prošlog povlačenja), inače ime pa aliasi;
//      MediaWiki API slijedi preusmjeravanja (Koeln → Köln) i prepoznaje višeznačne stranice (Begriffsklärung)
//   2. posjećenost: medijan dnevnih pregleda zadnjih 60 dana × 30 → pv_monat (MediaWiki prop=pageviews; isti
//      zahtjev kao korak 1, 50 članaka odjednom – Wikimedia od 2026. ograničava broj zahtjeva po satu).
//      Medijan: vijesti i jednokratni skokovi ne odlučuju. Sezona (60 dana) pogađa sve odgovore istog pitanja
//      slično, a rijetkost ovisi samo o udjelima unutar pitanja.
//   3. u YAML: pv_monat, pv_quelle: wiki, artikel (samo ako se razlikuje od imena), pv_hinweis kad nešto ne štima:
//      fehlt = nema članka · mehrdeutig = samo višeznačna stranica (upiši `artikel` u editoru) · alias = nađeno preko aliasa
//   Vrijednost iz Excela (ChatGPT) zamjenjuje se izmjerenom; izvješće pokazuje koliko su se razlikovale.
//   Ako članak nije nađen: pv_monat = null, procjena iz Excela ostaje kao pv_excel (u jednom pitanju ne miješaju se
//   procjene i mjerenja). Kako build tretira odgovor bez pv_monat, odlučuje se u 09e.
// Cache: editor/.cache/wiki.json (članci i pregledi po danu) – ponovno pokretanje ne preuzima isto; ako Wikipedia
// odbija zahtjeve (HTTP 429), skripta poštuje Retry-After, a nakon više odbijanja staje (izlaz 2) i kasnije nastavlja.
import fs from "node:fs";
import path from "node:path";
import { B_APP, CACHE, KATALOG, WIKI, alleFragen, lesenYaml, schreibenYaml, FRAGE_KOPF, sortierenAntworten, seltenheit, heute, argWert } from "../lib/katalog.mjs";

const USER_AGENT = "wieweit-editor/0.2 (https://wieweit.com; dabrory.games@gmail.com)";
const API = `https://${WIKI}.wikipedia.org/w/api.php`; // 44-08: Wikipedia jezika igre (--spiel)
const TAGE = 60; // prop=pageviews daje najviše 60 dana dnevnih pregleda
const PAUSE_MS = 1500; // jedan zahtjev u isto vrijeme, s pauzom (Wikimedia: ograničenja po satu od 2026.)

const TROCKEN = process.argv.includes("--trocken");
const ALLE = process.argv.includes("--alle");
const NEU_AUFLOESEN = process.argv.includes("--neu-aufloesen");
const FILTER = argWert("--frage") ?? argWert("--untergruppe") ?? argWert("--gruppe") ?? "";

// ---------- cache ----------
const CACHE_DATEI = path.join(CACHE, WIKI === "de" ? "wiki.json" : `wiki_${WIKI}.json`); // 44-08: zasebno po jeziku
const IZVJESCE = FILTER ? `pageviews-izvjesce-${FILTER}.md` : "pageviews-izvjesce.md";
let cache = { titel: {}, pv: {} };
try {
  cache = { titel: {}, pv: {}, ...JSON.parse(fs.readFileSync(CACHE_DATEI, "utf8")) };
} catch {}
function cacheSpeichern() {
  fs.mkdirSync(CACHE, { recursive: true });
  // drugi prozor (npr. druga grupa) možda je u međuvremenu spremio svoje – spoji s diskom, ne pregazi
  let disk = {};
  try {
    disk = JSON.parse(fs.readFileSync(CACHE_DATEI, "utf8"));
  } catch {}
  cache = { ...disk, ...cache, titel: { ...(disk.titel ?? {}), ...cache.titel }, pv: { ...(disk.pv ?? {}), ...cache.pv } };
  fs.writeFileSync(CACHE_DATEI, JSON.stringify(cache));
}

// ---------- HTTP (poštuje Retry-After; nakon više odbijanja staje – ponovno pokretanje nastavlja iz cachea) ----------
class Gesperrt extends Error {}
const warte = (ms) => new Promise((r) => setTimeout(r, ms));
let zahtjeva = 0;
async function holeJson(url) {
  const pauzen = [5, 15, 45, 120]; // sekunde, ako Retry-After nema
  for (let versuch = 0; ; versuch++) {
    let res;
    try {
      zahtjeva++;
      res = await fetch(url, { headers: { "User-Agent": USER_AGENT, "Api-User-Agent": USER_AGENT, Accept: "application/json" } });
    } catch (e) {
      if (versuch >= pauzen.length) throw e;
      await warte(pauzen[versuch] * 1000);
      continue;
    }
    if (res.ok) return await res.json();
    const tekst = (await res.text().catch(() => "")).replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim().slice(0, 300);
    if (res.status !== 429 && res.status < 500) throw new Error(`HTTP ${res.status}: ${tekst}`);
    const ra = Number(res.headers.get("retry-after"));
    const sek = Number.isFinite(ra) && ra > 0 ? ra : pauzen[versuch] ?? 0;
    if (versuch >= pauzen.length || sek > 600) throw new Gesperrt(`HTTP ${res.status}${ra ? ` (Retry-After ${ra} s)` : ""}: ${tekst}`);
    console.log(`  Wikipedia: HTTP ${res.status}, čekam ${sek} s …`);
    await warte(sek * 1000);
  }
}

// ---------- članak + posjećenost, 50 naslova po upitu ----------
// cache.titel[upitani naslov] = { status: "ok" | "fehlt" | "mehrdeutig", artikel }
// cache.pv["<dan>|<članak>"] = pv_monat (medijan dnevnih pregleda zadnjih 60 dana × 30)
const pvKey = (artikel) => `${heute()}|${artikel}`;
function pvMonat(tage) {
  const w = Object.values(tage ?? {}).map((x) => x ?? 0);
  while (w.length < TAGE) w.push(0);
  w.sort((a, b) => a - b);
  return Math.round(((w[TAGE / 2 - 1] + w[TAGE / 2]) / 2) * 30);
}
async function abfragen(titelListe) {
  const offen = [...new Set(titelListe.filter((t) => t && !(t in cache.titel && (cache.titel[t].status !== "ok" || pvKey(cache.titel[t].artikel) in cache.pv))))];
  for (let i = 0; i < offen.length; i += 50) {
    const teil = offen.slice(i, i + 50);
    const basis = `${API}?action=query&format=json&formatversion=2&redirects=1&prop=pageprops|pageviews&ppprop=disambiguation&pvipdays=${TAGE}&titles=${encodeURIComponent(teil.join("|"))}`;
    const weiter = new Map(); // naslov → sljedeći naslov (normalizacija, preusmjeravanje)
    const seiten = new Map();
    let fortsetzung = "";
    for (let runde = 0; runde < 20; runde++) {
      const d = await holeJson(basis + fortsetzung);
      const q = d?.query ?? {};
      for (const n of q.normalized ?? []) weiter.set(n.from, n.to);
      for (const r of q.redirects ?? []) weiter.set(r.from, r.to);
      for (const p of q.pages ?? []) {
        const alt = seiten.get(p.title) ?? {};
        seiten.set(p.title, { ...alt, ...p, pageviews: { ...(alt.pageviews ?? {}), ...(p.pageviews ?? {}) } });
      }
      await warte(PAUSE_MS);
      if (!d?.continue) break;
      fortsetzung = "&" + new URLSearchParams(d.continue).toString();
    }
    for (const t of teil) {
      let x = t;
      for (let k = 0; k < 5 && weiter.has(x); k++) x = weiter.get(x);
      const p = seiten.get(x);
      if (!p || p.missing || p.invalid) cache.titel[t] = { status: "fehlt", artikel: null };
      else if (p.pageprops && "disambiguation" in p.pageprops) cache.titel[t] = { status: "mehrdeutig", artikel: p.title };
      else {
        cache.titel[t] = { status: "ok", artikel: p.title };
        cache.pv[pvKey(p.title)] = pvMonat(p.pageviews);
      }
    }
    cacheSpeichern();
    process.stdout.write(`  … ${Math.min(i + 50, offen.length)}/${offen.length} naslova\r`);
  }
  if (offen.length) process.stdout.write("\n");
}

async function main() {
  const z = { text: `${TAGE} dana do ${heute()}` };
  const dateien = alleFragen().filter((p) => path.basename(p, ".yaml").startsWith(FILTER));
  if (!dateien.length) throw new Error(`nema pitanja${FILTER ? ` za „${FILTER}“` : ""} u ${path.relative(B_APP, KATALOG).replace(/\\/g, "/")} – prvo npm run import`);
  const fragen = dateien.map((p) => ({ pfad: p, d: lesenYaml(p) }));

  // koji odgovori se obrađuju
  const auftrag = [];
  for (const f of fragen)
    for (const a of f.d.antworten ?? []) {
      if (!ALLE && a.pv_quelle === "wiki" && a.pv_monat != null) continue; // već izmjereno (ponovno: --alle)
      auftrag.push({ f, a });
    }
  console.log(`pageviews: ${fragen.length} pitanja, ${auftrag.length} odgovora za obradu (razdoblje ${z.text})`);
  if (!auftrag.length) return;

  // 1. članak i posjećenost: ručni `artikel` ima prednost, inače ime pa aliasi – u krugovima
  //    (prvi krug svi prvi kandidati, drugi krug drugi kandidat samo za neriješene …), 50 naslova po zahtjevu
  const kandidaten = (a) => (a.artikel && !NEU_AUFLOESEN ? [a.artikel] : [a.name, ...(a.aliase ?? [])]);
  const ergebnis = (a) => {
    for (const [i, t] of kandidaten(a).entries()) if (cache.titel[t]?.status === "ok") return { i, ...cache.titel[t] };
    return null;
  };
  try {
    const maxK = Math.max(...auftrag.map(({ a }) => kandidaten(a).length));
    for (let k = 0; k < maxK; k++) {
      const titel = auftrag.filter(({ a }) => !ergebnis(a) || k === 0).map(({ a }) => kandidaten(a)[k]).filter(Boolean);
      if (!titel.length) break;
      if (k > 0) console.log(`  krug ${k + 1} (aliasi): ${titel.length} naslova`);
      await abfragen(titel);
    }
  } catch (e) {
    if (!(e instanceof Gesperrt)) throw e;
    cacheSpeichern();
    console.error(`\npageviews: Wikipedia trenutno odbija zahtjeve (${e.message}).`);
    console.error("pageviews: dosad preuzeto je spremljeno – pričekaj (npr. sat vremena) i ponovno pokreni, nastavlja gdje je stao.");
    process.exit(2);
  }

  // 2. upis u odgovore
  const vergleich = []; // [excel, wiki] za izvješće
  const probleme = { fehlt: [], mehrdeutig: [] };
  for (const { f, a } of auftrag) {
    const treffer = ergebnis(a);
    const mehrdeutig = kandidaten(a).map((t) => cache.titel[t]).find((r) => r?.status === "mehrdeutig")?.artikel ?? null;
    // pv_quelle "zufall" / "rang" = privremena posjećenost (pageviews-zufall.mjs / schaetzung.mjs) – nije procjena
    // iz Excela ni mjerenje: zamjenjuje se mjerenjem, a ako članka nema, briše se (ne postaje pv_excel)
    const zufall = a.pv_quelle === "zufall" || a.pv_quelle === "rang";
    const alt = a.pv_quelle === "wiki" ? null : zufall ? a.pv_excel ?? null : a.pv_monat ?? a.pv_excel ?? null;
    delete a.pv_hinweis;
    if (treffer && pvKey(treffer.artikel) in cache.pv) {
      a.pv_monat = cache.pv[pvKey(treffer.artikel)];
      a.pv_quelle = "wiki";
      if (treffer.artikel !== a.name) a.artikel = treffer.artikel;
      else delete a.artikel;
      if (treffer.i > 0) a.pv_hinweis = "alias";
      delete a.pv_excel;
      if (alt != null) vergleich.push([alt, a.pv_monat]);
    } else {
      // ne miješati procjenu iz Excela s izmjerenim brojevima: pv_monat prazno, procjena ostaje kao pv_excel
      if (a.pv_quelle !== "wiki") {
        if (a.pv_monat != null && !zufall) a.pv_excel = a.pv_monat;
        a.pv_monat = null;
        delete a.pv_quelle;
      }
      a.pv_hinweis = mehrdeutig ? "mehrdeutig" : "fehlt";
      (mehrdeutig ? probleme.mehrdeutig : probleme.fehlt).push(`${f.d.code} ${a.code} ${a.name}${mehrdeutig ? ` → „${mehrdeutig}“` : ""}`);
    }
  }

  // 3. zapis
  let geschrieben = 0;
  const geaendert = new Set(auftrag.map(({ f }) => f));
  for (const f of geaendert) {
    // stalan redoslijed polja odgovora
    f.d.antworten = sortierenAntworten(
      f.d.antworten.map(({ code, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_excel, status, ...rest }) =>
        Object.fromEntries(Object.entries({ code, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_excel, status, ...rest }).filter(([, v]) => v !== undefined))
      )
    );
    f.d.pv_zeitraum = z.text;
    schreibenYaml(f.pfad, FRAGE_KOPF, f.d, { trocken: TROCKEN });
    geschrieben++;
  }

  // ---------- izvješće ----------
  const sve = fragen.flatMap((f) => f.d.antworten);
  const mitWiki = sve.filter((a) => a.pv_quelle === "wiki").length;
  const faktoren = vergleich.filter(([e, w]) => e > 0 && w > 0).map(([e, w]) => e / w).sort((a, b) => a - b);
  const med = (l) => (l.length ? l[Math.floor(l.length / 2)] : null);
  const zuMehrdeutig = probleme.mehrdeutig.length;
  // pregled rijetkosti: najčešći i najrjeđi odgovor po pitanju (za osjećaj)
  const beispiele = fragen.slice(0, 12).map((f) => {
    const l = f.d.antworten.filter((a) => a.pv_monat != null);
    if (!l.length) return `- ${f.d.code}: —`;
    const r = seltenheit(l.map((a) => a.pv_monat));
    const fmt = (i) => `${l[i].name} (${l[i].pv_monat}/mj., r ${r[i].toFixed(2)})`;
    return `- ${f.d.code} ${f.d.frage}: ${fmt(0)} … ${fmt(l.length - 1)}`;
  });
  const izvj = `# Posjećenost ${WIKI}.wikipedia – izvješće (${heute()})

Razdoblje: ${z.text} (medijan dnevnih pregleda × 30) · filtar: ${FILTER || "sve"}${TROCKEN ? " · **--trocken: YAML nije mijenjan**" : ""}

| | |
|---|---|
| Pitanja / odgovora u obradi | ${geaendert.size} / ${auftrag.length} |
| Odgovora s posjećenošću s Wikipedije (ukupno u filtru) | ${mitWiki} od ${sve.length} |
| Bez članka (\`pv_hinweis: fehlt\`) | ${probleme.fehlt.length} |
| Samo višeznačna stranica (\`pv_hinweis: mehrdeutig\`) | ${zuMehrdeutig} |
| Nađeno preko aliasa (\`pv_hinweis: alias\`) | ${sve.filter((a) => a.pv_hinweis === "alias").length} |
| Excel (ChatGPT) prema Wikipediji – medijan omjera | ${faktoren.length ? `${med(faktoren).toFixed(2)}× (${faktoren.length} usporedbi; 1,00 = isto)` : "—"} |

Za \`mehrdeutig\` i \`fehlt\`: u editoru upisati \`artikel\` (točan naslov članka, npr. „Essen (Stadt)“) ili ispraviti ime, pa ponovno \`npm run pageviews\`.

## Višeznačne stranice
${probleme.mehrdeutig.map((x) => `- ${x}`).join("\n") || "—"}

## Bez članka
${probleme.fehlt.map((x) => `- ${x}`).join("\n") || "—"}

## Primjeri rijetkosti (prvih 12 pitanja: najčešći … najrjeđi)
${beispiele.join("\n")}
`;
  fs.mkdirSync(KATALOG, { recursive: true });
  fs.writeFileSync(path.join(KATALOG, IZVJESCE), izvj);
  console.log(
    `pageviews: ${TROCKEN ? "--trocken, " : ""}zapisano pitanja ${TROCKEN ? 0 : geschrieben} · s Wikipedije ${mitWiki}/${sve.length} · bez članka ${probleme.fehlt.length} · višeznačno ${zuMehrdeutig}`
  );
  console.log(`pageviews: izvješće u ${path.relative(B_APP, path.join(KATALOG, IZVJESCE)).replace(/\\/g, "/")} (zahtjeva prema Wikipediji: ${zahtjeva})`);
}

main().catch((e) => {
  try {
    cacheSpeichern();
  } catch {}
  console.error(e instanceof Error ? e.message : e);
  process.exit(1);
});
