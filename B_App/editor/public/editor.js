// Wie weit? – editor (Sprint 09c). Vanilla JS, bez builda.
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const normS = (s) =>
  String(s ?? "").toLowerCase().replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss").normalize("NFD").replace(/[̀-ͯ]/g, "");

const STATUS_TXT = { entwurf: "nacrt", pruefen: "provjera", bereit: "spremno", verlaengern: "produljiti", inaktiv: "neaktivno" };
let U = null; // pregled sa servera
let aktiv = null; // otvoreno pitanje (kopija za uređivanje)
let geaendert = false;

async function api(pfad, opt = {}) {
  const res = await fetch(pfad, { headers: { "Content-Type": "application/json" }, ...opt, body: opt.body ? JSON.stringify(opt.body) : undefined });
  const typ = res.headers.get("content-type") ?? "";
  const data = typ.includes("json") ? await res.json() : await res.text();
  if (!res.ok) throw new Error((data.fehler ?? [String(data)]).join(" · "));
  return data;
}
function meldung(text, art = "info") {
  const m = $("#meldung");
  m.textContent = text;
  m.className = art;
  m.hidden = !text;
  clearTimeout(meldung.t);
  if (text && art !== "fehler") meldung.t = setTimeout(() => (m.hidden = true), 4000);
}

// rijetkost kao u igri (09): r = 1 − ln(1 + 100·udio)/ln(101); bez posjećenosti = 0,95
function seltenheit(antworten) {
  const summe = antworten.reduce((s, a) => s + (a.pv_monat ?? 0), 0);
  return antworten.map((a) => (a.pv_monat == null || summe <= 0 ? 0.95 : 1 - Math.log(1 + (100 * a.pv_monat) / summe) / Math.log(101)));
}
const kmProzent = (r) => 1.5 + 11 * r;
// ključevi „10“–„24“ u JS objektu idu ispred „01“–„09“ → uvijek sortirati
const sortiert = (o) => Object.entries(o ?? {}).sort(([a], [b]) => a.localeCompare(b));

