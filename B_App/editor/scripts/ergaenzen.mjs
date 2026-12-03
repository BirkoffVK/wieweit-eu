// Sprint 53 – nadopuna popisa odgovora u Katalogu (prolaz 1: očite, svakodnevne riječi).
//   node scripts/ergaenzen.mjs export --gruppe 15 --aus <mapa>     ← <mapa>/15.txt: pitanja s postojećim odgovorima (ulaz za agenta)
//   node scripts/ergaenzen.mjs upis --datei <mapa>/15.tsv [--trocken] [--markierung p1]
//   node scripts/ergaenzen.mjs pruefung --datei <mapa>/15_pruef.tsv [--trocken] [--markierung p1]
// Prijedlozi (TSV): šifra pitanja <TAB> naziv [<TAB> alias1|alias2]; prazni retci i retci s # se preskaču.
// Upis samo dopisuje: nova šifra = najveći broj + 1, pv_monat: null (mjeri ga kasnije npm run pageviews), status: Aktivno,
// neu: <markierung>. Preskače naziv koji već postoji kao naziv ili alias (i neaktivni), po norm() kao igra, i varijante
// jednine/množine (Auto/Autos, Ei/Eier) – igra ih ionako prepoznaje kao isto.
// Provjereni prijedlozi (TSV nakon provjere agenta), tri vrste redaka:
//   OK   <TAB> šifra <TAB> naziv [<TAB> aliasi]      ← dopisuje se u postojeće pitanje
//   NEU  <TAB> šifra <TAB> nova formulacija [<TAB> granice]   ← šire sestrinsko pitanje (jedno po pitanju)
//   SIRE <TAB> šifra <TAB> naziv [<TAB> aliasi]      ← samo u novo šire pitanje
// Novo pitanje: sljedeća slobodna šifra u podgrupi; ostala polja od starog pitanja; odgovori = svi stari (nove šifre)
// + OK + SIRE; oznaka entstanden: { aus: <stara šifra>, prolaz: <markierung> }. Staro pitanje se ne mijenja osim OK.
import fs from "node:fs";
import path from "node:path";
import { alleFragen, argWert, FRAGE_KOPF, fragePfad, heute, lesenYaml, norm, schreibenYaml } from "../lib/katalog.mjs";

const befehl = process.argv[2];
const STATISTIK = argWert("--statistik"); // TSV: šifra, aktivni odgovori nakon upisa, novo pitanje (1/0), pitanje
const stat = [];
const aktiv = (ant) => ant.filter((a) => a.status !== "Neaktivno").length;
const TROCKEN = process.argv.includes("--trocken");

// moguće osnove riječi za usporedbu jednine/množine (grubo kao erkennen: padežni nastavci);
// dvije riječi su ista ako dijele barem jednu osnovu (Bein/Beine → bein, Ei/Eier → ei)
const ENDUNGEN = ["es", "en", "er", "e", "n", "s"];
const staemmeVon = (s) => {
  const t = norm(s);
  return [t, ...ENDUNGEN.filter((e) => t.endsWith(e) && t.length - e.length >= 2).map((e) => t.slice(0, -e.length))];
};

function exportieren() {
  const gruppe = argWert("--gruppe");
  const aus = argWert("--aus");
  if (!gruppe || !aus) throw new Error("treba --gruppe GG i --aus <mapa>");
  const zeilen = [];
  for (const p of alleFragen().filter((p) => path.basename(p).startsWith(gruppe + "."))) {
    const d = lesenYaml(p);
    zeilen.push(`## ${d.code} | ${d.frage}${d.grenzen ? ` | Grenzen: ${d.grenzen}` : ""}`);
    const namen = (d.antworten ?? []).map((a) => [a.name, ...(a.aliase ?? [])].join(" = "));
    zeilen.push(namen.join("; "), "");
  }
  fs.mkdirSync(aus, { recursive: true });
  const ziel = path.join(aus, `${gruppe}.txt`);
  fs.writeFileSync(ziel, zeilen.join("\n"));
  console.log(`${ziel}: ${zeilen.filter((z) => z.startsWith("## ")).length} pitanja`);
}

