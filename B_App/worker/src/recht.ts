// Sprint 105-01 (24. 12. 2026): pravne stranice iz baze (recht_seite, uređuju se u adminu › Rad › Pravne stranice) – bez prijave i bez builda.
//   /impressum/ · /terms/ · /privacy/ · /refunds/ · /pricing/;   stara /datenschutz/ → 301 /privacy/
// Jezik: ?sprache= (izbor na stranici, veze u tekstu) → kolačić igre → jezik preglednika → engleski. Nema prijevoda → službeni engleski uz napomenu.
// 105-12: u Québecu uvijek najprije francuski; drugi jezik tek izborom na stranici (?wahl=1) – uvjeti, točka 15.
// Cjenik: cijene za zemlju posjetitelja čita preglednik iz Paddlea (PricePreview, kao web/lib/abo.ts); [[PRICE]] se nikad ne vidi.
import daten from "./daten.json";
import { OHNE_CENT, PLUS_STEUER, type PreisArt } from "../../web/lib/preis";
import { RECHT_SEITEN, rechtHtml, type RechtSeite } from "../../web/lib/rechtText";
import { esc, rahmen, type Umgebung } from "./seiten";
import { aktuelleSprache, intlCode, sprachKurzName, t as T, type TextKey } from "./texte";

export type RechtDaten = { verzija: number; vrijedi_od: string; sprache: string; tekst: string; ersatz: boolean; sprachen: string[] };
type Paddle = { token: string; preise: Record<PreisArt, string> };

const NASLOV: Record<RechtSeite, TextKey> = {
  impressum: "fuss.impressum",
  terms: "fuss.nutzung",
  privacy: "fuss.datenschutz",
  refunds: "fuss.erstattung",
  pricing: "fuss.preise",
};
const PFAD = new RegExp(`^/(${RECHT_SEITEN.join("|")}|datenschutz)(/?)$`);

/** stranica adrese i kanonska adresa (null = nije pravna stranica) */
export function rechtZiel(pfad: string): { seite: RechtSeite; kanon: string } | null {
  const m = PFAD.exec(pfad);
  if (!m) return null;
  const seite = (m[1] === "datenschutz" ? "privacy" : m[1]) as RechtSeite;
  return { seite, kanon: `/${seite}/` };
}
/** dan za ključ predmemorije: nova verzija počinje vrijediti u ponoć (Berlin, kao recht_aktuell u bazi) */
export const rechtTag = () => new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date());

/** 105-06: ?verzija=N (0 = verzija koja vrijedi) */
export const rechtVerzija = (url: URL) => {
  const v = url.searchParams.get("verzija") ?? "";
  return /^[1-9]\d{0,3}$/.test(v) ? Number(v) : 0;
};

/** poveznice u podnožju svih stranica */
export const rechtLinks = () => RECHT_SEITEN.map((s) => `<a href="/${s}/">${esc(T(NASLOV[s]))}</a>`).join(" · ");

function preiseJs(p: Paddle): string {
  const cfg = { ...p, plus: PLUS_STEUER, ohneCent: OHNE_CENT, sprache: intlCode(aktuelleSprache()), steuer: T("abo.plus_steuer"), fehler: T("recht.preis_fehler") };
  return `<script>(function(){var c=${JSON.stringify(cfg).replace(/</g, "\\u003c")},f=[].slice.call(document.querySelectorAll("[data-preis]"));
function leer(){f.forEach(function(e){if(!e.dataset.da)e.textContent=c.fehler})}
if(!c.token)return leer();
var s=document.createElement("script");s.src="https://cdn.paddle.com/paddle/v2/paddle.js";s.onerror=leer;
s.onload=function(){try{var P=window.Paddle;if(c.token.indexOf("test_")===0)P.Environment.set("sandbox");P.Initialize({token:c.token});
var ids=Object.keys(c.preise).filter(function(k){return c.preise[k]});if(!ids.length)return leer();
P.PricePreview({items:ids.map(function(k){return{priceId:c.preise[k],quantity:1}})}).then(function(r){var d=r.data,w=d.currencyCode,plus=c.plus.indexOf((d.address||{}).countryCode)>=0;
f.forEach(function(e){var z=d.details.lineItems.filter(function(x){return x.price.id===c.preise[e.dataset.preis]})[0];if(!z)return;
var b=Number(plus?z.totals.subtotal:z.totals.total);if(c.ohneCent.indexOf(w)<0)b=b/100;var n=b%1?2:0;
var t=new Intl.NumberFormat(c.sprache,{style:"currency",currency:w,minimumFractionDigits:n,maximumFractionDigits:n}).format(b);
e.textContent=plus?c.steuer.replace("{preis}",function(){return t}):t;e.dataset.da="1"});leer()}).catch(leer)}catch(x){leer()}};
document.head.appendChild(s)})();</script>`;
}

export function seiteRecht(u: Umgebung, seite: RechtSeite, d: RechtDaten | null, nr = 0): string {
  const titel = T(NASLOV[seite]);
  const kopf = { titel: `${titel} – WieWeit?`, beschreibung: titel, pfad: `/${seite}/`, index: !!d && !nr };
  if (!d)
    return rahmen(u, kopf, `<section class="kachel"><h1>${esc(titel)}</h1><p>${esc(T("recht.kommt"))}</p><p><a class="knopf" href="/">${esc(T("recht.zum_spiel"))}</a></p></section>`);
  const sprachen =
    d.sprachen.length > 1
      ? `<details class="recht-wahl klein"><summary>${esc(T("recht.sprachen"))}: <b lang="${esc(intlCode(d.sprache))}">${esc(sprachKurzName(d.sprache))}</b></summary><nav class="recht-sprachen" aria-label="${esc(T("recht.sprachen"))}">${d.sprachen
          .map((s) => {
            const n = `<span lang="${esc(intlCode(s))}">${esc(sprachKurzName(s))}</span>`;
            return s === d.sprache ? `<b aria-current="true">${n}</b>` : `<a href="/${seite}/?sprache=${encodeURIComponent(s)}${nr ? `&amp;verzija=${nr}` : ""}&amp;wahl=1">${n}</a>`;
          })
          .join("")}</nav></details>`
      : "";
  const hinweis = d.ersatz ? `<p class="hinweis klein">${esc(T("recht.andere_sprache"))}</p>` : "";
  const tekst = rechtHtml(d.tekst, { datum: d.vrijedi_od, sprache: intlCode(d.sprache), leser: aktuelleSprache() });
  const paddle = (daten as { paddle?: Paddle }).paddle ?? { token: "", preise: { monat: "", jahr: "", familie_monat: "", familie_jahr: "" } };
  return rahmen(u, kopf, `${sprachen}${hinweis}<article class="kachel recht" lang="${esc(intlCode(d.sprache))}">${tekst}</article>${seite === "pricing" ? preiseJs(paddle) : ""}`);
}
