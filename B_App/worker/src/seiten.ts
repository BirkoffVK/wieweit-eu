// HTML stranica Reisen (Sprint 04f, odluke Kresimira 19. 11. 2026, toč. 2–6, 13, 16 u A_Doku/AC_Sprint/04_…).
// Podaci dolaze iz baze (reisen_tag / reisen_uebersicht / reisen_archiv – pragovi su već primijenjeni u bazi).
// Javno samo zbirni podaci; osobni okvir „Deine Fahrt“ puni preglednik (klient.ts), nikad ovaj HTML.
import daten from "./daten.json"; // 78-00i: samo izgled (cssVars, kopfCss) i verzija objave koda
import { t as T, tn as Tn, PSEUDO, aktuelleSprache, aktuelleZone, datumText, intlZahl, landEigenName, sprachGruppen, sprachKurz, sprachKurzName, sprachName, sprachenListe, tGruppe, uiJetzt, type TextKey } from "./texte";
import { aktuelleIgra, aktuelleKarta, bahnhofBasis, igraQuery, kartaSprachen, kartaVon, seitenKarta } from "./sprachpfad";
import { hauptSpiel, inhalt as sadrzaj, offeneSpiele, spiele } from "./inhalt";
import { rechtLinks } from "./recht"; // 105-01
import { vertragLinks } from "./vertrag"; // 105-10

export type Zelle = number | string;
export type Histo = { n: number; radar: number; avg: number | null; max: number | null; bins: number[] };
export type Frage = {
  richtung: "hin" | "rueck";
  position: number;
  lokal: boolean;
  id: string;
  frage: string;
  grenzen: string | null;
  bereich: string | null;
  schwierigkeit: string | null;
  ort: string | null;
  anzahl_antworten: number;
  fahrten: number;
  treffer: number | null;
  treffer_prozent: number | null;
  top: { antwort: string; prozent: number | null }[] | null;
};
export type TagDaten = {
  datum: string;
  tag: number;
  stationen: string[];
  trassen: Record<string, { ueber: string[]; km: number; ids: string[] }> | null;
  endgueltig: boolean;
  stand: string;
  fahrten: number;
  statistik_ok: boolean;
  statistik: null | {
    rueck: number;
    meister: Zelle;
    radar_hin: Zelle;
    radar_rueck: Zelle;
    richtungen: Record<string, Zelle>;
    hin: Histo;
    rueck_hist: Histo | null;
  };
  fragen: Frage[];
  schwerste: Frage | null;
  vortag: string | null;
  folgetag: string | null;
  konst: { min_tag: number };
};
export type ArchivTag = { datum: string; tag: number; stationen: string[]; fahrten: number | null; index: boolean };
export type Uebersicht = {
  heute: { datum: string; tag: number; stationen: string[] } | null;
  gestern: { datum: string; tag: number; stationen: string[]; fahrten: number | null; statistik_ok: boolean; schwerste: Frage | null } | null;
  letzte: ArchivTag[];
  monate: { monat: string; tage: number }[];
  konst: { min_tag: number };
};
// analyticsToken (Sprint 22): Cloudflare Web Analytics – bez kolačića; prazno (lokalno) = bez skripte
export type Umgebung = { origin: string; supabaseUrl: string; publishableKey: string; indexieren: boolean; analyticsToken?: string };

// 44-04: igra je na putanji jezika (/de/) – zaglavlje i sitemap vode izravno onamo (ne preko „/“)
// 78-00i: sadržaj iz baze (src/inhalt.ts) – funkcije umjesto konstanti (mijenja se u radu, bez deploya)
const start = () => hauptSpiel()?.pfad ?? "/de/";
// Sprint 16: sva mjesta svih liga (poveznice na stranice kolodvora)
const ORTE = () => sadrzaj().orte;

// Sprint 17 (odluke Kresimira 22. 11. 2026, A_Doku/AC_Sprint/17_Sprint_Reisen.md): Reisen za sve lige.
// R1 (iz 10a): Bundesliga /de/reisen/… (Sprint 60: Regio lige ukinute); R2: javno za sve; R3/R7: isti pragovi i indeks.
export type Liga = { id: string; name: string; kurz: string; art: string; pfad: string; zeitzone?: string };
// 57-09: dan igre po zoni karte (spiele.zeitzone, Admin › Mreža) – „danas“, „jučer“ i „privremeno“ na Reisen
export const ligaZone = (s: Liga) => s.zeitzone || aktuelleZone();
export const ligen = (): Liga[] => offeneSpiele(); // 109-01: bez zatvorenih zemalja
// 109-03 (O2): u tražilice samo stranice nacionalnih igara
const indexLiga = (s: Liga & { razina?: string }) => (s.razina ?? "nac") === "nac";
// prazna igra samo dok sadržaj još nije učitan (baza nikad nije odgovorila)
export const haupt = (): Liga => hauptSpiel() ?? { id: "", name: "", kurz: "", art: "haupt", pfad: "/de/" };
export const reisenBasis = (s: Liga) => `${s.pfad}reisen/`;
// 73-04: jedna liga bez imena – lige se razlikuju samo po jeziku (kao web/lib/liga.ts ligaName)
// 106-03: čip = zemlja na svom jeziku (Hrvatska, Ελλάδα), KO i IR = naziv igre – prije jezik igre („srpski“ dvaput, „Macedonian (North Macedonia)“)
type LigaZemlja = Liga & { sprache?: string; razina?: string; land?: string; karta?: string };
export const ligaTitel = (s: LigaZemlja) => {
  const z = s.land ?? s.karta;
  if ((s.razina ?? "nac") !== "nac") return s.kurz && s.kurz !== s.id ? s.kurz : (s.karta ?? "");
  return (z && landEigenName(z, s.sprache)) || z || sprachName(s.sprache ?? "de-DE");
};
type OrtVoll = { n: string; tx?: string; g?: string; s: Record<string, [number, number, number | null]> };
const OV = () => sadrzaj().orte as Record<string, OrtVoll>;
const KARTEN = () => sadrzaj().karten;
const MEDIEN = () => sadrzaj().medien;

export const esc = (t: unknown) =>
  String(t ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c] as string);
