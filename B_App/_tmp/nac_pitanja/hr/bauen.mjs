// 87-11 nacionalna pitanja HR (ed_03): odabir1 + odabir2 + sirovo3 → Claudeovi ispravci → final/hr.json + SQL (migrations/20261214130000_nac_hr_ed03_NN.sql)
//   node bauen.mjs
import fs from "node:fs";
import path from "node:path";

const D = path.dirname(new URL(import.meta.url).pathname.replace(/^\/(\w:)/, "$1"));
const rd = (f) => JSON.parse(fs.readFileSync(path.join(D, f), "utf8"));
const ZG = "hr-HR", ED = "03", RAZINA = "nac:HR", DANAS = "2026-12-14";
const PV = { 5: 100000, 4: 30000, 3: 8000, 2: 2000, 1: 400 };

const r12 = [...rd("odabir1.json"), ...rd("odabir2.json")];
const r3 = rd("sirovo3.json");
const a = (n, b = 3, al = "") => ({ n, al, b, j: false });
const nadji = (l, t) => { const q = l.find((x) => x.frage.includes(t)); if (!q) throw new Error("nema: " + t); return q; };
const van = (q, ...imena) => { q.a = q.a.filter((x) => !imena.includes(x.n)); };
const dodaj = (q, ...nova) => { for (const x of nova) if (!q.a.some((y) => y.n.toLowerCase() === x.n.toLowerCase())) q.a.push(x); };

// --- krug 1 + 2: cijela pitanja van
const VAN = ["aplikaciju za plaćanje", "pticu koju se može vidjeti uz hrvatsku obalu"];
let L = r12.filter((q) => !VAN.some((t) => q.frage.includes(t)));
// --- ispravci (Claude, 14. 12.)
let q = nadji(L, "TV seriju ili emisiju koju su");
q.frage = "Navedi hrvatsku TV seriju."; q.gr = "Igrane i humoristične serije hrvatske produkcije; strane serije se ne računaju.";
q.a = q.a.filter((x) => ["Naša mala klinika", "Larin izbor"].includes(x.n));
dodaj(q, a("Gruntovčani", 4), a("Smogovci", 4), a("Malo misto", 4), a("Kuda idu divlje svinje", 3), a("Bitange i princeze", 4), a("Zabranjena ljubav", 3),
  a("Kud puklo da puklo", 3), a("Naši i vaši", 3), a("Ne daj se Nina", 3), a("Stipe u gostima", 3));
q = nadji(L, "internetsku tražilicu");
q.frage = "Navedi hrvatski internetski portal."; q.gr = "Informativni i zabavni portali iz Hrvatske; strane stranice i tražilice se ne računaju.";
van(q, "Google", "Wikipedija", "Bing", "DuckDuckGo", "Yahoo", "Ecosia");
dodaj(q, a("Telegram.hr", 3), a("Tportal", 3), a("Dnevnik.hr", 3), a("Večernji.hr", 3, "Vecernji.hr"));
van(nadji(L, "kartašku igru"), "poker", "uno", "bridž", "remi", "crni Petar");
q = nadji(L, "glazbeni instrument koji se svira");
q.frage = "Navedi narodni glazbeni instrument iz Hrvatske."; q.gr = "Instrumenti hrvatske narodne glazbe; moderni instrumenti (gitara, klavir …) se ne računaju.";
van(q, "gitara", "violina", "klavir", "bubanj", "bas-gitara", "truba", "saksofon", "klavijature", "kontrabas");
q = nadji(L, "vjetar ili vremensku pojavu");
q.frage = "Navedi vjetar na Jadranu."; q.gr = "Vjetrovi na hrvatskoj obali s domaćim nazivom; ostale vremenske pojave se ne računaju.";
q.a = q.a.filter((x) => ["bura", "jugo", "maestral", "levant", "tramontana", "gregal", "garbin"].includes(x.n));
dodaj(q, a("lebić", 2, "lebic"), a("oštro", 2, "ostro"), a("burin", 2));
van(nadji(L, "kobasicu ili suhomesnati"), "hrenovka", "sremska kobasica");
dodaj(nadji(L, "nebesko tijelo"), a("Kumova slama", 3, "Kumovska slama"));
dodaj(nadji(L, "božićnog ukrašavanja"), a("božićna pšenica", 4, "bozicna psenica; pšenica"), a("licitarsko srce", 3, "licitar"));
dodaj(nadji(L, "jugoslavenski auto"), a("Yugo", 4, "Jugo; Zastava Yugo"));

