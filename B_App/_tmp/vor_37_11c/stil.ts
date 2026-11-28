// Stil stranica Reisen (Sprint 04f): iste boje kao igra (varijable iz web/app/globals.css, src/daten.json),
// isto zaglavlje i navigacija (mobitel: traka dolje, računalo: u zaglavlju).
export function stil(cssVars: string): string {
  return `${cssVars}
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-400-normal.woff2") format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-600-normal.woff2") format("woff2"); font-weight: 600; font-display: swap; }
@font-face { font-family: "Poppins"; src: url("/fonts/poppins-latin-700-normal.woff2") format("woff2"); font-weight: 700; font-display: swap; }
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

/* zaglavlje i navigacija – 1:1 kao igra (web/app/globals.css: .kopf, .marke, .kopf-info, .thema, .konto-knopf, .navi; 27. 11. 2026) */
/* 37-11b (odluka Kresimira 27. 11. 2026): jedna širina za igru i Worker – na računalu zaglavlje i sadržaj u istom stupcu od 980 px
   (16 px ruba → sadržaj 948 px, logo poravnat sa sadržajem); mobitel 560 px. Isto: globals.css .seite.ohne-karte. */
.kopf { display: flex; justify-content: space-between; align-items: center; padding: 16px 16px 10px; max-width: 980px; margin: 0 auto; }
.marke { font: inherit; font-weight: 700; font-size: clamp(1.05rem, 5vw, 1.35rem); letter-spacing: -0.01em; display: flex; align-items: center; gap: 8px; white-space: nowrap; flex: none; color: inherit; text-decoration: none; }
.marke-logo { height: 1.75em; width: auto; flex: none; margin: -0.2em 0; }
.kopf-info { display: flex; gap: 12px; color: var(--leise); font-size: var(--fs-s, 0.875rem); align-items: center; white-space: nowrap; flex: none; }
.thema { display: inline-flex; align-items: center; justify-content: center; background: var(--flaeche); border: 1px solid var(--linie); border-radius: 999px; width: 34px; height: 34px; cursor: pointer; font-size: 1rem; font: inherit; padding: 0; color: var(--tinte); text-decoration: none; }
.hilfe-knopf { font-weight: 700; color: var(--leise); }
.konto-knopf { position: relative; flex: none; }
.konto-figur svg { display: block; color: var(--tinte); }
.konto-knopf.an { border-color: #3FAD6A; }
.konto-haken { position: absolute; right: -4px; bottom: -4px; width: 16px; height: 16px; border-radius: 50%; background: #3FAD6A; color: #fff; font-size: 10px; line-height: 16px; font-weight: 700; text-align: center; }
.konto-knopf.gast { width: auto; gap: 6px; padding: 0 12px 0 9px; }
.konto-knopf.gast .konto-figur { opacity: 0.8; }
.konto-text { font-size: 0.875rem; font-weight: 600; color: var(--tinte); }
.navi { position: fixed; left: 0; right: 0; bottom: 0; z-index: 30; display: flex; justify-content: space-around; background: var(--flaeche); border-top: 1px solid var(--linie); padding: 4px 4px calc(4px + env(safe-area-inset-bottom)); box-shadow: 0 -2px 12px rgba(20, 25, 27, 0.06); }
.navi a { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 1px; padding: 6px 2px; color: var(--leise); font-size: 0.75rem; font-weight: 600; text-decoration: none; border-radius: 10px; }
.navi a.an { color: var(--tinte); background: var(--flaeche-2); }
.navi-icon { width: 24px; height: 24px; display: block; color: var(--leise); }
.navi a.an .navi-icon { color: var(--radnja); }
@media (max-width: 480px) { .kopf-info > .thema:not(.hilfe-knopf):not(.konto-knopf):not(.klang) { display: none; } }
@media (max-width: 599px), (min-width: 900px) and (max-width: 1099px) { .konto-knopf.gast { width: 34px; padding: 0; } .konto-text { display: none; } }
@media (min-width: 900px) and (max-width: 1099px) { .kopf-info > .thema:not(.hilfe-knopf):not(.konto-knopf):not(.klang) { display: none; } }
@media (max-width: 399px) { .kopf .marke-name { display: none; } .kopf-info > .thema:not(.hilfe-knopf):not(.konto-knopf) { display: none; } }
@media (min-width: 900px) {
  body { padding-bottom: 0; }
  .kopf { position: sticky; top: 0; z-index: 20; background: var(--bg); gap: 16px; }
  .navi { position: static; z-index: auto; flex: 1; justify-content: center; gap: 4px; background: none; border: 0; box-shadow: none; padding: 0; }
  .navi a { flex: 0 0 auto; flex-direction: row; gap: 8px; font-size: 1rem; padding: 8px 14px; }
}
@media (min-width: 900px) and (max-width: 1150px) {
  .kopf { gap: 10px; }
  .marke { font-size: 1.125rem; }
  .navi a { padding: 6px 8px; font-size: 0.875rem; gap: 4px; }
  .kopf-info { gap: 8px; }
}

/* sadržaj */
.inhalt { max-width: 560px; margin: 0 auto; padding: 0 16px 16px; }
@media (min-width: 900px) { .inhalt { max-width: 980px; } }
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
.fuss { max-width: 980px; margin: 0 auto; padding: 24px 16px 28px; color: var(--leise); font-size: 0.8rem; display: flex; flex-wrap: wrap; gap: 8px; align-items: center; justify-content: center; text-align: center; }
.fuss a { color: inherit; }
.quellen { width: 100%; font-size: 0.7rem; opacity: 0.7; }

/* Deine Fahrt (učitava preglednik, fahrt.js) */
section#deine-fahrt { border: 2px solid var(--gelb); }
section#deine-fahrt h2 { margin: 0 0 6px; }
.df-teil { margin: 10px 0 4px; }
.df-liste { list-style: none; margin: 0; padding: 0; }
.df-liste > li { padding: 6px 0; border-bottom: 1px solid var(--linie); }
.df-liste > li:last-child { border-bottom: 0; }
.df-antwort { display: flex; justify-content: space-between; gap: 8px; }
.df-liste details { margin-top: 4px; font-size: 0.88rem; }
.df-liste details ul { columns: 2; margin: 4px 0 0; padding-left: 1.1rem; }
.df-status { font-size: 0.85rem; }
.df-status.offen { color: #8a6d00; }
.df-status.anerkannt { color: #2e8b57; }
.df-status.abgelehnt { color: #9a3b3b; }

/* Sprint 16 (O1: kao igra) – zaglavlje, tema, stranice kolodvora */
@media (pointer: coarse) { .thema { position: relative; } .thema::after { content: ""; position: absolute; inset: -5px; } }
.bild { margin: 0 0 12px; }
.bild img { display: block; width: 100%; max-width: 640px; height: auto; border-radius: 14px; border: 1px solid var(--linie); background: var(--flaeche-2); }
.bild figcaption { margin-top: 4px; }
.pillen { display: flex; gap: 6px; overflow-x: auto; white-space: nowrap; padding: 2px 0 8px; scrollbar-width: none; }
.pillen::-webkit-scrollbar { display: none; }
/* 37-11b: red liga kao u igri (globals.css .dp-chips button) – tirkizna aktivna liga */
.pillen a { flex: none; display: inline-flex; align-items: center; gap: 4px; min-height: 36px; border: 1px solid var(--linie); background: var(--flaeche); color: var(--tinte); border-radius: 999px; padding: 0 12px; font-size: 0.875rem; text-decoration: none; }
.pillen a.an { background: var(--radnja); border-color: var(--radnja); color: #fff; }
.pillen a.an .leise { color: #fff; opacity: 0.8; }
@media (pointer: coarse) { .pillen a { min-height: 44px; display: inline-flex; align-items: center; gap: 4px; } }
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

/* Sprint 17 – Reisen za sve lige: kartice kolodvora (R5), „Regio heute“ (R4), „Am selben Tag“ (R6) */
.ort-karten { display: grid; gap: 10px; margin: 4px 0 14px; }
@media (min-width: 640px) { .ort-karten { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.ort-karte { display: flex; flex-direction: column; background: var(--flaeche); border: 1px solid var(--linie); border-radius: 14px; overflow: hidden; color: var(--tinte); text-decoration: none; box-shadow: var(--schatten); min-height: 44px; }
.ort-karte:hover { border-color: var(--teal-hell); }
.ort-karte img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; background: var(--flaeche-2); }
.ort-text { display: flex; flex-direction: column; gap: 2px; padding: 10px 14px 12px; }
.ort-text b { font-size: 1.05rem; }
.ort-mehr { margin-top: 4px; color: var(--teal-hell); font-weight: 600; }
.liga-karten { display: grid; gap: 10px; margin-bottom: 12px; }
@media (min-width: 640px) { .liga-karten { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 980px) { .liga-karten { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (min-width: 980px) { .liga-karten { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.liga-karten .kachel { margin: 0; }
.liga-links { display: flex; gap: 8px; flex-wrap: wrap; margin: 0; }
.am-selben { margin-top: 16px; }
`;
}
