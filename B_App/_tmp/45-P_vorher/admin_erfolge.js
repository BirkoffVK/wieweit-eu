// Wie weit? – Admin: Erfolge, Bahnpunkte, Stufen, Tausch (Sprint 37-06, odluke Kresimira 26. 11. 2026).
// Sve brojke i tekstovi Erfolga žive u bazi (erfolg_familien, fortschritt_konfig) i mijenjaju se ovdje – bez SQL-a i deploya
// (public.admin_erfolge / admin_erfolg_setzen / admin_bp_setzen). Nakon promjene: „Alle neu berechnen“ (admin_fortschritt_neu).
// content/erfolge.yaml je samo početno punjenje. Učitava se nakon admin.js (koristi sb, $, el, zeige, meldung, fmtZeit).
"use strict";

const EF_GRUPPEN = ["fahren", "wissen", "karte", "duell", "gemeinsam", "zuege", "geheim"];
const EF_KONFIG = ["fahrt_km_teiler", "ziel", "serie_7", "rakete", "antwort_anerkannt", "duell_sieg", "duell_remis", "duell_niederlage",
  "liga_tagessieg", "gruppe_gespielt", "gruppe_sieg", "gruppe_min_fertig", "gruppe_max_tag", "min_fahrten_tag",
  "stufe_basis", "stufe_exponent", "tausch_fahrschein", "tausch_gruppe"];

const efText = (k, v) => (T(k, v) !== k ? T(k, v) : null);
const efFehler = (e) => efText(`admin.ef_fehler_${e.message}`) || e.message;
const efListe = (s) => String(s).split(/[,;\s]+/).filter(Boolean).map(Number);
// 44-09 (odluka Kresimira 28. 11. 2026, O3): tekstovi Erfolga po jeziku – osnova de-DE (erfolg_familien), ostali jezici prijevodi
// (erfolg_texte; prazno polje = osnova). Izbor jezika vidljiv tek kad postoji više jezika (WIEWEIT_TEXTE_ALLE).
let EF_SPRACHE = "de-DE";

async function erfolgeLaden() {
  meldung("");
  const { data, error } = await sb.rpc("admin_erfolge");
  if (error) return meldung(error.message, true);
  efZeigen(data);
}

function efZeigen(d) {
  const k = d.konfig || {};
  const quellen = el("div", { class: "st-block" },
    el("h3", {}, T("admin.ef_quellen")),
    el("table", { class: "st-tab es-tab" },
      el("colgroup", {}, el("col", { class: "es-c1" }), el("col", { class: "es-c2" }), el("col", { class: "es-c3" })),
      el("tbody", {}, ...EF_KONFIG.filter((s) => s in k).map((s) => efKonfigZeile(s, k[s])))),
    el("p", { class: "leise" }, (d.stufen_beispiel || []).map((x) => T("admin.ef_stufe_bsp", { nr: x.nr, ab: stZahl(x.ab) })).join(" · ")));
  const neu = el("button", { class: "haupt" }, T("admin.ef_neu"));
  // 37-06b: u obrocima od 20 igrača (jedan zahtjev za sve prelazi vremensko ograničenje); greške se pokazuju
  neu.addEventListener("click", async () => {
    neu.disabled = true;
    let ab = 0, fehler = 0, letzter = null, gesamt = 0;
    for (;;) {
      meldung(T("admin.ef_neu_laeuft", { n: stZahl(ab), von: gesamt ? stZahl(gesamt) : "…" }));
      const { data: r, error } = await sb.rpc("admin_fortschritt_neu", { p_ab: ab, p_anzahl: 200 });
      if (error) { neu.disabled = false; return meldung(error.message, true); }
      ab += r.anzahl; gesamt = r.gesamt; fehler += r.fehler; letzter = r.letzter_fehler || letzter;
      if (!r.weiter || r.anzahl === 0) break;
    }
    neu.disabled = false;
    if (fehler) return meldung(T("admin.ef_neu_fehler", { n: stZahl(ab), f: stZahl(fehler), text: letzter || "" }), true);
    meldung(T("admin.ef_neu_ok", { n: stZahl(ab) }));
  });
  const bloecke = EF_GRUPPEN.map((g) => {
    const zeilen = (d.familien || []).filter((f) => f.gruppe === g);
    if (!zeilen.length) return null;
    return el("div", { class: "st-block" },
      el("h3", {}, T(`admin.ef_g_${g}`)),
      el("div", { class: "st-scroll" }, el("table", { class: "st-tab ef-tab" },
        el("thead", {}, el("tr", {},
          ...[T("admin.ef_col_erfolg"), T("admin.ef_col_name"), T("admin.ef_col_text"), T("admin.ef_col_stufen"), T("admin.ef_col_punkte"),
            T("admin.ef_col_geheim"), T("admin.ef_col_aktiv"), T("admin.ef_col_erreicht"), ""]
            .map((c, i) => el("th", { class: i < 5 ? "links" : "" }, c)))),
        el("tbody", {}, ...zeilen.map(efZeile)))));
  });
  // gumb na vrhu, uz poruku (Kresimir 26. 11.)
  const jezici = Object.keys(WIEWEIT_TEXTE_ALLE);
  const sj = el("select", { "aria-label": T("admin.ef_sprache_aria") }, ...jezici.map((c) => el("option", { value: c }, sprachName(c))));
  sj.value = EF_SPRACHE;
  sj.addEventListener("change", () => {
    EF_SPRACHE = sj.value;
    efZeigen(d);
  });
  $("ef-oben").replaceChildren(neu, " ", ...(jezici.length > 1 ? [sj, " "] : []), el("span", { class: "leise" }, T("admin.ef_spieler", { n: stZahl(d.spieler) })));
  $("ef-liste").replaceChildren(quellen, ...bloecke.filter(Boolean));
}

