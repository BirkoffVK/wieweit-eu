// Stil stranica Reisen (Sprint 04f): iste boje kao igra (varijable iz web/app/globals.css, src/daten.json),
// isto zaglavlje i navigacija (mobitel: traka dolje, računalo: u zaglavlju).
export function stil(cssVars: string, kopfCss: string): string {
  return `${cssVars}
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-400-normal.woff2") format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-600-normal.woff2") format("woff2"); font-weight: 600; font-display: swap; }
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-700-normal.woff2") format("woff2"); font-weight: 700; font-display: swap; }
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-ext-400-normal.woff2") format("woff2"); font-weight: 400; font-display: swap; unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-ext-600-normal.woff2") format("woff2"); font-weight: 600; font-display: swap; unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-ext-700-normal.woff2") format("woff2"); font-weight: 700; font-display: swap; unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF; }
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--bg); color: var(--tinte); font-family: "Poppins", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; font-size: 16px; line-height: 1.45; padding-bottom: calc(84px + env(safe-area-inset-bottom)); }
a { color: var(--teal-hell); }
h1 { font-size: 1.45rem; line-height: 1.2; margin: 0 0 4px; }
h2 { font-size: 1.1rem; margin: 22px 0 8px; }
h3 { font-size: 0.98rem; margin: 14px 0 6px; }
p { margin: 0 0 8px; }
.leise { color: var(--leise); }
.klein { font-size: 0.86rem; }
.caps { font-size: 0.78rem; letter-spacing: 0.06em; text-transform: uppercase; color: var(--leise); font-weight: 600; }
.gelb { color: var(--gelb); }

/* 37-11c: zaglavlje, navigacija i red liga = web/app/kopf.css (kopira ga vorbereiten.mjs) – ovdje se NE pišu */
${kopfCss}
/* razmještaj Workera (igra: .seite u globals.css): mobitel 560 px, računalo var(--stupac) – zaglavlje i sadržaj isti stupac.
   Rub 16 px i razmak gore kao igra (.seite 12 px + .kopf 4 px). */
.kopf { max-width: 560px; margin: 0 auto; padding: 16px 16px 10px; }
@media (min-width: 900px) {
  body { padding-bottom: 0; }
  .kopf { max-width: var(--stupac); }
}

/* sadržaj */
.inhalt { max-width: 560px; margin: 0 auto; padding: 0 16px 16px; }
@media (min-width: 900px) { .inhalt { max-width: var(--stupac); } }
.kachel { background: var(--flaeche); border: 1px solid var(--linie); border-radius: 14px; padding: 14px 16px; box-shadow: var(--schatten); margin: 0 0 12px; }
.kachel h2 { margin-top: 0; }
/* Sprint 37-08: javna stranica Erfolga – značka (rub + ikona) kao u igri */
.abz { position: relative; display: inline-block; flex: none; vertical-align: middle; }
.abz img { position: absolute; inset: 0; width: 100%; height: 100%; }
.erf-raster { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 10px; }
.erf-karte { display: flex; align-items: center; gap: 12px; margin: 0; color: var(--tinte); text-decoration: none; }
.erf-karte > span:last-child { display: flex; flex-direction: column; min-width: 0; }
.erf-kopf { display: flex; align-items: center; gap: 16px; margin: 6px 0 14px; }
.erf-tabelle { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
.erf-tabelle th, .erf-tabelle td { text-align: left; padding: 6px 6px; border-bottom: 1px solid var(--linie); vertical-align: middle; }
.erf-tabelle th { color: var(--leise); font-weight: 600; font-size: 0.8rem; }
.erf-tabelle .zahl, .erf-teile .zahl { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
.erf-stufe { white-space: nowrap; font-weight: 600; }
.erf-teile { list-style: none; margin: 0 0 12px; padding: 0; display: grid; gap: 8px; }
.erf-teile li { display: flex; align-items: center; gap: 10px; }
.erf-teile li > span:nth-child(2) { display: flex; flex-direction: column; min-width: 0; flex: 1; }
.raster { display: grid; gap: 16px; }
@media (min-width: 820px) { .raster { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); align-items: start; } }
.knopf { display: inline-block; border: 1px solid var(--gelb); background: var(--gelb); color: #111; border-radius: 12px; padding: 11px 18px; font-weight: 700; text-decoration: none; }
.knopf.zweit { background: var(--flaeche); border-color: var(--linie); color: var(--tinte); }
.zahlen { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; margin: 8px 0; }
.zahlen div { background: var(--flaeche-2); border-radius: 10px; padding: 8px; text-align: center; }
.zahlen b { display: block; font-size: 1.25rem; font-variant-numeric: tabular-nums; }
.zahlen span { color: var(--leise); font-size: 0.76rem; }

/* karta trokuta */
.tag-karte { width: 100%; max-width: 440px; height: auto; display: block; margin: 0 auto; }
.tag-karte .route { fill: none; stroke: var(--teal); stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; opacity: 0.85; }
.tag-karte .halt { fill: var(--flaeche); stroke: var(--teal); stroke-width: 2; }
.tag-karte .bahnhof { fill: var(--gelb); stroke: #111; stroke-width: 2.5; }
.tag-karte text { font: 700 22px "Poppins", sans-serif; fill: var(--tinte); paint-order: stroke; stroke: var(--bg); stroke-width: 5px; }

/* stanice (05c) */
.tag-karte .netz { stroke: var(--leise); stroke-width: 1.2; opacity: 0.35; }
.tag-karte .netz.eigen { stroke: var(--teal); stroke-width: 4; opacity: 0.9; stroke-linecap: round; }
.tag-karte .punkt { fill: var(--leise); opacity: 0.45; }
.gruss { display: inline-block; background: var(--flaeche); border: 1px solid var(--linie); border-radius: 14px 14px 14px 4px; padding: 4px 12px; font-weight: 700; margin: 4px 0 10px; }
.hinweis-heute { border: 2px solid var(--gelb); }
.bahnhof-liste { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 18px; }
.bahnhof-liste li { padding: 3px 0; break-inside: avoid; }
@media (min-width: 820px) { .bahnhof-liste { columns: 3; } }
.caps a { color: inherit; }

/* histogram (isto kao igra) */
.histo { display: flex; align-items: flex-end; gap: 3px; height: 110px; border-bottom: 1px solid var(--linie); }
.histo div { flex: 1; min-height: 2px; border-radius: 3px 3px 0 0; background: var(--teal-hell); opacity: 0.8; }
.histo-achse { display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--leise); margin: 3px 0 8px; }

/* pitanja */
.fragen { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px; }
.fragen li { background: var(--flaeche); border: 1px solid var(--linie); border-radius: 12px; padding: 10px 14px; }
.frage-kopf { display: flex; justify-content: space-between; gap: 8px; align-items: baseline; }
.frage-text { font-weight: 600; }
.frage-nr { color: var(--leise); font-size: 0.8rem; white-space: nowrap; }
.top { margin: 4px 0 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 4px 6px; counter-reset: top; }
.fragen .top li { counter-increment: top; border: 1px solid var(--linie); background: var(--flaeche-2); border-radius: 999px; padding: 1px 10px; font-size: 0.88rem; }
.top li::before { content: counter(top) ". "; color: var(--leise); }
.top .p { color: var(--leise); font-variant-numeric: tabular-nums; }
@media (min-width: 820px) { .fragen { display: grid; grid-template-columns: 1fr 1fr; } }
.tabelle { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
.tabelle td { padding: 4px 0; border-bottom: 1px solid var(--linie); }
.tabelle td:last-child { text-align: right; font-variant-numeric: tabular-nums; }
.tage { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 8px; }
.tage a { display: flex; justify-content: space-between; gap: 10px; background: var(--flaeche); border: 1px solid var(--linie); border-radius: 12px; padding: 10px 14px; color: var(--tinte); text-decoration: none; }
.tage a:hover { border-color: var(--teal-hell); }
.blaettern { display: flex; justify-content: space-between; gap: 8px; margin: 18px 0; flex-wrap: wrap; }
.hinweis { border-left: 4px solid var(--gelb); padding: 6px 12px; background: var(--flaeche); border-radius: 0 10px 10px 0; }
.fuss { max-width: 980px; margin: 0 auto; padding: 24px 16px 28px; color: var(--leise); font-size: 0.8rem; display: flex; flex-wrap: wrap; gap: 8px; align-items: center; justify-content: center; text-align: center; background: color-mix(in srgb, var(--bg) 85%, transparent); border-radius: 12px; } /* 106-17 f: čitljivo preko krajolika */
.fuss a { color: inherit; }
.fuss-recht { width: 100%; line-height: 1.9; }
/* 105-01: pravne stranice (recht.ts) */
.recht { overflow-wrap: anywhere; }
.recht h1 { margin-bottom: 12px; }
.recht ul, .recht ol { margin: 0 0 10px; padding-left: 1.3rem; }
.recht li { margin: 0 0 4px; }
.recht-tab { overflow-x: auto; margin: 0 0 12px; }
.recht table { width: 100%; min-width: 520px; border-collapse: collapse; font-size: 0.9rem; overflow-wrap: normal; }
.recht th, .recht td { text-align: left; vertical-align: top; padding: 8px 10px 8px 0; border-bottom: 1px solid var(--linie); font-weight: 400; }
.recht thead th { font-weight: 600; }
/* 106-17 b: tablica do tri stupca (cjenik) stane na mobitel */
@media (max-width: 560px) { .recht table:not(:has(tr > :nth-child(4))) { min-width: 0; font-size: 0.82rem; overflow-wrap: break-word; hyphens: auto; } .recht table:not(:has(tr > :nth-child(4))) :is(th, td) { padding-right: 6px; } }
.recht .preis { font-weight: 700; }
.recht-wahl { margin: 0 0 10px; }
.recht-wahl summary { cursor: pointer; padding: 10px 0; }
.recht-sprachen { display: flex; flex-wrap: wrap; gap: 4px 14px; margin: 0 0 10px; }
.recht-sprachen > * { padding: 6px 0; }
/* 105-10: otkaz i odustanak bez prijave (vertrag.ts) */
.vertrag form { display: flex; flex-direction: column; gap: 14px; margin-top: 14px; }
.vertrag fieldset { border: 1px solid var(--linie); border-radius: 12px; padding: 8px 14px 12px; margin: 0; min-width: 0; }
.vertrag legend { font-weight: 600; padding: 0 4px; }
.vt-wahl { display: flex; align-items: center; flex-wrap: wrap; gap: 4px 10px; min-height: 40px; }
.vt-wahl > span { flex: 1; min-width: 0; }
.vt-wahl input[type="radio"] { width: 20px; height: 20px; accent-color: var(--teal); flex: none; }
.vt-feld { display: flex; flex-direction: column; gap: 4px; }
.vt-feld > span { font-weight: 600; font-size: 0.92rem; }
.vertrag input:not([type="radio"]):not([type="hidden"]), .vertrag select, .vertrag textarea { font: inherit; color: var(--tinte); background: var(--bg); border: 1px solid var(--linie); border-radius: 10px; padding: 10px 12px; width: 100%; }
.vertrag .vt-wahl input[type="date"] { width: auto; }
@media (max-width: 480px) { .vertrag .vt-wahl input[type="date"] { flex: 1 0 100%; width: 100%; } } /* 106-17 a: datum u svom redu */
.vt-grund { display: none; margin-top: 6px; }
.vertrag fieldset:has(input[value="ausserordentlich"]:checked) .vt-grund { display: flex; }
.vertrag button.knopf { align-self: flex-start; font: inherit; font-weight: 700; cursor: pointer; }
.vt-beleg { margin: 10px 0 12px; }
.vt-beleg th { text-align: left; font-weight: 600; padding: 6px 12px 6px 0; vertical-align: top; border-bottom: 1px solid var(--linie); }
.vt-beleg td, .vt-beleg td:last-child { text-align: left; overflow-wrap: anywhere; }
.quellen { width: 100%; font-size: 0.7rem; opacity: 0.7; }

/* Deine Fahrt (učitava preglednik, fahrt.js) */
section#deine-fahrt { border: 2px solid var(--gelb); }
section#deine-fahrt h2 { margin: 0 0 6px; }
.df-liste { list-style: none; margin: 0; padding: 0; }
.df-liste > li { padding: 6px 0; border-bottom: 1px solid var(--linie); }
.df-liste > li:last-child { border-bottom: 0; }
.df-antwort { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.df-fz { display: inline-flex; align-items: center; gap: 8px; flex-wrap: wrap; } /* 37-11d: slika vozila / logo partnera uz odgovor */
.df-fz .sponsor .sp-name-kurz { color: var(--leise); }
.df-liste details li .fz-bild { margin-right: 4px; }
.df-liste details { margin-top: 4px; font-size: 0.88rem; }
.df-liste details ul { columns: 2; margin: 4px 0 0; padding-left: 1.1rem; }
.df-status { font-size: 0.85rem; }
.df-status.offen { color: #8a6d00; }
.df-status.anerkannt { color: #2e8b57; }
.df-status.abgelehnt { color: #9a3b3b; }

/* Sprint 16 (O1: kao igra) – zaglavlje, tema, stranice kolodvora */
.bild { margin: 0 0 12px; }
.bild img { display: block; width: 100%; max-width: 640px; height: auto; border-radius: 14px; border: 1px solid var(--linie); background: var(--flaeche-2); }
.bild figcaption { margin-top: 4px; }
.dp-chips a.an .leise { color: #fff; opacity: 0.8; } /* 37-11c: broj uz ligu u aktivnom čipu */
.liga-abz { display: inline-flex; gap: 2px; vertical-align: 1px; }
.liga-abz i { font-style: normal; font-weight: 700; font-size: 0.62rem; line-height: 1; padding: 2px 3px; border-radius: 3px; background: var(--flaeche-2); color: var(--leise); }
.az { margin: 6px 0 4px; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.heute-ligen { list-style: none; margin: 0 0 8px; padding: 0; display: flex; flex-direction: column; gap: 4px; }
.bhf-suche input { width: 100%; max-width: 420px; min-height: 44px; padding: 8px 12px; border: 1px solid var(--linie); border-radius: 12px; font: inherit; background: var(--flaeche); color: inherit; }
.az summary { cursor: pointer; color: var(--leise); font-weight: 600; }
.az .bahnhof-liste { margin-top: 8px; }
.tag-ohne { display: flex; justify-content: space-between; gap: 10px; background: var(--flaeche); border: 1px solid var(--linie); border-radius: 12px; padding: 10px 14px; }
.raster > div > .kachel + .kachel { margin-top: 0; }

/* Sprint 17 – Reisen za sve lige: kartice kolodvora (R5), „Am selben Tag“ (R6) */
.ort-karten { display: grid; gap: 10px; margin: 4px 0 14px; }
@media (min-width: 640px) { .ort-karten { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.ort-karte { display: flex; flex-direction: column; background: var(--flaeche); border: 1px solid var(--linie); border-radius: 14px; overflow: hidden; color: var(--tinte); text-decoration: none; box-shadow: var(--schatten); min-height: 44px; }
.ort-karte:hover { border-color: var(--teal-hell); }
.ort-karte img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; background: var(--flaeche-2); }
.ort-text { display: flex; flex-direction: column; gap: 2px; padding: 10px 14px 12px; }
.ort-text b { font-size: 1.05rem; }
.ort-mehr { margin-top: 4px; color: var(--teal-hell); font-weight: 600; }
.liga-links { display: flex; gap: 8px; flex-wrap: wrap; margin: 0; }
.am-selben { margin-top: 16px; }
/* 72-07: slika kolodvora dok se učitava – rezervirano mjesto u boji igre (ne prazan sivi okvir), bez skakanja rasporeda */
.bild img { aspect-ratio: 3 / 2; object-fit: cover; }
.bild img, .ort-karte img { background: linear-gradient(135deg, color-mix(in srgb, var(--teal-hell) 22%, var(--flaeche-2)), var(--flaeche-2) 70%); }
/* 73-04: PC – fotografija kolodvora preko cijele širine stupca (prije 640 px i prazan desni dio), niža;
   kartice kolodvora dana dijele širinu koliko ih ima (dan ima 2 kolodvora – prije prazan treći stupac) */
.bild img { max-width: none; }
@media (min-width: 820px) { .bild img { aspect-ratio: 16 / 7; } }
@media (min-width: 640px) { .ort-karten { grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); } }
`;
}