// ---------- pregled ----------
async function laden() {
  U = await api("/api/uebersicht");
  if (U.regio || U.edition) {
    // Sprint 10b: --regio <ime> – Regio pitanja; izdanje (--edition, zadano 01) uvijek u naslovu
    const t = `Editor · ${U.spiel_name ?? (U.regio ? `Regio ${U.regio}` : "")} · izdanje ${U.edition ?? "01"}`; // 44-08: igra koja se uređuje
    document.title = `WieWeit? – ${t}`;
    document.querySelector("h1 span").textContent = t;
  }
  const gr = $("#f-gruppe");
  gr.innerHTML = `<option value="">sve grupe</option>` + sortiert(U.gruppen).map(([k, g]) => `<option value="${k}">${k} ${esc(g.name)}</option>`).join("");
  $("#f-status").innerHTML = `<option value="">svi statusi</option>` + U.status.map((s) => `<option value="${s}">${STATUS_TXT[s]}</option>`).join("");
  $("#sammel-status").innerHTML = U.status.map((s) => `<option value="${s}"${s === "bereit" ? " selected" : ""}>→ ${STATUS_TXT[s]}</option>`).join("");
  $("#f-bereich").innerHTML = `<option value="">sva područja</option><option value="-">bez područja</option>` + U.bereiche.map((b) => `<option>${b}</option>`).join("");
  filterLaden();
  untergruppen();
  liste();
  zahlen();
}
function untergruppen() {
  const g = $("#f-gruppe").value;
  const ug = g ? U.gruppen[g]?.untergruppen ?? {} : {};
  const alt = $("#f-untergruppe").value;
  $("#f-untergruppe").innerHTML = `<option value="">sve podgrupe</option>` + sortiert(ug).map(([k, u]) => `<option value="${k}">${k} ${esc(u.name)}</option>`).join("");
  if (alt && ug[alt]) $("#f-untergruppe").value = alt;
}
function zahlen() {
  const f = U.fragen;
  const nach = (s) => f.filter((x) => x.status === s).length;
  $("#zahlen").innerHTML = `${f.length} pitanja · <b>${nach("bereit")}</b> spremno · ${nach("verlaengern")} produljiti · ${f.reduce((s, x) => s + x.n, 0)} odgovora`;
}
const FILTER_IDS = ["f-suche", "f-gruppe", "f-untergruppe", "f-status", "f-bereich", "f-kurz", "f-ohnepv", "f-grenzen"];
function filterSpeichern() {
  const o = {};
  for (const id of FILTER_IDS) o[id] = $("#" + id).type === "checkbox" ? $("#" + id).checked : $("#" + id).value;
  try {
    localStorage.setItem("editor-filter", JSON.stringify(o));
  } catch {}
}
function filterLaden() {
  let o = {};
  try {
    o = JSON.parse(localStorage.getItem("editor-filter") ?? "{}");
  } catch {}
  for (const id of FILTER_IDS) if (id in o && id !== "f-untergruppe") $("#" + id)[$("#" + id).type === "checkbox" ? "checked" : "value"] = o[id];
  untergruppen();
  if (o["f-untergruppe"]) $("#f-untergruppe").value = o["f-untergruppe"];
}
function gefiltert() {
  const q = normS($("#f-suche").value.trim());
  const g = $("#f-gruppe").value, ug = $("#f-untergruppe").value, st = $("#f-status").value, be = $("#f-bereich").value;
  const kurz = $("#f-kurz").checked, ohne = $("#f-ohnepv").checked, ohneG = $("#f-grenzen").checked;
  return U.fragen.filter(
    (x) =>
      (!g || x.gruppe === g) &&
      (!ug || x.untergruppe === ug) &&
      (!st || x.status === st) &&
      (!be || (be === "-" ? !x.bereich_eff : x.bereich_eff === be)) &&
      (!kurz || x.n < x.min) &&
      (!ohne || x.ohne_pv > 0) &&
      (!ohneG || !x.grenzen) &&
      (!q || x.code.startsWith(q) || normS(x.frage).includes(q) || x.such.includes(q))
  );
}
function liste() {
  const l = gefiltert();
  $("#f-anzahl").textContent = `${l.length} pitanja`;
  $("#liste").innerHTML = l
    .map(
      (x) => `<li data-code="${x.code}" class="${aktiv?.code === x.code ? "aktiv" : ""}">
      <div><b>${x.code}</b> <span class="st st-${x.status}">${STATUS_TXT[x.status] ?? x.status}</span></div>
      <div class="frage">${esc(x.frage)}</div>
      <div class="leise klein">${x.n} odg.${x.n < x.min ? ` <span class="warn">&lt; ${x.min}</span>` : ""}${x.ohne_pv ? ` · ${x.ohne_pv} bez pv` : ""}${x.bereich_eff ? ` · ${x.bereich_eff}` : ""}${x.komplett ? " · komplett" : ""}${x.raketen !== 2 ? ` · <span class="warn">🚀 ${x.raketen}</span>` : ""}</div>
    </li>`
    )
    .join("");
}

// ---------- detalj ----------
async function oeffnen(code) {
  if (geaendert && !confirm("Ima nespremljenih izmjena. Odbaciti ih?")) return;
  aktiv = await api(`/api/frage/${code}`);
  geaendert = false;
  detail();
  $$("#liste li").forEach((li) => li.classList.toggle("aktiv", li.dataset.code === code));
  history.replaceState(null, "", `#${code}`);
}
const opt = (liste, wert, leerTxt) => (leerTxt != null ? `<option value="">${leerTxt}</option>` : "") + liste.map((v) => `<option value="${v}"${v === wert ? " selected" : ""}>${STATUS_TXT[v] ?? v}</option>`).join("");

