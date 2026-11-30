// Sprint 09c – lokalni editor baze pitanja (content/katalog). Samo na ovom računalu: sluša na 127.0.0.1.
//   npm run editor   →  http://localhost:8095
// Bez builda i bez dodatnih paketa: Node http + statične datoteke iz editor/public.
// Sprema izravno u YAML (isti format kao uvoz); git (Kresimir) čuva povijest.
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";
import { pathToFileURL } from "node:url";
import { offeneRegeln, uebernehmen } from "./lib/moderation.mjs";
import { EDITOR, B_APP, KATALOG, REGIO, SPIEL, SPIEL_NAME, HAUPT, START, EDITION, PLAN_ID, KAT_PREFIX, alleFragen, lesenYaml, schreibenYaml, FRAGE_KOPF, sortierenAntworten, fragePfad, heute, norm } from "./lib/katalog.mjs";

const PORT = Number(process.env.EDITOR_PORT || 8095);
const PUBLIC = path.join(EDITOR, "public");
const GRUPPEN = path.join(KATALOG, "gruppen.yaml");

export const BEREICHE = ["geografie", "natur", "essen", "sport", "kultur", "wissenschaft", "alltag", "offen"];
const STATUS = ["entwurf", "pruefen", "bereit", "verlaengern", "inaktiv"];
const TYP = ["geschlossen", "offen"];
const MODUS = ["hinfahrt", "rueckfahrt"];
const SCHWIERIGKEIT = ["leicht", "mittel", "schwer"];
const MIN = (q) => (q.komplett || q.kurzliste ? 0 : q.typ === "offen" ? 100 : 30);

// ---------- čitanje s cacheom po mtime ----------
const cache = new Map(); // pfad → { mtime, d }
function lesen(p) {
  const mtime = fs.statSync(p).mtimeMs;
  const c = cache.get(p);
  if (c && c.mtime === mtime) return c;
  const n = { mtime, d: lesenYaml(p) };
  cache.set(p, n);
  return n;
}
const gruppenLesen = () => (fs.existsSync(GRUPPEN) ? lesenYaml(GRUPPEN) ?? {} : {});

function uebersicht() {
  const gruppen = gruppenLesen();
  const fragen = alleFragen().map((p) => {
    const { d } = lesen(p);
    const a = d.antworten ?? [];
    const g = gruppen[d.gruppe] ?? {};
    return {
      code: d.code,
      gruppe: d.gruppe,
      untergruppe: d.untergruppe,
      frage: d.frage,
      status: d.status,
      bereich: d.bereich ?? null,
      bereich_eff: d.bereich ?? g.bereich ?? null,
      typ: d.typ ?? null,
      komplett: !!d.komplett,
      kurzliste: !!d.kurzliste,
      schwierigkeit: d.schwierigkeit ?? null,
      n: a.length,
      min: MIN(d),
      ohne_pv: a.filter((x) => x.pv_monat == null).length,
      fehlt: a.filter((x) => x.pv_hinweis === "fehlt").length,
      mehrdeutig: a.filter((x) => x.pv_hinweis === "mehrdeutig").length,
      grenzen: !!d.grenzen,
      raketen: a.filter((x) => x.jackpot).length,
      leichtigkeit: d.leichtigkeit ?? null,
      such: a.map((x) => [x.name, ...(x.aliase ?? [])].map(norm).join("|")).join("|"), // pretraga po odgovorima
      stand: d.stand ?? null,
      freigabe: d.freigabe === true,
      objave: (d.veroeffentlicht ?? []).length,
    };
  });
  return { gruppen, fragen, bereiche: BEREICHE, status: STATUS, regio: REGIO, edition: EDITION, spiel: SPIEL, spiel_name: SPIEL_NAME }; // 10b: Regio; izdanje; 44-08: igra
}

