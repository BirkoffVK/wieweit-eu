// HTML stranica Reisen (Sprint 04f, odluke Kresimira 19. 11. 2026, toč. 2–6, 13, 16 u A_Doku/AC_Sprint/04_…).
// Podaci dolaze iz baze (reisen_tag / reisen_uebersicht / reisen_archiv – pragovi su već primijenjeni u bazi).
// Javno samo zbirni podaci; osobni okvir „Deine Fahrt“ puni preglednik (klient.ts), nikad ovaj HTML.
import daten from "./daten.json";
import { t as T, tn as Tn, PSEUDO, aktuelleSprache, aktuelleZone, intlSprache, sprachGruppen, sprachKurz, sprachName, sprachenListe, tGruppe, uiJetzt, type TextKey } from "./texte";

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
const START = ((daten as { spiele?: { art: string; pfad: string }[] }).spiele ?? []).find((s) => s.art === "haupt")?.pfad ?? "/de/";
const ST = daten.stationen as Record<string, { n: string; x: number; y: number }>;
// Sprint 16: sva mjesta svih liga (poveznice na stranice kolodvora i za Regio mjesta)
const ORTE = daten.orte as unknown as Record<string, { n: string }>;

// Sprint 17 (odluke Kresimira 22. 11. 2026, A_Doku/AC_Sprint/17_Sprint_Reisen.md): Reisen za sve lige.
// R1 (iz 10a): Bundesliga /de/reisen/…, Regio /de/regio/<ime>/reisen/…; R2: javno za sve; R3/R7: isti pragovi i indeks.
export type Liga = { id: string; name: string; kurz: string; art: string; pfad: string };
export const LIGEN = daten.spiele as Liga[];
export const HAUPT = LIGEN.find((s) => s.art === "haupt") ?? LIGEN[0];
const regioName = (s: Liga) => s.id.replace(/^de-regio-/, "");
export const reisenBasis = (s: Liga) => (s.art === "haupt" ? "/de/reisen/" : `/de/regio/${regioName(s)}/reisen/`);
export const ligaTitel = (s: Liga) => (s.art === "haupt" ? T("liga.bundesliga") : T("liga.regio_name", { kurz: s.kurz }));
export const ligaAusRegio = (ime: string) => LIGEN.find((s) => s.art === "regio" && regioName(s) === ime) ?? null;
type OrtVoll = { n: string; tx?: string; g?: string; s: Record<string, [number, number, number | null]> };
const OV = daten.orte as unknown as Record<string, OrtVoll>;
const KARTEN = daten.karten as unknown as Record<string, { w: number; h: number; box: number[] }>;
const MEDIEN = daten.medien as unknown as Record<string, { bild?: { src: string } }>;

export const esc = (t: unknown) =>
  String(t ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c] as string);
export const name = (id: string) => ST[id]?.n ?? ORTE[id]?.n ?? id;
export const zahl = (n: number) => n.toLocaleString(aktuelleSprache());
const proz = (x: number | null | undefined) => (x == null ? "–" : T("allgemein.prozent", { n: Math.round(x) }));
export const zelle = (z: Zelle | undefined) => (typeof z === "number" ? zahl(z) : esc(z ?? "–"));
// 05c: poveznica na stranicu stanice (slug = ID s „-“)
export const slug = (id: string) => id.replace(/_/g, "-");
export const bahnhofLink = (id: string) => (ORTE[id] ? `<a href="/de/bahnhof/${slug(id)}/">${esc(name(id))}</a>` : esc(name(id)));