const nummer = (a) => Number(String(a.code).match(/_(\d+)$/)?.[1] ?? 0);
const istCode = (c) => /^\d{2}\.\d{2}\.\d{2}$/.test(c ?? "");
const aliasListe = (teil) => (teil ?? "").split("|").map((s) => s.trim()).filter(Boolean);

// dopisuje prijedloge u popis odgovora (mijenja ant); vraća [dodano, preskočeno]
function dazuschreiben(code, ant, liste, markierung) {
  const bekannt = new Set(ant.flatMap((a) => [a.name, ...(a.aliase ?? [])]).map(norm));
  const staemme = new Set(ant.flatMap((a) => [a.name, ...(a.aliase ?? [])]).flatMap(staemmeVon));
  let n = Math.max(0, ...ant.map(nummer));
  const breite = Math.max(3, ...ant.map((a) => String(a.code).split("_")[1]?.length ?? 3));
  let dazu = 0, doppelt = 0;
  for (const { name, aliase } of liste) {
    if (bekannt.has(norm(name)) || staemmeVon(name).some((s) => staemme.has(s))) {
      doppelt++;
      continue;
    }
    const eigeneAliase = [...new Set(aliase.filter((x) => norm(x) !== norm(name) && !bekannt.has(norm(x))))];
    n++;
    ant.push({ code: `${code}_${String(n).padStart(breite, "0")}`, name, aliase: eigeneAliase, pv_monat: null, status: "Aktivno", neu: markierung });
    for (const x of [name, ...eigeneAliase]) {
      bekannt.add(norm(x));
      for (const s of staemmeVon(x)) staemme.add(s);
    }
    dazu++;
  }
  return [dazu, doppelt];
}

function upisen() {
  const datei = argWert("--datei");
  const markierung = argWert("--markierung") ?? "p1";
  if (!datei) throw new Error("treba --datei <tsv>");
  const vorschlaege = new Map(); // šifra pitanja → [{ name, aliase }]
  let fehler = 0;
  for (const roh of fs.readFileSync(datei, "utf8").split(/\r?\n/)) {
    const z = roh.trim();
    if (!z || z.startsWith("#")) continue;
    const [code, name, aliasTeil] = z.split("\t").map((s) => s?.trim());
    if (!istCode(code) || !name) {
      console.log(`  ✗ neispravan redak: ${z}`);
      fehler++;
      continue;
    }
    if (!vorschlaege.has(code)) vorschlaege.set(code, []);
    vorschlaege.get(code).push({ name, aliase: aliasListe(aliasTeil) });
  }
  let neu = 0, doppelt = 0, fragen = 0;
  for (const [code, liste] of vorschlaege) {
    const p = fragePfad(code);
    if (!fs.existsSync(p)) {
      console.log(`  ✗ nema pitanja ${code}`);
      fehler++;
      continue;
    }
    const d = lesenYaml(p);
    const ant = d.antworten ?? [];
    const [dazu, dop] = dazuschreiben(code, ant, liste, markierung);
    doppelt += dop;
    if (!dazu) continue;
    d.antworten = ant;
    schreibenYaml(p, FRAGE_KOPF, d, { trocken: TROCKEN });
    neu += dazu;
    fragen++;
  }
  console.log(`${TROCKEN ? "[trocken] " : ""}${datei}: ${neu} novih odgovora u ${fragen} pitanja, ${doppelt} već postoji, ${fehler} grešaka`);
}

// sljedeća slobodna šifra u podgrupi (pamti i šifre zauzete u ovom pokretanju)
const vergeben = new Set();
function naechsterCode(untergruppe) {
  const dir = path.dirname(fragePfad(untergruppe + ".01"));
  const vorhanden = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.startsWith(untergruppe + ".")).map((f) => f.slice(0, 8)) : [];
  let n = Math.max(0, ...[...vorhanden, ...vergeben].filter((c) => c.startsWith(untergruppe + ".")).map((c) => Number(c.slice(6))));
  const code = `${untergruppe}.${String(n + 1).padStart(2, "0")}`;
  vergeben.add(code);
  return code;
}