export const name = (id: string) => ORTE()[id]?.n ?? id;
export const zahl = (n: number) => n.toLocaleString(intlZahl());
const proz = (x: number | null | undefined) => (x == null ? "–" : T("allgemein.prozent", { n: Math.round(x) }));
export const zelle = (z: Zelle | undefined) => (typeof z === "number" ? zahl(z) : esc(z ?? "–"));
// 05c: poveznica na stranicu stanice (slug = ID s „-“)
export const slug = (id: string) => id.replace(/_/g, "-");
export const bahnhofLink = (id: string) => (ORTE()[id] ? `<a href="${bahnhofBasis(kartaVon(id))}${slug(id)}/${igraQuery()}">${esc(name(id))}</a>` : esc(name(id)));

export function datumLang(iso: string) {
  return datumText(new Date(`${iso}T12:00:00Z`), { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
}
export const datumKurz = (iso: string) =>
  datumText(new Date(`${iso}T12:00:00Z`), { day: "numeric", month: "long", timeZone: "UTC" });
const monatName = (ym: string) =>
  datumText(new Date(`${ym}-15T12:00:00Z`), { month: "long", year: "numeric", timeZone: "UTC" });
// 73-04: dan je jedna trasa Von → cilj (Sprint 60) – nema više „Tagesdreieck“; stari nazivi funkcija ostaju
const dreieck = (st: string[]) => st.map(name).join(" → ");
const dreieckLinks = (st: string[]) => st.map(bahnhofLink).join(" → ");

// ---------- okvir stranice ----------
// Sprint 16 (O1, odluka Kresimira 21. 11. 2026: stranice izgledaju kao igra): isto zaglavlje (marka, navigacija
// Heute · Freunde · Duell · Reisen – kao Navi.tsx; ?, Konto, zvuk, jezik – kao Teile.tsx Kopf; 27. 11. 2026), isto podnožje; bild/jsonld za SEO (H), fotos = napomena o izvoru
type Kopf = { titel: string; beschreibung: string; pfad: string; index: boolean; aktiv?: "reisen"; bild?: string; jsonld?: object; fotos?: boolean; zone?: string; zu?: boolean }; // zu = 105-12: zatvorena zemlja, bez izbornika i poveznica na igru
// 45-03c (odluka Kresimira 1. 12. 2026): jezik sučelja u zaglavlju umjesto gumba teme (tema je u igri › Fahrgast) – isti izgled kao
// web/components/SprachKnopf.tsx. Stranice nemaju vezu s profilom: izbor ide u preglednik i kolačić `wieweit_ui` uz oznaku
// `wieweit:ui_neu` – igra ga pri sljedećem učitavanju upiše u profil (inače bi ga jezik iz profila pregazio).
const ZNAK: Record<string, string> = { "la-VA": "🏛️" }; // 45-03k: latinski (la-VA) – antički hram umjesto zastave Vatikana; isto kao web/lib/liga.ts
const flagge = (s: string) => ZNAK[s] ?? String.fromCodePoint(...(s.split("-")[1] ?? "DE").toUpperCase().split("").map((c) => 0x1f1e6 + c.charCodeAt(0) - 65));
// 84-03 (Kresimir 12. 12. 2026): jezik slijedi zemlju – izbor samo kad karta stranice ima više jezika (Švicarska), kao web SprachKnopf
// 16. 12. 2026: s otvorenom igrom (?igra=) jezici te igre ako je nacionalna (Švicarska: de · fr · it); KO i IR bez izbora –
// jezik slijedi nacionalnu igru igrača (inhaltUi u igri); bez parametra jezici karte adrese
function sprachKnopf(): string {
  const igra = spiele().find((s) => s.id === aktuelleIgra());
  const liste = igra ? ((igra.razina ?? "nac") === "nac" ? (igra.sprachen ?? []) : []) : kartaSprachen();
  const jetzt = uiJetzt();
  if (liste.length < 2 && jetzt !== PSEUDO) return "";
  const anzeige = jetzt === PSEUDO ? "[xx]" : `${flagge(jetzt)} ${sprachKurz(jetzt)}`;
  const optionen =
    (liste.includes(jetzt) ? "" : `<option value="" selected>${esc(jetzt === PSEUDO ? "[xx]" : jetzt)}</option>`) +
    liste.map((s) => `<option value="${esc(s)}"${s === jetzt ? " selected" : ""}>${esc(sprachKurzName(s))}</option>`).join("");
  return `<label class="sprach-knopf" title="${esc(T("fahrgast.ui_sprache"))}"><span aria-hidden="true">${anzeige} <span class="sprach-pfeil">▾</span></span><select id="sprache" aria-label="${esc(T("fahrgast.ui_sprache"))}">${optionen}</select></label>`;
}
// 86-04 (Kresimir 12. 12. 2026: „unutar jedne zemlje korisnik ne smije primijetiti promjenu“): pozadina koju je igra nacrtala za kartu
// (spremljena u pregledniku, web/components/Pozadina.tsx) – ista na stranicama Workera te karte; bez nje stranica ostaje bez pozadine.
const pozadinaJs = () =>
  `(function(){try{var h=localStorage.getItem("wieweit:pozadina:${seitenKarta().toUpperCase()}");if(h&&h.indexOf('<div class="pozadina"')===0)document.body.insertAdjacentHTML("afterbegin",h)}catch(e){}})();` +
  // 90-15: naglasak u boji zemlje (90-14) – boje koje je igra spremila za kartu
  `(function(){try{var f=JSON.parse(localStorage.getItem("wieweit:land:${seitenKarta().toUpperCase()}")||"null");if(f&&f.a){var s=document.documentElement.style;s.setProperty("--land-a",f.a);s.setProperty("--land-b",f.b);s.setProperty("--land-c",f.c)}}catch(e){}})();`;
// 90-15: znakovi mojih igara u zaglavlju kao poveznice (iz pohrane preglednika – igra ih upisuje u SpielFlaggen; profil se ne čita);
// zastava zemlje igre (106-04: x.l, ne jezik) ili slika /znakovi/<znak>.webp (greška → ništa); igra ove karte istaknuta
// 16. 12. 2026: pozadina, boje i istaknuta zastava po karti otvorene igre (?igra=), inače karte adrese
// 16. 12. 2026: igra kontinenta bez znaka – zastava EU, ostali kontinenti globus (28. 12.: KO-SA je davao zastavu Saudijske Arabije), kao SpielZnak u igri
const meineJs = () =>
  `(function(){try{var l=JSON.parse(localStorage.getItem("wieweit:meine_spiele")||"[]"),c=document.getElementById("meine-spiele");if(!c||!l.length)return;var k=${JSON.stringify(seitenKarta().toUpperCase())},lab=${JSON.stringify(T("kopf.spiel_wechseln", { name: "{{n}}" }))};l.forEach(function(x){var a=document.createElement("a");a.className="flagge"+(x.k===k?" an":"");a.href=x.p;a.title=x.n;a.setAttribute("aria-label",lab.replace("{{n}}",x.n));if(x.z){var i=document.createElement("img");i.className="spiel-znak";i.src="/znakovi/"+x.z+".webp";i.alt="";i.width=24;i.height=24;i.onerror=function(){i.remove()};a.appendChild(i)}else if((x.k||"").indexOf("KO-")===0){a.textContent={"KO-EU":"🇪🇺","KO-NA":"🌎","KO-SA":"🌎","KO-OC":"🌏"}[x.k]||""}else{var z=x.l||x.k;if(z&&/^[A-Z]{2}$/.test(z))a.textContent=String.fromCodePoint(127462+z.charCodeAt(0)-65,127462+z.charCodeAt(1)-65)}c.appendChild(a)});c.hidden=false}catch(e){}})();`;
const spracheJs = () => `(function(){var s=document.getElementById("sprache");if(!s)return;s.addEventListener("change",function(){var v=s.value;try{if(v)localStorage.setItem("wieweit:ui_sprache",v);else localStorage.removeItem("wieweit:ui_sprache");localStorage.setItem("wieweit:ui_neu","1")}catch(e){}document.cookie=v?"wieweit_ui="+encodeURIComponent(v)+"; path=/; max-age=31536000; SameSite=Lax":"wieweit_ui=; path=/; max-age=0; SameSite=Lax";s.disabled=true;/[?&]sprache=/.test(location.search)?location.assign(location.pathname):location.reload()})})();`;

// Sprint 32 (K6): prijavljeni igrač i na stranicama Workera vidi da je prijavljen – samo iz pohrane preglednika, bez poziva serveru
const kontoJs = () => `(function(){try{var a=document.getElementById("konto-link");var j=JSON.parse(localStorage.getItem("wieweit-auth")||"null");if(a&&j&&j.user&&!j.user.is_anonymous){a.classList.remove("gast");a.classList.add("an");var t=a.querySelector(".konto-text");if(t)t.remove();var h=document.createElement("span");h.className="konto-haken";h.setAttribute("aria-hidden","true");h.textContent="\u2713";a.appendChild(h);a.setAttribute("aria-label",${JSON.stringify(T("worker.fahrgast_angemeldet"))});a.title=a.getAttribute("aria-label")}}catch(e){}})();`; // 90-03: \uD83D\uDD0A vi\u0161e nije u zaglavlju (samo Putnik \u203A Postavke u igri)

// 77-07 (O3): adresa nosi kartu, jezik je izbor posjetitelja (kolačić) – jedna adresa po stranici, bez jezičnih inačica adrese.
// 109-03: zato ove stranice nemaju hreflang (prije su sve, i hrvatske, javljale de-DE/AT/CH); imaju ga samo stranice zemalja (landseite.ts)

const navigacija = () => `<nav class="navi" aria-label="${esc(T("navi.aria"))}">
    <a href="${start()}"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M3 6.5A2.5 2.5 0 0 1 5.5 4h13A2.5 2.5 0 0 1 21 6.5V9a2.5 2.5 0 0 0 0 5v2.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 16.5V14a2.5 2.5 0 0 0 0-5V6.5Z"/><path fill="var(--gelb)" d="M12 7.6l1.25 2.55 2.8.4-2.03 1.98.48 2.79L12 14l-2.5 1.32.48-2.79-2.03-1.98 2.8-.4L12 7.6Z"/></svg></span><span class="navi-name">${esc(T("navi.heute"))}</span></a>
    <a href="${start()}?ansicht=ligen"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="15.5" cy="8" r="3.2" fill="var(--gelb)"/><path fill="var(--gelb)" d="M10.6 19c.3-3.2 2.4-5.5 4.9-5.5s4.6 2.3 4.9 5.5H10.6Z"/><circle cx="8.5" cy="8.5" r="3.6" fill="currentColor"/><path fill="currentColor" d="M2.5 20c.3-3.7 2.9-6.3 6-6.3s5.7 2.6 6 6.3h-12Z"/></svg></span><span class="navi-name">${esc(T("navi.freunde"))}</span></a>
    <a href="${start()}?ansicht=duell"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M4 3h3.2l8.6 8.6-1.6 1.6L5.6 4.6 4 3Zm16 0h-3.2l-8.6 8.6 1.6 1.6 8.6-8.6L20 3Z"/><path fill="var(--gelb)" d="M6.2 13.4l1.4-1.4 4.4 4.4-1.4 1.4-1-1-2.4 2.4.7.7-1.4 1.4-3.5-3.5 1.4-1.4.7.7 2.4-2.4-1.3-1.3Zm11.6 0-1.4-1.4-4.4 4.4 1.4 1.4 1-1 2.4 2.4-.7.7 1.4 1.4 3.5-3.5-1.4-1.4-.7.7-2.4-2.4 1.3-1.3Z"/></svg></span><span class="navi-name">${esc(T("navi.duell"))}</span></a>
    <a href="${start()}?ansicht=lernen"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M2 5.2C4.8 4 8 4 11 5.6V20c-3-1.6-6.2-1.6-9-.4V5.2Zm11 .4C16 4 19.2 4 22 5.2v14.4c-2.8-1.2-6-1.2-9 .4V5.6Z"/><path fill="var(--gelb)" d="M16 4.6h3v7l-1.5-1.2L16 11.6v-7Z"/></svg></span><span class="navi-name">${esc(T("navi.lernen"))}</span></a>
  </nav>
  <div class="kopf-info">
    <div class="flaggen" id="meine-spiele" role="group" aria-label="${esc(T("kopf.spiele_aria"))}" hidden></div>
    <a class="thema hilfe-knopf" href="${start()}?ansicht=regeln" title="${esc(T("hilfe.so_funktionierts"))}" aria-label="${esc(T("hilfe.so_funktionierts"))}">?</a>
    <a class="thema konto-knopf gast" id="konto-link" href="${start()}?ansicht=fahrgast" title="${esc(T("konto.anmelden"))}" aria-label="${esc(T("konto.anmelden"))}"><span class="konto-figur" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="currentColor"/><path fill="currentColor" d="M4 20.5c.4-4.2 3.7-7 8-7s7.6 2.8 8 7H4Z"/><circle cx="18" cy="5" r="2.6" fill="var(--gelb)"/></svg></span><span class="konto-text" aria-hidden="true">${esc(T("konto.anmelden"))}</span></a>    ${sprachKnopf()}
  </div>`;
export function rahmen(u: Umgebung, k: Kopf, inhalt: string, mitFahrt = false): string {
  const robots = u.indexieren && k.index ? "index, follow" : "noindex, follow";
  const kanon = `${u.origin}${k.pfad}`;
  const cfg = mitFahrt
    ? `<script type="application/json" id="wieweit-cfg">${JSON.stringify({
        url: u.supabaseUrl,
        key: u.publishableKey,
        st: Object.fromEntries(Object.entries(ORTE()).map(([id, o]) => [id, o.n])),
        fz: Object.fromEntries([...sadrzaj().fahrzeuge.map((f) => [f.id, f.e]), [sadrzaj().jackpot.id, sadrzaj().jackpot.e]]),
        fs: sadrzaj().fahrzeuge.map((f) => [f.ab, f.id]), // 37-11d: prag rijetkosti → vozilo (slika); emoji (fz) samo kao rezerva
        j: sadrzaj().jackpot.id,
        fn: Object.fromEntries([...sadrzaj().fahrzeuge.map((f) => f.id), sadrzaj().jackpot.id].map((id) => [id, T(`fahrzeug.${id}` as TextKey)])),
        anz: T("sponsor.anzeige"),
        spt: T("sponsor.titel"),
        tx: tGruppe("klient."), // Sprint 37: tekstovi skripte u pregledniku (klient.ts)
        sprache: aktuelleSprache(),
        zone: k.zone ?? aktuelleZone(), // 57-09: zona karte stranice
      }).replace(/</g, "\\u003c")}</script><script src="/de/reisen/fahrt.js?v=${daten.version}" defer></script>`
    : "";
  return `<!DOCTYPE html>
<html lang="${aktuelleSprache().slice(0, 2)}" data-theme="hell">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>${esc(k.titel)}</title>
<meta name="description" content="${esc(k.beschreibung)}">
<meta name="robots" content="${robots}">
<link rel="canonical" href="${esc(kanon)}">
<meta property="og:title" content="${esc(k.titel)}">
<meta property="og:description" content="${esc(k.beschreibung)}">
<meta property="og:url" content="${esc(kanon)}">
<meta property="og:type" content="website">
<meta property="og:image" content="${esc(k.bild?.startsWith("http") ? k.bild : u.origin + (k.bild || "/og.png"))}">${/* Sprint 28 (H1): zadana slika za dijeljenje */ ""}${
  /* 23. 12. 2026: og.png je 1200 × 630 – veličina unaprijed, pregled odmah velik */
  !k.bild || k.bild === "/og.png" ? `<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">` : ""
}
<link rel="manifest" href="/manifest/${aktuelleSprache()}.webmanifest"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
${k.jsonld ? `<script type="application/ld+json">${JSON.stringify(k.jsonld).replace(/</g, "\\u003c")}</script>` : ""}
<meta name="theme-color" content="#F5F6F3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0A0A" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/wieweit-logo.svg" type="image/svg+xml"><link rel="icon" href="/icon-192.png" sizes="192x192" type="image/png">
<script>try{document.documentElement.dataset.theme=localStorage.getItem("wieweit:theme")||"hell"}catch(e){}</script>
<link rel="stylesheet" href="/de/reisen/stil.css?v=${daten.version}">
</head>
<body>
<script>${pozadinaJs()}</script>
<script src="/pozadina-zivot.js?v=${daten.version}" defer></script>${/* 17. 12. 2026: ptice, leptiri, šišmiši, padalice, avion – isto kao u igri (web/public) */ ""}
<header class="kopf">
  <a class="marke" href="${start()}" aria-label="${esc(T("kopf.zur_startseite"))}"><img class="marke-logo" src="/wieweit-logo.svg" alt="" width="20" height="25"><span class="marke-name">WieWeit<span class="gelb">?</span><span class="marke-quiz"> – Quiz</span></span></a>
${k.zu ? "" : navigacija()}
</header>
<main class="inhalt">
${inhalt}
</main>
<footer class="fuss"><img src="/dabrory-d.svg" alt="" width="26" height="21"> ${k.zu ? "" : `<span>${T("worker.fuss", { studio: '<a href="https://dabrory.games">dabrory.games</a>', archiv: `<a href="/de/reisen/archiv/">${esc(T("worker.archiv"))}</a>`, bahnhoefe: `<a href="${bahnhofBasis()}">${esc(T("worker.bahnhoefe"))}</a>` })}</span>`}
<span class="quellen">${esc(T("fuss.quellen"))}${k.fotos ? esc(T("worker.fotos_commons")) : ""}</span>
<span class="fuss-recht">${rechtLinks()} · ${vertragLinks()}</span></footer>
${k.zu ? "" : `<script>${spracheJs()}${kontoJs()}${meineJs()}</script>`}
${cfg}
${u.analyticsToken ? `<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="${esc(JSON.stringify({ token: u.analyticsToken }))}"></script>` : ""}
</body>
</html>`;
}

// zahtjev Kresimira 22. 11. 2026: km su naše zračne udaljenosti (tools/netz.py), ne stvarne duljine pruge
// Sprint 25 (tekst, pravilo 1.7): kraće; zahtjev Kresimira 22. 11. 2026 (km = zračna linija) ostaje
export const kmHinweis = () => T("worker.km_hinweis");

// ---------- karta trokuta (Sprint 17: po ligi – položaji i osnovna karta lige) ----------
function karte(t: { stationen: string[]; trassen: TagDaten["trassen"] }, liga: Liga = haupt()): string {
  const tr = t.trassen ?? {};
  const k = KARTEN()[liga.id];
  if (!k) return ""; // 78-00i: karta igre još nema obris
  type P = { id: string; x: number; y: number; n: string };
  const pos = (id: string): P | null => {
    const p = OV()[id]?.s[liga.id];
    return p ? { id, x: p[0], y: p[1], n: OV()[id].n } : null;
  };
  // Sprint 60: dan ima jednu trasu (2 kolodvora); stari dani s trokutom (3) i dalje rade
  const paare = t.stationen.flatMap((x, i) => t.stationen.slice(i + 1).map((y) => [x, y]));
  const linien = paare
    .map(([x, y]) => tr[`${x}>${y}`]?.ids ?? tr[`${y}>${x}`]?.ids ?? [x, y])
    .map((ids) => ids.map(pos).filter((p): p is P => p !== null))
    .filter((p) => p.length > 1);
  const halte = new Map(linien.flat().map((p) => [p.id, p]));
  const pfade = linien.map((p) => `<polyline class="route" points="${p.map((q) => `${q.x},${q.y}`).join(" ")}"/>`).join("");
  const punkte = [...halte.values()]
    .filter((p) => !t.stationen.includes(p.id))
    .map((p) => `<circle class="halt" cx="${p.x}" cy="${p.y}" r="4"/>`)
    .join("");
  const bahnhoefe = t.stationen
    .map(pos)
    .filter((p): p is P => p !== null)
    .map((p) => {
      const links = p.x > k.box[0] + k.box[2] * 0.62;
      return `<circle class="bahnhof" cx="${p.x}" cy="${p.y}" r="9"/><text x="${p.x + (links ? -14 : 14)}" y="${p.y + 7}" text-anchor="${links ? "end" : "start"}">${esc(p.n)}</text>`;
    })
    .join("");
  return `<svg class="tag-karte" viewBox="${k.box.join(" ")}" role="img" aria-label="Karte: ${esc(dreieck(t.stationen))}">
<image href="/de/reisen/karte-${esc(liga.id)}.svg?v=${esc(sadrzaj().v)}" x="0" y="0" width="${k.w}" height="${k.h}"/>${pfade}${punkte}${bahnhoefe}</svg>`;
}

// R5 (odluka Kresimira 22. 11. 2026): na stranici dana kratka kartica kolodvora – pozdrav, ime, prva rečenica teksta,
// mala slika (samo odobrena), „Zum Bahnhof“; puni tekst i činjenice samo na stranici kolodvora (bez duplog sadržaja)
const KRATICE = new Set(["St", "Dr", "Nr", "Hl", "ca", "z", "u", "bzw", "usw"]);
export function ersterSatz(t: string): string {
  const re = /[.!?](?=\s+[A-ZÄÖÜ„"])/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(t))) {
    const vor = t.slice(0, m.index).split(/\s/).pop() ?? "";
    if (/\d$/.test(vor) || KRATICE.has(vor)) continue; // „1. FC …“, „St. Michael“
    return t.slice(0, m.index + 1);
  }
  return t;
}
// 73-04: fotografije kolodvora su originali (140–250 KB, Storage bez keširanja) – preglednik dobiva smanjenu inačicu
// (Supabase Storage render/image, širina po zaslonu); src koji nije iz Storagea ostaje kakav jest
const BREITEN = [480, 800, 1200];
export const bildUrl = (src: string, w: number) =>
  src.includes("/storage/v1/object/public/") ? `${src.replace("/storage/v1/object/public/", "/storage/v1/render/image/public/")}?width=${w}&quality=72` : src;
export const bildSrcset = (src: string) =>
  src.includes("/storage/v1/object/public/") ? BREITEN.map((w) => `${bildUrl(src, w)} ${w}w`).join(", ") : "";
function ortKarten(stationen: string[]): { html: string; fotos: boolean } {
  let fotos = false;
  const karten = stationen
    .map((id) => {
      const o = OV()[id];
      if (!o) return "";
      const bild = MEDIEN()[id]?.bild;
      if (bild) fotos = true;
      return `<a class="ort-karte" href="${bahnhofBasis(kartaVon(id))}${slug(id)}/">${bild ? `<img src="${esc(bildUrl(bild.src, 480))}" srcset="${esc(bildSrcset(bild.src))}" sizes="(min-width: 900px) 320px, 100vw" alt="" loading="lazy" decoding="async" width="320" height="200">` : ""}<span class="ort-text">${
        o.g ? `<span class="leise klein">${esc(o.g)}</span>` : ""
      }<b>${esc(o.n)}</b>${o.tx ? `<span class="klein">${esc(ersterSatz(o.tx))}</span>` : ""}<span class="klein ort-mehr">${esc(T("worker.zum_bahnhof"))}</span></span></a>`;
    })
    .join("");
  return { html: `<div class="ort-karten">${karten}</div>`, fotos };
}

// osnovna karta Njemačke (/de/reisen/karte-de.svg): 78-00i – karta zadane igre preko bahnhof.ts karteSvgLiga (obris iz baze)

// ---------- dijelovi ----------
function histogramm(h: Histo): string {
  const max = Math.max(1, ...h.bins);
  return `<div class="histo" role="img" aria-label="${esc(T("vergleich.verteilung_aria", { n: h.n }))}">${h.bins
    .map((n, i) => `<div style="height:${((100 * n) / max).toFixed(1)}%" title="${esc(T("vergleich.bin_titel", { von: i * 5, bis: i * 5 + 5, n }))}"></div>`)
    .join("")}</div><div class="histo-achse">${[0, 25, 50, 75, 100].map((p) => `<span>${esc(T("allgemein.prozent", { n: p }))}</span>`).join("")}</div>`;
}

function strecken(t: TagDaten): string {
  const tr = t.trassen ?? {};
  return `<ul>${t.stationen
    .flatMap((x, i) => t.stationen.slice(i + 1).map((y) => [x, y]))
    .map(([x, y]) => {
      const s = tr[`${x}>${y}`] ?? tr[`${y}>${x}`];
      return `<li>${bahnhofLink(x)} – ${bahnhofLink(y)}${s ? `: ${esc(T("einheit.km", { n: zahl(s.km) }))}${s.ueber.length ? ` ${esc(T("bilanz.ueber"))} ${s.ueber.map(bahnhofLink).join(", ")}` : ""}` : ""}</li>`;
    })
    .join("")}</ul>`;
}

export function frageKarte(f: Frage, mitStat: boolean): string {
  // Sprint 25 (K2): bez internih oznaka H1 … H8; ostaje samo mjesto lokalnog pitanja
  const nr = f.lokal && f.ort ? esc(f.ort) : "";
  const quote =
    mitStat && f.treffer != null
      ? f.treffer_prozent != null
        ? T("worker.prozent_fanden", { n: zahl(f.treffer_prozent) })
        : T("worker.von_fanden", { n: zahl(f.treffer), von: zahl(f.fahrten) })
      : "";
  const top =
    mitStat && f.top?.length
      ? `<p class="leise klein" style="margin:6px 0 0">${esc(T("worker.am_haeufigsten"))}</p><ol class="top">${f.top
          .slice(0, 3) // O5 (odluka Kresimira 21. 11. 2026): javno 3 najčešća – baza od migracije 16 vraća samo 3
          .map((a) => `<li>${esc(a.antwort)}${a.prozent != null ? ` <span class="p">· ${esc(T("allgemein.prozent", { n: zahl(a.prozent) }))}</span>` : ""}</li>`)
          .join("")}</ol>`
      : "";
  return `<li><div class="frage-kopf"><span class="frage-text">${esc(f.frage)}</span>${nr ? `<span class="frage-nr">${nr}</span>` : ""}</div>
${f.grenzen ? `<p class="leise klein" style="margin:2px 0 0">${esc(f.grenzen)}</p>` : ""}
<p class="leise klein" style="margin:4px 0 0">${esc(T("worker.gueltige_antworten", { n: zahl(f.anzahl_antworten) }))}${quote ? ` · ${esc(quote)}` : ""}</p>${top}</li>`;
}

function schwersteKarte(f: Frage | null, titel: string): string {
  if (!f || f.treffer == null) return "";
  const wert = f.treffer_prozent != null ? T("worker.nur_prozent", { n: zahl(f.treffer_prozent) }) : T("worker.nur_von", { n: zahl(f.treffer), von: zahl(f.fahrten) });
  return `<section class="kachel"><p class="caps">${esc(titel)}</p><p class="frage-text" style="margin:4px 0">${esc(f.frage)}</p>
<p class="leise klein">${esc(T("worker.schwerste_text", { wert, n: zahl(f.anzahl_antworten) }))}</p></section>`;
}

// ---------- stranica dana: /de/reisen/YYYY-MM-DD/ ----------
export function seiteTag(u: Umgebung, t: TagDaten, liga: Liga = haupt(), amSelbenTag: Liga[] = []): string {
  const basis = reisenBasis(liga);
  const spielName = T("meta.seitenname");
  const titel = T("worker.tag_titel", { spiel: spielName, datum: datumKurz(t.datum), jahr: t.datum.slice(0, 4), dreieck: dreieck(t.stationen) });
  const beschreibung = `${T("worker.tag_beschreibung_datum", { datum: datumLang(t.datum), dreieck: dreieck(t.stationen), fahrten: t.statistik_ok ? T("worker.tag_beschreibung_fahrten", { n: zahl(t.fahrten) }) : "" })}`;
  const st = t.statistik;
  // pitanje koje taj dan nitko nije dobio (zadano mjesto zamijenila su lokalna pitanja) se ne prikazuje (19. 11. 2026)
  const gestellt = (f: Frage) => t.fahrten === 0 || f.fahrten > 0;
  const hin = t.fragen.filter((f) => f.richtung === "hin" && gestellt(f));
  const statistik =
    t.statistik_ok && st
      ? `<section class="kachel"><h2>${esc(T("worker.unterwegs"))}</h2>
<div class="zahlen"><div><b>${zahl(t.fahrten)}</b><span>${esc(T("worker.offizielle_fahrten"))}</span></div><div><b>${zelle(st.meister)}</b><span>${esc(T("worker.streckenmeister"))}</span></div></div>
<h3>${esc(T("worker.hinfahrt_wie_weit"))}</h3>${histogramm(st.hin)}
<p class="leise klein">${esc(T("worker.histo_info", { avg: proz(st.hin.avg), max: proz(st.hin.max) }))}${zelle(st.radar_hin)}</p>
<h3>${esc(T("worker.gewaehlte_strecken"))}</h3><table class="tabelle">${Object.entries(st.richtungen)
          .sort((x, y) => x[0].localeCompare(y[0]))
          .map(([r, n]) => {
            const [v, z] = r.split(">");
            return `<tr><td>${esc(name(v))} → ${esc(name(z))}</td><td>${zelle(n)}</td></tr>`;
          })
          .join("")}</table></section>`
      : `<section class="kachel"><h2>${esc(T("worker.unterwegs"))}</h2><p>${esc(T("worker.zu_wenig", { n: zahl(t.konst.min_tag) }))}</p></section>`;

  const blaettern = `<nav class="blaettern">${t.vortag ? `<a class="knopf zweit" href="${basis}${t.vortag}/">‹ ${esc(datumKurz(t.vortag))}</a>` : "<span></span>"}<a class="knopf zweit" href="${basis}archiv/">${esc(T("worker.archiv"))}</a>${
    t.folgetag ? `<a class="knopf zweit" href="${basis}${t.folgetag}/">${esc(datumKurz(t.folgetag))} ›</a>` : `<a class="knopf" href="${esc(liga.pfad)}">${esc(T("worker.heute_spielen"))}</a>`
  }</nav>`;
  // R6 (odluka Kresimira 22. 11. 2026): isti dan u ostalim ligama (samo zatvoreni dani)
  const selben = amSelbenTag.length
    ? `<section class="am-selben"><h2>${esc(T("worker.am_selben_tag"))}</h2><nav class="dp-chips" aria-label="${esc(T("worker.andere_ligen"))}">${amSelbenTag
        .map((s) => `<a href="${reisenBasis(s)}${t.datum}/">${esc(ligaTitel(s))}</a>`)
        .join("")}</nav></section>`
    : "";
  const orte = ortKarten(t.stationen);
  // R7: BreadcrumbList (Reisen › Liga › Datum)
  const krumen = [
    { name: T("navi.reisen"), item: `${u.origin}/de/reisen/` },
    { name: datumLang(t.datum), item: `${u.origin}${basis}${t.datum}/` },
  ];
  const jsonld = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: krumen.map((x, i) => ({ "@type": "ListItem", position: i + 1, name: x.name, item: x.item })),
  };

  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}</p>
<h1>${esc(datumLang(t.datum))}</h1>
<p class="leise">${esc(T("worker.tag_strecke"))} <b>${dreieckLinks(t.stationen)}</b></p>
${t.endgueltig || t.datum !== heuteZone(ligaZone(liga)) ? "" : `<p class="hinweis klein">${esc(T("worker.vorlaeufig"))}</p>` /* 73-04: „bis Mitternacht“ samo za tekući dan */}
${orte.html}
<section class="kachel" id="deine-fahrt" data-datum="${t.datum}" data-spiel="${esc(liga.id)}" hidden></section>
<div class="raster">
  <div><section class="kachel">${karte(t, liga)}<h3>${esc(T("worker.die_strecke"))}</h3>${strecken(t)}<p class="leise klein">${esc(kmHinweis())}</p></section></div>
  <div>${statistik}${t.statistik_ok ? schwersteKarte(t.schwerste, T("worker.schwerste_frage")) : ""}</div>
</div>
<h2>${esc(T("worker.die_fragen"))}</h2><ol class="fragen">${hin.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>
<p class="leise klein" style="margin-top:12px">${esc(T("worker.oeffentlich_hinweis"))}</p>
${selben}
${blaettern}`;
  const bild = t.stationen.map((id) => MEDIEN()[id]?.bild?.src).find(Boolean);
  return rahmen(
    u,
    { titel, beschreibung, pfad: `${basis}${t.datum}/`, index: t.statistik_ok && indexLiga(liga), aktiv: "reisen", jsonld, fotos: orte.fotos, zone: ligaZone(liga), ...(bild ? { bild } : {}) },
    inhalt,
    true
  );
}

// ---------- početna: /de/reisen/ ----------
const heuteZone = (zone = aktuelleZone()) => new Intl.DateTimeFormat("sv-SE", { timeZone: zone }).format(new Date()); // Sprint 37 / 57-09: zona igre
function gesternZone(zone?: string): string {
  const heute = heuteZone(zone);
  const d = new Date(`${heute}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() - 1);
  return d.toISOString().slice(0, 10);
}

function tagZeile(t: ArchivTag, liga: Liga = haupt()): string {
  return `<li><a href="${reisenBasis(liga)}${t.datum}/"><span><b>${esc(datumKurz(t.datum))}</b><br><span class="klein">${esc(
    dreieck(t.stationen)
  )}</span></span><span class="leise klein">${t.fahrten != null ? esc(T("worker.n_fahrten", { n: zahl(t.fahrten) })) : ""}</span></a></li>`;
}

// pilule lige (kao na /de/bahnhof/) – samo kad ima više igara
function ligaPillen(aktiv: Liga, ziel: (s: Liga) => string): string {
  if (ligen().length < 2) return "";
  return `<nav class="dp-chips" aria-label="${esc(T("fahrgast.liga_aria"))}">${[aktiv, ...ligen().filter((s) => s.id !== aktiv.id)].map( // 106-17 g: izabrana igra prva, uvijek vidljiva
    (s) => `<a href="${ziel(s)}" class="${s.id === aktiv.id ? "an" : ""}"${s.id === aktiv.id ? ' aria-current="page"' : ""}>${esc(ligaTitel(s))}</a>`
  ).join("")}</nav>`;
}

export function seiteUebersicht(u: Umgebung, d: Uebersicht, liga: Liga = haupt()): string {
  const basis = reisenBasis(liga);
  const heute = d.heute
    ? `<section class="kachel"><p class="caps">${esc(T("navi.heute"))} · ${esc(datumKurz(d.heute.datum))}</p><h1>${esc(T("start.ab", { ort: name(d.heute.stationen[0]) }))}</h1>
<p class="leise">${esc(T("worker.heute_text"))}</p><a class="knopf" href="${esc(liga.pfad)}">${esc(T("worker.jetzt_spielen"))}</a></section>`
    : "";
  const g = d.gestern;
  const gestern = g
    ? `<section class="kachel"><p class="caps">${esc(g.datum === gesternZone(ligaZone(liga)) ? T("worker.gestern_unterwegs") : T("worker.zuletzt_unterwegs"))}</p><h2 style="margin-top:4px"><a href="${basis}${g.datum}/">${esc(dreieck(g.stationen))}</a></h2>
<p class="leise">${esc(datumLang(g.datum))}${g.fahrten != null ? ` · ${esc(T("worker.n_offizielle_fahrten", { n: zahl(g.fahrten) }))}` : ""}</p>
<div id="deine-fahrt" data-datum="${g.datum}" data-spiel="${esc(liga.id)}" data-kompakt data-link="${basis}${g.datum}/" hidden></div>
<a class="knopf zweit" href="${basis}${g.datum}/">${esc(T("worker.zum_tag"))}</a></section>${schwersteKarte(g.schwerste, T("worker.schwerste_gestern"))}`
    : "";
  const letzte = d.letzte.length ? `<h2>${esc(T("worker.letzte_tage"))}</h2><ol class="tage">${d.letzte.map((t) => tagZeile(t, liga)).join("")}</ol>` : "";
  const monate = d.monate.length
    ? `<h2>${esc(T("worker.archiv"))}</h2><p>${d.monate
        .map((m) => `<a href="${basis}archiv/#m-${m.monat}">${esc(monatName(m.monat))}</a> <span class="leise klein">(${m.tage})</span>`)
        .join(" · ")}</p>`
    : "";
  const bahnhoefe = `<h2>${esc(T("worker.bahnhoefe"))}</h2><p>${esc(T("worker.bahnhoefe_alle", { n: Object.keys(ORTE()).length }))} <a href="${bahnhofBasis()}">${esc(T("worker.zu_den_bahnhoefen"))}</a></p>`;
  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}</p>${ligaPillen(liga, reisenBasis)}${heute}${gestern}${letzte}${monate}${bahnhoefe}${!d.gestern ? `<p class="leise">${esc(T("worker.erste_reise"))}</p>` : ""}`;
  return rahmen(
    u,
    {
      titel: T("worker.reisen_titel"),
      beschreibung: T("worker.reisen_beschreibung"),
      pfad: basis,
      index: indexLiga(liga),
      zone: ligaZone(liga),
      aktiv: "reisen",
    },
    inhalt,
    true
  );
}

// ---------- arhiva: /de/reisen/archiv/ ----------
export function seiteArchiv(u: Umgebung, tage: ArchivTag[], liga: Liga = haupt()): string {
  const nachMonat = new Map<string, ArchivTag[]>();
  for (const t of tage) nachMonat.set(t.datum.slice(0, 7), [...(nachMonat.get(t.datum.slice(0, 7)) ?? []), t]);
  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}</p><h1>${esc(T("worker.archiv"))}</h1>${ligaPillen(liga, (s) => `${reisenBasis(s)}archiv/`)}${
    tage.length
      ? [...nachMonat.entries()].map(([m, ts]) => `<h2 id="m-${m}">${esc(monatName(m))}</h2><ol class="tage">${ts.map((t) => tagZeile(t, liga)).join("")}</ol>`).join("")
      : `<p class="leise">${esc(T("worker.noch_keine_tage"))}</p>`
  }`;
  return rahmen(
    u,
    {
      titel: T("worker.archiv_titel"),
      beschreibung: T("worker.archiv_beschreibung"),
      pfad: `${reisenBasis(liga)}archiv/`,
      index: indexLiga(liga),
      aktiv: "reisen",
    },
    inhalt
  );
}

// ---------- 404 i greška ----------
export function seiteNichtGefunden(u: Umgebung, pfad: string, text: string): string {
  return rahmen(
    u,
    { titel: T("worker.nicht_gefunden_titel"), beschreibung: text, pfad, index: false, aktiv: "reisen" },
    `<h1>${esc(T("worker.reise_gibt_es_nicht"))}</h1><p>${esc(text)}</p><p><a class="knopf" href="/de/reisen/">${esc(T("worker.zu_den_reisen"))}</a> <a class="knopf zweit" href="${start()}">${esc(T("worker.heute_spielen"))}</a></p>`
  );
}

/** 109-08 (B1): adresa koja ne postoji – na jeziku posjetitelja, s povratkom u igru („/“ = zapamćena igra ili izbor zemlje) */
export function seiteUnbekannt(u: Umgebung): string {
  const text = T("worker.seite_fehlt");
  return rahmen(u, { titel: T("worker.nicht_gefunden_titel"), beschreibung: text, pfad: "/", index: false }, `<section class="kachel"><h1>${esc(text)}</h1><p><a class="knopf" href="/">${esc(T("worker.jetzt_spielen"))}</a></p></section>`);
}

/** 105-12: igra se u zemlji posjetitelja ne nudi (uvjeti, točka 15); otkaz, odustanak i pravne stranice ostaju.
 *  109-01 (O7): vonAussen = posjetitelj iz druge zemlje na adresi zatvorene (/gb/) – ista stranica, s putem na izbor zemlje. */
export function seiteGesperrt(u: Umgebung, vonAussen = false): string {
  const titel = T(vonAussen ? "gesperrt.land" : "gesperrt.titel");
  const dalje = vonAussen ? `<p><a class="knopf" href="/">${esc(T("worker.jetzt_spielen"))}</a></p>` : "";
  return rahmen(u, { titel, beschreibung: titel, pfad: "/", index: false, zu: true }, `<section class="kachel"><h1>${esc(titel)}</h1>${dalje}<p>${esc(T("gesperrt.text"))}</p><p>${vertragLinks()}</p></section>`);
}

// ---------- sitemap i robots ----------
// 109-03: „/“ i sve otvorene zemlje (prije samo prva igra popisa, /ko-eu/); Reisen samo nacionalnih igara
export function sitemap(u: Umgebung, zemlje: string[], tageProLiga: { liga: Liga; tage: string[] }[], bahnhoefe: { id: string; zuletzt: string }[] = [], weitere: string[] = []): string {
  const urls = [
    ...zemlje.map((loc) => ({ loc, prio: "1.0" })),
    ...[...new Set(bahnhoefe.map((b) => kartaVon(b.id)))].map((k) => ({ loc: bahnhofBasis(k), prio: "0.6" })), // 77-07: popis kolodvora po karti
    ...tageProLiga.filter((x) => indexLiga(x.liga)).flatMap(({ liga, tage }) => [
      { loc: reisenBasis(liga), prio: liga.art === "haupt" ? "0.8" : "0.6" },
      { loc: `${reisenBasis(liga)}archiv/`, prio: "0.5" },
      ...tage.map((t) => ({ loc: `${reisenBasis(liga)}${t}/`, prio: "0.6", lastmod: t })),
    ]),
    ...bahnhoefe.map((b) => ({ loc: `${bahnhofBasis(kartaVon(b.id))}${slug(b.id)}/`, prio: "0.7", lastmod: b.zuletzt })), // 77-07: jedna adresa (karta kolodvora)
    ...weitere.map((loc) => ({ loc, prio: "0.5" })), // Sprint 37-08: stranice Erfolga
  ];
  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((x) => `<url><loc>${esc(u.origin + x.loc)}</loc>${"lastmod" in x && x.lastmod ? `<lastmod>${x.lastmod}</lastmod>` : ""}<priority>${x.prio}</priority></url>`).join("\n")}
</urlset>`;
}

export function robots(u: Umgebung): string {
  // 24. 12. 2026: i prije otvaranja igre pregled poveznice (slika, naslov) smiju čitati aplikacije za poruke; tražilice i dalje ne (i „noindex“ ostaje)
  const pregled = ["facebookexternalhit", "WhatsApp", "Twitterbot", "TelegramBot", "LinkedInBot", "Slackbot-LinkExpanding", "Discordbot"];
  // 109-04 (O3): roboti koji skupljaju sadržaj za učenje modela ne smiju (pitanja su naš sadržaj); tražilice i pretraga umjetne inteligencije
  // smiju (OAI-SearchBot, Claude-SearchBot, PerplexityBot … – vrijedi „*“). Google-Extended ne utječe na Google pretragu.
  const ucenje = ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "meta-externalagent", "Amazonbot", "CCBot", "Bytespider"];
  return u.indexieren
    ? `${ucenje.map((x) => `User-agent: ${x}\n`).join("")}Disallow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: ${u.origin}/sitemap.xml\n`
    : `${pregled.map((x) => `User-agent: ${x}\n`).join("")}Allow: /\n\nUser-agent: *\nDisallow: /\n`;
}