// ---------- provjera i spremanje pitanja ----------
function pruefen(neu, alt) {
  const fehler = [];
  if (neu.code !== alt.code) fehler.push("šifra se ne smije mijenjati");
  if (!String(neu.frage ?? "").trim()) fehler.push("pitanje je prazno");
  if (!STATUS.includes(neu.status)) fehler.push(`status: ${neu.status}`);
  if (neu.bereich != null && !BEREICHE.includes(neu.bereich)) fehler.push(`područje: ${neu.bereich}`);
  if (neu.typ != null && !TYP.includes(neu.typ)) fehler.push(`typ: ${neu.typ}`);
  if (neu.modus != null && !MODUS.includes(neu.modus)) fehler.push(`modus: ${neu.modus}`);
  if (neu.schwierigkeit != null && !SCHWIERIGKEIT.includes(neu.schwierigkeit)) fehler.push(`težina: ${neu.schwierigkeit}`);
  if (neu.leichtigkeit != null && !(Number.isInteger(neu.leichtigkeit) && neu.leichtigkeit >= 1 && neu.leichtigkeit <= 10)) fehler.push("lakoća mora biti 1–10");
  if (!Array.isArray(neu.antworten)) fehler.push("odgovori nedostaju");
  const codes = new Set();
  const namen = new Map();
  for (const a of neu.antworten ?? []) {
    if (!/^\d{2}\.\d{2}\.\d{2}_\d{3}$/.test(a.code ?? "") || !a.code.startsWith(neu.code + "_")) fehler.push(`šifra odgovora: ${a.code}`);
    if (codes.has(a.code)) fehler.push(`šifra odgovora dvaput: ${a.code}`);
    codes.add(a.code);
    if (!String(a.name ?? "").trim()) fehler.push(`${a.code}: ime je prazno`);
    for (const t of [a.name, ...(a.aliase ?? [])]) {
      const n = norm(t);
      if (n && namen.has(n) && namen.get(n) !== a.code) fehler.push(`„${t}“ dvaput (${namen.get(n)} i ${a.code})`);
      else if (n) namen.set(n, a.code);
    }
    if (a.pv_monat != null && !(Number.isInteger(a.pv_monat) && a.pv_monat >= 0)) fehler.push(`${a.code}: posjećenost mora biti cijeli broj`);
  }
  return fehler;
}

const leer = (v) => v == null || v === "";
function bereinigen(neu) {
  const s = (v) => (v == null ? null : String(v).trim() || null);
  const q = {
    ...neu,
    frage: String(neu.frage).trim(),
    grenzen: s(neu.grenzen),
    bereich: s(neu.bereich),
    typ: s(neu.typ),
    modus: s(neu.modus),
    schwierigkeit: s(neu.schwierigkeit),
    komplett: neu.komplett ? true : null,
    kurzliste: neu.kurzliste ? true : undefined,
  };
  q.antworten = sortierenAntworten(
    neu.antworten.map((a) => {
      const aliase = [...new Set((a.aliase ?? []).map((x) => String(x).trim()).filter(Boolean))];
      const o = { code: a.code, name: String(a.name).trim(), aliase };
      if (s(a.artikel) && s(a.artikel) !== o.name) o.artikel = s(a.artikel);
      o.pv_monat = a.pv_monat ?? null;
      for (const k of ["pv_quelle", "pv_hinweis", "pv_excel"]) if (!leer(a[k])) o[k] = a[k];
      o.status = a.status ?? null;
      for (const [k, v] of Object.entries(a)) if (!(k in o) && !leer(v) && !k.startsWith("_")) o[k] = v;
      return o;
    })
  );
  for (const k of Object.keys(q)) if (q[k] === undefined || k.startsWith("_")) delete q[k];
  q.stand = heute();
  return q;
}

function speichern(code, body) {
  const p = fragePfad(code);
  if (!fs.existsSync(p)) return [404, { fehler: ["pitanje ne postoji"] }];
  const { mtime, d: alt } = lesen(p);
  if (body._mtime != null && Math.abs(body._mtime - mtime) > 1) return [409, { fehler: ["datoteka je u međuvremenu promijenjena (npr. uvoz) – ponovno učitaj pitanje"] }];
  const fehler = pruefen(body, alt);
  if (fehler.length) return [422, { fehler }];
  const q = bereinigen(body);
  objavaPolja(q, alt);
  // Naše izmjene koje ponovni uvoz iz Excela poštuje (20. 11. 2026), po imenu odgovora:
  //   entfernt [{code, name}] – obrisani odgovori se ne vraćaju; umbenannt {ime iz Excela: naše ime} – preimenovanja
  const jetztNamen = new Set(q.antworten.map((a) => norm(a.name)));
  const jetztCodes = new Set(q.antworten.map((a) => a.code));
  const entfernt = new Map((alt.entfernt ?? []).filter((x) => x && typeof x === "object").map((x) => [x.code, x]));
  for (const a of alt.antworten ?? [])
    if (!jetztCodes.has(a.code) && !a.eigen) entfernt.set(a.code, { code: a.code, name: a.name });
  for (const [c, x] of entfernt) if (jetztNamen.has(norm(x.name))) entfernt.delete(c); // vraćen ručno
  if (entfernt.size) q.entfernt = [...entfernt.values()].sort((a, b) => a.code.localeCompare(b.code));
  else delete q.entfernt;
  const umbenannt = { ...(alt.umbenannt ?? {}) };
  const altPoCodu = new Map((alt.antworten ?? []).map((a) => [a.code, a]));
  for (const a of q.antworten) {
    const x = altPoCodu.get(a.code);
    if (!x || x.eigen || x.name === a.name) continue;
    const quelle = Object.keys(umbenannt).find((k) => umbenannt[k] === x.name) ?? x.name;
    if (quelle === a.name) delete umbenannt[quelle];
    else umbenannt[quelle] = a.name;
  }
  if (Object.keys(umbenannt).length) q.umbenannt = umbenannt;
  else delete q.umbenannt;
  schreibenYaml(p, FRAGE_KOPF, q);
  cache.delete(p);
  const n = lesen(p);
  return [200, { ...n.d, _mtime: n.mtime }];
}

