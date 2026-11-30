// Sprint 19 – duel-pitanja (odluke Kresimira 22. 11. 2026, A_Doku/AC_Sprint/19_Sprint_Duell.md, prompti 19a_Prompt_V9_…):
// uvoz Excel datoteka koje pravi ChatGPT (content/duell/eingang/duell_<paket>.xlsx) i provjera svih duel-pitanja.
//
//   npm run duell                     uvoz svih .xlsx iz content/duell/eingang/ → content/duell/<liga>/<paket>.yaml
//                                     (postoji li već: <paket>.neu.yaml – uređeno se ne pregazi) + izvještaj
//   npm run duell -- --ueberschreiben postojeći <paket>.yaml se prepisuje (samo ako u njemu još ništa nije odobreno)
//   npm run duell -- --pruefen        samo provjera svih content/duell/**/*.yaml (i testnih pitanja)
//   npm run duell -- --freigabe       uvoz kao gore; pitanja sa status ok i bez pogreške (F) odmah dobiju freigabe: true
//                                     (QA-Excel nakon drugog prolaza – odluka Kresimira 23. 11. 2026)
//
// Izvještaj: content/duell/pruefbericht.md (pogreške = pitanje ne ide u igru dok se ne ispravi; upozorenja = pogledati).
// U igru (baza, Sprint 19b) idu samo pitanja sa status ok, bez pogrešaka i s freigabe: true.
import fs from "node:fs";
import path from "node:path";
import XLSX from "xlsx";
import YAML from "yaml";
import { B_APP, heute } from "../lib/katalog.mjs";
import { spielPfade, spieleLaden } from "../../web/scripts/spiele.mjs";
// normalizacija kao u igri (web/lib/erkennen.ts normalisieren) – kopija, da editor ne uvozi .ts iz web/ (upozorenje Nodea)
const ARTIKEL = /^(der|die|das|den|dem|des|ein|eine|einen|einem|einer) /;
function normalisieren(s) {
  let t = String(s).toLowerCase().trim();
  t = t.replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss");
  t = t.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  t = t.replace(/[-–—_/.,;:!?'"„“”‚‘’()[\]{}&*]/g, " ");
  t = t.replace(/\s+/g, " ").trim();
  return t.replace(ARTIKEL, "");
}

const DUELL = path.join(B_APP, "content", "duell");
const EINGANG = path.join(DUELL, "eingang");
// 44-08: sve igre iz content/spiele.yaml (glavne i Regio) – nova igra bez izmjene koda
const LIGEN = spieleLaden(path.join(B_APP, "content")).spiele.map((s) => s.id);
const SPALTEN = [
  "liga", "paket", "nr", "katalog_code", "gruppe", "begriff_code", "begriff", "typ", "frage", "schwierigkeit",
  "a1_text", "a1_richtig", "a1_erklaerung", "a2_text", "a2_richtig", "a2_erklaerung",
  "a3_text", "a3_richtig", "a3_erklaerung", "a4_text", "a4_richtig", "a4_erklaerung", "quelle", "status", "hinweis",
];
const TYPEN = ["dazu", "nicht_dazu"];
const STATUS = ["ok", "unsicher", "uebersprungen"];
const STUFEN = ["leicht", "mittel", "schwer"];
const MAX_FRAGE = 140;
const MAX_ERKL = 200;

const args = process.argv.slice(2);
const NUR_PRUEFEN = args.includes("--pruefen");
const UEBERSCHREIBEN = args.includes("--ueberschreiben");
const FREIGABE = args.includes("--freigabe");

// ───────────── naši pojmovi (provjera kodova): Katalog DE i Regio ─────────────
function yamlDateien(dir) {
  if (!fs.existsSync(dir)) return [];
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...yamlDateien(p));
    else if (e.name.endsWith(".yaml") && !e.name.endsWith(".neu.yaml") && e.name !== "gruppen.yaml") out.push(p);
  }
  return out;
}
const BEGRIFFE = new Map(); // liga → Map(begriff_code → name)
function begriffeLaden() {
  // 44-08: Katalog svake igre po pravilu imena (spielPfade)
  const quellen = LIGEN.map((id) => [id, path.join(B_APP, "content", spielPfade(path.join(B_APP, "content"), id).katalog)]);
  for (const [liga, dir] of quellen) {
    const m = new Map();
    for (const f of yamlDateien(dir)) {
      let k;
      try {
        k = YAML.parse(fs.readFileSync(f, "utf8"));
      } catch {
        continue;
      }
      for (const a of k?.antworten ?? []) if (a?.code) m.set(String(a.code), String(a.name));
    }
    BEGRIFFE.set(liga, m);
  }
}
// ChatGPT može pisati kod s oznakom regije (npr. R1.01.01.05_003) – usporedba i bez nje
const codeNorm = (c) => String(c ?? "").trim().replace(/^R\d+\./i, "");

