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
  // 37-11d (odluka Kresimira 27. 11. 2026): vozila kao u igri (components/FahrzeugBild.tsx) – slika iz Blendera
  // (/fahrzeuge/<id>.webp); uz vlastiti odgovor prodano vozilo = logo partnera u krugu + „Anzeige“ (zakupi: public.sponsoren,
  // po datumu dana – kao lib/sponsoren.ts). Slika ili logo koji se ne učita → slika vozila / emoji.
  var BILDER = { zu_fuss: 1, fahrrad: 1, bus: 1, auto: 1, zug: 1, schnellzug: 1, flugzeug: 1, rakete: 1 };
  var sp = null;
  function zakup(id) {
    var l = (sp && sp.buchungen) || [];
    for (var i = 0; i < l.length; i++) if (l[i].fahrzeug === id && l[i].von <= datum && datum <= l[i].bis) return l[i];
    return null;
  }
  function logoUrl(b) { return b.logo_url || "/sponsoren/" + encodeURIComponent(b.logo); }
  function spTitel(b) { return esc((cfg.spt || "").split("{name}").join(b.name)); }
  function bild(id, gr, mitLogo) {
    if (!id) return "";
    var n = esc((cfg.fn && cfg.fn[id]) || id);
    var b = mitLogo ? zakup(id) : null;
    if (b) return '<span class="fz-logo" data-fz="' + esc(id) + '" data-gr="' + gr + '" style="width:' + gr + "px;height:" + gr + 'px" title="' + spTitel(b) + '"><img src="' + esc(logoUrl(b)) + '" alt="' + n + " · " + esc(b.name) + '"></span>';
    var e = (cfg.fz && cfg.fz[id]) || "";
    if (!BILDER[id]) return e;
    return '<img class="fz-bild" data-e="' + esc(e) + '" src="/fahrzeuge/' + id + '.webp" alt="' + n + '" title="' + n + '" width="' + gr + '" height="' + gr + '">';
  }
  function marke(id) {
    var b = zakup(id);
    if (!b) return "";
    var inn = '<span class="sp-name-kurz">' + esc(b.name) + '</span> <span class="sp-anzeige">' + esc(cfg.anz || "") + "</span>";
    if (!b.url) return ' <span class="sponsor kurz" title="' + spTitel(b) + '">' + inn + "</span>";
    return ' <a class="sponsor kurz" data-sp="' + esc(b.id) + '" href="' + esc(b.url) + '" target="_blank" rel="sponsored noopener noreferrer" title="' + spTitel(b) + '">' + inn + "</a>";
  }
  function fzFuerS(a) {
    if (a.j) return cfg.j || "";
    var id = cfg.fs && cfg.fs.length ? cfg.fs[0][1] : "";
    for (var i = 0; i < (cfg.fs || []).length; i++) if (a.s >= cfg.fs[i][0]) id = cfg.fs[i][1];
    return id;
  }
  function rpc(fn, args) {
    return fetch(cfg.url + "/rest/v1/rpc/" + fn, { method: "POST", headers: { "Content-Type": "application/json", apikey: cfg.key }, body: JSON.stringify(args) });
  }
  // nakon iscrtavanja: rezerva za slike koje se ne učitaju, klik na partnera (+1 po danu, kao u igri)
  function nachZeichnen() {
    var bl = el.querySelectorAll("img.fz-bild");
    for (var i = 0; i < bl.length; i++) bl[i].addEventListener("error", function () { this.replaceWith(document.createTextNode(this.getAttribute("data-e") || "")); });
    var lg = el.querySelectorAll(".fz-logo img");
    for (var j = 0; j < lg.length; j++) lg[j].addEventListener("error", function () {
      var s = this.parentNode, t = document.createElement("span");
      t.innerHTML = bild(s.getAttribute("data-fz"), +s.getAttribute("data-gr"), false);
      s.replaceWith(t.firstChild || document.createTextNode(""));
    });
    var sl = el.querySelectorAll("a.sponsor[data-sp]");
    for (var k = 0; k < sl.length; k++) sl[k].addEventListener("click", function () { rpc("sponsor_klick", { p_id: this.getAttribute("data-sp") }).catch(function () {}); });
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
      // 37-11d: zakupi lige za logo partnera (bez njih: slike vozila)
      if (kompakt) return zeichnen(j.fahrt); // kratki redak na /de/reisen bez vozila
      return rpc("sponsoren", { p_spiel: spiel })
        .then(function (r) { return r.ok ? r.json() : null; })
        .catch(function () { return null; })
        .then(function (d) { sp = d; zeichnen(j.fahrt); });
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
      var fz = erg.fahrzeug ? bild(erg.fahrzeug, 34, true) : "⚠️"; // 37-11d: kao odgovori u igri (34 px, logo partnera)
      h += "<li><div class=\\"leise klein\\">" + esc(f.frage) + "</div>";
      h += '<div class="df-antwort"><span class="df-fz">' + fz + " <b>" + (a ? esc(a.n) : "–") + "</b>" + (a ? marke(erg.fahrzeug) : "") + "</span><span>" + T("plus_km", { n: Math.round(Number(erg.km) || 0) }) + "</span></div>";
      h += status(erg);
      var alle = (f.antworten || []).filter(function (x) { return x; });
      if (alle.length && !f.nur_eigene) {
        alle.sort(function (x, y) { return x.s - y.s || String(x.n).localeCompare(String(y.n), cfg.sprache || "de"); });
        h += "<details><summary>" + T("alle_antworten", { n: alle.length }) + "</summary><ul>";
        for (var i = 0; i < alle.length; i++) h += "<li>" + bild(fzFuerS(alle[i]), 22, false) + " " + esc(alle[i].n) + "</li>"; // kao u igri: bez loga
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
    nachZeichnen();
  }
})();
`;
