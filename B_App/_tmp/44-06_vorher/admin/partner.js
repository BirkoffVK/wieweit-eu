// Wie weit? – Admin: Partner (Sprint 37-09, odluke Kresimira 26. 11. 2026).
// Vozila se prodaju po tjednima (ponedjeljak–nedjelja); prodano vozilo u igri pokazuje logo partnera umjesto naše ikone.
// Ovdje: raspored po tjednima, novi zakup / izmjena / storno, upload logotipa u Supabase Storage (bucket „partner“),
// izvještaj za partnera (PDF/CSV), osnova za račun (PDF/CSV – račun se izdaje izvan admina), Mediadaten (PDF).
// Pravila provodi baza (admin_partner_speichern): ništa se ne briše, bez preklapanja, započet zakup se ne mijenja (osim imena, linka,
// kraja, dogovora i bilješke), zaključan zakup (kraj + 2 dana) se ne mijenja.
// Učitava se nakon admin.js i statistik.js (koristi sb, $, el, zeige, meldung, fmtDatum, berlinDatum, stZahl, stKachel, spFz).
"use strict";

const PA_FAHRZEUGE = ["zu_fuss", "fahrrad", "bus", "auto", "zug", "schnellzug", "flugzeug", "rakete"];
const PA_LOGO_MAX = 300 * 1024;
const PA_LOGO_TYPEN = ["image/png", "image/svg+xml", "image/webp", "image/jpeg"];
let paDaten = null;
let paVon = null;
let paWochen = 12;