// ───────────── provjera jednog pitanja ─────────────
const gleich = (a, b) => normalisieren(String(a ?? "")) === normalisieren(String(b ?? ""));
function pruefen(f, liga) {
  const fehler = [];
  const warnungen = [];
  if (!LIGEN.includes(f.liga)) fehler.push(`liga „${f.liga}“ nepoznata`);
  if (liga && f.liga !== liga) fehler.push(`liga „${f.liga}“ ≠ liga paketa „${liga}“`);
  if (!STATUS.includes(f.status)) fehler.push(`status „${f.status}“ (dopušteno: ${STATUS.join(", ")})`);
  if (f.status === "uebersprungen") {
    if (!f.hinweis) warnungen.push("preskočeno bez razloga (hinweis)");
    return { fehler, warnungen };
  }
  if (!TYPEN.includes(f.typ)) fehler.push(`typ „${f.typ}“ (dazu | nicht_dazu)`);
  if (!f.frage) fehler.push("nema pitanja");
  else if (f.frage.length > MAX_FRAGE) warnungen.push(`pitanje dugo (${f.frage.length} znakova)`);
  if (f.schwierigkeit && !STUFEN.includes(f.schwierigkeit)) warnungen.push(`schwierigkeit „${f.schwierigkeit}“`);
  const a = f.antworten ?? [];
  if (a.length !== 4 || a.some((x) => !x.text)) fehler.push("treba točno 4 odgovora s tekstom");
  const norm = a.map((x) => normalisieren(String(x.text ?? "")));
  if (new Set(norm).size !== norm.length) fehler.push("odgovori se ponavljaju");
  const richtige = a.filter((x) => x.richtig);
  if (richtige.length !== 1) fehler.push(`točnih odgovora: ${richtige.length} (mora biti 1)`);
  else if (f.begriff && !gleich(richtige[0].text, f.begriff)) {
    // točan odgovor = pojam (prompt); blago: pojam sadržan u odgovoru ili obrnuto
    const r = normalisieren(richtige[0].text);
    const b = normalisieren(f.begriff);
    if (r.includes(b) || b.includes(r)) warnungen.push(`točan odgovor „${richtige[0].text}“ ≈ pojam „${f.begriff}“`);
    else fehler.push(`točan odgovor „${richtige[0].text}“ nije pojam „${f.begriff}“`);
  }
  let leer = 0;
  a.forEach((x, i) => {
    if (!x.erklaerung) fehler.push(`odgovor ${i + 1}: nema objašnjenja`);
    else if (x.erklaerung.length > MAX_ERKL) warnungen.push(`odgovor ${i + 1}: objašnjenje dugo (${x.erklaerung.length})`);
    // „X liegt nicht am Rhein.“ – samo niječe, ne daje činjenicu (prompt v2)
    if (x.erklaerung && !x.richtig && /\b(nicht|kein|keine|keinen|außerhalb)\b/i.test(x.erklaerung) && x.erklaerung.length < 70) leer++;
  });
  if (leer >= 2) warnungen.push(`${leer} objašnjenja samo niječu (bez nove činjenice)`);
  // pitanje ne smije otkriti odgovor
  if (f.frage && f.begriff && normalisieren(f.begriff).length >= 4 && normalisieren(f.frage).includes(normalisieren(f.begriff)))
    warnungen.push("pitanje sadrži pojam (otkriva odgovor?)");
  if (f.typ === "nicht_dazu" && f.frage && !/\b(nicht|kein|keine|keinen|keinem|keiner)\b/i.test(f.frage))
    warnungen.push("nicht_dazu bez „nicht/kein“ u pitanju");
  const laengen = a.map((x) => String(x.text ?? "").length).filter(Boolean);
  if (laengen.length === 4 && Math.max(...laengen) > 3 * Math.min(...laengen) && Math.max(...laengen) > 12)
    warnungen.push("odgovori vrlo različite duljine");
  if (!f.quelle) warnungen.push("nema izvora");
  if (f.status === "unsicher") warnungen.push(`ChatGPT nesiguran: ${f.hinweis || "(bez napomene)"}`);
  if (f.begriff_code && BEGRIFFE.size) {
    const m = BEGRIFFE.get(f.liga);
    if (m && m.size) {
      const name = m.get(String(f.begriff_code)) ?? m.get(codeNorm(f.begriff_code));
      if (name == null) warnungen.push(`begriff_code ${f.begriff_code} nije u našem katalogu`);
      else if (f.begriff && !gleich(name, f.begriff)) warnungen.push(`kod ${f.begriff_code} je kod nas „${name}“, ne „${f.begriff}“`);
    }
  }
  return { fehler, warnungen };
}

