// Wie weit? – Admin: Statistik (Sprint 22, odluke Kresimira 23. 11. 2026).
// Samo zbirne brojke po danu (public.admin_statistik); nikad pojedinačni igrači. Posjete (posjetitelji, prikazi stranica,
// države, uređaji) su u Cloudflare Web Analytics – tek online. Učitava se nakon admin.js (koristi sb, $, el, zeige, meldung).
"use strict";

const ST_SPALTEN = [
  ["periode", "admin.st_sp_periode"], ["tage", "admin.st_sp_tage"], ["aktive_schnitt", "admin.st_sp_aktive_schnitt"], ["aktive_gesamt", "admin.st_sp_aktive_gesamt"],
  ["neue", "admin.st_sp_neue"], ["gaeste_schnitt", "admin.st_sp_gaeste_schnitt"], ["angemeldet_schnitt", "admin.st_sp_angemeldet_schnitt"], ["fahrten", "admin.st_sp_fahrten"],
  ["fahrten_rueck", "admin.st_sp_fahrten_rueck"], ["km_schnitt", "admin.st_sp_km_schnitt"], ["proz_schnitt", "admin.st_sp_proz_schnitt"], ["perfekt", "admin.st_sp_perfekt"],
  ["duell_spieler_schnitt", "admin.st_sp_duell_spieler_schnitt"], ["duelle_neu", "admin.st_sp_duelle_neu"], ["duelle_beendet", "admin.st_sp_duelle_beendet"],
  ["antworten_neu", "admin.st_sp_antworten_neu"], ["moderiert", "admin.st_sp_moderiert"], ["ligen_neu", "admin.st_sp_ligen_neu"], ["liga_beitritte", "admin.st_sp_liga_beitritte"],
];
const ST_START = "2026-11-16"; // Tag 1
let stDaten = null;
let stSpieleGeladen = false;

const stZahl = (v, nachkomma = 0) =>
  v === null || v === undefined || v === "" ? "–" : Number(v).toLocaleString(WIEWEIT_SPRACHE, { maximumFractionDigits: nachkomma, minimumFractionDigits: 0 });
const stProz = (v) => (v === null || v === undefined ? "–" : T("admin.prozent", { n: stZahl(v, 1) }));

function stPeriodeText(r, gruppe) {
  if (gruppe === "tag") return fmtDatum(r.periode);
  const d = new Date(`${r.periode}T12:00:00Z`);
  if (gruppe === "monat") return d.toLocaleDateString(WIEWEIT_SPRACHE, { month: "long", year: "numeric" });
  return T("admin.st_kw_ab", { datum: d.toLocaleDateString(WIEWEIT_SPRACHE, { day: "2-digit", month: "2-digit", year: "numeric" }) });
}

function stZeitraum(tage) {
  $("st-bis").value = berlinDatum(0);
  $("st-von").value = tage ? berlinDatum(-(tage - 1)) : ST_START;
}

async function stSpieleLaden() {
  if (stSpieleGeladen) return;
  const { data, error } = await sb.rpc("admin_statistik_spiele");
  if (error) return meldung(error.message, true);
  const sel = $("st-spiel");
  for (const s of data) sel.append(el("option", { value: s.spiel }, s.name));
  stSpieleGeladen = true;
}

async function statistikLaden() {
  meldung("");
  if (!$("st-von").value) stZeitraum(30);
  await stSpieleLaden();
  $("st-stand").textContent = T("admin.st_laedt");
  const { data, error } = await sb.rpc("admin_statistik", {
    p_von: $("st-von").value, p_bis: $("st-bis").value, p_gruppe: $("st-gruppe").value, p_spiel: $("st-spiel").value,
  });
  if (error) { $("st-stand").textContent = ""; return meldung(error.message, true); }
  stDaten = data;
  stZeigen(data);
  spLaden().catch((e) => meldung(`${T("admin.sponsoren")}: ${e.message || e}`, true));
  // Sprint 37-05: pregled Fahrscheina (einstellungen.js); bez migracije 37-05 samo poruka u bloku
  if (typeof fsStatistikLaden === "function") fsStatistikLaden().catch(() => {});
}

