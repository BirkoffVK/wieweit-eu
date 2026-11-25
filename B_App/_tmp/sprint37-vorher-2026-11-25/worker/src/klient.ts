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

  function esc(t) {
    return String(t == null ? "" : t).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function name(id) { return (cfg.st && cfg.st[id]) || id; }
  function proz(x) { return Math.round(Number(x) || 0) + " %"; }
  function heuteBerlin() { return new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date()); }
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
    if (!kompakt && !alt) zeige('<h2>Deine Fahrt</h2><p class="leise">Öffne kurz <a href="/">das Spiel</a> – danach siehst du hier deine Fahrt.</p>');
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
        if (!kompakt) zeige('<h2>Deine Fahrt</h2><p>Du bist an diesem Tag gefahren: <b>' + esc(name(j.fahrt.von)) + " → " + esc(name(j.fahrt.nach)) + '</b>.</p><p>🔒 Alle Details siehst du mit <b>Meine Fahrtenbuch</b> – kommt bald.</p>');
        return;
      }
      zeichnen(j.fahrt);
    })
    .catch(function () {});

  function teilText(t, rueck) {
    if (!t || !t.ende) return "";
    var e = t.ende;
    if (e.radar) return (rueck ? "Rück" : "Hin") + " 📸 geblitzt";
    return (rueck ? "Rück " : "Hin ") + proz(e.proz) + " bis " + esc(name(e.station)) + (e.meister ? " 🏅" : "");
  }

  function status(erg) {
    var k = erg && erg.kandidatur;
    var p = erg && erg.pruefung && erg.pruefung.length ? erg.pruefung[erg.pruefung.length - 1] : null;
    if (!k || k.nr == null || !p) return "";
    var txt = p.status === "anerkannt" ? "✓ anerkannt" + (p.als && p.als !== p.text ? " als " + esc(p.als) : "")
      : p.status === "abgelehnt" ? "✗ nicht anerkannt" : "⏳ wird geprüft";
    return '<div class="df-status ' + esc(p.status) + '">Eingereicht: „' + esc(p.text) + '“ – ' + txt + "</div>";
  }

  function liste(titel, t) {
    if (!t || !t.fragen) return "";
    var h = '<h3 class="df-teil">' + titel + "</h3><ol class=\\"df-liste\\">";
    for (var k = 0; k < t.fragen.length; k++) {
      var f = t.fragen[k], erg = (t.erg || [])[k] || {};
      var a = erg.antwort != null && f.antworten ? f.antworten[erg.antwort] : null;
      var fz = erg.fahrzeug && cfg.fz ? cfg.fz[erg.fahrzeug] || "" : "⚠️";
      h += "<li><div class=\\"leise klein\\">" + esc(f.frage) + "</div>";
      h += '<div class="df-antwort"><span>' + fz + " <b>" + (a ? esc(a.n) : "–") + "</b></span><span>+" + Math.round(Number(erg.km) || 0) + " km</span></div>";
      h += status(erg);
      var alle = (f.antworten || []).filter(function (x) { return x; });
      if (alle.length && !f.nur_eigene) {
        alle.sort(function (x, y) { return x.s - y.s || String(x.n).localeCompare(String(y.n), "de"); });
        h += "<details><summary>Alle " + alle.length + " gültigen Antworten</summary><ul>";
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
      zeige('<p><b>Deine Fahrt gestern:</b> ' + proz(tag) + " · " + strecke + (link ? ' · <a href="' + esc(link) + '#deine-fahrt">ansehen</a>' : "") + "</p>");
      return;
    }
    var h = "<h2>Deine Fahrt</h2>";
    h += "<p><b>" + strecke + "</b> · <b>" + proz(tag) + "</b> erobert</p>";
    h += '<p class="leise klein">' + teilText(f.hin, false) + (f.rueck ? " · " + teilText(f.rueck, true) : " · ohne Rückfahrt") + "</p>";
    h += liste("Hinfahrt", f.hin) + liste("Rückfahrt", f.rueck);
    zeige(h);
  }
})();
`;