// ───────────── čitanje Excel datoteke ─────────────
const zuBool = (v) => v === 1 || v === true || /^(1|ja|yes|true|x|richtig)$/i.test(String(v ?? "").trim());
const txt = (v) => (v == null ? "" : String(v).replace(/\s+/g, " ").trim());
function excelLesen(datei) {
  const wb = XLSX.readFile(datei);
  const blatt = wb.Sheets["Fragen"] ?? wb.Sheets[wb.SheetNames[0]];
  const zeilen = XLSX.utils.sheet_to_json(blatt, { defval: "" });
  if (!zeilen.length) throw new Error("list „Fragen“ je prazan");
  const kopf = Object.keys(zeilen[0]).map((k) => k.trim().toLowerCase());
  const fehlend = SPALTEN.filter((s) => !kopf.includes(s));
  if (fehlend.length) throw new Error(`nedostaju stupci: ${fehlend.join(", ")}`);
  return zeilen.map((z0) => {
    const z = Object.fromEntries(Object.entries(z0).map(([k, v]) => [k.trim().toLowerCase(), v]));
    return {
      liga: txt(z.liga),
      paket: txt(z.paket),
      nr: Number(z.nr) || null,
      katalog_code: txt(z.katalog_code),
      gruppe: txt(z.gruppe),
      begriff_code: txt(z.begriff_code),
      begriff: txt(z.begriff),
      typ: txt(z.typ).toLowerCase(),
      frage: txt(z.frage),
      schwierigkeit: txt(z.schwierigkeit).toLowerCase(),
      antworten: [1, 2, 3, 4].map((i) => ({ text: txt(z[`a${i}_text`]), richtig: zuBool(z[`a${i}_richtig`]), erklaerung: txt(z[`a${i}_erklaerung`]) })),
      quelle: txt(z.quelle),
      status: txt(z.status).toLowerCase() || "ok",
      hinweis: txt(z.hinweis),
    };
  });
}

// ───────────── pisanje paketa ─────────────
const KOPF = (paket, datei) =>
  `# Wie weit? – duel-pitanja, paket ${paket} (Sprint 19). Izvor: ${datei} (ChatGPT, prompt A_Doku/AC_Sprint/19a_…).\n` +
  `# Točan odgovor = pojam. pruefung = pogreške (F) i upozorenja (W) iz uvoza. U igru samo status ok, bez F, freigabe: true.\n` +
  `# Uređuje se ovdje; ponovni uvoz piše <paket>.neu.yaml.\n`;
