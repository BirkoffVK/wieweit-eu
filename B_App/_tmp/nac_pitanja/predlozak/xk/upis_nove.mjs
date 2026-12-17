// Kosovo nove nacionalne teme (16. 12. 2026): agenti/odgovori → Claudeov pregled → SQL ed 03 sq-XK (kao bauen.mjs sql).
import fs from "fs";
const PV = { 5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400 };
const norm = (s) => s.normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();
const VAN = new Set(["22.04.XK01", "15.03.XK01", "07.06.XK02", "16.05.XK01", "17.03.XK01"]);
const IZBACI = { "14.06.XK01": ["Noizy"], "04.02.XK01": ["Shpella e Mermerit"], "07.03.XK01": ["Conad"], "10.06.XK01": ["Radavci", "Dikanca", "Burimi"],
  "16.01.XK01": ["Baboo"], "24.02.XK02": ["sod"], "24.03.XK01": ["Sampo"], "21.05.XK02": ["Tërfil"] };
const DODAJ = { "07.03.XK01": [[4, "ETC", "ETC Market"], [4, "Spar", "Spar Kosova"]], "04.02.XK01": [[3, "Ujëvara e Drinit të Bardhë", "Ujevara e Drinit te Bardhe"], [3, "Shpella e Radavcit", "Shpella e Radavcit"]],
  "21.05.XK02": [[2, "Tërshërë", "Tershere"], [2, "Jonxhë", "Jonxhe"]], "13.01.XK01": [[3, "Martesa", ""]] };
const ALIAS_VAN = { "Shpella e Gadimes": [], "Fusha e Dukagjinit": ["Metohia"], "Dyshekë": ["Dyshemeja"], "Misër": ["Koruza"] };
const ALIAS_PLUS = { "Shpella e Gadimes": ["Shpella e Mermerit"] };
const out = [];
for (const f of fs.readdirSync("agenti/odgovori").sort()) {
  const code = f.replace(".txt", ""); const L = fs.readFileSync("agenti/odgovori/" + f, "utf8").split(/\r?\n/);
  if (L[0].startsWith("VAN") || VAN.has(code)) continue;
  const frage = L.find((l) => l.startsWith("PITANJE:")).slice(8).trim(), grenzen = (L.find((l) => l.startsWith("GRANICE:")) ?? "GRANICE:").slice(8).trim();
  let a = L.filter((l) => /^[1-5]\t/.test(l)).map((l) => { const s = l.split("\t"); return { b: +s[0], n: s[1].trim(), al: (s[2] ?? "").split(";").map((x) => x.trim()).filter(Boolean) }; });
  a = a.filter((y) => !(IZBACI[code] ?? []).includes(y.n));
  for (const [b, n, al] of DODAJ[code] ?? []) a.push({ b, n, al: al ? [al] : [] });
  for (const y of a) { y.al = y.al.filter((z) => !(ALIAS_VAN[y.n] ?? []).includes(z)).concat(ALIAS_PLUS[y.n] ?? []);
    y.al = [...new Map(y.al.filter((z) => norm(z) !== norm(y.n)).map((z) => [norm(z), z])).values()].slice(0, 5); }
  const seen = new Set(); a = a.filter((y) => !seen.has(norm(y.n)) && seen.add(norm(y.n)));
  a.forEach((y) => (y.j = false)); [...a].reverse().sort((p, r) => Math.abs(p.b - 3) - Math.abs(r.b - 3)).slice(0, 2).forEach((y) => (y.j = true));
  const top = a.map((y) => y.b).sort((p, r) => r - p).slice(0, 5);
  out.push({ code, frage, grenzen, leichtigkeit: Math.max(1, Math.min(10, Math.round((2 * top.reduce((s, v) => s + v, 0)) / top.length))), a });
}
const D = "2026-12-16", zg = "sq-XK", fr = [], ft = [], an = [], at = [];
for (const x of out) {
  fr.push({ zielgruppe: zg, edition: "03", code: x.code, gruppe: x.code.slice(0, 2), untergruppe: x.code.slice(0, 5), razina: "nac:XK", typ: "offen", komplett: false,
    kurzliste: false, leichtigkeit: x.leichtigkeit, aktiv: true, freigabe: false, status: "bereit", status_katalog: "Spremno", qa: "00", version: 1,
    antworten_art: "universal", geltung: "land:XK", quelle: `claude teme + sonnet liste + claude pregled ${D} (nacionalno XK, dopuna)`, quelle_sprache: "sq", stand: D, meta: {} });
  ft.push({ zielgruppe: zg, edition: "03", code: x.code, sprache: "sq", frage: x.frage, grenzen: x.grenzen || null, qa: "00", version: 1 });
  x.a.forEach((y, i) => { const c = `${x.code}_${String(i + 1).padStart(3, "0")}`;
    an.push({ zielgruppe: zg, edition: "03", code: c, frage_code: x.code, status: "Aktivno", aktiv: true, jackpot: y.j, qa: "00", version: 1, quelle_sprache: "sq" });
    at.push({ zielgruppe: zg, edition: "03", code: c, sprache: "sq", name: y.n.slice(0, 200), aliase: y.al, pv_monat: PV[y.b], pv_quelle: "schaetzung",
      pv_hinweis: `Sonnet / Claude poznatost 1–5, ${D}`, qa: "00", version: 1 }); });
}
const lit = (o) => "$j$" + JSON.stringify(o) + "$j$";
let s = "-- Kosovo: nove nacionalne teme (dopuna slabih ćelija), izdanje 03, bez odobrenja. Generira _tmp/nac_pitanja/predlozak/xk/upis_nove.mjs\nbegin;\n";
for (const [tab, rows] of [["katalog_fragen", fr], ["katalog_fragen_text", ft], ["katalog_antworten", an], ["katalog_antworten_text", at]]) {
  const st = Object.keys(rows[0]);
  s += `insert into public.${tab} (${st.join(", ")})\nselect ${st.join(", ")} from jsonb_populate_recordset(null::public.${tab}, ${lit(rows)}::jsonb)\non conflict do nothing;\n`;
}
fs.writeFileSync("C:/B_U_26/wieweit-eu/B_App/supabase/migrations/20261217002000_nac_xk_dopuna.sql", s + "commit;\n");
fs.writeFileSync("nove_final.json", JSON.stringify(out, null, 1));
console.log(out.length, "pitanja,", an.length, "odgovora"); for (const x of out) console.log(x.code, x.leichtigkeit, x.a.length);