function efKonfigZeile(s, wert) {
  const feld = el("input", { type: "number", value: String(wert), min: "0", step: s === "stufe_exponent" ? "0.05" : "1", class: "es-feld", "aria-label": s });
  const knopf = el("button", { class: "leise sp-knopf", disabled: true }, T("admin.es_speichern"));
  feld.addEventListener("input", () => { knopf.disabled = feld.value === String(wert); });
  knopf.addEventListener("click", async () => {
    knopf.disabled = true;
    const { data, error } = await sb.rpc("admin_bp_setzen", { p_schluessel: s, p_wert: Number(feld.value) });
    if (error) { knopf.disabled = false; return meldung(efFehler(error), true); }
    meldung(T("admin.es_gespeichert", { name: s, wert: feld.value }));
    efZeigen(data);
  });
  return el("tr", {},
    el("td", { class: "links" }, el("code", {}, s), el("div", { class: "leise es-hinweis" }, efText(`admin.eb_h_${s}`) || "")),
    el("td", {}, feld), el("td", {}, knopf));
}

function efZeile(f) {
  // 44-09: drugi jezik – polja pokazuju prijevod, osnova (de-DE) je u placeholderu
  const tr = EF_SPRACHE === "de-DE" ? null : (f.texte || {})[EF_SPRACHE] || {};
  const wert = (k) => (tr ? tr[k] || "" : f[k] || "");
  const halter = (k, sonst) => (tr ? f[k] || sonst || "" : sonst);
  const name = el("input", { type: "text", value: wert("name"), class: "es-text", maxlength: "60", placeholder: halter("name"), "aria-label": T("admin.ef_col_name") });
  const text = el("input", { type: "text", value: wert("text"), class: "es-text", maxlength: "200", placeholder: halter("text"), "aria-label": T("admin.ef_col_text") });
  const hinweis = el("input", { type: "text", value: wert("hinweis"), class: "es-text", maxlength: "120", placeholder: halter("hinweis", T("admin.ef_col_hinweis")), "aria-label": T("admin.ef_col_hinweis") });
  const eins = el("input", { type: "text", value: wert("text_eins"), class: "es-text", maxlength: "200", placeholder: halter("text_eins", T("admin.ef_col_text_eins")), "aria-label": T("admin.ef_col_text_eins") });
  const stufen = el("input", { type: "text", value: (f.stufen || []).join(", "), class: "es-text", "aria-label": T("admin.ef_col_stufen") });
  const punkte = el("input", { type: "text", value: (f.punkte || []).join(", "), class: "es-text", "aria-label": T("admin.ef_col_punkte") });
  const geheim = el("input", { type: "checkbox", "aria-label": T("admin.ef_col_geheim") });
  const aktiv = el("input", { type: "checkbox", "aria-label": T("admin.ef_col_aktiv") });
  geheim.checked = !!f.geheim;
  aktiv.checked = !!f.aktiv;
  const knopf = el("button", { class: "leise sp-knopf", disabled: true }, T("admin.es_speichern"));
  for (const x of [name, text, eins, hinweis, stufen, punkte, geheim, aktiv]) x.addEventListener("input", () => { knopf.disabled = false; });
  knopf.addEventListener("click", async () => {
    knopf.disabled = true;
    const p = { id: f.id, name: name.value, text: text.value, text_eins: eins.value, hinweis: hinweis.value, stufen: efListe(stufen.value), punkte: efListe(punkte.value),
      geheim: geheim.checked, aktiv: aktiv.checked, ...(tr ? { sprache: EF_SPRACHE } : {}) };
    const { data, error } = await sb.rpc("admin_erfolg_setzen", { p });
    if (error) { knopf.disabled = false; return meldung(efFehler(error), true); }
    meldung(T("admin.ef_gespeichert", { name: p.name || f.name }));
    efZeigen(data);
  });
  const erreicht = Object.entries(f.erreicht || {}).map(([s, n]) => `${s}: ${stZahl(n)}`).join(" · ");
  return el("tr", { class: f.aktiv ? "" : "storniert" },
    el("td", { class: "links" }, el("code", {}, f.id), el("div", { class: "leise es-hinweis" }, `${f.metrik}${f.sammlung ? " · " + T("admin.ef_teil") : ""}`)),
    el("td", { class: "links" }, name),
    el("td", { class: "links" }, text, f.sammlung ? "" : eins, f.geheim ? hinweis : ""),
    el("td", { class: "links" }, stufen),
    el("td", { class: "links" }, punkte),
    el("td", {}, geheim), el("td", {}, aktiv),
    el("td", { class: "leise" }, erreicht),
    el("td", {}, knopf, f.geaendert ? el("div", { class: "leise es-hinweis" }, fmtZeit(f.geaendert)) : ""));
}

$("nav-erfolge").addEventListener("click", () => { zeige("erfolge"); erfolgeLaden(); });