function stKachel(titel, wert, unter) {
  return el("div", { class: "kachel" }, el("div", { class: "kachel-titel" }, titel), el("div", { class: "kachel-wert" }, wert),
    unter ? el("div", { class: "kachel-unter" }, unter) : null);
}

function stZeigen(d) {
  const k = d.kennzahlen, r = d.rueckkehr;
  const spielName = $("st-spiel").selectedOptions[0]?.textContent || T("admin.alle_spiele");
  $("st-titel").textContent = `${spielName} · ${fmtDatum(d.von)} – ${fmtDatum(d.bis)}`;
  $("st-stand").textContent = d.stand
    ? T("admin.st_stand", { zeit: fmtZeit(d.stand), n: d.tage_im_snapshot })
    : T("admin.st_stand_leer");

  const alle = d.spiel === "alle";
  $("st-kacheln").replaceChildren(
    stKachel(T("admin.k1"), stZahl(k.dau_heute), T("admin.k1_u")),
    stKachel(T("admin.k2"), stZahl(k.dau_schnitt_30, 1), T("admin.k2_u")),
    stKachel(T("admin.k3"), stZahl(k.wau), T("admin.k3_u")),
    stKachel(T("admin.k4"), stZahl(k.mau), T("admin.k4_u")),
    stKachel(T("admin.k5"), stProz(k.klebrigkeit), T("admin.k5_u")),
    stKachel(T("admin.k6"), stZahl(k.spieler_gesamt), T("admin.k6_u")),
    stKachel(T("admin.k7"), stZahl(k.neue_zeitraum)),
    stKachel(T("admin.k8"), stZahl(k.fahrten_zeitraum)),
    alle ? stKachel(T("admin.k9"), stZahl(k.duelle_zeitraum)) : null,
    stKachel(T("admin.k10"), stProz(r.d1), T("admin.von_neuen", { n: stZahl(r.d1_n) })),
    stKachel(T("admin.k11"), stProz(r.d7), T("admin.von_neuen", { n: stZahl(r.d7_n) })),
    stKachel(T("admin.k12"), stProz(r.d30), T("admin.von_neuen", { n: stZahl(r.d30_n) })),
    alle ? stKachel(T("admin.k13"), `${stZahl(k.serie_7)} / ${stZahl(k.serie_30)}`, T("admin.k13_u")) : null,
    alle ? stKachel(T("admin.k14"), stZahl(k.ligen_aktiv), T("admin.n_mitglieder", { n: stZahl(k.liga_mitglieder) })) : null,
    alle ? stKachel(T("admin.k15"), stZahl(k.abo_aktiv)) : null,
  );

  stDiagramm(d);

  const tab = $("st-tabelle");
  const kopf = el("tr", {}, ...ST_SPALTEN.map(([, t]) => el("th", {}, T(t))));
  const zeilen = d.zeilen.slice().reverse().map((z) =>
    el("tr", {}, ...ST_SPALTEN.map(([s]) => el("td", {}, s === "periode" ? stPeriodeText(z, d.gruppe)
      : stZahl(z[s], ["aktive_schnitt", "gaeste_schnitt", "angemeldet_schnitt", "duell_spieler_schnitt", "km_schnitt", "proz_schnitt"].includes(s) ? 1 : 0)))));
  tab.replaceChildren(el("thead", {}, kopf), el("tbody", {}, ...zeilen));

  $("st-spiele").replaceChildren(
    el("thead", {}, el("tr", {}, el("th", {}, T("admin.spiel")), el("th", {}, T("admin.spieler")), el("th", {}, T("admin.st_sp_fahrten")))),
    el("tbody", {}, ...d.spiele.map((s) => el("tr", {}, el("td", {}, s.name), el("td", {}, stZahl(s.spieler)), el("td", {}, stZahl(s.fahrten))))),
  );
}