function detail() {
  const q = aktiv;
  const g = U.gruppen[q.gruppe] ?? {};
  const ug = g.untergruppen?.[q.untergruppe] ?? {};
  const r = seltenheit(q.antworten);
  const min = q.komplett || q.kurzliste ? 0 : q.typ === "offen" ? 100 : 30;
  $("#detail").innerHTML = `
  <div class="kopf">
    <div class="leise">${q.code} · ${esc(g.name ?? "")} › ${esc(ug.name ?? "")}${q.quelle ? ` · <span title="izvor">${esc(q.quelle)}</span>` : ""}</div>
    <div class="aktionen"><span id="dirty" class="leise"></span><button id="speichern">Spremi</button></div>
  </div>
  <label>Pitanje (DE) <input id="d-frage" value="${esc(q.frage)}"></label>
  <label>Granice – što vrijedi (igrač vidi) <input id="d-grenzen" value="${esc(q.grenzen ?? "")}" placeholder="npr. samo samostalni gradovi, bez kotara"></label>
  <div class="raster">
    <label>Status <select id="d-status">${opt(U.status, q.status)}</select></label>
    <label>Područje <select id="d-bereich">${opt(U.bereiche, q.bereich, `iz grupe${g.bereich ? ` (${g.bereich})` : " (—)"}`)}</select></label>
    <label>Tip <select id="d-typ">${opt(["geschlossen", "offen"], q.typ, "—")}</select></label>
    <label>Težina <select id="d-schwierigkeit">${opt(["leicht", "mittel", "schwer"], q.schwierigkeit, "—")}</select></label>
    <label>Smjer <select id="d-modus">${opt(["hinfahrt", "rueckfahrt"], q.modus, "—")}</select></label>
    <label title="koliko lako prosječna odrasla osoba nabroji 3 odgovora (10 = vrlo lako); iz toga 09e računa težinu">Lakoća 1–10 <input id="d-leichtigkeit" type="number" min="1" max="10" value="${q.leichtigkeit ?? ""}"></label>
    <label class="kv"><input type="checkbox" id="d-komplett"${q.komplett ? " checked" : ""}> komplett (zatvoren skup)</label>
    <label class="kv"><input type="checkbox" id="d-kurzliste"${q.kurzliste ? " checked" : ""}> kratka lista</label>
    <label class="kv" title="u plan dana idu samo „bereit“ s ovom kvačicom; postavlja se sama kad pitanje postane „bereit“, a pri objavi se skida"><input type="checkbox" id="d-freigabe"${q.freigabe ? " checked" : ""}> smije se objaviti</label>
  </div>
  <p class="leise klein">Izdanje ${esc(q.edition ?? "01")} · ${
    (q.veroeffentlicht ?? []).length
      ? "objavljeno: " + q.veroeffentlicht.map((o) => `${esc(o.datum)} (${esc(o.spiel ?? "")}${o.tag ? `, dan ${o.tag}` : ""})`).join(", ")
      : "još nije objavljeno"
  }</p>
  <div class="odg-kopf">
    <h3>Odgovori <span class="leise">${q.antworten.length}${min ? ` / min. ${min}` : ""} · 🚀 ${q.antworten.filter((a) => a.jackpot).length}/2</span></h3>
    <div><input id="neu-name" placeholder="novi odgovor"><button id="neu-btn" class="leise">Dodaj</button></div>
  </div>
  <table class="odg">
    <thead><tr><th>Ime</th><th>Aliasi (odvojeni ;)</th><th>Članak (Wikipedia)</th><th title="posjećenost mjesečno">pv/mj.</th><th title="rijetkost 0–1">r</th><th title="dio trase">% trase</th><th title="Raketa: točan, poznat, ali neočekivan ili duhovit odgovor (2 po pitanju)">🚀</th><th></th></tr></thead>
    <tbody>${q.antworten
      .map(
        (a, i) => `<tr data-i="${i}" class="${a.pv_hinweis && a.pv_hinweis !== "alias" ? "hinweis" : ""}">
        <td><input data-f="name" value="${esc(a.name)}"><div class="leise klein">${a.code}${a.status && a.status !== "Aktivno" ? ` · ${esc(a.status)}` : ""}</div></td>
        <td><input data-f="aliase" value="${esc((a.aliase ?? []).join("; "))}"></td>
        <td><input data-f="artikel" value="${esc(a.artikel ?? "")}" placeholder="${a.pv_hinweis === "mehrdeutig" ? "višeznačno – upiši točan članak" : a.pv_hinweis === "fehlt" ? "nema članka" : ""}">
          ${a.artikel || a.pv_quelle === "wiki" ? `<a class="klein" target="_blank" rel="noopener" href="https://de.wikipedia.org/wiki/${encodeURIComponent((a.artikel ?? a.name).replace(/ /g, "_"))}">↗</a>` : ""}</td>
        <td class="zahl">${a.pv_monat ?? "—"}${a.pv_hinweis ? `<div class="klein warn">${a.pv_hinweis}</div>` : a.pv_quelle !== "wiki" && a.pv_monat != null ? `<div class="klein leise">Excel</div>` : ""}</td>
        <td class="zahl">${r[i].toFixed(2)}</td>
        <td class="zahl">${kmProzent(r[i]).toFixed(1)}</td>
        <td><input type="checkbox" data-f="jackpot"${a.jackpot ? " checked" : ""}></td>
        <td><button class="x" data-weg="${i}" title="ukloni odgovor">✕</button></td>
      </tr>`
      )
      .join("")}</tbody>
  </table>
  <p class="leise klein">r i % trase: početna rijetkost iz posjećenosti (bez posjećenosti = 0,95); u igri je zamjenjuju odgovori igrača. km = trasa × (1,5 % + 11 % × r).</p>`;
  dirty(false);
}
function dirty(d = true) {
  geaendert = d;
  const el = $("#dirty");
  if (el) el.textContent = d ? "nespremljeno" : "";
  $("#speichern")?.classList.toggle("puls", d);
}
function ausFormular() {
  const q = aktiv;
  q.frage = $("#d-frage").value;
  q.grenzen = $("#d-grenzen").value || null;
  for (const k of ["status", "bereich", "typ", "schwierigkeit", "modus"]) q[k] = $("#d-" + k).value || null;
  q.komplett = $("#d-komplett").checked || null;
  q.leichtigkeit = $("#d-leichtigkeit").value ? Number($("#d-leichtigkeit").value) : null;
  q.kurzliste = $("#d-kurzliste").checked || undefined;
  q.freigabe = $("#d-freigabe").checked;
  for (const tr of $$("table.odg tbody tr")) {
    const a = q.antworten[Number(tr.dataset.i)];
    const nameNeu = $("[data-f=name]", tr).value;
    const artNeu = $("[data-f=artikel]", tr).value.trim();
    // promjena imena ili članka → posjećenost treba ponovno izmjeriti
    if (nameNeu.trim() !== a.name || artNeu !== (a.artikel ?? "")) {
      if (a.pv_quelle === "wiki") {
        delete a.pv_quelle;
        a.pv_monat = null; // izmjeri ponovno: Alati → Posjećenost
      }
      delete a.pv_hinweis;
    }
    a.name = nameNeu;
    a.aliase = $("[data-f=aliase]", tr).value.split(";").map((x) => x.trim()).filter(Boolean);
    if (artNeu) a.artikel = artNeu;
    else delete a.artikel;
    if ($("[data-f=jackpot]", tr).checked) a.jackpot = true;
    else delete a.jackpot;
  }
}
async function speichern() {
  ausFormular();
  try {
    aktiv = await api(`/api/frage/${aktiv.code}`, { method: "PUT", body: aktiv });
    meldung(`Spremljeno: ${aktiv.code}`);
    U = await api("/api/uebersicht");
    zahlen();
    liste();
    detail();
  } catch (e) {
    meldung(e.message, "fehler");
  }
}
function neueAntwort() {
  const name = $("#neu-name").value.trim();
  if (!name) return;
  ausFormular();
  const max = aktiv.antworten.reduce((m, a) => Math.max(m, Number(a.code.slice(-3))), 0);
  aktiv.antworten.push({ code: `${aktiv.code}_${String(max + 1).padStart(3, "0")}`, name, aliase: [], pv_monat: null, status: "Pregled", eigen: true }); // eigen: ostaje i nakon ponovnog uvoza
  detail();
  dirty();
}

