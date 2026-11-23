// Wie weit? – Admin: Statistik (Sprint 22, odluke Kresimira 23. 11. 2026).
// Samo zbirne brojke po danu (public.admin_statistik); nikad pojedinačni igrači. Posjete (posjetitelji, prikazi stranica,
// države, uređaji) su u Cloudflare Web Analytics – tek online. Učitava se nakon admin.js (koristi sb, $, el, zeige, meldung).
"use strict";

const ST_SPALTEN = [
  ["periode", "Zeitraum"], ["tage", "Tage"], ["aktive_schnitt", "Aktive Ø/Tag"], ["aktive_gesamt", "Aktive (verschiedene)"],
  ["neue", "Neue"], ["gaeste_schnitt", "Gäste Ø"], ["angemeldet_schnitt", "Angemeldet Ø"], ["fahrten", "Fahrten"],
  ["fahrten_rueck", "davon Rückfahrt"], ["km_schnitt", "Ø km"], ["proz_schnitt", "Ø %"], ["perfekt", "Perfekt"],
  ["duell_spieler_schnitt", "Duell-Spieler Ø"], ["duelle_neu", "Duelle neu"], ["duelle_beendet", "Duelle beendet"],
  ["antworten_neu", "Antwortvorschläge"], ["moderiert", "moderiert"], ["ligen_neu", "Ligen neu"], ["liga_beitritte", "Liga-Beitritte"],
];
const ST_START = "2026-11-16"; // Tag 1
let stDaten = null;
let stSpieleGeladen = false;

const stZahl = (v, nachkomma = 0) =>
  v === null || v === undefined || v === "" ? "–" : Number(v).toLocaleString("de-DE", { maximumFractionDigits: nachkomma, minimumFractionDigits: 0 });
const stProz = (v) => (v === null || v === undefined ? "–" : `${stZahl(v, 1)} %`);

function stPeriodeText(r, gruppe) {
  if (gruppe === "tag") return fmtDatum(r.periode);
  const d = new Date(`${r.periode}T12:00:00Z`);
  if (gruppe === "monat") return d.toLocaleDateString("de-DE", { month: "long", year: "numeric" });
  return `KW ab ${d.toLocaleDateString("de-DE", { day: "2-digit", month: "2-digit", year: "numeric" })}`;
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
  $("st-stand").textContent = "lädt …";
  const { data, error } = await sb.rpc("admin_statistik", {
    p_von: $("st-von").value, p_bis: $("st-bis").value, p_gruppe: $("st-gruppe").value, p_spiel: $("st-spiel").value,
  });
  if (error) { $("st-stand").textContent = ""; return meldung(error.message, true); }
  stDaten = data;
  stZeigen(data);
  spLaden().catch((e) => meldung(`Sponsoren: ${e.message || e}`, true));
}

function stKachel(titel, wert, unter) {
  return el("div", { class: "kachel" }, el("div", { class: "kachel-titel" }, titel), el("div", { class: "kachel-wert" }, wert),
    unter ? el("div", { class: "kachel-unter" }, unter) : null);
}