const paTag = (iso, n) => { const d = new Date(`${iso}T12:00:00Z`); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
const paMontag = (iso) => { const d = new Date(`${iso}T12:00:00Z`); const w = (d.getUTCDay() + 6) % 7; return paTag(iso, -w); };
function paKw(iso) {
  const d = new Date(`${iso}T12:00:00Z`);
  const do_ = paTag(iso, 3 - ((d.getUTCDay() + 6) % 7)); // Donnerstag derselben Woche
  const j = new Date(`${do_.slice(0, 4)}-01-01T12:00:00Z`);
  return 1 + Math.floor((new Date(`${do_}T12:00:00Z`) - j) / 604800000);
}
const paKurz = (iso) => new Date(`${iso}T12:00:00Z`).toLocaleDateString(WIEWEIT_SPRACHE, { day: "2-digit", month: "2-digit" });
const paLiga = (id) => {
  if (id === "de") return T("liga.bundesliga");
  const s = paDaten?.spiele?.find((x) => x.id === id);
  return s ? String(s.name).replace(/^Wie weit\?\s*/, "") : id;
};
const paFz = (id) => (typeof spFz === "function" ? spFz(id) : T(`fahrzeug.${id}`));
const paEuro = (v) => (v === null || v === undefined || v === "" ? "–" : Number(v).toLocaleString(WIEWEIT_SPRACHE, { style: "currency", currency: "EUR" }));
const paCsvZahl = (v) => (v === null || v === undefined || v === "" ? "" : String(v).replace(".", ","));
const paFehler = (e) => { const m = /partner:(\w+)/.exec(e.message || ""); return m && T(`admin.pa_fehler_${m[1]}`) !== `admin.pa_fehler_${m[1]}` ? T(`admin.pa_fehler_${m[1]}`) : e.message; };
const paFahrzeuge = () => (paDaten?.konfig?.fahrzeuge?.length ? paDaten.konfig.fahrzeuge : PA_FAHRZEUGE);
const paWochenZahl = (b) => Math.ceil((new Date(`${b.bis}T12:00:00Z`) - new Date(`${b.von}T12:00:00Z`) + 86400000) / 604800000);

async function partnerLaden() {
  meldung("");
  if (!paVon) paVon = paMontag(berlinDatum(0));
  const { data, error } = await sb.rpc("admin_partner", { p_von: paVon, p_wochen: paWochen });
  if (error) return meldung(paFehler(error), true);
  paDaten = data;
  paZeigen();
}

function paStatus(b) {
  if (b.storniert) return T("admin.pa_st_storniert");
  if (b.abgeschlossen) return T("admin.pa_st_abgeschlossen");
  if (b.von > paDaten.heute) return T("admin.pa_st_geplant");
  if (b.bis < paDaten.heute) return T("admin.pa_st_beendet");
  return T("admin.pa_st_laeuft");
}

function paPrognose(spiel, fz) {
  const f = paDaten.prognose_fahrt.find((x) => x.spiel === spiel && x.fahrzeug === fz)?.anzeigen || 0;
  const s = paDaten.prognose_start.find((x) => x.spiel === spiel)?.anzeigen || 0;
  return { fahrt: Number(f), start: Number(s), gesamt: Number(f) + Number(s) };
}

function paZeigen() {
  const d = paDaten;
  // gornja traka
  const von = el("input", { type: "date", value: paVon });
  von.addEventListener("change", () => { if (von.value) { paVon = paMontag(von.value); partnerLaden(); } });
  const wochen = el("select", {}, ...[8, 12, 26, 52].map((n) => el("option", { value: String(n), selected: n === paWochen }, Tn("admin.pa_n_wochen", n))));
  wochen.addEventListener("change", () => { paWochen = Number(wochen.value); partnerLaden(); });
  const tkp = el("input", { type: "number", min: "0", step: "0.5", class: "es-feld", value: d.konfig?.tkp_standard ?? "" });
  const tkpSpeichern = el("button", { class: "leise" }, T("admin.pa_speichern"));
  tkpSpeichern.addEventListener("click", async () => {
    const { error } = await sb.rpc("admin_partner_konfig", { p_tkp: tkp.value === "" ? null : Number(tkp.value) });
    if (error) return meldung(paFehler(error), true);
    meldung(T("admin.pa_gespeichert")); partnerLaden();
  });
  $("pa-oben").replaceChildren(
    el("label", {}, T("admin.pa_ab_woche"), von),
    el("label", {}, T("admin.pa_zeitraum"), wochen),
    el("label", {}, T("admin.pa_tkp_standard"), el("span", {}, tkp, " ", tkpSpeichern)),
    el("button", { onclick: () => paNeu() }, T("admin.pa_neu")),
    el("button", { class: "leise", onclick: paMediadaten }, T("admin.pa_mediadaten")),
    el("button", { class: "leise", onclick: paAlleCsv }, T("admin.pa_alle_csv")));

  // raspored: lige × vozila × tjedni
  const aktiv = d.buchungen.filter((b) => !b.storniert);
  const kopf = el("tr", {}, el("th", { class: "links" }, T("admin.pa_platz")),
    ...d.wochen.map((mo) => el("th", { class: mo <= d.heute && d.heute <= paTag(mo, 6) ? "pa-jetzt" : "" },
      T("admin.pa_kw", { n: paKw(mo) }), el("br"), el("span", { class: "leise" }, paKurz(mo)))),
    el("th", {}, T("admin.pa_prognose")), el("th", {}, T("admin.pa_preis_woche_kurz")));
  const zeilen = [];
  for (const s of d.spiele) {
    zeilen.push(el("tr", { class: "pa-liga" }, el("td", { class: "links", colspan: String(d.wochen.length + 3) }, paLiga(s.id))));
    for (const fz of paFahrzeuge()) {
      const p = paPrognose(s.id, fz);
      const preis = d.konfig?.tkp_standard ? (p.gesamt / 1000) * Number(d.konfig.tkp_standard) : null;
      zeilen.push(el("tr", {},
        el("td", { class: "links" }, paFz(fz)),
        ...d.wochen.map((mo) => {
          const so = paTag(mo, 6);
          const b = aktiv.find((x) => x.spiel === s.id && x.fahrzeug === fz && x.von <= so && x.bis >= mo);
          if (b) return el("td", { class: `pa-belegt${b.test ? " pa-test" : ""}`, title: `${b.name} · ${fmtDatum(b.von)} – ${fmtDatum(b.bis)}` },
            el("button", { class: "pa-zelle", onclick: () => paBearbeiten(b.id) }, b.name));
          if (so < d.heute) return el("td", { class: "pa-vorbei" }, "");
          return el("td", { class: "pa-frei" }, el("button", { class: "pa-zelle", title: T("admin.pa_neu"), onclick: () => paNeu({ spiel: s.id, fahrzeug: fz, von: mo }) }, "+"));
        }),
        el("td", { title: T("admin.pa_prognose_titel", { f: stZahl(p.fahrt), s: stZahl(p.start) }) }, stZahl(p.gesamt)),
        el("td", {}, preis === null ? "–" : paEuro(Math.round(preis)))));
    }
  }
  $("pa-raster").replaceChildren(el("thead", {}, kopf), el("tbody", {}, ...zeilen));

  // popis zakupa u prikazanom razdoblju (i nedavni)
  const liste = d.buchungen.slice().sort((a, b) => (a.von < b.von ? 1 : -1));
  $("pa-liste").replaceChildren(
    el("thead", {}, el("tr", {}, ...[T("admin.pa_partner"), T("admin.pa_platz"), T("admin.pa_liga"), T("admin.pa_zeitraum"), T("admin.pa_vereinbarung"), T("admin.pa_status"), ""]
      .map((c, i) => el("th", { class: i < 6 ? "links" : "" }, c)))),
    el("tbody", {}, ...(liste.length ? liste.map((b) => el("tr", { class: b.storniert ? "storniert" : "" },
      el("td", { class: "links" }, b.name, b.test ? ` (${T("admin.sp_test")})` : ""),
      el("td", { class: "links" }, paFz(b.fahrzeug)),
      el("td", { class: "links" }, paLiga(b.spiel)),
      el("td", { class: "links" }, `${fmtDatum(b.von)} – ${fmtDatum(b.bis)} (${Tn("admin.pa_n_wochen", paWochenZahl(b))})`),
      el("td", { class: "links" }, paVereinbarungText(b)),
      el("td", { class: "links" }, paStatus(b)),
      el("td", {},
        el("button", { class: "leise sp-knopf", onclick: () => paBearbeiten(b.id) }, T("admin.pa_bearbeiten")),
        el("button", { class: "leise sp-knopf", onclick: () => paBericht(b.id, "partner") }, T("admin.pa_bericht")),
        el("button", { class: "leise sp-knopf", onclick: () => paBericht(b.id, "rechnung") }, T("admin.pa_rechnung")),
        el("button", { class: "leise sp-knopf", onclick: () => paCsv(b.id) }, "CSV")))) : [el("tr", {}, el("td", { class: "links leise", colspan: "7" }, T("admin.sp_keine_buchungen")))])));
}

function paVereinbarungText(b) {
  const t = [];
  if (b.preis_woche != null) t.push(T("admin.pa_v_fest", { preis: paEuro(b.preis_woche) }));
  if (b.tkp != null) t.push(T("admin.pa_v_tkp", { tkp: paEuro(b.tkp) }));
  if (b.garantie != null) t.push(T("admin.pa_v_garantie", { n: stZahl(b.garantie) }));
  return t.join(" · ") || "–";
}

// ---------- obrazac zakupa ----------
function paNeu(vor = {}) {
  paForm({ id: null, spiel: vor.spiel || "de", fahrzeug: vor.fahrzeug || "zug", von: vor.von || paMontag(berlinDatum(7)), wochen: 1, name: "", url: "",
    preis_woche: null, tkp: paDaten?.konfig?.tkp_standard ?? null, garantie: null, notiz: "", logo: null, logo_url: null, begonnen: false, archiv_ausblenden: false });
}
function paBearbeiten(id) {
  const b = paDaten.buchungen.find((x) => x.id === id);
  if (!b) return;
  paForm({ ...b, wochen: paWochenZahl(b) });
}

function paForm(b) {
  const fest = !!b.begonnen; // započet zakup: liga, vozilo, početak i logo ostaju
  const zu = !!b.abgeschlossen || b.storniert;
  const f = {
    name: el("input", { type: "text", maxlength: "60", value: b.name || "" }),
    url: el("input", { type: "url", placeholder: "https://…", value: b.url || "" }),
    spiel: el("select", { disabled: fest }, ...paDaten.spiele.map((s) => el("option", { value: s.id, selected: s.id === b.spiel }, paLiga(s.id)))),
    fahrzeug: el("select", { disabled: fest }, ...paFahrzeuge().map((z) => el("option", { value: z, selected: z === b.fahrzeug }, paFz(z)))),
    von: el("input", { type: "date", value: b.von, disabled: fest }),
    wochen: el("input", { type: "number", min: "1", max: "104", value: String(b.wochen || 1), class: "es-feld" }),
    preis: el("input", { type: "number", min: "0", step: "0.01", class: "es-feld", value: b.preis_woche ?? "" }),
    tkp: el("input", { type: "number", min: "0", step: "0.01", class: "es-feld", value: b.tkp ?? "" }),
    garantie: el("input", { type: "number", min: "0", step: "1", class: "es-feld", value: b.garantie ?? "" }),
    notiz: el("input", { type: "text", maxlength: "300", value: b.notiz || "" }),
    archiv: el("input", { type: "checkbox", checked: !!b.archiv_ausblenden }),
    datei: el("input", { type: "file", accept: PA_LOGO_TYPEN.join(","), disabled: fest }),
  };
  const zeitraum = el("span", { class: "leise" });
  const zeitraumZeigen = () => {
    const mo = paMontag(f.von.value || b.von);
    const so = paTag(mo, 7 * Math.max(1, Number(f.wochen.value) || 1) - 1);
    zeitraum.textContent = T("admin.pa_zeitraum_text", { von: fmtDatum(mo), bis: fmtDatum(so), kw1: paKw(mo), kw2: paKw(so) });
  };
  f.von.addEventListener("change", zeitraumZeigen); f.wochen.addEventListener("input", zeitraumZeigen); zeitraumZeigen();

  // pregled loga: krug (kao u igri), redak, legenda
  let neueDatei = null;
  let vorschauUrl = b.logo_url || null;
  const vorschau = el("div", { class: "pa-vorschau" });
  const vorschauZeigen = () => {
    if (!vorschauUrl) return vorschau.replaceChildren(el("span", { class: "leise" }, T("admin.pa_logo_fehlt")));
    vorschau.replaceChildren(
      el("span", { class: "pa-kreis pa-k44" }, el("img", { src: vorschauUrl, alt: "" })),
      el("span", { class: "pa-kreis pa-k40" }, el("img", { src: vorschauUrl, alt: "" })),
      el("span", { class: "pa-kreis pa-k28" }, el("img", { src: vorschauUrl, alt: "" })),
      el("span", { class: "leise" }, T("admin.pa_logo_vorschau")));
  };
  vorschauZeigen();
  f.datei.addEventListener("change", () => {
    const d = f.datei.files?.[0];
    neueDatei = null;
    if (!d) return;
    if (!PA_LOGO_TYPEN.includes(d.type)) { f.datei.value = ""; return meldung(T("admin.pa_logo_typ"), true); }
    if (d.size > PA_LOGO_MAX) { f.datei.value = ""; return meldung(T("admin.pa_logo_gross", { kb: Math.round(d.size / 1024) }), true); }
    meldung("");
    neueDatei = d;
    vorschauUrl = URL.createObjectURL(d);
    vorschauZeigen();
  });

  const speichern = el("button", { disabled: zu }, T("admin.pa_speichern"));
  speichern.addEventListener("click", async () => {
    meldung("");
    speichern.disabled = true;
    try {
      const mo = paMontag(f.von.value || b.von);
      const so = paTag(mo, 7 * Math.max(1, Number(f.wochen.value) || 1) - 1);
      let logo = b.logo, logoUrl = b.logo_url;
      if (neueDatei) {
        const endung = { "image/png": "png", "image/svg+xml": "svg", "image/webp": "webp", "image/jpeg": "jpg" }[neueDatei.type];
        const basis = (f.name.value || "partner").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ß/g, "ss").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 30) || "partner";
        const pfad = `${basis}-${Date.now()}.${endung}`;
        const { error: e1 } = await sb.storage.from("partner").upload(pfad, neueDatei, { upsert: false, contentType: neueDatei.type, cacheControl: "31536000" });
        if (e1) throw new Error(T("admin.pa_logo_upload", { text: e1.message }));
        logo = pfad;
        logoUrl = sb.storage.from("partner").getPublicUrl(pfad).data.publicUrl;
      }
      const p = {
        id: b.id, spiel: f.spiel.value, fahrzeug: f.fahrzeug.value, name: f.name.value, url: f.url.value, von: mo, bis: so,
        preis_woche: f.preis.value, tkp: f.tkp.value, garantie: f.garantie.value, notiz: f.notiz.value, archiv_ausblenden: f.archiv.checked,
        ...(fest ? {} : { logo, logo_url: logoUrl }),
      };
      const { data: id, error } = await sb.rpc("admin_partner_speichern", { p });
      if (error) throw error;
      $("pa-form").hidden = true;
      meldung(T("admin.pa_gespeichert_id", { id }));
      await partnerLaden();
    } catch (e) {
      meldung(paFehler(e), true);
    } finally {
      speichern.disabled = zu;
    }
  });
  const storno = b.id && !fest && !b.storniert ? el("button", { class: "leise" }, T("admin.pa_storno")) : null;
  storno?.addEventListener("click", async () => {
    if (!confirm(T("admin.pa_storno_frage", { name: b.name }))) return;
    const { error } = await sb.rpc("admin_partner_storno", { p_id: b.id });
    if (error) return meldung(paFehler(error), true);
    $("pa-form").hidden = true; meldung(T("admin.pa_storniert")); partnerLaden();
  });

  const feld = (titel, eingabe, hinweis) => el("label", {}, titel, eingabe, hinweis ? el("span", { class: "leise" }, hinweis) : null);
  $("pa-form").replaceChildren(
    el("h3", {}, b.id ? T("admin.pa_form_bearbeiten", { name: b.name }) : T("admin.pa_form_neu")),
    b.id ? el("p", { class: "leise" }, `${b.id} · ${paStatus(b)}${fest ? ` · ${T("admin.pa_fest_hinweis")}` : ""}`) : null,
    el("div", { class: "pa-felder" },
      feld(T("admin.pa_partner"), f.name), feld(T("admin.pa_link"), f.url),
      feld(T("admin.pa_liga"), f.spiel), feld(T("admin.pa_fahrzeug"), f.fahrzeug),
      feld(T("admin.pa_ab_woche"), f.von), feld(T("admin.pa_wochen"), f.wochen, zeitraum),
      feld(T("admin.pa_preis_woche"), f.preis), feld(T("admin.pa_tkp"), f.tkp, T("admin.pa_tkp_hinweis")),
      feld(T("admin.pa_garantie"), f.garantie, T("admin.pa_garantie_hinweis")), feld(T("admin.pa_notiz"), f.notiz),
      feld(T("admin.pa_logo"), f.datei, T("admin.pa_logo_hinweis")),
      el("label", { class: "pa-check" }, f.archiv, " ", T("admin.pa_archiv"))),
    vorschau,
    el("p", {}, speichern, " ", el("button", { class: "leise", onclick: () => { $("pa-form").hidden = true; } }, T("admin.pa_abbrechen")), " ", storno));
  $("pa-form").hidden = false;
  $("pa-form").scrollIntoView({ behavior: "smooth", block: "start" });
}

