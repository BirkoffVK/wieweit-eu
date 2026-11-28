// Wie weit? – Admin: Einstellungen i pregled Fahrscheina (Sprint 37-05, odluke Kresimira 26. 11. 2026).
// Postavke karata (fahrschein_einstellungen) mijenjaju se ovdje i odmah vrijede – bez SQL-a i bez deploya
// (public.admin_einstellungen / admin_einstellung_setzen; baza provjerava oblik i da je „od“ prije „do“).
// Pregled karata: samo zbrojevi po danu (public.admin_fahrscheine), nikad pojedinačni igrači.
// Učitava se nakon admin.js i statistik.js (koristi sb, $, el, zeige, meldung, fmtDatum, stZahl).
"use strict";

const ES_BEREICHE = ["frei", "fenster", "abo", "paket", "gruppe", "probe", "test"]; // test: Sprint 39 (Testmodus-E-Mails)

async function einstellungenLaden() {
  meldung("");
  const { data, error } = await sb.rpc("admin_einstellungen");
  if (error) return meldung(error.message, true);
  esZeigen(data);
}

function esZeigen(liste) {
  const box = $("es-liste");
  const bloecke = ES_BEREICHE.map((b) => {
    const zeilen = liste.filter((x) => x.bereich === b);
    if (!zeilen.length) return null;
    return el("div", { class: "st-block" },
      el("h3", {}, T(`admin.es_bereich_${b}`)),
      el("table", { class: "st-tab es-tab" },
        // isti stupci u svim blokovima (opis · vrijednost · gumb · vrijeme promjene)
        el("colgroup", {}, el("col", { class: "es-c1" }), el("col", { class: "es-c2" }), el("col", { class: "es-c3" }), el("col", { class: "es-c4" })),
        el("tbody", {}, ...zeilen.map(esZeile))));
  });
  box.replaceChildren(...bloecke.filter(Boolean));
}

// opis iz datoteke jezika (admin.es_h_<ključ>); bez prijevoda – opis iz baze (hrvatski, za razvoj)
function esHinweis(x) {
  const k = `admin.es_h_${x.schluessel}`;
  return T(k) !== k ? T(k) : x.hinweis || "";
}

function esZeile(x) {
  const feld = el("input", {
    type: x.typ === "zahl" ? "number" : x.typ === "zeit" ? "time" : "text",
    value: x.wert,
    min: x.typ === "zahl" ? "0" : null,
    step: x.typ === "zahl" ? "1" : null,
    class: x.typ === "text" || x.typ === "emails" ? "es-text" : "es-feld",
    "aria-label": x.schluessel,
  });
  const knopf = el("button", { class: "leise sp-knopf", disabled: true }, T("admin.es_speichern"));
  feld.addEventListener("input", () => { knopf.disabled = feld.value === x.wert; });
  knopf.addEventListener("click", async () => {
    knopf.disabled = true;
    const { data, error } = await sb.rpc("admin_einstellung_setzen", { p_schluessel: x.schluessel, p_wert: feld.value });
    if (error) {
      knopf.disabled = false;
      return meldung(T(`admin.es_fehler_${error.message}`) !== `admin.es_fehler_${error.message}` ? T(`admin.es_fehler_${error.message}`) : error.message, true);
    }
    meldung(T("admin.es_gespeichert", { name: x.schluessel, wert: feld.value }), false);
    esZeigen(data);
  });
  return el("tr", {},
    el("td", { class: "links" }, el("code", {}, x.schluessel), el("div", { class: "leise es-hinweis" }, esHinweis(x))),
    el("td", {}, feld),
    el("td", {}, knopf),
    el("td", { class: "leise" }, x.geaendert ? fmtZeit(x.geaendert) : ""));
}

// ───────── pregled karata (u kartici Statistik, isto razdoblje) ─────────
async function fsStatistikLaden() {
  const box = $("fs-statistik");
  if (!box) return;
  const { data, error } = await sb.rpc("admin_fahrscheine", { p_von: $("st-von").value, p_bis: $("st-bis").value });
  if (error) { box.replaceChildren(el("p", { class: "leise" }, error.message)); return; }
  const b = data.bestand || {};
  const spalten = [
    ["tag", "admin.fs_tag"], ["frei", "admin.fs_frei"], ["abo", "admin.fs_abo"], ["pakete", "admin.fs_pakete"],
    ["verbraucht", "admin.fs_verbraucht"], ["zurueck", "admin.fs_zurueck"],
    ["frei_gruppe", "admin.fs_frei_gruppe"], ["abo_gruppe", "admin.fs_abo_gruppe"], ["verbraucht_gruppe", "admin.fs_verbraucht_gruppe"],
    ["fruehzug", "admin.fs_fruehzug"], ["pendlerzug", "admin.fs_pendlerzug"], ["mittagszug", "admin.fs_mittagszug"], ["feierabendzug", "admin.fs_feierabendzug"],
    ["gruppen", "admin.fs_gruppen"], ["gruppen_eingeladen", "admin.fs_gruppen_eingeladen"],
  ];
  const kopf = el("tr", {}, ...spalten.map(([, k], i) => el("th", { class: i === 0 ? "links" : "" }, T(k))));
  const zeilen = data.tage.slice().reverse().map((z) =>
    el("tr", {}, ...spalten.map(([s], i) => el("td", { class: i === 0 ? "links" : "" }, i === 0 ? fmtDatum(z[s]) : stZahl(z[s])))));
  box.replaceChildren(
    el("div", { class: "kacheln" },
      stKachel(T("admin.fs_bestand"), stZahl((b.frei || 0) + (b.abo || 0) + (b.paket || 0)), T("admin.fs_bestand_u", { frei: stZahl(b.frei), abo: stZahl(b.abo), paket: stZahl(b.paket) })),
      stKachel(T("admin.fs_bestand_gruppe"), stZahl((b.frei_gruppe || 0) + (b.abo_gruppe || 0) + (b.paket_gruppe || 0)), T("admin.fs_bestand_u", { frei: stZahl(b.frei_gruppe), abo: stZahl(b.abo_gruppe), paket: stZahl(b.paket_gruppe) })),
      stKachel(T("admin.fs_spieler"), stZahl(b.spieler))),
    el("div", { class: "st-scroll" }, el("table", { class: "st-tab" }, el("thead", {}, kopf), el("tbody", {}, ...zeilen))));
}

$("nav-einstellungen").addEventListener("click", () => { zeige("einstellungen"); einstellungenLaden(); });
// pregled karata osvježava statistikLaden (statistik.js) zajedno sa statistikom – isto razdoblje