// --- krug 3: ispravci i početni odgovori
q = nadji(r3, "slatkiš"); van(q, "Najlepše želje");
dodaj(q, a("Životinjsko carstvo", 4), a("Kiki", 4), a("Domaćica", 4, "Domacica"), a("Bronhi", 3), a("Dorina", 3), a("Griotte", 3));
q = nadji(r3, "hrvatski sir"); van(q, "Međimurski sir"); dodaj(q, a("Lički škripavac", 3, "škripavac; Licki skripavac"), a("Sir iz mišine", 3, "sir iz misine"), a("Krčki sir", 2, "Krcki sir"));
q = nadji(r3, "hrvatsko pivo"); van(q, "Zlatni dukat"); dodaj(q, a("Pan", 3), a("Velebitsko", 3));
q = nadji(r3, "mineralnu vodu"); van(q, "Cockta"); dodaj(q, a("Studena", 3), a("Pipi", 3));
q = nadji(r3, "slavonsko jelo"); van(q, "Sarma"); dodaj(q, a("Šaran na rašljama", 3, "Saran na rasljama"));
dodaj(nadji(r3, "marku odjeće"), a("Galeb", 3), a("Kroata", 2, "Croata"));
dodaj(nadji(r3, "lik iz hrvatske TV serije"), a("Dudek", 4, "Đuro Dudek"));
dodaj(nadji(r3, "TV voditelja"), a("Tarik Filipović", 4, "Tarik Filipovic"), a("Duško Ćurlić", 3, "Dusko Curlic"), a("Antonija Blaće", 3, "Antonija Blace"), a("Mirko Fodor", 3));
dodaj(nadji(r3, "Euroviziji"), a("Maja Blagdan", 3), a("Danijela", 3, "Danijela Martinović"), a("Let 3", 4), a("Jacques Houdek", 3), a("Nina Badrić", 3, "Nina Badric"));
dodaj(nadji(r3, "svadbi"), a("Cesarica", 4), a("Neka mi ne svane", 4), a("Ne dirajte mi ravnicu", 3));
dodaj(nadji(r3, "brojalicu"), a("Kolo kolo naokolo", 4), a("Ide maca oko tebe", 3));
q = nadji(r3, "sveca zaštitnika"); van(q, "Sveti Šimun");
dodaj(q, a("Sveta Stošija", 3, "Sv. Stošija; Stosija"), a("Sveti Jakov", 2, "Sv. Jakov"), a("Sveti Kvirin", 2, "Sv. Kvirin"));
dodaj(nadji(r3, "olimpijskom medaljom"), a("Dražen Petrović", 4, "Drazen Petrovic"), a("Goran Ivanišević", 4, "Ivanisevic"), a("Ivica Kostelić", 4, "Kostelic"),
  a("Sara Kolak", 3), a("Duje Draganja", 3), a("Martin Sinković", 3, "Sinković"), a("Valent Sinković", 3), a("Mate Pavić", 3, "Pavic"), a("Nikola Mektić", 3, "Mektic"),
  a("Josip Glasnović", 2, "Glasnovic"), a("Filip Hrgović", 2, "Hrgovic"));
dodaj(nadji(r3, "nacionalni simbol"), a("dalmatinac", 3), a("licitarsko srce", 3, "licitar"), a("glagoljica", 3));
dodaj(nadji(r3, "lik iz hrvatske književnosti"), a("Regoč", 3, "Regoc"), a("Koko", 3), a("Grga Čvarak", 3, "Grga Cvarak"), a("Petrica Kerempuh", 3),
  a("Filip Latinovicz", 3), a("Stribor", 2));
dodaj(nadji(r3, "baku ili djeda"), a("nono", 4), a("did", 3), a("baba", 4), a("deda", 3));
dodaj(nadji(r3, "talijanskog podrijetla"), a("pomidor", 4), a("bevanda", 3), a("ponistra", 3), a("šugaman", 3, "sugaman"), a("piron", 3), a("kušin", 2, "kusin"));
L = [...L, ...r3];