export function datumLang(iso: string) {
  return new Intl.DateTimeFormat(intlSprache(), { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(
    new Date(`${iso}T12:00:00Z`)
  );
}
export const datumKurz = (iso: string) =>
  new Intl.DateTimeFormat(intlSprache(), { day: "numeric", month: "long", timeZone: "UTC" }).format(new Date(`${iso}T12:00:00Z`));
const monatName = (ym: string) =>
  new Intl.DateTimeFormat(intlSprache(), { month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(`${ym}-15T12:00:00Z`));
const dreieck = (st: string[]) => st.map(name).join(" · ");
const dreieckLinks = (st: string[]) => st.map(bahnhofLink).join(" · ");

// ---------- okvir stranice ----------
// Sprint 16 (O1, odluka Kresimira 21. 11. 2026: stranice izgledaju kao igra): isto zaglavlje (marka, navigacija
// Heute · Freunde · Duell · Reisen – kao Navi.tsx; ?, Konto, zvuk, jezik – kao Teile.tsx Kopf; 27. 11. 2026), isto podnožje; bild/jsonld za SEO (H), fotos = napomena o izvoru
type Kopf = { titel: string; beschreibung: string; pfad: string; index: boolean; aktiv?: "reisen"; bild?: string; jsonld?: object; fotos?: boolean };
// 45-03c (odluka Kresimira 1. 12. 2026): jezik sučelja u zaglavlju umjesto gumba teme (tema je u igri › Fahrgast) – isti izgled kao
// web/components/SprachKnopf.tsx. Stranice nemaju vezu s profilom: izbor ide u preglednik i kolačić `wieweit_ui` uz oznaku
// `wieweit:ui_neu` – igra ga pri sljedećem učitavanju upiše u profil (inače bi ga jezik iz profila pregazio).
const ZNAK: Record<string, string> = { "la-VA": "🏛️" }; // 45-03k: latinski (la-VA) – antički hram umjesto zastave Vatikana; isto kao web/lib/liga.ts
const flagge = (s: string) => ZNAK[s] ?? String.fromCodePoint(...(s.split("-")[1] ?? "DE").toUpperCase().split("").map((c) => 0x1f1e6 + c.charCodeAt(0) - 65));
function sprachKnopf(): string {
  const liste = sprachenListe();
  if (liste.length < 2) return "";
  const jetzt = uiJetzt();
  const anzeige = jetzt === PSEUDO ? "[xx]" : `${flagge(jetzt)} ${sprachKurz(jetzt)}`;
  const optionen =
    (liste.includes(jetzt) ? "" : `<option value="" selected>${esc(jetzt)}</option>`) +
    sprachGruppen(liste)
      .map((g) => `<optgroup label="${esc(g.titel)}">${g.sprachen.map((s) => `<option value="${esc(s)}"${s === jetzt ? " selected" : ""}>${flagge(s)} ${esc(sprachName(s))}</option>`).join("")}</optgroup>`)
      .join("");
  return `<label class="sprach-knopf" title="${esc(T("fahrgast.ui_sprache"))}"><span aria-hidden="true">${anzeige} <span class="sprach-pfeil">▾</span></span><select id="sprache" aria-label="${esc(T("fahrgast.ui_sprache"))}">${optionen}</select></label>`;
}
const spracheJs = () => `(function(){var s=document.getElementById("sprache");if(!s)return;s.addEventListener("change",function(){var v=s.value;try{if(v)localStorage.setItem("wieweit:ui_sprache",v);else localStorage.removeItem("wieweit:ui_sprache");localStorage.setItem("wieweit:ui_neu","1")}catch(e){}document.cookie=v?"wieweit_ui="+encodeURIComponent(v)+"; path=/; max-age=31536000; SameSite=Lax":"wieweit_ui=; path=/; max-age=0; SameSite=Lax";s.disabled=true;location.reload()})})();`;

// Sprint 32 (K6): prijavljeni igrač i na stranicama Workera vidi da je prijavljen – samo iz pohrane preglednika, bez poziva serveru
const kontoJs = () => `(function(){try{var a=document.getElementById("konto-link");var j=JSON.parse(localStorage.getItem("wieweit-auth")||"null");if(a&&j&&j.user&&!j.user.is_anonymous){a.classList.remove("gast");a.classList.add("an");var t=a.querySelector(".konto-text");if(t)t.remove();var h=document.createElement("span");h.className="konto-haken";h.setAttribute("aria-hidden","true");h.textContent="\u2713";a.appendChild(h);a.setAttribute("aria-label",${JSON.stringify(T("worker.fahrgast_angemeldet"))});a.title=a.getAttribute("aria-label")}}catch(e){}
var k=document.getElementById("klang");if(k){function z(){var an=true;try{an=localStorage.getItem("wieweit:klang")!=="aus"}catch(e){}k.textContent=an?"\uD83D\uDD0A":"\uD83D\uDD07";k.setAttribute("aria-label",an?${JSON.stringify(T("schalter.ton_aus"))}:${JSON.stringify(T("schalter.ton_an"))});k.title=k.getAttribute("aria-label");k.setAttribute("aria-pressed",an?"true":"false")}z();k.addEventListener("click",function(){var an=true;try{an=localStorage.getItem("wieweit:klang")!=="aus";localStorage.setItem("wieweit:klang",an?"aus":"an")}catch(e){}z()})}})();`;

export function rahmen(u: Umgebung, k: Kopf, inhalt: string, mitFahrt = false): string {
  const robots = u.indexieren && k.index ? "index, follow" : "noindex, follow";
  const kanon = `${u.origin}${k.pfad}`;
  const cfg = mitFahrt
    ? `<script type="application/json" id="wieweit-cfg">${JSON.stringify({
        url: u.supabaseUrl,
        key: u.publishableKey,
        st: Object.fromEntries(Object.entries(ORTE).map(([id, o]) => [id, o.n])),
        fz: Object.fromEntries([...daten.fahrzeuge.map((f) => [f.id, f.e]), [daten.jackpot.id, daten.jackpot.e]]),
        fs: daten.fahrzeuge.map((f) => [f.ab, f.id]), // 37-11d: prag rijetkosti → vozilo (slika); emoji (fz) samo kao rezerva
        j: daten.jackpot.id,
        fn: Object.fromEntries([...daten.fahrzeuge.map((f) => f.id), daten.jackpot.id].map((id) => [id, T(`fahrzeug.${id}` as TextKey)])),
        anz: T("sponsor.anzeige"),
        spt: T("sponsor.titel"),
        tx: tGruppe("klient."), // Sprint 37: tekstovi skripte u pregledniku (klient.ts)
        sprache: aktuelleSprache(),
        zone: aktuelleZone(),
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
<meta property="og:image" content="${esc(u.origin + (k.bild || "/og.png"))}">${/* Sprint 28 (H1): zadana slika za dijeljenje */ ""}
<link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" hreflang="de-DE" href="${esc(kanon)}">
<link rel="alternate" hreflang="de-AT" href="${esc(kanon)}">
<link rel="alternate" hreflang="de-CH" href="${esc(kanon)}">
<link rel="alternate" hreflang="x-default" href="${esc(kanon)}">
${k.jsonld ? `<script type="application/ld+json">${JSON.stringify(k.jsonld).replace(/</g, "\\u003c")}</script>` : ""}
<meta name="theme-color" content="#F5F6F3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0A0A" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/wieweit-logo.svg" type="image/svg+xml"><link rel="icon" href="/icon-192.png" sizes="192x192" type="image/png">
<script>try{document.documentElement.dataset.theme=localStorage.getItem("wieweit:theme")||"hell"}catch(e){}</script>
<link rel="stylesheet" href="/de/reisen/stil.css?v=${daten.version}">
</head>
<body>
<header class="kopf">
  <a class="marke" href="${START}" aria-label="${esc(T("kopf.zur_startseite"))}"><img class="marke-logo" src="/wieweit-logo.svg" alt="" width="20" height="25"><span class="marke-name">WieWeit<span class="gelb">?</span><span class="marke-quiz"> – Quiz</span></span></a>
  <nav class="navi" aria-label="${esc(T("navi.aria"))}">
    <a href="${START}"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M3 6.5A2.5 2.5 0 0 1 5.5 4h13A2.5 2.5 0 0 1 21 6.5V9a2.5 2.5 0 0 0 0 5v2.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 16.5V14a2.5 2.5 0 0 0 0-5V6.5Z"/><path fill="var(--gelb)" d="M12 7.6l1.25 2.55 2.8.4-2.03 1.98.48 2.79L12 14l-2.5 1.32.48-2.79-2.03-1.98 2.8-.4L12 7.6Z"/></svg></span><span class="navi-name">${esc(T("navi.heute"))}</span></a>
    <a href="${START}?ansicht=ligen"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="15.5" cy="8" r="3.2" fill="var(--gelb)"/><path fill="var(--gelb)" d="M10.6 19c.3-3.2 2.4-5.5 4.9-5.5s4.6 2.3 4.9 5.5H10.6Z"/><circle cx="8.5" cy="8.5" r="3.6" fill="currentColor"/><path fill="currentColor" d="M2.5 20c.3-3.7 2.9-6.3 6-6.3s5.7 2.6 6 6.3h-12Z"/></svg></span><span class="navi-name">${esc(T("navi.freunde"))}</span></a>
    <a href="${START}?ansicht=duell"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M4 3h3.2l8.6 8.6-1.6 1.6L5.6 4.6 4 3Zm16 0h-3.2l-8.6 8.6 1.6 1.6 8.6-8.6L20 3Z"/><path fill="var(--gelb)" d="M6.2 13.4l1.4-1.4 4.4 4.4-1.4 1.4-1-1-2.4 2.4.7.7-1.4 1.4-3.5-3.5 1.4-1.4.7.7 2.4-2.4-1.3-1.3Zm11.6 0-1.4-1.4-4.4 4.4 1.4 1.4 1-1 2.4 2.4-.7.7 1.4 1.4 3.5-3.5-1.4-1.4-.7.7-2.4-2.4 1.3-1.3Z"/></svg></span><span class="navi-name">${esc(T("navi.duell"))}</span></a>
    <a href="/de/reisen/" class="${k.aktiv === "reisen" ? "an" : ""}"${k.aktiv === "reisen" ? ' aria-current="page"' : ""}><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M6 4.5A2.5 2.5 0 0 1 8.5 2h7A2.5 2.5 0 0 1 18 4.5V15a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3V4.5Zm2 1.5v4h8V6H8Z"/><circle cx="9" cy="14.2" r="1.3" fill="var(--gelb)"/><circle cx="15" cy="14.2" r="1.3" fill="var(--gelb)"/><path fill="currentColor" d="M8.2 18.5h2.2L8.6 22H6.4l1.8-3.5Zm5.4 0h2.2l1.8 3.5h-2.2l-1.8-3.5Z"/></svg></span><span class="navi-name">${esc(T("navi.reisen"))}</span></a>
    <a href="${START}?ansicht=lernen"><span class="navi-emoji" aria-hidden="true"><svg class="navi-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M2 5.2C4.8 4 8 4 11 5.6V20c-3-1.6-6.2-1.6-9-.4V5.2Zm11 .4C16 4 19.2 4 22 5.2v14.4c-2.8-1.2-6-1.2-9 .4V5.6Z"/><path fill="var(--gelb)" d="M16 4.6h3v7l-1.5-1.2L16 11.6v-7Z"/></svg></span><span class="navi-name">${esc(T("navi.lernen"))}</span></a>
  </nav>
  <div class="kopf-info">
    <a class="thema hilfe-knopf" href="${START}?ansicht=regeln" title="${esc(T("hilfe.so_funktionierts"))}" aria-label="${esc(T("hilfe.so_funktionierts"))}">?</a>
    <a class="thema konto-knopf gast" id="konto-link" href="${START}?ansicht=fahrgast" title="${esc(T("konto.anmelden"))}" aria-label="${esc(T("konto.anmelden"))}"><span class="konto-figur" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="currentColor"/><path fill="currentColor" d="M4 20.5c.4-4.2 3.7-7 8-7s7.6 2.8 8 7H4Z"/><circle cx="18" cy="5" r="2.6" fill="var(--gelb)"/></svg></span><span class="konto-text" aria-hidden="true">${esc(T("konto.anmelden"))}</span></a>
    <button class="thema klang" id="klang" type="button" title="${esc(T("schalter.ton_aus"))}" aria-label="${esc(T("schalter.ton_aus"))}">🔊</button>
    ${sprachKnopf()}
  </div>
</header>
<main class="inhalt">
${inhalt}
</main>
<footer class="fuss"><img src="/dabrory-d.svg" alt="" width="26" height="21"> <span>${T("worker.fuss", { studio: '<a href="https://dabrory.games">dabrory.games</a>', archiv: `<a href="/de/reisen/archiv/">${esc(T("worker.archiv"))}</a>`, bahnhoefe: `<a href="/de/bahnhof/">${esc(T("worker.bahnhoefe"))}</a>` })}</span>
<span class="quellen">${esc(T("fuss.quellen"))}${k.fotos ? esc(T("worker.fotos_commons")) : ""}</span>
<span class="fuss-recht"><a href="/impressum/">${esc(T("fuss.impressum"))}</a> · <a href="/datenschutz/">${esc(T("fuss.datenschutz"))}</a></span></footer>
<script>${spracheJs()}${kontoJs()}</script>
${cfg}
${u.analyticsToken ? `<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="${esc(JSON.stringify({ token: u.analyticsToken }))}"></script>` : ""}
</body>
</html>`;
}

// zahtjev Kresimira 22. 11. 2026: km su naše zračne udaljenosti (tools/netz.py), ne stvarne duljine pruge
// Sprint 25 (tekst, pravilo 1.7): kraće; zahtjev Kresimira 22. 11. 2026 (km = zračna linija) ostaje
export const kmHinweis = () => T("worker.km_hinweis");

// ---------- karta trokuta (Sprint 17: po ligi – položaji i osnovna karta lige) ----------
function karte(t: { stationen: string[]; trassen: TagDaten["trassen"] }, liga: Liga = HAUPT): string {
  const tr = t.trassen ?? {};
  const k = KARTEN[liga.id] ?? { w: daten.w, h: daten.h, box: daten.box };
  type P = { id: string; x: number; y: number; n: string };
  const pos = (id: string): P | null => {
    const p = OV[id]?.s[liga.id];
    return p ? { id, x: p[0], y: p[1], n: OV[id].n } : null;
  };
  const [a, b, c] = t.stationen;
  const paare = [
    [a, b],
    [a, c],
    [b, c],
  ];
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
<image href="/de/reisen/karte-${esc(liga.id)}.svg" x="0" y="0" width="${k.w}" height="${k.h}"/>${pfade}${punkte}${bahnhoefe}</svg>`;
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
function ortKarten(stationen: string[]): { html: string; fotos: boolean } {
  let fotos = false;
  const karten = stationen
    .map((id) => {
      const o = OV[id];
      if (!o) return "";
      const bild = MEDIEN[id]?.bild;
      if (bild) fotos = true;
      return `<a class="ort-karte" href="/de/bahnhof/${slug(id)}/">${bild ? `<img src="${esc(bild.src)}" alt="" loading="lazy" width="320" height="200">` : ""}<span class="ort-text">${
        o.g ? `<span class="leise klein">${esc(o.g)}</span>` : ""
      }<b>${esc(o.n)}</b>${o.tx ? `<span class="klein">${esc(ersterSatz(o.tx))}</span>` : ""}<span class="klein ort-mehr">${esc(T("worker.zum_bahnhof"))}</span></span></a>`;
    })
    .join("");
  return { html: `<div class="ort-karten">${karten}</div>`, fotos };
}

// osnovna karta Njemačke (statično, keširano dugo) – neutralne boje jer <image> ne vidi varijable teme
export function karteSvg(): string {
  const l = daten.laender.map((d) => `<path d="${d}"/>`).join("");
  const s = daten.seen.map((d) => `<path d="${d}"/>`).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${daten.w} ${daten.h}"><g fill="#8A949A" fill-opacity="0.16" stroke="#8A949A" stroke-opacity="0.55" stroke-width="1.2">${l}</g><g fill="#5AA9C8" fill-opacity="0.35">${s}</g></svg>`;
}

// ---------- dijelovi ----------
function histogramm(h: Histo): string {
  const max = Math.max(1, ...h.bins);
  return `<div class="histo" role="img" aria-label="${esc(T("vergleich.verteilung_aria", { n: h.n }))}">${h.bins
    .map((n, i) => `<div style="height:${((100 * n) / max).toFixed(1)}%" title="${esc(T("vergleich.bin_titel", { von: i * 5, bis: i * 5 + 5, n }))}"></div>`)
    .join("")}</div><div class="histo-achse">${[0, 25, 50, 75, 100].map((p) => `<span>${esc(T("allgemein.prozent", { n: p }))}</span>`).join("")}</div>`;
}

function strecken(t: TagDaten): string {
  const [a, b, c] = t.stationen;
  const tr = t.trassen ?? {};
  return `<ul>${[
    [a, b],
    [a, c],
    [b, c],
  ]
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

// ---------- stranica dana: /de/reisen/YYYY-MM-DD/ i /de/regio/<ime>/reisen/YYYY-MM-DD/ ----------
export function seiteTag(u: Umgebung, t: TagDaten, liga: Liga = HAUPT, amSelbenTag: Liga[] = []): string {
  const regio = liga.art !== "haupt";
  const basis = reisenBasis(liga);
  const spielName = regio ? T("worker.spielname_regio", { liga: ligaTitel(liga) }) : T("meta.seitenname");
  const titel = T("worker.tag_titel", { spiel: spielName, datum: datumKurz(t.datum), jahr: t.datum.slice(0, 4), dreieck: dreieck(t.stationen) });
  const beschreibung = `${regio ? `${ligaTitel(liga)} · ` : ""}${T("worker.tag_beschreibung", { n: t.tag, dreieck: dreieck(t.stationen), fahrten: t.statistik_ok ? T("worker.tag_beschreibung_fahrten", { n: zahl(t.fahrten) }) : "" })}`;
  const st = t.statistik;
  // pitanje koje taj dan nitko nije dobio (zadano mjesto zamijenila su lokalna pitanja) se ne prikazuje (19. 11. 2026)
  const gestellt = (f: Frage) => t.fahrten === 0 || f.fahrten > 0;
  const hin = t.fragen.filter((f) => f.richtung === "hin" && gestellt(f));
  const rueck = t.fragen.filter((f) => f.richtung === "rueck" && gestellt(f));
  const statistik =
    t.statistik_ok && st
      ? `<section class="kachel"><h2>${esc(T("worker.unterwegs"))}</h2>
<div class="zahlen"><div><b>${zahl(t.fahrten)}</b><span>${esc(T("worker.offizielle_fahrten"))}</span></div>${st.rueck ? `<div><b>${zahl(st.rueck)}</b><span>${esc(T("worker.mit_rueckfahrt"))}</span></div>` : ""}<div><b>${zelle(st.meister)}</b><span>${esc(T("worker.streckenmeister"))}</span></div></div>
<h3>${esc(T("worker.hinfahrt_wie_weit"))}</h3>${histogramm(st.hin)}
<p class="leise klein">${esc(T("worker.histo_info", { avg: proz(st.hin.avg), max: proz(st.hin.max) }))}${zelle(st.radar_hin)}</p>
${st.rueck_hist ? `<h3>${esc(T("worker.rueckfahrt"))}</h3>${histogramm(st.rueck_hist)}<p class="leise klein">${esc(T("worker.histo_info", { avg: proz(st.rueck_hist.avg), max: proz(st.rueck_hist.max) }))}${zelle(st.radar_rueck)}</p>` : ""}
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
    ...(regio ? [{ name: ligaTitel(liga), item: `${u.origin}${basis}` }] : []),
    { name: datumLang(t.datum), item: `${u.origin}${basis}${t.datum}/` },
  ];
  const jsonld = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: krumen.map((x, i) => ({ "@type": "ListItem", position: i + 1, name: x.name, item: x.item })),
  };

  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}${regio ? ` · ${esc(ligaTitel(liga))}` : ""} · ${esc(T("spiel.tag_nr", { n: t.tag }))}</p>
<h1>${esc(datumLang(t.datum))}</h1>
<p class="leise">${esc(T("bilanz.tagesdreieck"))} <b>${dreieckLinks(t.stationen)}</b></p>
${t.endgueltig ? "" : `<p class="hinweis klein">${esc(T("worker.vorlaeufig"))}</p>`}
${orte.html}
<section class="kachel" id="deine-fahrt" data-datum="${t.datum}" data-spiel="${esc(liga.id)}" hidden></section>
<div class="raster">
  <div><section class="kachel">${karte(t, liga)}<h3>${esc(T("worker.drei_strecken"))}</h3>${strecken(t)}<p class="leise klein">${esc(kmHinweis())}</p></section></div>
  <div>${statistik}${t.statistik_ok ? schwersteKarte(t.schwerste, T("worker.schwerste_frage")) : ""}</div>
</div>
<h2>${esc(rueck.length ? T("worker.hin_fragen") : T("worker.die_fragen"))}</h2><ol class="fragen">${hin.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>
${rueck.length ? `<h2>${esc(T("worker.rueck_fragen"))}</h2><ol class="fragen">${rueck.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>` : "" /* od Sprinta 06a samo Hinfahrt */}
<p class="leise klein" style="margin-top:12px">${esc(T("worker.oeffentlich_hinweis"))}</p>
${selben}
${blaettern}`;
  const bild = t.stationen.map((id) => MEDIEN[id]?.bild?.src).find(Boolean);
  return rahmen(
    u,
    { titel, beschreibung, pfad: `${basis}${t.datum}/`, index: t.statistik_ok, aktiv: "reisen", jsonld, fotos: orte.fotos, ...(bild ? { bild } : {}) },
    inhalt,
    true
  );
}

// ---------- početna: /de/reisen/ ----------
function gesternBerlin(): string {
  const heute = new Intl.DateTimeFormat("sv-SE", { timeZone: aktuelleZone() }).format(new Date()); // Sprint 37: zona igre
  const d = new Date(`${heute}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() - 1);
  return d.toISOString().slice(0, 10);
}