// Objava (odluka Kresimira 20. 11. 2026): veroeffentlicht upisuje samo supabase:tage (editor ga ne mijenja);
// kad pitanje prijeđe u „bereit“ i još nije objavljeno, freigabe se postavlja samo; inače vrijedi kvačica u editoru.
function objavaPolja(q, alt) {
  const objave = alt?.veroeffentlicht ?? [];
  if (objave.length) q.veroeffentlicht = objave;
  else delete q.veroeffentlicht;
  if (q.status === "bereit" && alt?.status !== "bereit" && !objave.length) q.freigabe = true;
  else q.freigabe = q.freigabe === true;
  q.edition = alt?.edition ?? q.edition ?? EDITION;
}

// skupna promjena statusa (09f): pitanja s filtra u editoru
function statusSetzen({ codes, status }) {
  if (!STATUS.includes(status)) return [422, { fehler: [`status: ${status}`] }];
  let n = 0;
  for (const c of codes ?? []) {
    if (!/^\d{2}\.\d{2}\.\d{2}$/.test(c)) continue;
    const p = fragePfad(c);
    if (!fs.existsSync(p)) continue;
    const { d } = lesen(p);
    if (d.status === status) continue;
    const q = { ...d, status, stand: heute() };
    objavaPolja(q, d);
    schreibenYaml(p, FRAGE_KOPF, q);
    cache.delete(p);
    n++;
  }
  return [200, { geaendert: n }];
}

function gruppenSpeichern(body) {
  const g = gruppenLesen();
  for (const [k, v] of Object.entries(body ?? {})) {
    if (!g[k]) continue;
    if (v != null && !BEREICHE.includes(v)) return [422, { fehler: [`područje: ${v}`] }];
    g[k].bereich = v ?? null;
  }
  const kopf = " Wie weit? – grupe i podgrupe kataloga (uvoz iz „00 Katalog pitanja.xlsx“, Sprint 09a).\n bereich = jedno od 8 područja igre – mijenja se u editoru (Područja).";
  // Map: redoslijed 01…24
  schreibenYaml(GRUPPEN, kopf, new Map(Object.keys(g).sort().map((k) => [k, g[k]])));
  return [200, gruppenLesen()];
}

// ---------- izvoz za ChatGPT (produljenje popisa) ----------
function exportVerlaengern(codes) {
  const zeilen = [];
  for (const c of codes) {
    const p = fragePfad(c);
    if (!fs.existsSync(p)) continue;
    const { d } = lesen(p);
    const a = d.antworten ?? [];
    const zadnji = a.map((x) => Number(String(x.code).slice(-3))).reduce((m, x) => Math.max(m, x), 0);
    zeilen.push(
      `### ${d.code} – ${d.frage}`,
      d.grenzen ? `Granice: ${d.grenzen}` : null,
      `Postojećih odgovora: ${a.length} (cilj: barem ${Math.max(MIN(d), 30)}). Nove šifre počinju od ${d.code}_${String(zadnji + 1).padStart(3, "0")}.`,
      `Postojeći (ne ponavljati): ${a.map((x) => x.name).join("; ")}`,
      ""
    );
  }
  const kopf = `Zadatak: za svako pitanje niže dopuni popis točnih odgovora na njemačkom (samo NOVI odgovori, bez ponavljanja postojećih).
Vrati Excel u istom formatu kao dosad: list po podgrupi (GG.PP), stupci
Rang | Šifra odgovora | Šifra pitanja | Pitanje (DE) | Kanonski odgovor (DE) | Alias / Varijacije (DE) (odvojeno s ;) | Učestalost (DE Wiki / mj.) | Status
Šifre odgovora nastavljaju od navedenog broja. Učestalost može ostati prazna (editor je mjeri sam). Status: Pregled.

`;
  return kopf + zeilen.filter((x) => x != null).join("\n");
}