// ---------- područja ----------
// prijedlog Claudea 19. 11. 2026 (24 grupe → 8 područja, otprilike 3 po području) – vrijedi tek kad Kresimir spremi
// 27. 11. 2026 (odluka Kresimira, Sprint 37-10): 3 grupe po području – svaki dan po jedno pitanje iz svakog područja, zalihe ujednačene
const PRIJEDLOG = {
  "01": "geografie", "02": "geografie", "05": "geografie",
  "04": "natur", "20": "natur", "21": "natur",
  "08": "essen", "09": "essen", "11": "essen",
  "15": "sport", "18": "sport", "19": "sport",
  "13": "kultur", "14": "kultur", "24": "kultur",
  "10": "wissenschaft", "16": "wissenschaft", "22": "wissenschaft",
  "06": "alltag", "07": "alltag", "12": "alltag",
  "03": "offen", "17": "offen", "23": "offen",
};
function bereicheTab() {
  const zaehl = {};
  for (const f of U.fragen) zaehl[f.gruppe] = (zaehl[f.gruppe] ?? 0) + (f.status === "bereit" ? 1 : 0);
  const svi = {};
  for (const f of U.fragen) svi[f.gruppe] = (svi[f.gruppe] ?? 0) + 1;
  $("#bereich-tabelle").innerHTML =
    `<tr><th>Grupa</th><th>Naziv</th><th>Pitanja (uvezeno / spremno)</th><th>Područje</th></tr>` +
    sortiert(U.gruppen)
      .map(
        ([k, g]) => `<tr><td>${k}</td><td>${esc(g.name)}<div class="leise klein">${sortiert(g.untergruppen).map(([, u]) => esc(u.name)).join(" · ")}</div></td>
        <td class="zahl">${svi[k] ?? 0} / ${zaehl[k] ?? 0}</td>
        <td><select data-gruppe="${k}">${opt(U.bereiche, g.bereich, "—")}</select>${PRIJEDLOG[k] && PRIJEDLOG[k] !== g.bereich ? `<div class="leise klein">prijedlog: ${PRIJEDLOG[k]}</div>` : ""}</td></tr>`
      )
      .join("");
  bereichZaehler();
}
function bereichZaehler() {
  const z = {};
  const p = {}; // pitanja po području (27. 11. 2026: zalihe po području trebaju biti ujednačene – svaki dan po jedno iz svakog)
  const proGruppe = {};
  for (const f of U.fragen) proGruppe[f.gruppe] = (proGruppe[f.gruppe] ?? 0) + 1;
  for (const s of $$("#bereich-tabelle select"))
    if (s.value) {
      z[s.value] = (z[s.value] ?? 0) + 1;
      p[s.value] = (p[s.value] ?? 0) + (proGruppe[s.dataset.gruppe] ?? 0);
    }
  $("#bereich-zaehler").textContent = U.bereiche.map((b) => `${b}: ${z[b] ?? 0} gr. / ${p[b] ?? 0} pit.`).join(" · ");
}
async function bereicheSpeichern() {
  const body = {};
  for (const s of $$("#bereich-tabelle select")) body[s.dataset.gruppe] = s.value || null;
  try {
    await api("/api/gruppen", { method: "PUT", body });
    U = await api("/api/uebersicht");
    meldung("Područja spremljena");
    liste();
  } catch (e) {
    meldung(e.message, "fehler");
  }
}