function stZeigen(d) {
  const k = d.kennzahlen, r = d.rueckkehr;
  const spielName = $("st-spiel").selectedOptions[0]?.textContent || "Alle Spiele";
  $("st-titel").textContent = `${spielName} · ${fmtDatum(d.von)} – ${fmtDatum(d.bis)}`;
  $("st-stand").textContent = d.stand
    ? `Tagesstand berechnet: ${fmtZeit(d.stand)} · heute live · ${d.tage_im_snapshot} Tage gespeichert`
    : "Noch keine gespeicherten Tage – heute live.";

  const alle = d.spiel === "alle";
  $("st-kacheln").replaceChildren(
    stKachel("Aktive heute", stZahl(k.dau_heute), "Fahrt oder Duell"),
    stKachel("Ø aktive pro Tag", stZahl(k.dau_schnitt_30, 1), "letzte 30 Tage"),
    stKachel("WAU", stZahl(k.wau), "aktiv in 7 Tagen"),
    stKachel("MAU", stZahl(k.mau), "aktiv in 30 Tagen"),
    stKachel("Klebrigkeit", stProz(k.klebrigkeit), "Ø pro Tag ÷ MAU"),
    stKachel("Spieler gesamt", stZahl(k.spieler_gesamt), "je gespielt"),
    stKachel("Neue im Zeitraum", stZahl(k.neue_zeitraum)),
    stKachel("Fahrten im Zeitraum", stZahl(k.fahrten_zeitraum)),
    alle ? stKachel("Duelle im Zeitraum", stZahl(k.duelle_zeitraum)) : null,
    stKachel("Rückkehr nach 1 Tag", stProz(r.d1), `von ${stZahl(r.d1_n)} Neuen`),
    stKachel("Rückkehr nach 7 Tagen", stProz(r.d7), `von ${stZahl(r.d7_n)} Neuen`),
    stKachel("Rückkehr nach 30 Tagen", stProz(r.d30), `von ${stZahl(r.d30_n)} Neuen`),
    alle ? stKachel("Serie ≥ 7 / ≥ 30 Tage", `${stZahl(k.serie_7)} / ${stZahl(k.serie_30)}`, "Spieler am Stichtag") : null,
    alle ? stKachel("Private Ligen", stZahl(k.ligen_aktiv), `${stZahl(k.liga_mitglieder)} Mitglieder`) : null,
    alle ? stKachel("Abo aktiv", stZahl(k.abo_aktiv)) : null,
  );

  stDiagramm(d);

  const tab = $("st-tabelle");
  const kopf = el("tr", {}, ...ST_SPALTEN.map(([, t]) => el("th", {}, t)));
  const zeilen = d.zeilen.slice().reverse().map((z) =>
    el("tr", {}, ...ST_SPALTEN.map(([s]) => el("td", {}, s === "periode" ? stPeriodeText(z, d.gruppe)
      : stZahl(z[s], ["aktive_schnitt", "gaeste_schnitt", "angemeldet_schnitt", "duell_spieler_schnitt", "km_schnitt", "proz_schnitt"].includes(s) ? 1 : 0)))));
  tab.replaceChildren(el("thead", {}, kopf), el("tbody", {}, ...zeilen));

  $("st-spiele").replaceChildren(
    el("thead", {}, el("tr", {}, el("th", {}, "Spiel"), el("th", {}, "Spieler"), el("th", {}, "Fahrten"))),
    el("tbody", {}, ...d.spiele.map((s) => el("tr", {}, el("td", {}, s.name), el("td", {}, stZahl(s.spieler)), el("td", {}, stZahl(s.fahrten))))),
  );
}

// jedna serija (aktivni po razdoblju): linija + točke, naslov imenuje seriju (bez legende); tooltip kod prelaska mišem
function stDiagramm(d) {
  const box = $("st-diagramm");
  const NS = "http://www.w3.org/2000/svg";
  const s = (tag, a = {}, ...k) => { const e = document.createElementNS(NS, tag); for (const [x, v] of Object.entries(a)) e.setAttribute(x, v); e.append(...k); return e; };
  const punkte = d.zeilen.map((z) => ({ x: z, y: Number(d.gruppe === "tag" ? z.aktive_schnitt : z.aktive_gesamt) || 0 }));
  $("st-diagramm-titel").textContent = d.gruppe === "tag" ? "Aktive Spieler pro Tag" : `Aktive Spieler (verschiedene) pro ${d.gruppe === "woche" ? "Woche" : "Monat"}`;
  if (!punkte.length) return box.replaceChildren(el("p", { class: "leise" }, "Keine Daten im Zeitraum."));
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
      const t = d.gruppe === "tag" ? new Date(`${p.x.periode}T12:00:00Z`).toLocaleDateString("de-DE", { day: "2-digit", month: "2-digit" }) : stPeriodeText(p.x, d.gruppe);
      svg.append(s("text", { x: xs(i), y: H - 8, class: "st-achse", "text-anchor": "middle" }, t));
    }
  });
  svg.append(s("polyline", { points: punkte.map((p, i) => `${xs(i)},${ys(p.y)}`).join(" "), class: "st-linie" }));
  punkte.forEach((p, i) => {
    const g = s("g", { class: "st-punkt" });
    g.append(s("title", {}, `${stPeriodeText(p.x, d.gruppe)}: ${stZahl(p.y, 1)} aktiv`));
    g.append(s("circle", { cx: xs(i), cy: ys(p.y), r: 12, class: "st-treffer" }));
    g.append(s("circle", { cx: xs(i), cy: ys(p.y), r: 4, class: "st-marke" }));
    svg.append(g);
  });
  box.replaceChildren(svg);
}