// ---------- pokretanje skripti (09c/09f) ----------
// editor: uvoz, posjećenost · web: provjera, plan, podaci za igru, dani u Supabase (pokreće Kresimir klikom)
const WEB = path.join(B_APP, "web");
const SKRIPTE = {
  import: { cwd: EDITOR, datei: "scripts/import.mjs", args: [] },
  pageviews: { cwd: EDITOR, datei: "scripts/pageviews.mjs", args: [] },
  pruefen: { cwd: WEB, datei: "scripts/pruefen.mjs", args: [] },
  plan: { cwd: WEB, datei: "scripts/plan.mjs", args: [] },
  "plan-alle": { cwd: WEB, datei: "scripts/plan.mjs", args: ["--ueberschreiben"] },
  data: { cwd: WEB, datei: "scripts/build-data.mjs", args: [] },
  "tage-probe": { cwd: WEB, datei: "scripts/supabase-tage.mjs", args: ["--trocken"] },
  tage: { cwd: WEB, datei: "scripts/supabase-tage.mjs", args: [] },
};
let laeuft = null;
function skripta(name) {
  return new Promise((resolve) => {
    if (laeuft) return resolve([409, { fehler: [`već radi: ${laeuft}`] }]);
    const sk = SKRIPTE[name];
    if (!sk) return resolve([404, { fehler: ["nepoznata skripta"] }]);
    if (!fs.existsSync(path.join(sk.cwd, sk.datei))) return resolve([404, { fehler: [`nema ${path.relative(B_APP, path.join(sk.cwd, sk.datei))}`] }]);
    laeuft = name;
    let out = "";
    const pr = spawn(process.execPath, [sk.datei, ...sk.args], { cwd: sk.cwd });
    pr.stdout.on("data", (b) => (out += b));
    pr.stderr.on("data", (b) => (out += b));
    pr.on("close", (code) => {
      laeuft = null;
      cache.clear();
      resolve([200, { code, out: out.replace(/\r/g, "\n").replace(/\n{2,}/g, "\n").slice(-60000) }]);
    });
  });
}

// ---------- zalihe (09f): spremna pitanja Kataloga po području i težini, potrošena u planu ----------
const START_DATUM = START; // Tag 1 igre iz content/spiele.yaml (44-08)
async function zalihen() {
  const { katalogLaden } = await import(pathToFileURL(path.join(WEB, "scripts", "katalog.mjs")).href);
  const K = katalogLaden(path.join(B_APP, "content"), REGIO, HAUPT); // 10b: --regio → katalog-regio/<ime>; 44-08: Katalog glavne igre
  // pitanja u postojećim danima plana
  const planDir = path.join(B_APP, "content", "plan", PLAN_ID);
  const imPlan = new Set();
  let tage = 0;
  if (fs.existsSync(planDir))
    for (const f of fs.readdirSync(planDir).filter((x) => /^tag-\d+\.yaml$/.test(x))) {
      tage++;
      const t = fs.readFileSync(path.join(planDir, f), "utf8");
      for (const m of t.matchAll(/kat_(?:[a-z]+_)?e\d{2}_\d{2}_\d{2}_\d{2}/g)) imPlan.add(m[0]); // sva izdanja
    }
  const zeilen = {};
  for (const b of BEREICHE) zeilen[b] = { leicht: [0, 0], mittel: [0, 0], schwer: [0, 0] }; // [spremno, slobodno]
  const status = {};
  for (const { k } of K.alle) status[k.status] = (status[k.status] ?? 0) + 1;
  for (const { k } of K.bereit) {
    if (!zeilen[k.bereich]) continue;
    const z = zeilen[k.bereich][k.schwierigkeit] ?? zeilen[k.bereich].mittel;
    z[0]++;
    if (!imPlan.has(k.id)) z[1]++;
  }
  // gruba procjena: dnevno po području 2 pitanja (Hin + Rück)
  const frei = (b) => Object.values(zeilen[b]).reduce((s, x) => s + x[1], 0);
  const tageKatalog = Math.min(...BEREICHE.map((b) => Math.floor(frei(b) / 2)));
  const bis = new Date(Date.parse(START_DATUM + "T12:00:00Z") + (tage - 1) * 864e5).toISOString().slice(0, 10);
  return { bereiche: BEREICHE, zeilen, status, alle: K.alle.length, bereit: K.bereit.length, imPlan: imPlan.size, ohneBereich: K.ohneBereich.length, tage, planBis: tage ? bis : null, tageKatalog };
}