function paketSchreiben(paket, liga, datei, fragen) {
  const ziel = path.join(DUELL, liga, `${paket}.yaml`);
  fs.mkdirSync(path.dirname(ziel), { recursive: true });
  let pfad = ziel;
  if (fs.existsSync(ziel)) {
    const alt = YAML.parse(fs.readFileSync(ziel, "utf8"));
    const odobreno = (alt?.fragen ?? []).some((f) => f.freigabe === true);
    if (!UEBERSCHREIBEN || odobreno) pfad = ziel.replace(/\.yaml$/, ".neu.yaml");
  }
  const obj = { paket, liga, quelle_datei: path.basename(datei), importiert: heute(), fragen };
  fs.writeFileSync(pfad, KOPF(paket, path.basename(datei)) + YAML.stringify(obj, { lineWidth: 0 }));
  return pfad;
}

// ───────────── glavni dio ─────────────
begriffeLaden();
const bericht = [`# Duel-pitanja – izvještaj provjere (${heute()})`, ""];
const gesamt = { fragen: 0, ok: 0, unsicher: 0, uebersprungen: 0, fehler: 0, warnungen: 0, dazu: 0, nicht_dazu: 0 };
const pos = [0, 0, 0, 0];

function auswerten(titel, fragen, liga) {
  const zeilenF = [];
  const zeilenW = [];
  // raznolikost paketa (prompt v2): isto pitanje i isti netočni odgovor
  const fz = new Map();
  const dz = new Map();
  for (const f of fragen) {
    if (f.status === "uebersprungen" || !f.frage) continue;
    const k = normalisieren(f.frage);
    fz.set(k, (fz.get(k) ?? 0) + 1);
    for (const x of f.antworten ?? []) if (!x.richtig && x.text) dz.set(x.text, (dz.get(x.text) ?? 0) + 1);
  }
  const fgesehen = new Map();
  for (const f of fragen) {
    const { fehler, warnungen } = pruefen(f, liga);
    if (f.frage && f.status !== "uebersprungen") {
      const k = normalisieren(f.frage);
      fgesehen.set(k, (fgesehen.get(k) ?? 0) + 1);
      if (fgesehen.get(k) > 1) warnungen.push(`isto pitanje već ${fgesehen.get(k) - 1}× u paketu`);
    }
    f.pruefung = [...fehler.map((x) => `F: ${x}`), ...warnungen.map((x) => `W: ${x}`)];
    if (!f.pruefung.length) delete f.pruefung;
    gesamt.fragen++;
    gesamt[f.status] = (gesamt[f.status] ?? 0) + 1;
    if (TYPEN.includes(f.typ) && f.status !== "uebersprungen") gesamt[f.typ]++;
    const ri = (f.antworten ?? []).findIndex((x) => x.richtig);
    if (ri >= 0 && f.status !== "uebersprungen") pos[ri]++;
    if (fehler.length) gesamt.fehler++;
    if (warnungen.length) gesamt.warnungen++;
    const wer = `${f.id ?? f.nr ?? "?"} ${f.begriff ? `(${f.begriff})` : ""}`;
    if (fehler.length) zeilenF.push(`- ${wer}: ${fehler.join("; ")}`);
    if (warnungen.length) zeilenW.push(`- ${wer}: ${warnungen.join("; ")}`);
  }
  const oft = [...dz.entries()].filter(([, n]) => n > 3).sort((x, y) => y[1] - x[1]);
  const sch = {};
  for (const f of fragen) if (f.status !== "uebersprungen") sch[f.schwierigkeit || "?"] = (sch[f.schwierigkeit || "?"] ?? 0) + 1;
  bericht.push(
    `## ${titel}`,
    `${fragen.length} redaka · pogreške ${zeilenF.length} · upozorenja ${zeilenW.length}`,
    `Različitih pitanja: ${fz.size} od ${[...fz.values()].reduce((s, n) => s + n, 0)} · težina: ${Object.entries(sch).map(([k, n]) => `${k} ${n}`).join(", ")}`,
    ""
  );
  if (zeilenF.length) bericht.push("**Pogreške**", ...zeilenF, "");
  if (zeilenW.length) bericht.push("**Upozorenja**", ...zeilenW.slice(0, 300), zeilenW.length > 300 ? `- … i još ${zeilenW.length - 300}` : "", "");
}