// jedna serija (aktivni po razdoblju): linija + točke, naslov imenuje seriju (bez legende); tooltip kod prelaska mišem
function stDiagramm(d) {
  const box = $("st-diagramm");
  const NS = "http://www.w3.org/2000/svg";
  const s = (tag, a = {}, ...k) => { const e = document.createElementNS(NS, tag); for (const [x, v] of Object.entries(a)) e.setAttribute(x, v); e.append(...k); return e; };
  const punkte = d.zeilen.map((z) => ({ x: z, y: Number(d.gruppe === "tag" ? z.aktive_schnitt : z.aktive_gesamt) || 0 }));
  $("st-diagramm-titel").textContent = d.gruppe === "tag" ? T("admin.diagramm_tag") : T(d.gruppe === "woche" ? "admin.diagramm_woche" : "admin.diagramm_monat");
  if (!punkte.length) return box.replaceChildren(el("p", { class: "leise" }, T("admin.keine_daten")));
  const B = 900, H = 240, L = 44, R = 12, T = 12, U = 28;
  const maxY = Math.max(1, ...punkte.map((p) => p.y));
  const stufe = Math.pow(10, Math.floor(Math.log10(maxY)));
  const top = Math.ceil(maxY / stufe) * stufe;
  const xs = (i) => L + (punkte.length === 1 ? (B - L - R) / 2 : (i * (B - L - R)) / (punkte.length - 1));
  const ys = (v) => T + (H - T - U) * (1 - v / top);
  const svg = s("svg", { viewBox: `0 0 ${B} ${H}`, class: "st-svg", role: "img", "aria-label": $("st-diagramm-titel").textContent });
  for (let i = 0; i <= 4; i++) {
    const v = (top * i) / 4, y = ys(v);
    svg.append(s("line", { x1: L, x2: B - R, y1: y, y2: y, class: "st-gitter" }));
    svg.append(s("text", { x: L - 6, y: y + 4, class: "st-achse", "text-anchor": "end" }, stZahl(v, 1)));
  }
  const jede = Math.max(1, Math.ceil(punkte.length / 8));
  punkte.forEach((p, i) => {
    if (i % jede === 0 || i === punkte.length - 1) {
      const t = d.gruppe === "tag" ? new Date(`${p.x.periode}T12:00:00Z`).toLocaleDateString(WIEWEIT_SPRACHE, { day: "2-digit", month: "2-digit" }) : stPeriodeText(p.x, d.gruppe);
      svg.append(s("text", { x: xs(i), y: H - 8, class: "st-achse", "text-anchor": "middle" }, t));
    }
  });
  svg.append(s("polyline", { points: punkte.map((p, i) => `${xs(i)},${ys(p.y)}`).join(" "), class: "st-linie" }));
  punkte.forEach((p, i) => {
    const g = s("g", { class: "st-punkt" });
    g.append(s("title", {}, T("admin.punkt_titel", { periode: stPeriodeText(p.x, d.gruppe), n: stZahl(p.y, 1) })));
    g.append(s("circle", { cx: xs(i), cy: ys(p.y), r: 12, class: "st-treffer" }));
    g.append(s("circle", { cx: xs(i), cy: ys(p.y), r: 4, class: "st-marke" }));
    svg.append(g);
  });
  box.replaceChildren(svg);
}