// ---------- izvještaji ----------
function paDrucken(inhalt) {
  const box = $("sp-bericht");
  box.replaceChildren(...inhalt);
  box.hidden = false;
  document.body.classList.add("druck-bericht");
  const fertig = () => { document.body.classList.remove("druck-bericht"); box.hidden = true; window.removeEventListener("afterprint", fertig); };
  window.addEventListener("afterprint", fertig);
  window.print();
}
const paStand = (r) => (r.abgeschlossen ? T("admin.pa_abgeschlossen_am", { zeit: fmtZeit(r.abgeschlossen) }) : T("admin.pa_vorlaeufig", { datum: fmtDatum(r.stand) }));
const paRate = (k, a) => (a ? T("admin.prozent", { n: stZahl((100 * k) / a, 2) }) : "–");

async function paBerichtLaden(id) {
  const { data, error } = await sb.rpc("admin_partner_bericht", { p_id: id });
  if (error) { meldung(paFehler(error), true); return null; }
  return data;
}

async function paBericht(id, art) {
  const r = await paBerichtLaden(id);
  if (!r) return;
  const kopf = el("div", { class: "sp-kopf" },
    el("div", {},
      el("h2", {}, T(art === "rechnung" ? "admin.pa_r_titel" : "admin.pa_b_titel", { name: r.name })),
      el("p", { class: "leise" }, T("admin.pa_b_kopf", { platz: paFz(r.fahrzeug), liga: paLiga(r.spiel), von: fmtDatum(r.von), bis: fmtDatum(r.bis), kw1: paKw(r.von), kw2: paKw(r.bis) })),
      el("p", { class: "leise" }, paStand(r))),
    r.logo_url ? el("img", { src: r.logo_url, alt: r.name }) : null);
  const kacheln = el("div", { class: "kacheln" },
    stKachel(T("admin.pa_k_gesamt"), stZahl(r.gesamt), T("admin.pa_k_gesamt_u", { f: stZahl(r.fahrt), s: stZahl(r.start) })),
    stKachel(T("admin.pa_k_spieler"), stZahl(r.spieler), T("admin.pa_k_spieler_u")),
    stKachel(T("admin.pa_k_klicks"), stZahl(r.klicks), T("admin.pa_k_rate", { r: paRate(r.klicks, r.gesamt) })));
  const garantie = r.garantie != null
    ? el("p", {}, r.fehlend > 0 ? T("admin.pa_garantie_fehlt", { g: stZahl(r.garantie), n: stZahl(r.fehlend) }) : T("admin.pa_garantie_ok", { g: stZahl(r.garantie) }))
    : null;
  if (art === "rechnung") {
    const zeile = (a, b) => el("tr", {}, el("td", { class: "links" }, a), el("td", {}, b));
    paDrucken([kopf,
      el("table", { class: "st-tab pa-rechnung" }, el("tbody", {},
        zeile(T("admin.pa_r_partner"), r.name),
        zeile(T("admin.pa_r_leistung"), T("admin.pa_r_leistung_text", { platz: paFz(r.fahrzeug).replace(/^\S+\s/, ""), liga: paLiga(r.spiel), n: r.wochen })),
        zeile(T("admin.pa_r_zeitraum"), `${fmtDatum(r.von)} – ${fmtDatum(r.bis)} (${T("admin.pa_kw", { n: paKw(r.von) })} – ${T("admin.pa_kw", { n: paKw(r.bis) })})`),
        zeile(T("admin.pa_k_gesamt"), T("admin.pa_k_gesamt_u2", { g: stZahl(r.gesamt), f: stZahl(r.fahrt), s: stZahl(r.start) })),
        zeile(T("admin.pa_k_spieler"), stZahl(r.spieler)),
        zeile(T("admin.pa_k_klicks"), stZahl(r.klicks)),
        r.preis_woche != null ? zeile(T("admin.pa_r_fest"), T("admin.pa_r_fest_text", { preis: paEuro(r.preis_woche), n: r.wochen, summe: paEuro(r.betrag_fest) })) : null,
        r.tkp != null ? zeile(T("admin.pa_r_tkp"), T("admin.pa_r_tkp_text", { tkp: paEuro(r.tkp), g: stZahl(r.gesamt), summe: paEuro(r.betrag_tkp) })) : null,
        r.garantie != null ? zeile(T("admin.pa_garantie"), r.fehlend > 0 ? T("admin.pa_r_fehlt", { g: stZahl(r.garantie), n: stZahl(r.fehlend) }) : T("admin.pa_garantie_ok", { g: stZahl(r.garantie) })) : null,
        r.notiz ? zeile(T("admin.pa_notiz"), r.notiz) : null)),
      el("p", { class: "leise" }, T("admin.pa_r_fuss"))]);
    return;
  }
  paDrucken([kopf, kacheln, garantie,
    el("table", { class: "st-tab" },
      el("thead", {}, el("tr", {}, ...[T("admin.sp_tag"), T("admin.pa_k_fahrt"), T("admin.pa_k_start"), T("admin.pa_k_klicks")].map((c, i) => el("th", { class: i ? "" : "links" }, c)))),
      el("tbody", {}, ...r.tage.map((t) => el("tr", {}, el("td", { class: "links" }, fmtDatum(t.datum)), el("td", {}, stZahl(t.fahrt)), el("td", {}, stZahl(t.start)), el("td", {}, stZahl(t.klicks)))))),
    el("p", { class: "leise" }, T("admin.pa_b_fuss"))]);
}