if (NUR_PRUEFEN) {
  for (const datei of yamlDateien(DUELL)) {
    if (datei.includes(`${path.sep}eingang${path.sep}`)) continue;
    const d = YAML.parse(fs.readFileSync(datei, "utf8"));
    auswerten(path.relative(B_APP, datei), d?.fragen ?? [], null);
  }
} else {
  fs.mkdirSync(EINGANG, { recursive: true });
  const dateien = fs.readdirSync(EINGANG).filter((x) => /\.xlsx$/i.test(x) && !x.startsWith("~$"));
  if (!dateien.length) console.log(`duell: u ${path.relative(B_APP, EINGANG)} nema .xlsx datoteka`);
  for (const name of dateien.sort()) {
    const datei = path.join(EINGANG, name);
    let zeilen;
    try {
      zeilen = excelLesen(datei);
    } catch (e) {
      bericht.push(`## ${name}`, `**Datoteka se ne može uvesti:** ${e.message}`, "");
      console.log(`duell: ${name} – ${e.message}`);
      continue;
    }
    // 27. 11. 2026: paket = ime datoteke (duell_de_01_03_03.xlsx → de_01_03_03). Generator (duell-generator) u stupac „paket“ piše
    // ime grupe (de-01) za sve podgrupe, pa su se datoteke iste grupe međusobno pregazile (481 umjesto ~5.000 pitanja).
    const paket = name.replace(/^duell_|\.xlsx$/gi, "");
    const liga = zeilen.find((z) => z.liga)?.liga || "";
    if (!LIGEN.includes(liga)) {
      bericht.push(`## ${name}`, `**Nepoznata liga „${liga}“** – datoteka preskočena.`, "");
      continue;
    }
    const fragen = zeilen.map((z, i) => ({
      id: `duell_${paket}_${String(z.nr ?? i + 1).padStart(3, "0")}`,
      ...z,
      paket,
      freigabe: false,
    }));
    auswerten(`${name} → ${liga}/${paket}`, fragen, liga);
    let frei = 0;
    if (FREIGABE)
      for (const f of fragen)
        if (f.status === "ok" && !(f.pruefung ?? []).some((x) => x.startsWith("F:"))) { f.freigabe = true; frei++; }
    if (FREIGABE) bericht.push(`freigabe: true za ${frei} od ${fragen.length} pitanja (--freigabe)`, "");
    const pfad = paketSchreiben(paket, liga, datei, fragen);
    console.log(`duell: ${name} → ${path.relative(B_APP, pfad)} (${fragen.length} redaka${FREIGABE ? `, freigabe ${frei}` : ""})`);
  }
}

const p = gesamt.dazu + gesamt.nicht_dazu;
bericht.splice(
  2,
  0,
  `Ukupno ${gesamt.fragen} redaka: ok ${gesamt.ok} · unsicher ${gesamt.unsicher} · uebersprungen ${gesamt.uebersprungen} · ` +
    `s pogreškom ${gesamt.fehler} · s upozorenjem ${gesamt.warnungen}`,
  `Tipovi: dazu ${gesamt.dazu} · nicht_dazu ${gesamt.nicht_dazu}${p ? ` (${Math.round((100 * gesamt.dazu) / p)} % dazu)` : ""} · ` +
    `položaj točnog odgovora a1–a4: ${pos.join(" / ")}`,
  ""
);
fs.mkdirSync(DUELL, { recursive: true });
fs.writeFileSync(path.join(DUELL, "pruefbericht.md"), bericht.join("\n") + "\n");
console.log(
  `duell: ${gesamt.fragen} redaka · ok ${gesamt.ok} · unsicher ${gesamt.unsicher} · uebersprungen ${gesamt.uebersprungen} · ` +
    `pogreške ${gesamt.fehler} · upozorenja ${gesamt.warnungen} → content/duell/pruefbericht.md`
);
process.exit(gesamt.fehler ? 1 : 0);