// ---------- moderacija (09d) ----------
let MOD = [];
async function modLaden() {
  $("#mod-info").textContent = "učitavam …";
  try {
    MOD = await api("/api/moderation");
    modZeigen();
  } catch (e) {
    $("#mod-info").textContent = "";
    meldung(e.message, "fehler");
  }
}
function modZeigen() {
  const za = MOD.filter((r) => r.zustand === "za upis").length;
  $("#mod-info").textContent = `${MOD.length} neupisanih odluka · ${za} za upis · ${MOD.filter((r) => r.zustand === "već u YAML-u").length} već u YAML-u`;
  $("#mod-tabelle").innerHTML =
    `<tr><th>Pitanje</th><th>Odluka</th><th>Upis igrača</th><th>Odgovor</th><th>Stanje</th><th></th></tr>` +
    MOD.map(
      (r) => `<tr data-id="${r.id}">
      <td>${esc(r.frage ?? r.question_id)}<div class="leise klein">${esc(r.datei ?? r.question_id)}</div></td>
      <td>${r.kind === "dauerhaft" ? "novi odgovor" : "alias"}</td>
      <td>${esc(r.display)}</td>
      <td>${esc(r.canonical ?? "")}</td>
      <td class="${r.zustand === "za upis" ? "" : "warn"}">${esc(r.zustand)}</td>
      <td class="red">${r.zustand === "za upis" || r.zustand === "već u YAML-u" ? `<button data-mod="${r.id}">${r.zustand === "za upis" ? "Upiši" : "Označi"}</button>` : ""}<button class="leise" data-mod-nur="${r.id}" title="označi gotovo bez upisa u YAML">Samo označi</button></td>
    </tr>`
    ).join("");
}
async function modEins(id, nurMarkieren) {
  const r = await api(`/api/moderation/${id}`, { method: "POST", body: { nurMarkieren } });
  MOD = MOD.filter((x) => x.id !== r.id);
  return r;
}