function stCsv() {
  if (!stDaten) return;
  const esc = (v) => { const t = v === null || v === undefined ? "" : String(v); return /[;"\n]/.test(t) ? `"${t.replace(/"/g, '""')}"` : t; };
  const zeilen = [ST_SPALTEN.map(([, t]) => T(t)).join(";")];
  for (const z of stDaten.zeilen) zeilen.push(ST_SPALTEN.map(([sp]) => esc(typeof z[sp] === "number" ? String(z[sp]).replace(".", ",") : z[sp])).join(";"));
  zeilen.push("", T("admin.csv_kennzahl"));
  for (const [n, v] of Object.entries({ ...stDaten.kennzahlen, ...Object.fromEntries(Object.entries(stDaten.rueckkehr).map(([a, b]) => [`rueckkehr_${a}`, b])) }))
    zeilen.push(`${n};${esc(typeof v === "number" ? String(v).replace(".", ",") : v)}`);
  zeilen.push("", T("admin.csv_spiele"), ...stDaten.spiele.map((s) => `${esc(s.name)};${s.spieler};${s.fahrten}`));
  const blob = new Blob(["﻿" + zeilen.join("\r\n")], { type: "text/csv;charset=utf-8" });
  const a = el("a", { href: URL.createObjectURL(blob), download: `wieweit-statistik_${stDaten.spiel}_${stDaten.von}_${stDaten.bis}_${stDaten.gruppe}.csv` });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}

async function stNeuBerechnen() {
  const von = $("st-von").value, bis = $("st-bis").value;
  $("st-neu").disabled = true;
  const { data, error } = await sb.rpc("admin_statistik_nachholen", { p_von: von, p_bis: bis });
  $("st-neu").disabled = false;
  if (error) return meldung(error.message, true);
  meldung(Tn("admin.tage_neu_berechnet", data));
  await statistikLaden();
}

// ---------- Sprint 23: Sponsoren (prikazi = vozilo dodijeljeno u službenim vožnjama, klikovi na logo) ----------
// Sprint 37: emoji ostaje ovdje, naziv vozila iz texte/ (fahrzeug.<id>)
const SP_EMOJI = { zu_fuss: "🚶", fahrrad: "🚲", bus: "🚌", auto: "🚗", zug: "🚆", schnellzug: "🚄", flugzeug: "✈️", rakete: "🚀" };
const spFz = (id) => (SP_EMOJI[id] ? `${SP_EMOJI[id]} ${T(`fahrzeug.${id}`)}` : id);
const spRate = (k, a) => (a ? T("admin.prozent", { n: stZahl((100 * k) / a, 2) }) : "–");
let spDaten = null;

async function spLaden() {
  const { data, error } = await sb.rpc("admin_sponsoren", { p_von: $("st-von").value, p_bis: $("st-bis").value });
  if (error) throw new Error(error.message);
  spDaten = data;
  const kopf = el("tr", {}, ...[T("admin.sp_sponsor"), T("admin.sp_platz"), T("admin.sp_liga"), T("admin.sp_buchung"), T("admin.sp_anzeigen"), T("admin.sp_klicks"), T("admin.sp_klickrate"), ""].map((t, i) => el("th", { class: i < 4 ? "links" : "" }, t)));
  const zeilen = data.buchungen.map((b) =>
    el("tr", { class: b.storniert ? "storniert" : "" },
      el("td", { class: "links" }, b.name, b.test ? ` (${T("admin.sp_test")})` : "", b.storniert ? ` (${T("admin.sp_storniert")})` : ""),
      el("td", { class: "links" }, spFz(b.fahrzeug)),
      el("td", { class: "links" }, b.spiel_name),
      el("td", { class: "links" }, `${fmtDatum(b.von)} – ${fmtDatum(b.bis)}`),
      el("td", {}, stZahl(b.anzeigen)),
      el("td", {}, stZahl(b.klicks)),
      el("td", {}, spRate(b.klicks, b.anzeigen)),
      el("td", {},
        el("button", { class: "leise sp-knopf", onclick: () => spBericht(b.id) }, T("admin.sp_bericht_pdf")),
        el("button", { class: "leise sp-knopf", onclick: () => spCsv(b.id) }, "CSV"))));
  $("sp-buchungen").replaceChildren(el("thead", {}, kopf),
    el("tbody", {}, ...(zeilen.length ? zeilen : [el("tr", {}, el("td", { class: "links leise", colspan: "8" }, T("admin.sp_keine_buchungen")))])));

  const akopf = el("tr", {}, ...[T("admin.sp_liga"), T("admin.sp_platz"), T("admin.sp_anzeigen_zeitraum"), T("admin.sp_heute"), T("admin.sp_naechste")].map((t, i) => el("th", { class: i < 2 || i > 2 ? "links" : "" }, t)));
  const azeilen = data.angebot.map((a) =>
    el("tr", {},
      el("td", { class: "links" }, a.spiel_name),
      el("td", { class: "links" }, spFz(a.fahrzeug)),
      el("td", {}, stZahl(a.anzeigen)),
      el("td", { class: "links" }, a.heute ? T("admin.sp_bis", { name: a.heute.name, datum: fmtDatum(a.heute.bis) }) : el("span", { class: "sp-frei-tag" }, T("admin.sp_frei"))),
      el("td", { class: "links" }, a.naechste ? T("admin.sp_ab", { name: a.naechste.name, datum: fmtDatum(a.naechste.von) }) : "–")));
  $("sp-angebot").replaceChildren(el("thead", {}, akopf),
    el("tbody", {}, ...(azeilen.length ? azeilen : [el("tr", {}, el("td", { class: "links leise", colspan: "5" }, T("admin.sp_keine_plaetze")))])));
}

// cijeli zakup (od početka do danas), neovisno o filtru razdoblja
async function spBuchungGanz(id) {
  const b0 = spDaten?.buchungen.find((x) => x.id === id);
  if (!b0) return null;
  const bis = b0.bis < berlinDatum(0) ? b0.bis : berlinDatum(0);
  const { data, error } = await sb.rpc("admin_sponsoren", { p_von: b0.von, p_bis: bis });
  if (error) { meldung(error.message, true); return null; }
  return data.buchungen.find((x) => x.id === id) || null;
}

async function spBericht(id) {
  const b = await spBuchungGanz(id);
  if (!b) return;
  const box = $("sp-bericht");
  const laeuft = b.bis >= berlinDatum(0);
  box.replaceChildren(
    el("div", { class: "sp-kopf" },
      el("div", {},
        el("h2", {}, T("admin.sp_bericht_titel", { name: b.name })),
        el("p", { class: "leise" }, T("admin.sp_bericht_kopf", { platz: spFz(b.fahrzeug), liga: b.spiel_name, von: fmtDatum(b.von), bis: fmtDatum(b.bis) })),
        el("p", { class: "leise" }, `${T("admin.stand", { zeit: new Date().toLocaleString(WIEWEIT_SPRACHE, { timeZone: "Europe/Berlin" }) })}${laeuft ? ` (${T("admin.sp_laeuft")})` : ""}`))),
    el("div", { class: "kacheln" },
      stKachel(T("admin.sp_anzeigen"), stZahl(b.anzeigen), T("admin.sp_anzeigen_u")),
      stKachel(T("admin.sp_klicks_logo"), stZahl(b.klicks)),
      stKachel(T("admin.sp_klickrate"), spRate(b.klicks, b.anzeigen))),
    el("table", { class: "st-tab" },
      el("thead", {}, el("tr", {}, el("th", { class: "links" }, T("admin.sp_tag")), el("th", {}, T("admin.sp_anzeigen")), el("th", {}, T("admin.sp_klicks")))),
      el("tbody", {}, ...b.tage.map((t) => el("tr", {}, el("td", { class: "links" }, fmtDatum(t.datum)), el("td", {}, stZahl(t.anzeigen)), el("td", {}, stZahl(t.klicks)))))),
    el("p", { class: "leise" }, T("admin.sp_bericht_fuss")));
  box.hidden = false;
  document.body.classList.add("druck-bericht");
  const fertig = () => { document.body.classList.remove("druck-bericht"); box.hidden = true; window.removeEventListener("afterprint", fertig); };
  window.addEventListener("afterprint", fertig);
  window.print();
}

async function spCsv(id) {
  const b = await spBuchungGanz(id);
  if (!b) return;
  const z = [`${T("admin.sp_sponsor")};${b.name}`, `${T("admin.sp_platz")};${spFz(b.fahrzeug).replace(/^\S+\s/, "")} – ${b.spiel_name}`, `${T("admin.sp_buchung")};${b.von} – ${b.bis}`,
             `${T("admin.sp_anzeigen_gesamt")};${b.anzeigen}`, `${T("admin.sp_klicks_gesamt")};${b.klicks}`, "", T("admin.sp_csv_tage"),
             ...b.tage.map((t) => `${t.datum};${t.anzeigen};${t.klicks}`)];
  const blob = new Blob(["﻿" + z.join("\r\n")], { type: "text/csv;charset=utf-8" });
  const a = el("a", { href: URL.createObjectURL(blob), download: `wieweit-sponsor_${b.id}.csv` });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}

// navigacija Moderation ↔ Statistik
$("nav-moderation").addEventListener("click", () => { zeige("queue"); laden(); });
$("nav-statistik").addEventListener("click", () => { zeige("statistik"); statistikLaden(); });
for (const id of ["st-von", "st-bis", "st-gruppe", "st-spiel"]) $(id).addEventListener("change", statistikLaden);
$("st-laden").addEventListener("click", statistikLaden);
$("st-csv").addEventListener("click", stCsv);
$("st-druck").addEventListener("click", () => window.print());
$("st-neu").addEventListener("click", stNeuBerechnen);
for (const b of document.querySelectorAll("[data-st-tage]"))
  b.addEventListener("click", () => { stZeitraum(Number(b.dataset.stTage)); statistikLaden(); });