function stCsv() {
  if (!stDaten) return;
  const esc = (v) => { const t = v === null || v === undefined ? "" : String(v); return /[;"\n]/.test(t) ? `"${t.replace(/"/g, '""')}"` : t; };
  const zeilen = [ST_SPALTEN.map(([, t]) => t).join(";")];
  for (const z of stDaten.zeilen) zeilen.push(ST_SPALTEN.map(([sp]) => esc(typeof z[sp] === "number" ? String(z[sp]).replace(".", ",") : z[sp])).join(";"));
  zeilen.push("", "Kennzahl;Wert");
  for (const [n, v] of Object.entries({ ...stDaten.kennzahlen, ...Object.fromEntries(Object.entries(stDaten.rueckkehr).map(([a, b]) => [`rueckkehr_${a}`, b])) }))
    zeilen.push(`${n};${esc(typeof v === "number" ? String(v).replace(".", ",") : v)}`);
  zeilen.push("", "Spiel;Spieler;Fahrten", ...stDaten.spiele.map((s) => `${esc(s.name)};${s.spieler};${s.fahrten}`));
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
  meldung(`${data} Tag(e) neu berechnet.`);
  await statistikLaden();
}

// ---------- Sprint 23: Sponsoren (prikazi = vozilo dodijeljeno u službenim vožnjama, klikovi na logo) ----------
const SP_FAHRZEUG = { zu_fuss: "🚶 zu Fuß", fahrrad: "🚲 Fahrrad", bus: "🚌 Bus", auto: "🚗 Auto", zug: "🚆 Zug", schnellzug: "🚄 Schnellzug", flugzeug: "✈️ Flugzeug", rakete: "🚀 Rakete" };
const spFz = (id) => SP_FAHRZEUG[id] || id;
const spRate = (k, a) => (a ? `${stZahl((100 * k) / a, 2)} %` : "–");
let spDaten = null;

async function spLaden() {
  const { data, error } = await sb.rpc("admin_sponsoren", { p_von: $("st-von").value, p_bis: $("st-bis").value });
  if (error) throw new Error(error.message);
  spDaten = data;
  const kopf = el("tr", {}, ...["Sponsor", "Platz", "Liga", "Buchung", "Anzeigen", "Klicks", "Klickrate", ""].map((t, i) => el("th", { class: i < 4 ? "links" : "" }, t)));
  const zeilen = data.buchungen.map((b) =>
    el("tr", { class: b.storniert ? "storniert" : "" },
      el("td", { class: "links" }, b.name, b.test ? " (Test)" : "", b.storniert ? " (storniert)" : ""),
      el("td", { class: "links" }, spFz(b.fahrzeug)),
      el("td", { class: "links" }, b.spiel_name),
      el("td", { class: "links" }, `${fmtDatum(b.von)} – ${fmtDatum(b.bis)}`),
      el("td", {}, stZahl(b.anzeigen)),
      el("td", {}, stZahl(b.klicks)),
      el("td", {}, spRate(b.klicks, b.anzeigen)),
      el("td", {},
        el("button", { class: "leise sp-knopf", onclick: () => spBericht(b.id) }, "Bericht / PDF"),
        el("button", { class: "leise sp-knopf", onclick: () => spCsv(b.id) }, "CSV"))));
  $("sp-buchungen").replaceChildren(el("thead", {}, kopf),
    el("tbody", {}, ...(zeilen.length ? zeilen : [el("tr", {}, el("td", { class: "links leise", colspan: "8" }, "Keine Buchungen im Zeitraum."))])));

  const akopf = el("tr", {}, ...["Liga", "Platz", "Anzeigen im Zeitraum", "Heute", "Nächste Buchung"].map((t, i) => el("th", { class: i < 2 || i > 2 ? "links" : "" }, t)));
  const azeilen = data.angebot.map((a) =>
    el("tr", {},
      el("td", { class: "links" }, a.spiel_name),
      el("td", { class: "links" }, spFz(a.fahrzeug)),
      el("td", {}, stZahl(a.anzeigen)),
      el("td", { class: "links" }, a.heute ? `${a.heute.name} (bis ${fmtDatum(a.heute.bis)})` : el("span", { class: "sp-frei-tag" }, "frei")),
      el("td", { class: "links" }, a.naechste ? `${a.naechste.name} ab ${fmtDatum(a.naechste.von)}` : "–")));
  $("sp-angebot").replaceChildren(el("thead", {}, akopf),
    el("tbody", {}, ...(azeilen.length ? azeilen : [el("tr", {}, el("td", { class: "links leise", colspan: "5" }, "Noch keine Plätze – zuerst npm run supabase:sponsoren."))])));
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
        el("h2", {}, `Sponsoring-Bericht · ${b.name}`),
        el("p", { class: "leise" }, `Wie weit? – das tägliche Bahn-Quiz · Platz: ${spFz(b.fahrzeug)} in „${b.spiel_name}“ · Buchung ${fmtDatum(b.von)} – ${fmtDatum(b.bis)}`),
        el("p", { class: "leise" }, `Stand: ${new Date().toLocaleString("de-DE", { timeZone: "Europe/Berlin" })}${laeuft ? " (Buchung läuft noch)" : ""}`))),
    el("div", { class: "kacheln" },
      stKachel("Anzeigen", stZahl(b.anzeigen), "Fahrzeug in offiziellen Fahrten vergeben"),
      stKachel("Klicks auf das Logo", stZahl(b.klicks)),
      stKachel("Klickrate", spRate(b.klicks, b.anzeigen))),
    el("table", { class: "st-tab" },
      el("thead", {}, el("tr", {}, el("th", { class: "links" }, "Tag"), el("th", {}, "Anzeigen"), el("th", {}, "Klicks"))),
      el("tbody", {}, ...b.tage.map((t) => el("tr", {}, el("td", { class: "links" }, fmtDatum(t.datum)), el("td", {}, stZahl(t.anzeigen)), el("td", {}, stZahl(t.klicks)))))),
    el("p", { class: "leise" }, "Gezählt werden nur Summen pro Tag – ohne Cookies und ohne Daten einzelner Spieler. Eine Anzeige = das Fahrzeug wurde einem Spieler für eine richtige Antwort zugeteilt und mit dem Logo gezeigt."));
  box.hidden = false;
  document.body.classList.add("druck-bericht");
  const fertig = () => { document.body.classList.remove("druck-bericht"); box.hidden = true; window.removeEventListener("afterprint", fertig); };
  window.addEventListener("afterprint", fertig);
  window.print();
}

async function spCsv(id) {
  const b = await spBuchungGanz(id);
  if (!b) return;
  const z = [`Sponsor;${b.name}`, `Platz;${spFz(b.fahrzeug).replace(/^\S+\s/, "")} – ${b.spiel_name}`, `Buchung;${b.von} – ${b.bis}`,
             `Anzeigen gesamt;${b.anzeigen}`, `Klicks gesamt;${b.klicks}`, "", "Tag;Anzeigen;Klicks",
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