// ---------- alati i zalihe (09f) ----------
async function zalihen() {
  const el = $("#zalihe");
  try {
    const z = await api("/api/zalihe");
    const st = Object.entries(z.status).map(([k, v]) => `${STATUS_TXT[k] ?? k} ${v}`).join(" · ");
    el.className = "";
    el.innerHTML =
      `<p>Katalog: ${z.alle} pitanja (${esc(st)}) · <b>${z.bereit}</b> spremno · ${z.imPlan} već u planu${z.ohneBereich ? ` · <span class="warn">${z.ohneBereich} spremnih bez područja</span>` : ""}</p>` +
      `<p>Plan: <b>${z.tage}</b> dana${z.planBis ? ` (do ${z.planBis})` : ""} · slobodnih spremnih pitanja iz Kataloga ima za otprilike <b>${z.tageKatalog}</b> dana (najslabije područje, 2 pitanja dnevno)</p>` +
      `<table><tr><th>Područje</th><th>leicht</th><th>mittel</th><th>schwer</th><th>slobodno</th></tr>${z.bereiche
        .map((b) => {
          const r = z.zeilen[b];
          const f = r.leicht[1] + r.mittel[1] + r.schwer[1];
          const c = (x) => `<td class="zahl">${x[1]}<span class="leise"> / ${x[0]}</span></td>`;
          return `<tr><td>${b}</td>${c(r.leicht)}${c(r.mittel)}${c(r.schwer)}<td class="zahl ${f < 2 ? "warn" : ""}"><b>${f}</b></td></tr>`;
        })
        .join("")}</table><p class="leise klein">slobodno / spremno (slobodno = spremno, a još nije u planu). Za ostatak dana plan uzima stare kategorije.</p>`;
  } catch (e) {
    el.textContent = e.message;
  }
}
async function run(name, btn) {
  if (btn.dataset.pitaj && !confirm(btn.dataset.pitaj)) return;
  const out = $("#run-out");
  $$("[data-run]").forEach((b) => (b.disabled = true));
  out.hidden = false;
  out.textContent = `${btn.textContent} radi … (posjećenost i plan mogu trajati)`;
  try {
    const r = await api(`/api/run/${name}`, { method: "POST", body: {} });
    out.textContent = (r.out || "") + `\n— gotovo (izlaz ${r.code}${r.code ? ", GREŠKA" : ""})`;
    U = await api("/api/uebersicht");
    zahlen();
    liste();
    zalihen();
  } catch (e) {
    out.textContent = e.message;
  } finally {
    $$("[data-run]").forEach((b) => (b.disabled = false));
  }
}

// ---------- događaji ----------
$$("nav button").forEach((b) =>
  b.addEventListener("click", () => {
    $$("nav button").forEach((x) => x.classList.toggle("aktiv", x === b));
    $$(".tab").forEach((t) => (t.hidden = t.id !== "tab-" + b.dataset.tab));
    if (b.dataset.tab === "bereiche") bereicheTab();
    if (b.dataset.tab === "werkzeuge") zalihen();
    if (b.dataset.tab === "moderation" && !MOD.length) modLaden();
  })
);
for (const id of FILTER_IDS)
  $("#" + id).addEventListener("input", () => {
    if (id === "f-gruppe") untergruppen();
    filterSpeichern();
    liste();
  });