function tagZeile(t: ArchivTag, liga: Liga = HAUPT): string {
  return `<li><a href="${reisenBasis(liga)}${t.datum}/"><span><b>${esc(datumKurz(t.datum))}</b> <span class="leise klein">· ${esc(T("spiel.tag_nr", { n: t.tag }))}</span><br><span class="klein">${esc(
    dreieck(t.stationen)
  )}</span></span><span class="leise klein">${t.fahrten != null ? esc(T("worker.n_fahrten", { n: zahl(t.fahrten) })) : ""}</span></a></li>`;
}

// pilule lige (kao na /de/bahnhof/): Bundesliga + 5 Regio liga
function ligaPillen(aktiv: Liga, ziel: (s: Liga) => string): string {
  return `<nav class="dp-chips" aria-label="${esc(T("fahrgast.liga_aria"))}">${LIGEN.map(
    (s) => `<a href="${ziel(s)}" class="${s.id === aktiv.id ? "an" : ""}"${s.id === aktiv.id ? ' aria-current="page"' : ""}>${esc(ligaTitel(s))}</a>`
  ).join("")}</nav>`;
}

// R4 (odluka Kresimira 22. 11. 2026): na /de/reisen/ ispod Bundeslige blok „Regio heute“ – današnji trokut svake Regio lige
export type RegioHeute = { liga: Liga; heute: Uebersicht["heute"] }[];
function regioHeuteBlock(regio: RegioHeute): string {
  const mit = regio.filter((r) => r.heute);
  if (!mit.length) return "";
  return `<h2>${esc(T("worker.regio_heute"))}</h2><div class="liga-karten">${mit
    .map(
      (r) => `<section class="kachel"><p class="caps">${esc(ligaTitel(r.liga))} · ${esc(T("spiel.tag_nr", { n: r.heute!.tag }))}</p><p style="margin:4px 0 8px"><b>${esc(dreieck(r.heute!.stationen))}</b></p>
<p class="liga-links"><a class="knopf" href="${esc(r.liga.pfad)}">${esc(T("worker.jetzt_spielen"))}</a> <a class="knopf zweit" href="${reisenBasis(r.liga)}">${esc(T("navi.reisen"))}</a></p></section>`
    )
    .join("")}</div>`;
}