function paDownload(name, zeilen) {
  const blob = new Blob(["﻿" + zeilen.join("\r\n")], { type: "text/csv;charset=utf-8" });
  const a = el("a", { href: URL.createObjectURL(blob), download: name });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
const paCsvText = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;

async function paCsv(id) {
  const r = await paBerichtLaden(id);
  if (!r) return;
  paDownload(`wieweit-partner_${r.id}.csv`, [
    `${T("admin.pa_r_partner")};${paCsvText(r.name)}`,
    `${T("admin.pa_platz")};${paCsvText(T(`fahrzeug.${r.fahrzeug}`))}`,
    `${T("admin.pa_liga")};${paCsvText(paLiga(r.spiel))}`,
    `${T("admin.pa_r_zeitraum")};${r.von};${r.bis};${r.wochen}`,
    `${T("admin.pa_status")};${paCsvText(paStand(r))}`,
    `${T("admin.pa_k_fahrt")};${r.fahrt}`, `${T("admin.pa_k_start")};${r.start}`, `${T("admin.pa_k_gesamt")};${r.gesamt}`,
    `${T("admin.pa_k_spieler")};${r.spieler}`, `${T("admin.pa_k_klicks")};${r.klicks}`,
    `${T("admin.pa_preis_woche")};${paCsvZahl(r.preis_woche)};${T("admin.pa_r_fest")};${paCsvZahl(r.betrag_fest)}`,
    `${T("admin.pa_tkp")};${paCsvZahl(r.tkp)};${T("admin.pa_r_tkp")};${paCsvZahl(r.betrag_tkp)}`,
    `${T("admin.pa_garantie")};${r.garantie ?? ""};${T("admin.pa_fehlend")};${r.fehlend ?? ""}`,
    "", `${T("admin.sp_tag")};${T("admin.pa_k_fahrt")};${T("admin.pa_k_start")};${T("admin.pa_k_klicks")}`,
    ...r.tage.map((t) => `${t.datum};${t.fahrt};${t.start};${t.klicks}`)]);
}

function paAlleCsv() {
  const z = [[T("admin.pa_partner"), "ID", T("admin.pa_liga"), T("admin.pa_fahrzeug"), T("admin.von"), T("admin.bis"), T("admin.pa_wochen"),
    T("admin.pa_preis_woche"), T("admin.pa_tkp"), T("admin.pa_garantie"), T("admin.pa_status")].join(";")];
  for (const b of paDaten.buchungen)
    z.push([paCsvText(b.name), b.id, paCsvText(paLiga(b.spiel)), paCsvText(T(`fahrzeug.${b.fahrzeug}`)), b.von, b.bis, paWochenZahl(b),
      paCsvZahl(b.preis_woche), paCsvZahl(b.tkp), b.garantie ?? "", paCsvText(paStatus(b))].join(";"));
  paDownload(`wieweit-partner-buchungen_${paDaten.von}_${paDaten.bis}.csv`, z);
}

// visina stupca preko CSSOM-a (CSP admina ne dopušta atribut style)
function paBalken(proz) {
  const e = el("span", { class: "pa-balken" });
  e.style.height = `${proz}%`;
  return e;
}

// Mediadaten za partnere: prognoza, doseg, uređaji, sati, slobodni termini, cjenik (iz standardnog TKP-a)
function paMediadaten() {
  const d = paDaten;
  const tkp = d.konfig?.tkp_standard ? Number(d.konfig.tkp_standard) : null;
  const ws = d.wochen_spieler || [];
  const zadnje4 = ws.slice(-4);
  const schnitt = zadnje4.length ? Math.round(zadnje4.reduce((s, w) => s + Number(w.spieler), 0) / zadnje4.length) : 0;
  const ger = d.geraet || { mobil: 0, desktop: 0 };
  const gerSumme = Number(ger.mobil) + Number(ger.desktop);
  const startWoche = d.prognose_start.reduce((s, x) => s + Number(x.anzeigen), 0);
  const aktiv = d.buchungen.filter((b) => !b.storniert);
  const frei = (spiel, fz) => d.wochen.filter((mo) => paTag(mo, 6) >= d.heute && !aktiv.some((b) => b.spiel === spiel && b.fahrzeug === fz && b.von <= paTag(mo, 6) && b.bis >= mo)).length;
  const max = Math.max(1, ...d.stunden.map(Number));
  const prognoseZeilen = [];
  for (const s of d.spiele)
    for (const fz of paFahrzeuge()) {
      const p = paPrognose(s.id, fz);
      if (!p.gesamt && s.id !== "de") continue;
      prognoseZeilen.push(el("tr", {}, el("td", { class: "links" }, paLiga(s.id)), el("td", { class: "links" }, paFz(fz)),
        el("td", {}, stZahl(p.fahrt)), el("td", {}, stZahl(p.start)), el("td", {}, stZahl(p.gesamt)),
        el("td", {}, tkp ? paEuro(Math.round((p.gesamt / 1000) * tkp)) : "–"),
        el("td", {}, T("admin.pa_m_frei_n", { n: frei(s.id, fz), von: d.wochen.length }))));
    }
  paDrucken([
    el("div", { class: "sp-kopf" }, el("div", {},
      el("h2", {}, T("admin.pa_m_titel")),
      el("p", { class: "leise" }, T("admin.pa_m_kopf")),
      el("p", { class: "leise" }, T("admin.stand", { zeit: new Date().toLocaleString(WIEWEIT_SPRACHE, { timeZone: "Europe/Berlin" }) })))),
    el("div", { class: "kacheln" },
      stKachel(T("admin.pa_m_spieler_woche"), stZahl(schnitt), T("admin.pa_m_spieler_woche_u")),
      stKachel(T("admin.pa_m_start_woche"), stZahl(startWoche), T("admin.pa_m_start_woche_u")),
      stKachel(T("admin.pa_m_mobil"), gerSumme ? T("admin.prozent", { n: stZahl((100 * ger.mobil) / gerSumme) }) : "–", T("admin.pa_m_mobil_u"))),
    el("h3", {}, T("admin.pa_m_prognose")),
    el("p", { class: "leise" }, T("admin.pa_m_prognose_hinweis", { tkp: tkp ? paEuro(tkp) : "–" })),
    el("table", { class: "st-tab" },
      el("thead", {}, el("tr", {}, ...[T("admin.pa_liga"), T("admin.pa_fahrzeug"), T("admin.pa_k_fahrt"), T("admin.pa_k_start"), T("admin.pa_k_gesamt"), T("admin.pa_preis_woche"), T("admin.pa_m_frei")]
        .map((c, i) => el("th", { class: i < 2 ? "links" : "" }, c)))),
      el("tbody", {}, ...prognoseZeilen)),
    el("h3", {}, T("admin.pa_m_wochen")),
    el("table", { class: "st-tab" },
      el("thead", {}, el("tr", {}, el("th", { class: "links" }, T("admin.pa_m_woche")), el("th", {}, T("admin.pa_k_spieler")))),
      el("tbody", {}, ...ws.map((w) => el("tr", {}, el("td", { class: "links" }, `${T("admin.pa_kw", { n: paKw(w.woche) })} · ${paKurz(w.woche)}`), el("td", {}, stZahl(w.spieler)))))),
    el("h3", {}, T("admin.pa_m_stunden")),
    el("div", { class: "pa-stunden" }, ...d.stunden.map((n, h) => el("div", { class: "pa-stunde", title: `${h}:00 · ${stZahl(n)}` },
      paBalken(Math.round((Number(n) / max) * 100)), el("small", {}, String(h))))),
    el("p", { class: "leise" }, T("admin.pa_m_fuss"))]);
}

$("nav-partner").addEventListener("click", () => { zeige("partner"); partnerLaden(); });