// --- rakete: točno 2 (gdje ≥ 2 odgovora); ako nije, dvije srednje poznate s kraja liste
for (const x of L) {
  if (x.a.filter((y) => y.j).length === 2 || x.a.length < 2) continue;
  x.a.forEach((y) => (y.j = false));
  const kand = [...x.a].reverse().sort((p, r) => Math.abs(p.b - 3) - Math.abs(r.b - 3)).slice(0, 2);
  kand.forEach((y) => (y.j = true));
}

// --- šifre GG.PP.HRnn
const po = {};
const out = L.map((x) => {
  const pod = x.pod.trim();
  po[pod] = (po[pod] ?? 0) + 1;
  const code = `${pod}.HR${String(po[pod]).padStart(2, "0")}`;
  const top = x.a.map((y) => y.b).sort((p, r) => r - p).slice(0, 5);
  return {
    code, gruppe: pod.slice(0, 2), untergruppe: pod, frage: x.frage.trim(), grenzen: (x.gr ?? "").trim(),
    leichtigkeit: Math.max(1, Math.min(10, Math.round((2 * top.reduce((s, v) => s + v, 0)) / Math.max(top.length, 1)))),
    antworten: x.a.map((y, i) => ({
      nr: String(i + 1).padStart(3, "0"), name: y.n.slice(0, 200),
      aliase: (y.al ?? "").split(";").map((s) => s.trim()).filter((s) => s && s.toLowerCase() !== y.n.toLowerCase()),
      pv: PV[y.b] ?? 400, j: !!y.j,
    })),
  };
});
fs.mkdirSync(path.join(D, "final"), { recursive: true });
fs.writeFileSync(path.join(D, "final", "hr.json"), JSON.stringify(out, null, 1));
console.log(`hr ed_03: ${out.length} novih pitanja, ${out.reduce((s, x) => s + x.antworten.length, 0)} odgovora; bez odgovora: ${out.filter((x) => !x.antworten.length).map((x) => x.code)}`);

// --- SQL
const fr = [], ft = [], an = [], at = [];
for (const x of out) {
  fr.push({ zielgruppe: ZG, edition: ED, code: x.code, gruppe: x.gruppe, untergruppe: x.untergruppe, razina: RAZINA, typ: "offen", komplett: false, kurzliste: false,
    leichtigkeit: x.leichtigkeit, aktiv: true, freigabe: false, status: "bereit", status_katalog: "Spremno", qa: "00", version: 1, antworten_art: "universal",
    geltung: "land:HR", quelle: `haiku + claude ${DANAS} (nacionalno HR, 87-11)`, quelle_sprache: "hr", stand: DANAS, meta: {} });
  ft.push({ zielgruppe: ZG, edition: ED, code: x.code, sprache: "hr", frage: x.frage, grenzen: x.grenzen || null, qa: "00", version: 1 });
  for (const y of x.antworten) {
    an.push({ zielgruppe: ZG, edition: ED, code: `${x.code}_${y.nr}`, frage_code: x.code, status: "Aktivno", aktiv: true, jackpot: y.j, qa: "00", version: 1, quelle_sprache: "hr" });
    at.push({ zielgruppe: ZG, edition: ED, code: `${x.code}_${y.nr}`, sprache: "hr", name: y.name, aliase: y.aliase, pv_monat: y.pv, pv_quelle: "schaetzung",
      pv_hinweis: `Haiku / Claude poznatost 1–5, ${DANAS}`, qa: "00", version: 1 });
  }
}
const lit = (o) => "$j$" + JSON.stringify(o) + "$j$";
const mig = path.join(D, "..", "..", "..", "supabase", "migrations");
let n = 0;
for (const [tab, rows] of [["katalog_fragen", fr], ["katalog_fragen_text", ft], ["katalog_antworten", an], ["katalog_antworten_text", at]]) {
  n++;
  const st = Object.keys(rows[0]);
  const s = `-- 87-11 nacionalna pitanja HR, izdanje 03: ${tab} (${rows.length} redaka) – Haiku agenti + Claudeov pregled 14. 12. 2026, bez odobrenja\n` +
    `insert into public.${tab} (${st.join(", ")})\nselect ${st.join(", ")} from jsonb_populate_recordset(null::public.${tab}, ${lit(rows)}::jsonb)\non conflict do nothing;\n`;
  fs.writeFileSync(path.join(mig, `20261214130000_nac_hr_ed03_${String(n).padStart(2, "0")}.sql`), s);
  console.log(`${n} ${tab}: ${rows.length} redaka, ${(Buffer.byteLength(s) / 1e6).toFixed(2)} MB`);
}