$("#liste").addEventListener("click", (e) => {
  const li = e.target.closest("li[data-code]");
  if (li) oeffnen(li.dataset.code);
});
$("#detail").addEventListener("input", (e) => {
  if (e.target.matches("input, select")) dirty();
});
$("#detail").addEventListener("click", (e) => {
  if (e.target.id === "speichern") speichern();
  if (e.target.id === "neu-btn") neueAntwort();
  const weg = e.target.dataset.weg;
  if (weg != null) {
    ausFormular();
    const a = aktiv.antworten[Number(weg)];
    if (!confirm(`Ukloniti odgovor „${a.name}“ (${a.code})?`)) return;
    aktiv.antworten.splice(Number(weg), 1);
    detail();
    dirty();
  }
});
$("#detail").addEventListener("keydown", (e) => {
  if (e.target.id === "neu-name" && e.key === "Enter") neueAntwort();
});
document.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key === "s" && aktiv) {
    e.preventDefault();
    speichern();
  }
});
window.addEventListener("beforeunload", (e) => {
  if (geaendert) e.preventDefault();
});
$("#bereich-tabelle").addEventListener("input", bereichZaehler);
$("#mod-laden").addEventListener("click", modLaden);
$("#mod-tabelle").addEventListener("click", async (e) => {
  const id = e.target.dataset.mod ?? e.target.dataset.modNur;
  if (!id) return;
  const nur = e.target.dataset.modNur != null;
  if (nur && !confirm("Označiti kao gotovo BEZ upisa u YAML?")) return;
  try {
    const r = await modEins(Number(id), nur);
    meldung(r.ergebnis);
    modZeigen();
  } catch (err) {
    meldung(err.message, "fehler");
  }
});
$("#mod-alle").addEventListener("click", async () => {
  const offen = MOD.filter((r) => r.zustand === "za upis" || r.zustand === "već u YAML-u");
  if (!offen.length) return meldung("Nema odluka za upis");
  if (!confirm(`Upisati/označiti ${offen.length} odluka?`)) return;
  let ok = 0;
  for (const r of offen) {
    try {
      await modEins(r.id, false);
      ok++;
    } catch (err) {
      meldung(`${r.display}: ${err.message}`, "fehler");
      break;
    }
  }
  modZeigen();
  meldung(`Upisano: ${ok}`);
});
$("#bereiche-speichern").addEventListener("click", bereicheSpeichern);
$("#bereiche-prijedlog").addEventListener("click", () => {
  for (const s of $$("#bereich-tabelle select")) if (!s.value && PRIJEDLOG[s.dataset.gruppe]) s.value = PRIJEDLOG[s.dataset.gruppe];
  bereichZaehler();
  meldung("Prijedlog preuzet za prazna polja – provjeri i spremi");
});
$$("[data-run]").forEach((b) => b.addEventListener("click", () => run(b.dataset.run, b)));
$("#export-btn").addEventListener("click", async () => {
  const codes = gefiltert().map((x) => x.code);
  if (!codes.length) return meldung("Filtar je prazan", "fehler");
  if (codes.length > 60 && !confirm(`${codes.length} pitanja – ChatGPT bolje radi s manjim paketima (do ~30). Nastaviti?`)) return;
  $("#export-text").value = await api("/api/export/verlaengern", { method: "POST", body: { codes } });
  $("#export-dlg").showModal();
});
$("#sammel-btn").addEventListener("click", async () => {
  const codes = gefiltert().map((x) => x.code);
  const st = $("#sammel-status").value;
  if (!codes.length) return meldung("Filtar je prazan", "fehler");
  if (geaendert && !confirm("Otvoreno pitanje ima nespremljene izmjene – one se ne spremaju. Nastaviti?")) return;
  if (!confirm(`Status „${STATUS_TXT[st]}“ za ${codes.length} pitanja s filtra?`)) return;
  try {
    const r = await api("/api/status", { method: "POST", body: { codes, status: st } });
    U = await api("/api/uebersicht");
    zahlen();
    liste();
    if (aktiv && codes.includes(aktiv.code)) {
      geaendert = false;
      await oeffnen(aktiv.code);
    }
    meldung(`Status promijenjen: ${r.geaendert} pitanja`);
  } catch (e) {
    meldung(e.message, "fehler");
  }
});
$("#export-kopieren").addEventListener("click", async () => {
  await navigator.clipboard.writeText($("#export-text").value);
  meldung("Kopirano");
});
$("#export-zu").addEventListener("click", () => $("#export-dlg").close());

laden()
  .then(() => {
    const code = location.hash.slice(1);
    if (/^\d{2}\.\d{2}\.\d{2}$/.test(code)) oeffnen(code);
  })
  .catch((e) => meldung(e.message, "fehler"));