function pruefungUpisen() {
  const datei = argWert("--datei");
  const markierung = argWert("--markierung") ?? "p1";
  if (!datei) throw new Error("treba --datei <tsv>");
  const fragen = new Map(); // šifra → { ok: [], sire: [], neu: { frage, grenzen } }
  const eintrag = (c) => fragen.get(c) ?? (fragen.set(c, { ok: [], sire: [], neu: null }), fragen.get(c));
  let fehler = 0;
  for (const roh of fs.readFileSync(datei, "utf8").split(/\r?\n/)) {
    const z = roh.trim();
    if (!z || z.startsWith("#")) continue;
    const [art, code, text, rest] = z.split("\t").map((s) => s?.trim());
    const A = (art ?? "").toUpperCase();
    if (!istCode(code) || !text || !["OK", "NEU", "SIRE"].includes(A)) {
      console.log(`  ✗ neispravan redak: ${z}`);
      fehler++;
      continue;
    }
    const e = eintrag(code);
    if (A === "OK") e.ok.push({ name: text, aliase: aliasListe(rest) });
    else if (A === "SIRE") e.sire.push({ name: text, aliase: aliasListe(rest) });
    else if (!e.neu) e.neu = { frage: text, grenzen: rest || null };
  }
  let ok = 0, okDoppelt = 0, okFragen = 0, neueFragen = 0, neueAntworten = 0;
  const neuListe = [];
  for (const [code, e] of fragen) {
    const p = fragePfad(code);
    if (!fs.existsSync(p)) {
      console.log(`  ✗ nema pitanja ${code}`);
      fehler++;
      continue;
    }
    const alt = lesenYaml(p);
    const altAnt = structuredClone(alt.antworten ?? []); // popis prije OK – osnova za novo pitanje
    if (e.ok.length) {
      const ant = alt.antworten ?? [];
      const [dazu, dop] = dazuschreiben(code, ant, e.ok, markierung);
      okDoppelt += dop;
      stat.push([code, aktiv(ant), 0, alt.frage]);
      if (dazu) {
        alt.antworten = ant;
        schreibenYaml(p, FRAGE_KOPF, alt, { trocken: TROCKEN });
        ok += dazu;
        okFragen++;
      }
    }
    if (e.sire.length && !e.neu) {
      console.log(`  ✗ ${code}: ${e.sire.length} SIRE bez NEU – preskočeno`);
      fehler++;
      continue;
    }
    if (!e.neu) continue;
    const neuCode = naechsterCode(alt.untergruppe ?? code.slice(0, 5));
    const breite = Math.max(3, String(altAnt.length + e.ok.length + e.sire.length).length);
    const ant = altAnt.map((a, i) => ({ ...a, code: `${neuCode}_${String(i + 1).padStart(breite, "0")}` }));
    const [dazu] = dazuschreiben(neuCode, ant, [...e.ok, ...e.sire], markierung);
    const { veroeffentlicht, antworten, ...felder } = alt;
    const d = {
      ...felder,
      code: neuCode,
      frage: e.neu.frage,
      grenzen: e.neu.grenzen ?? felder.grenzen ?? null,
      komplett: null,
      stand: heute(),
      frage_quelle: e.neu.frage,
      entstanden: { aus: code, prolaz: markierung },
      antworten: ant,
    };
    schreibenYaml(fragePfad(neuCode), FRAGE_KOPF, d, { trocken: TROCKEN });
    stat.push([neuCode, aktiv(ant), 1, e.neu.frage, code]);
    neueFragen++;
    neueAntworten += ant.length;
    neuListe.push(`${code} → ${neuCode}: ${e.neu.frage} (${ant.length} odgovora, ${dazu} novih)`);
  }
  for (const z of neuListe) console.log("  + " + z);
  if (STATISTIK) fs.appendFileSync(STATISTIK, stat.map((r) => r.join("\t") + "\n").join(""));
  console.log(
    `${TROCKEN ? "[trocken] " : ""}${datei}: OK ${ok} novih odgovora u ${okFragen} pitanja (${okDoppelt} već postoji); ` +
      `${neueFragen} novih pitanja s ukupno ${neueAntworten} odgovora; ${fehler} grešaka`
  );
}

if (befehl === "export") exportieren();
else if (befehl === "upis") upisen();
else if (befehl === "pruefung") pruefungUpisen();
else console.log("upotreba: export --gruppe GG --aus <mapa> | upis | pruefung --datei <tsv> [--trocken] [--markierung p1]");