export function seiteUebersicht(u: Umgebung, d: Uebersicht, liga: Liga = HAUPT, regio: RegioHeute = []): string {
  const istRegio = liga.art !== "haupt";
  const basis = reisenBasis(liga);
  const heute = d.heute
    ? `<section class="kachel"><p class="caps">${esc(T("navi.heute"))} · ${esc(T("spiel.tag_nr", { n: d.heute.tag }))}</p><h1>${esc(dreieck(d.heute.stationen))}</h1>
<p class="leise">${esc(T("worker.waehle_start"))}</p><a class="knopf" href="${esc(liga.pfad)}">${esc(T("worker.jetzt_spielen"))}</a></section>`
    : "";
  const g = d.gestern;
  const gestern = g
    ? `<section class="kachel"><p class="caps">${esc(g.datum === gesternBerlin() ? T("worker.gestern_unterwegs") : T("worker.zuletzt_unterwegs"))} · ${esc(T("spiel.tag_nr", { n: g.tag }))}</p><h2 style="margin-top:4px"><a href="${basis}${g.datum}/">${esc(dreieck(g.stationen))}</a></h2>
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
  const bahnhoefe = istRegio
    ? `<h2>${esc(T("worker.bahnhoefe"))}</h2><p>${esc(T("worker.bahnhoefe_regio", { liga: ligaTitel(liga) }))} <a href="/de/bahnhof/?liga=${esc(liga.id)}">${esc(T("worker.zu_den_bahnhoefen"))}</a></p>`
    : `<h2>${esc(T("worker.bahnhoefe"))}</h2><p>${esc(T("worker.bahnhoefe_alle", { n: Object.keys(ORTE).length }))} <a href="/de/bahnhof/">${esc(T("worker.zu_den_bahnhoefen"))}</a></p>`;
  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}${istRegio ? ` · ${esc(ligaTitel(liga))}` : ""}</p>${ligaPillen(liga, reisenBasis)}${heute}${gestern}${
    istRegio ? "" : regioHeuteBlock(regio)
  }${letzte}${monate}${bahnhoefe}${!d.gestern ? `<p class="leise">${esc(T("worker.erste_reise"))}</p>` : ""}`;
  return rahmen(
    u,
    {
      titel: istRegio ? T("worker.reisen_titel_regio", { liga: ligaTitel(liga) }) : T("worker.reisen_titel"),
      beschreibung: istRegio
        ? T("worker.reisen_beschreibung_regio", { liga: ligaTitel(liga) })
        : T("worker.reisen_beschreibung"),
      pfad: basis,
      index: true,
      aktiv: "reisen",
    },
    inhalt,
    true
  );
}