// ---------- HTTP ----------
const TYPEN = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml" };
function senden(res, status, obj, typ = "application/json; charset=utf-8") {
  res.writeHead(status, { "Content-Type": typ, "Cache-Control": "no-store" });
  res.end(typeof obj === "string" ? obj : JSON.stringify(obj));
}
async function body(req) {
  let s = "";
  for await (const ch of req) {
    s += ch;
    if (s.length > 5e6) throw new Error("prevelik zahtjev");
  }
  return s ? JSON.parse(s) : {};
}

const server = http.createServer(async (req, res) => {
  try {
    // zaštita: samo s ovog računala i s vlastite stranice (ne iz drugih web-stranica u pregledniku)
    const host = (req.headers.host ?? "").split(":")[0];
    if (!["localhost", "127.0.0.1"].includes(host)) return senden(res, 403, { fehler: ["samo localhost"] });
    if (req.method !== "GET" && req.headers.origin && !/^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(req.headers.origin))
      return senden(res, 403, { fehler: ["strani origin"] });

    const url = new URL(req.url, "http://localhost");
    const p = url.pathname;
    let m;
    if (p === "/api/uebersicht" && req.method === "GET") return senden(res, 200, uebersicht());
    if ((m = p.match(/^\/api\/frage\/(\d{2}\.\d{2}\.\d{2})$/))) {
      if (req.method === "GET") {
        const fp = fragePfad(m[1]);
        if (!fs.existsSync(fp)) return senden(res, 404, { fehler: ["nema pitanja"] });
        const { mtime, d } = lesen(fp);
        return senden(res, 200, { ...d, _mtime: mtime });
      }
      if (req.method === "PUT") return senden(res, ...speichern(m[1], await body(req)));
    }
    if (p === "/api/status" && req.method === "POST") return senden(res, ...statusSetzen(await body(req)));
    if (p === "/api/gruppen" && req.method === "PUT") return senden(res, ...gruppenSpeichern(await body(req)));
    if (p === "/api/export/verlaengern" && req.method === "POST") {
      const { codes } = await body(req);
      return senden(res, 200, exportVerlaengern(codes ?? []), "text/plain; charset=utf-8");
    }
    if ((m = p.match(/^\/api\/run\/([\w-]+)$/)) && req.method === "POST") return senden(res, ...(await skripta(m[1])));
    if (p === "/api/zalihe" && req.method === "GET") return senden(res, 200, await zalihen());
    // 09d – odluke moderacije → YAML (Supabase s tajnim ključem iz web/.env.local, samo na serveru)
    if (p === "/api/moderation" && req.method === "GET") return senden(res, 200, await offeneRegeln());
    if ((m = p.match(/^\/api\/moderation\/(\d+)$/)) && req.method === "POST") {
      const { nurMarkieren } = await body(req);
      const r = await uebernehmen(m[1], { nurMarkieren: !!nurMarkieren });
      cache.clear();
      return senden(res, 200, r);
    }
    if (p.startsWith("/api/")) return senden(res, 404, { fehler: ["nepoznato"] });

    // statične datoteke
    const datei = path.normalize(path.join(PUBLIC, p === "/" ? "index.html" : p));
    if (!datei.startsWith(PUBLIC) || !fs.existsSync(datei) || fs.statSync(datei).isDirectory()) return senden(res, 404, "nije nađeno", "text/plain");
    return senden(res, 200, fs.readFileSync(datei, "utf8"), TYPEN[path.extname(datei)] ?? "text/plain");
  } catch (e) {
    return senden(res, 500, { fehler: [e instanceof Error ? e.message : String(e)] });
  }
});

server.listen(PORT, "127.0.0.1", () => {
  const baza = `${path.relative(B_APP, KATALOG).split(path.sep).join("/")} – igra ${SPIEL}`; // 44-08
  console.log(`editor: http://localhost:${PORT}  (baza: ${baza}, ${alleFragen().length} pitanja) – zaustavljanje: Ctrl+C`);
});
