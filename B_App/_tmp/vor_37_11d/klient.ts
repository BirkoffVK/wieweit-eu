// Okvir „Deine Fahrt“ na stranici dana i na /de/reisen (Sprint 04f, odluke Kresimira 19. 11. 2026, toč. 5, 7, 10):
// - nikad u keširanom HTML-u: preglednik ga učitava sam, sesijom iz igre (localStorage „wieweit-auth“, isti origin)
//   preko Edge Function „fahrt“ (akcija fahrt) – server vraća samo vlastitu vožnju
// - vidi ga samo tko je taj dan vozio; danas i jučer besplatno; stariji dan: samo „Du bist an diesem Tag gefahren …
//   🔒 Meine Fahrtenbuch“ i to samo ako je igrač taj dan stvarno vozio (19. 11. 2026, zahtjev Kresimira);
//   server pretplatu još ne provjerava – to dolazi sa Sprintom 06
// - puni popis priznatih odgovora: dan je zatvoren (stranica dana postoji tek tada)
// - sesija se ovdje NE osvježava (rotacija refresh tokena mogla bi odjaviti anonimnog igrača u igri):
//   ako je istekla, poveznica „Öffne kurz das Spiel“
// Napomena: bez backtickova i ${ } – kod je u template stringu.
// Sprint 37: tekstovi dolaze iz cfg.tx (ključevi „klient.*“ iz web/texte/<jezik>.json, slaže seiten.ts → rahmen); T(ključ, vrijednosti).
export const KLIENT_JS = `(function () {
  "use strict";
  var el = document.getElementById("deine-fahrt");
  var cfgEl = document.getElementById("wieweit-cfg");
  if (!el || !cfgEl) return;
  var cfg = JSON.parse(cfgEl.textContent || "{}");
  var datum = el.getAttribute("data-datum");
  var kompakt = el.hasAttribute("data-kompakt");
  var link = el.getAttribute("data-link") || "";
  // Sprint 17: liga dana (Regio dnevne stranice) – fahrt vraća vožnju te lige
  var spiel = el.getAttribute("data-spiel") || "de";
  function T(k, v) {
    var s = (cfg.tx && cfg.tx["klient." + k]) || k;
    if (v) for (var x in v) s = s.split("{" + x + "}").join(v[x]);
    return s;
  }

  function esc(t) {
    return String(t == null ? "" : t).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function name(id) { return (cfg.st && cfg.st[id]) || id; }
  function proz(x) { return T("prozent", { n: Math.round(Number(x) || 0) }); }
  function heuteBerlin() { return new Intl.DateTimeFormat("sv-SE", { timeZone: cfg.zone || "Europe/Berlin" }).format(new Date()); }
  function minusTag(iso) { var d = new Date(iso + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() - 1); return d.toISOString().slice(0, 10); }
  function zeige(html) { el.innerHTML = html; el.hidden = false; }
  function emojiFuerS(a) {
    if (a.j) return cfg.j || "";
    var e = cfg.fs && cfg.fs.length ? cfg.fs[0][1] : "";
    for (var i = 0; i < (cfg.fs || []).length; i++) if (a.s >= cfg.fs[i][0]) e = cfg.fs[i][1];
    return e;
  }

  var s = null;
  try { s = JSON.parse(localStorage.getItem("wieweit-auth") || "null"); } catch (e) {}
  if (!s || !s.access_token) return; // na ovom uređaju se još nije igralo

  var alt = datum < minusTag(heuteBerlin()); // starije od jučer → Meine Fahrtenbuch
  if (s.expires_at && s.expires_at * 1000 < Date.now() + 30000) {
    if (!kompakt && !alt) zeige("<h2>" + T("deine_fahrt") + '</h2><p class="leise">' + T("oeffne_spiel", { link: '<a href="/">' + T("das_spiel") + "</a>" }) + "</p>");
    return;
  }

  fetch(cfg.url + "/functions/v1/fahrt", {
    method: "POST",
    headers: { "Content-Type": "application/json", apikey: cfg.key, Authorization: "Bearer " + s.access_token },
    body: JSON.stringify({ aktion: "fahrt", datum: datum, spiel: spiel })
  })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (j) {
      if (!j || !j.fahrt) return; // taj dan nije vozio → ništa
      if (alt) {
        if (!kompakt) zeige("<h2>" + T("deine_fahrt") + "</h2><p>" + T("gefahren", { strecke: "<b>" + esc(name(j.fahrt.von)) + " → " + esc(name(j.fahrt.nach)) + "</b>" }) + "</p><p>" + T("details_abo", { abo: "<b>Meine Fahrtenbuch</b>" }) + "</p>");
        return;
      }
      zeichnen(j.fahrt);
    })
    .catch(function () {});

  function teilText(t, rueck) {
    if (!t || !t.ende) return "";
    var e = t.ende;
    if (e.radar) return T(rueck ? "rueck_geblitzt" : "hin_geblitzt");
    return T(rueck ? "rueck_bis" : "hin_bis", { proz: proz(e.proz), ort: esc(name(e.station)) }) + (e.meister ? " 🏅" : "");
  }

  function status(erg) {
    var k = erg && erg.kandidatur;
    var p = erg && erg.pruefung && erg.pruefung.length ? erg.pruefung[erg.pruefung.length - 1] : null;
    if (!k || k.nr == null || !p) return "";
    var txt = p.status === "anerkannt" ? (p.als && p.als !== p.text ? T("anerkannt_als", { als: esc(p.als) }) : T("anerkannt"))
      : p.status === "abgelehnt" ? T("nicht_anerkannt") : T("wird_geprueft");
    return '<div class="df-status ' + esc(p.status) + '">' + T("eingereicht", { text: esc(p.text) }) + " – " + txt + "</div>";
  }

  function liste(titel, t) {
    if (!t || !t.fragen) return "";
    var h = '<h3 class="df-teil">' + titel + "</h3><ol class=\\"df-liste\\">";
    for (var k = 0; k < t.fragen.length; k++) {
      var f = t.fragen[k], erg = (t.erg || [])[k] || {};
      var a = erg.antwort != null && f.antworten ? f.antworten[erg.antwort] : null;
      var fz = erg.fahrzeug && cfg.fz ? cfg.fz[erg.fahrzeug] || "" : "⚠️";
      h += "<li><div class=\\"leise klein\\">" + esc(f.frage) + "</div>";
      h += '<div class="df-antwort"><span>' + fz + " <b>" + (a ? esc(a.n) : "–") + "</b></span><span>" + T("plus_km", { n: Math.round(Number(erg.km) || 0) }) + "</span></div>";
      h += status(erg);
      var alle = (f.antworten || []).filter(function (x) { return x; });
      if (alle.length && !f.nur_eigene) {
        alle.sort(function (x, y) { return x.s - y.s || String(x.n).localeCompare(String(y.n), cfg.sprache || "de"); });
        h += "<details><summary>" + T("alle_antworten", { n: alle.length }) + "</summary><ul>";
        for (var i = 0; i < alle.length; i++) h += "<li>" + emojiFuerS(alle[i]) + " " + esc(alle[i].n) + "</li>";
        h += "</ul></details>";
      }
      h += "</li>";
    }
    return h + "</ol>";
  }

  function zeichnen(f) {
    var km2 = (f.hin.ende.km2 || 0) + (f.rueck ? f.rueck.ende.km2 || 0 : 0);
    var mgl = (f.hin.ende.moeglich || 0) + (f.rueck ? f.rueck.ende.moeglich || 0 : 0);
    var tag = mgl ? (100 * km2) / mgl : 0;
    var strecke = esc(name(f.von)) + " → " + esc(name(f.nach));
    if (kompakt) {
      zeige("<p><b>" + T("gestern") + "</b> " + proz(tag) + " · " + strecke + (link ? ' · <a href="' + esc(link) + '#deine-fahrt">' + T("ansehen") + "</a>" : "") + "</p>");
      return;
    }
    var h = "<h2>" + T("deine_fahrt") + "</h2>";
    h += "<p><b>" + strecke + "</b> · " + T("erobert", { proz: "<b>" + proz(tag) + "</b>" }) + "</p>";
    h += '<p class="leise klein">' + teilText(f.hin, false) + (f.rueck ? " · " + teilText(f.rueck, true) : T("ohne_rueckfahrt")) + "</p>";
    h += liste(T("hinfahrt"), f.hin) + liste(T("rueckfahrt"), f.rueck);
    zeige(h);
  }
})();
`;