// ---------- arhiva: /de/reisen/archiv/ i /de/regio/<ime>/reisen/archiv/ ----------
export function seiteArchiv(u: Umgebung, tage: ArchivTag[], liga: Liga = HAUPT): string {
  const istRegio = liga.art !== "haupt";
  const nachMonat = new Map<string, ArchivTag[]>();
  for (const t of tage) nachMonat.set(t.datum.slice(0, 7), [...(nachMonat.get(t.datum.slice(0, 7)) ?? []), t]);
  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}${istRegio ? ` · ${esc(ligaTitel(liga))}` : ""}</p><h1>${esc(T("worker.archiv"))}</h1>${ligaPillen(liga, (s) => `${reisenBasis(s)}archiv/`)}${
    tage.length
      ? [...nachMonat.entries()].map(([m, ts]) => `<h2 id="m-${m}">${esc(monatName(m))}</h2><ol class="tage">${ts.map((t) => tagZeile(t, liga)).join("")}</ol>`).join("")
      : `<p class="leise">${esc(T("worker.noch_keine_tage"))}</p>`
  }`;
  return rahmen(
    u,
    {
      titel: istRegio ? T("worker.archiv_titel_regio", { liga: ligaTitel(liga) }) : T("worker.archiv_titel"),
      beschreibung: istRegio ? T("worker.archiv_beschreibung_regio", { liga: ligaTitel(liga) }) : T("worker.archiv_beschreibung"),
      pfad: `${reisenBasis(liga)}archiv/`,
      index: true,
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
    `<h1>${esc(T("worker.reise_gibt_es_nicht"))}</h1><p>${esc(text)}</p><p><a class="knopf" href="/de/reisen/">${esc(T("worker.zu_den_reisen"))}</a> <a class="knopf zweit" href="${START}">${esc(T("worker.heute_spielen"))}</a></p>`
  );
}

// ---------- sitemap i robots ----------
export function sitemap(u: Umgebung, tageProLiga: { liga: Liga; tage: ArchivTag[] }[], bahnhoefe: { id: string; zuletzt: string }[] = [], weitere: string[] = []): string {
  const urls = [
    { loc: START, prio: "1.0" }, // 44-04: „/“ je preusmjeravanje
    { loc: "/de/bahnhof/", prio: "0.6" },
    ...tageProLiga.flatMap(({ liga, tage }) => [
      { loc: reisenBasis(liga), prio: liga.art === "haupt" ? "0.8" : "0.6" },
      { loc: `${reisenBasis(liga)}archiv/`, prio: "0.5" },
      ...tage.filter((t) => t.index).map((t) => ({ loc: `${reisenBasis(liga)}${t.datum}/`, prio: "0.6", lastmod: t.datum })),
    ]),
    ...bahnhoefe.map((b) => ({ loc: `/de/bahnhof/${slug(b.id)}/`, prio: "0.7", lastmod: b.zuletzt })),
    ...weitere.map((loc) => ({ loc, prio: "0.5" })), // Sprint 37-08: stranice Erfolga
  ];
  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((x) => `<url><loc>${esc(u.origin + x.loc)}</loc>${"lastmod" in x && x.lastmod ? `<lastmod>${x.lastmod}</lastmod>` : ""}<priority>${x.prio}</priority></url>`).join("\n")}
</urlset>`;
}

export function robots(u: Umgebung): string {
  return u.indexieren ? `User-agent: *\nAllow: /\nSitemap: ${u.origin}/sitemap.xml\n` : `User-agent: *\nDisallow: /\n`;
}
