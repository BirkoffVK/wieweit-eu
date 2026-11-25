// HTML stranica Reisen (Sprint 04f, odluke Kresimira 19. 11. 2026, toč. 2–6, 13, 16 u A_Doku/AC_Sprint/04_…).
// Podaci dolaze iz baze (reisen_tag / reisen_uebersicht / reisen_archiv – pragovi su već primijenjeni u bazi).
// Javno samo zbirni podaci; osobni okvir „Deine Fahrt“ puni preglednik (klient.ts), nikad ovaj HTML.
import daten from "./daten.json";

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
export const ligaTitel = (s: Liga) => (s.art === "haupt" ? "Bundesliga" : `Regio ${s.kurz}`);
export const ligaAusRegio = (ime: string) => LIGEN.find((s) => s.art === "regio" && regioName(s) === ime) ?? null;
type OrtVoll = { n: string; tx?: string; g?: string; s: Record<string, [number, number, number | null]> };
const OV = daten.orte as unknown as Record<string, OrtVoll>;
const KARTEN = daten.karten as unknown as Record<string, { w: number; h: number; box: number[] }>;
const MEDIEN = daten.medien as unknown as Record<string, { bild?: { src: string } }>;

export const esc = (t: unknown) =>
  String(t ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c] as string);
export const name = (id: string) => ST[id]?.n ?? ORTE[id]?.n ?? id;
export const zahl = (n: number) => n.toLocaleString("de-DE");
const proz = (x: number | null | undefined) => (x == null ? "–" : `${Math.round(x)} %`);
export const zelle = (z: Zelle | undefined) => (typeof z === "number" ? zahl(z) : esc(z ?? "–"));
// 05c: poveznica na stranicu stanice (slug = ID s „-“)
export const slug = (id: string) => id.replace(/_/g, "-");
export const bahnhofLink = (id: string) => (ORTE[id] ? `<a href="/de/bahnhof/${slug(id)}/">${esc(name(id))}</a>` : esc(name(id)));

export function datumLang(iso: string) {
  return new Intl.DateTimeFormat("de-DE", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(
    new Date(`${iso}T12:00:00Z`)
  );
}
export const datumKurz = (iso: string) =>
  new Intl.DateTimeFormat("de-DE", { day: "numeric", month: "long", timeZone: "UTC" }).format(new Date(`${iso}T12:00:00Z`));
const monatName = (ym: string) =>
  new Intl.DateTimeFormat("de-DE", { month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(`${ym}-15T12:00:00Z`));
const dreieck = (st: string[]) => st.map(name).join(" · ");
const dreieckLinks = (st: string[]) => st.map(bahnhofLink).join(" · ");

// ---------- okvir stranice ----------
// Sprint 16 (O1, odluka Kresimira 21. 11. 2026: stranice izgledaju kao igra): isto zaglavlje (marka, navigacija
// Heute · Freunde · Reisen · Karte · Mehr, ?, 👤, tema), isto podnožje; bild/jsonld za SEO (H), fotos = napomena o izvoru
type Kopf = { titel: string; beschreibung: string; pfad: string; index: boolean; aktiv?: "reisen"; bild?: string; jsonld?: object; fotos?: boolean };
const THEMA_JS = `(function(){var b=document.getElementById("thema");if(!b)return;function s(){var d=document.documentElement.dataset.theme==="dunkel";b.textContent=d?"\u2600\uFE0F":"\uD83C\uDF19";b.setAttribute("aria-label",d?"Helles Design":"Dunkles Design")}s();b.addEventListener("click",function(){var n=document.documentElement.dataset.theme==="dunkel"?"hell":"dunkel";document.documentElement.dataset.theme=n;try{localStorage.setItem("wieweit:theme",n)}catch(e){}s()})})();`;

// Sprint 32 (K6): prijavljeni igrač i na stranicama Workera vidi da je prijavljen – samo iz pohrane preglednika, bez poziva serveru
const KONTO_JS = `(function(){try{var a=document.getElementById("konto-link");var j=JSON.parse(localStorage.getItem("wieweit-auth")||"null");if(a&&j&&j.user&&!j.user.is_anonymous){a.textContent="\uD83D\uDC64\u2713";a.setAttribute("aria-label","Fahrgast (angemeldet)")}}catch(e){}})();`;

export function rahmen(u: Umgebung, k: Kopf, inhalt: string, mitFahrt = false): string {
  const robots = u.indexieren && k.index ? "index, follow" : "noindex, follow";
  const kanon = `${u.origin}${k.pfad}`;
  const cfg = mitFahrt
    ? `<script type="application/json" id="wieweit-cfg">${JSON.stringify({
        url: u.supabaseUrl,
        key: u.publishableKey,
        st: Object.fromEntries(Object.entries(ORTE).map(([id, o]) => [id, o.n])),
        fz: Object.fromEntries([...daten.fahrzeuge.map((f) => [f.id, f.e]), [daten.jackpot.id, daten.jackpot.e]]),
        fs: daten.fahrzeuge.map((f) => [f.ab, f.e]),
        j: daten.jackpot.e,
      }).replace(/</g, "\\u003c")}</script><script src="/de/reisen/fahrt.js" defer></script>`
    : "";
  return `<!DOCTYPE html>
<html lang="de" data-theme="hell">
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
<link rel="icon" href="/wieweit-logo.svg" type="image/svg+xml">
<script>try{document.documentElement.dataset.theme=localStorage.getItem("wieweit:theme")||"hell"}catch(e){}</script>
<link rel="stylesheet" href="/de/reisen/stil.css">
</head>
<body>
<header class="kopf">
  <a class="marke" href="/" aria-label="Wie weit? – zur Startseite"><img class="marke-logo" src="/wieweit-logo.svg" alt="" width="20" height="25"><span>Wie weit<span class="gelb">?</span></span></a>
  <nav class="navi" aria-label="Navigation">
    <a href="/"><span class="e" aria-hidden="true">🎫</span><span>Heute</span></a>
    <a href="/?ansicht=ligen"><span class="e" aria-hidden="true">👥</span><span>Freunde</span></a>
    <a href="/?ansicht=duell"><span class="e" aria-hidden="true">⚔️</span><span>Duell</span></a>
    <a href="/de/reisen/" class="${k.aktiv === "reisen" ? "an" : ""}"${k.aktiv === "reisen" ? ' aria-current="page"' : ""}><span class="e" aria-hidden="true">🚆</span><span>Reisen</span></a>
    <a href="/?ansicht=mehr"><span class="e" aria-hidden="true">⚙️</span><span>Mehr</span></a>
  </nav>
  <div class="kopf-rechts">
    <a class="rund" href="/?ansicht=regeln" title="So funktioniert's" aria-label="So funktioniert's">?</a>
    <a class="rund" id="konto-link" href="/?ansicht=fahrgast" title="Fahrgast" aria-label="Fahrgast">👤</a>
    <button class="rund thema-knopf" id="thema" type="button" title="Design wechseln" aria-label="Dunkles Design">🌙</button>
  </div>
</header>
<main class="inhalt">
${inhalt}
</main>
<footer class="fuss"><img src="/dabrory-d.svg" alt="" width="26" height="21"> <span>Ein Spiel von <a href="https://dabrory.games">dabrory.games</a> · Prototyp · <a href="/de/reisen/archiv/">Archiv</a> · <a href="/de/bahnhof/">Bahnhöfe</a></span>
<span class="quellen">Karte: Natural Earth · Orte: GeoNames (CC BY 4.0)${k.fotos ? " · Fotos: Wikimedia Commons" : ""}</span></footer>
<script>${THEMA_JS}${KONTO_JS}</script>
${cfg}
${u.analyticsToken ? `<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon="${esc(JSON.stringify({ token: u.analyticsToken }))}"></script>` : ""}
</body>
</html>`;
}

// zahtjev Kresimira 22. 11. 2026: km su naše zračne udaljenosti (tools/netz.py), ne stvarne duljine pruge
// Sprint 25 (tekst, pravilo 1.7): kraće; zahtjev Kresimira 22. 11. 2026 (km = zračna linija) ostaje
export const KM_HINWEIS = "Kilometer: Luftlinie von Bahnhof zu Bahnhof – keine Gleislängen.";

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
      }<b>${esc(o.n)}</b>${o.tx ? `<span class="klein">${esc(ersterSatz(o.tx))}</span>` : ""}<span class="klein ort-mehr">Zum Bahnhof ›</span></span></a>`;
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
  return `<div class="histo" role="img" aria-label="Verteilung der Ergebnisse, ${h.n} Fahrten">${h.bins
    .map((n, i) => `<div style="height:${((100 * n) / max).toFixed(1)}%" title="${i * 5}–${i * 5 + 5} %: ${n}"></div>`)
    .join("")}</div><div class="histo-achse"><span>0 %</span><span>25 %</span><span>50 %</span><span>75 %</span><span>100 %</span></div>`;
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
      return `<li>${bahnhofLink(x)} – ${bahnhofLink(y)}${s ? `: ${zahl(s.km)} km${s.ueber.length ? ` über ${s.ueber.map(bahnhofLink).join(", ")}` : ""}` : ""}</li>`;
    })
    .join("")}</ul>`;
}

export function frageKarte(f: Frage, mitStat: boolean): string {
  // Sprint 25 (K2): bez internih oznaka H1 … H8; ostaje samo mjesto lokalnog pitanja
  const nr = f.lokal && f.ort ? esc(f.ort) : "";
  const quote =
    mitStat && f.treffer != null
      ? f.treffer_prozent != null
        ? `${zahl(f.treffer_prozent)} % fanden eine Antwort`
        : `${zahl(f.treffer)} von ${zahl(f.fahrten)} fanden eine Antwort`
      : "";
  const top =
    mitStat && f.top?.length
      ? `<p class="leise klein" style="margin:6px 0 0">Am häufigsten genannt:</p><ol class="top">${f.top
          .slice(0, 3) // O5 (odluka Kresimira 21. 11. 2026): javno 3 najčešća – baza od migracije 16 vraća samo 3
          .map((a) => `<li>${esc(a.antwort)}${a.prozent != null ? ` <span class="p">· ${zahl(a.prozent)} %</span>` : ""}</li>`)
          .join("")}</ol>`
      : "";
  return `<li><div class="frage-kopf"><span class="frage-text">${esc(f.frage)}</span>${nr ? `<span class="frage-nr">${nr}</span>` : ""}</div>
${f.grenzen ? `<p class="leise klein" style="margin:2px 0 0">${esc(f.grenzen)}</p>` : ""}
<p class="leise klein" style="margin:4px 0 0">${zahl(f.anzahl_antworten)} gültige Antworten${quote ? ` · ${quote}` : ""}</p>${top}</li>`;
}

function schwersteKarte(f: Frage | null, titel: string): string {
  if (!f || f.treffer == null) return "";
  const wert = f.treffer_prozent != null ? `nur ${zahl(f.treffer_prozent)} %` : `nur ${zahl(f.treffer)} von ${zahl(f.fahrten)}`;
  return `<section class="kachel"><p class="caps">${esc(titel)}</p><p class="frage-text" style="margin:4px 0">${esc(f.frage)}</p>
<p class="leise klein">${wert} der Fahrgäste fanden eine gültige Antwort (${zahl(f.anzahl_antworten)} wären möglich gewesen).</p></section>`;
}

// ---------- stranica dana: /de/reisen/YYYY-MM-DD/ i /de/regio/<ime>/reisen/YYYY-MM-DD/ ----------
export function seiteTag(u: Umgebung, t: TagDaten, liga: Liga = HAUPT, amSelbenTag: Liga[] = []): string {
  const regio = liga.art !== "haupt";
  const basis = reisenBasis(liga);
  const spielName = regio ? `Wie weit? ${ligaTitel(liga)}` : "Wie weit?";
  const titel = `${spielName} am ${datumKurz(t.datum)} ${t.datum.slice(0, 4)} – ${dreieck(t.stationen)}`;
  const beschreibung = `${regio ? `${ligaTitel(liga)} · ` : ""}Tag ${t.tag}: ${dreieck(t.stationen)}. ${t.statistik_ok ? `${zahl(t.fahrten)} offizielle Fahrten, ` : ""}die Fragen des Tages und die häufigsten Antworten.`;
  const st = t.statistik;
  // pitanje koje taj dan nitko nije dobio (zadano mjesto zamijenila su lokalna pitanja) se ne prikazuje (19. 11. 2026)
  const gestellt = (f: Frage) => t.fahrten === 0 || f.fahrten > 0;
  const hin = t.fragen.filter((f) => f.richtung === "hin" && gestellt(f));
  const rueck = t.fragen.filter((f) => f.richtung === "rueck" && gestellt(f));
  const statistik =
    t.statistik_ok && st
      ? `<section class="kachel"><h2>Unterwegs an diesem Tag</h2>
<div class="zahlen"><div><b>${zahl(t.fahrten)}</b><span>offizielle Fahrten</span></div>${st.rueck ? `<div><b>${zahl(st.rueck)}</b><span>mit Rückfahrt</span></div>` : ""}<div><b>${zelle(st.meister)}</b><span>🏅 Streckenmeister</span></div></div>
<h3>Hinfahrt: wie weit sind alle gekommen?</h3>${histogramm(st.hin)}
<p class="leise klein">Ø ${proz(st.hin.avg)} · Bestwert ${proz(st.hin.max)} · 📸 geblitzt: ${zelle(st.radar_hin)}</p>
${st.rueck_hist ? `<h3>Rückfahrt</h3>${histogramm(st.rueck_hist)}<p class="leise klein">Ø ${proz(st.rueck_hist.avg)} · Bestwert ${proz(st.rueck_hist.max)} · 📸 geblitzt: ${zelle(st.radar_rueck)}</p>` : ""}
<h3>Gewählte Strecken</h3><table class="tabelle">${Object.entries(st.richtungen)
          .sort((x, y) => x[0].localeCompare(y[0]))
          .map(([r, n]) => {
            const [v, z] = r.split(">");
            return `<tr><td>${esc(name(v))} → ${esc(name(z))}</td><td>${zelle(n)}</td></tr>`;
          })
          .join("")}</table></section>`
      : `<section class="kachel"><h2>Unterwegs an diesem Tag</h2><p>Weniger als ${zahl(t.konst.min_tag)} offizielle Fahrten – zu wenig für eine Statistik.</p></section>`;

  const blaettern = `<nav class="blaettern">${t.vortag ? `<a class="knopf zweit" href="${basis}${t.vortag}/">‹ ${esc(datumKurz(t.vortag))}</a>` : "<span></span>"}<a class="knopf zweit" href="${basis}archiv/">Archiv</a>${
    t.folgetag ? `<a class="knopf zweit" href="${basis}${t.folgetag}/">${esc(datumKurz(t.folgetag))} ›</a>` : `<a class="knopf" href="${esc(liga.pfad)}">Heute spielen</a>`
  }</nav>`;
  // R6 (odluka Kresimira 22. 11. 2026): isti dan u ostalim ligama (samo zatvoreni dani)
  const selben = amSelbenTag.length
    ? `<section class="am-selben"><h2>Am selben Tag</h2><nav class="pillen" aria-label="Andere Ligen">${amSelbenTag
        .map((s) => `<a href="${reisenBasis(s)}${t.datum}/">${esc(ligaTitel(s))}</a>`)
        .join("")}</nav></section>`
    : "";
  const orte = ortKarten(t.stationen);
  // R7: BreadcrumbList (Reisen › Liga › Datum)
  const krumen = [
    { name: "Reisen", item: `${u.origin}/de/reisen/` },
    ...(regio ? [{ name: ligaTitel(liga), item: `${u.origin}${basis}` }] : []),
    { name: datumLang(t.datum), item: `${u.origin}${basis}${t.datum}/` },
  ];
  const jsonld = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: krumen.map((x, i) => ({ "@type": "ListItem", position: i + 1, name: x.name, item: x.item })),
  };

  const inhalt = `<p class="caps">Reisen${regio ? ` · ${esc(ligaTitel(liga))}` : ""} · Tag ${t.tag}</p>
<h1>${esc(datumLang(t.datum))}</h1>
<p class="leise">Tagesdreieck: <b>${dreieckLinks(t.stationen)}</b></p>
${t.endgueltig ? "" : `<p class="hinweis klein">Vorläufig bis Mitternacht.</p>`}
${orte.html}
<section class="kachel" id="deine-fahrt" data-datum="${t.datum}" data-spiel="${esc(liga.id)}" hidden></section>
<div class="raster">
  <div><section class="kachel">${karte(t, liga)}<h3>Die drei Strecken</h3>${strecken(t)}<p class="leise klein">${KM_HINWEIS}</p></section></div>
  <div>${statistik}${t.statistik_ok ? schwersteKarte(t.schwerste, "Schwerste Frage") : ""}</div>
</div>
<h2>${rueck.length ? "Hinfahrt – die Fragen" : "Die Fragen"}</h2><ol class="fragen">${hin.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>
${rueck.length ? `<h2>Rückfahrt – die Fragen</h2><ol class="fragen">${rueck.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>` : "" /* od Sprinta 06a samo Hinfahrt */}
<p class="leise klein" style="margin-top:12px">Öffentlich zeigen wir nur die häufigsten Antworten. Wer an diesem Tag gefahren ist, sieht oben alle gültigen Antworten seiner Fragen.</p>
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
  const heute = new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date());
  const d = new Date(`${heute}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() - 1);
  return d.toISOString().slice(0, 10);
}

function tagZeile(t: ArchivTag, liga: Liga = HAUPT): string {
  return `<li><a href="${reisenBasis(liga)}${t.datum}/"><span><b>${esc(datumKurz(t.datum))}</b> <span class="leise klein">· Tag ${t.tag}</span><br><span class="klein">${esc(
    dreieck(t.stationen)
  )}</span></span><span class="leise klein">${t.fahrten != null ? `${zahl(t.fahrten)} Fahrten` : ""}</span></a></li>`;
}

// pilule lige (kao na /de/bahnhof/): Bundesliga + 5 Regio liga
function ligaPillen(aktiv: Liga, ziel: (s: Liga) => string): string {
  return `<nav class="pillen" aria-label="Liga">${LIGEN.map(
    (s) => `<a href="${ziel(s)}" class="${s.id === aktiv.id ? "an" : ""}"${s.id === aktiv.id ? ' aria-current="page"' : ""}>${esc(ligaTitel(s))}</a>`
  ).join("")}</nav>`;
}

// R4 (odluka Kresimira 22. 11. 2026): na /de/reisen/ ispod Bundeslige blok „Regio heute“ – današnji trokut svake Regio lige
export type RegioHeute = { liga: Liga; heute: Uebersicht["heute"] }[];
function regioHeuteBlock(regio: RegioHeute): string {
  const mit = regio.filter((r) => r.heute);
  if (!mit.length) return "";
  return `<h2>Regio heute</h2><div class="liga-karten">${mit
    .map(
      (r) => `<section class="kachel"><p class="caps">${esc(ligaTitel(r.liga))} · Tag ${r.heute!.tag}</p><p style="margin:4px 0 8px"><b>${esc(dreieck(r.heute!.stationen))}</b></p>
<p class="liga-links"><a class="knopf" href="${esc(r.liga.pfad)}">Jetzt spielen</a> <a class="knopf zweit" href="${reisenBasis(r.liga)}">Reisen</a></p></section>`
    )
    .join("")}</div>`;
}

export function seiteUebersicht(u: Umgebung, d: Uebersicht, liga: Liga = HAUPT, regio: RegioHeute = []): string {
  const istRegio = liga.art !== "haupt";
  const basis = reisenBasis(liga);
  const heute = d.heute
    ? `<section class="kachel"><p class="caps">Heute · Tag ${d.heute.tag}</p><h1>${esc(dreieck(d.heute.stationen))}</h1>
<p class="leise">Wähle deinen Start, fahre los – je seltener deine Antwort, desto weiter kommst du.</p><a class="knopf" href="${esc(liga.pfad)}">Jetzt spielen</a></section>`
    : "";
  const g = d.gestern;
  const gestern = g
    ? `<section class="kachel"><p class="caps">${g.datum === gesternBerlin() ? "Gestern" : "Zuletzt"} unterwegs · Tag ${g.tag}</p><h2 style="margin-top:4px"><a href="${basis}${g.datum}/">${esc(dreieck(g.stationen))}</a></h2>
<p class="leise">${esc(datumLang(g.datum))}${g.fahrten != null ? ` · ${zahl(g.fahrten)} offizielle Fahrten` : ""}</p>
<div id="deine-fahrt" data-datum="${g.datum}" data-spiel="${esc(liga.id)}" data-kompakt data-link="${basis}${g.datum}/" hidden></div>
<a class="knopf zweit" href="${basis}${g.datum}/">Zum Tag</a></section>${schwersteKarte(g.schwerste, "Schwerste Frage gestern")}`
    : "";
  const letzte = d.letzte.length ? `<h2>Letzte Tage</h2><ol class="tage">${d.letzte.map((t) => tagZeile(t, liga)).join("")}</ol>` : "";
  const monate = d.monate.length
    ? `<h2>Archiv</h2><p>${d.monate
        .map((m) => `<a href="${basis}archiv/#m-${m.monat}">${esc(monatName(m.monat))}</a> <span class="leise klein">(${m.tage})</span>`)
        .join(" · ")}</p>`
    : "";
  const bahnhoefe = istRegio
    ? `<h2>Bahnhöfe</h2><p>Alle Bahnhöfe der ${esc(ligaTitel(liga))} – mit Geschichten, Statistik und den Tagen im Tagesdreieck. <a href="/de/bahnhof/?liga=${esc(liga.id)}">Zu den Bahnhöfen</a></p>`
    : `<h2>Bahnhöfe</h2><p>Alle ${Object.keys(ORTE).length} Bahnhöfe von Wie weit? (Bundesliga und Regio-Ligen) – mit Geschichten, Statistik und den Tagen im Tagesdreieck. <a href="/de/bahnhof/">Zu den Bahnhöfen</a></p>`;
  const inhalt = `<p class="caps">Reisen${istRegio ? ` · ${esc(ligaTitel(liga))}` : ""}</p>${ligaPillen(liga, reisenBasis)}${heute}${gestern}${
    istRegio ? "" : regioHeuteBlock(regio)
  }${letzte}${monate}${bahnhoefe}${!d.gestern ? `<p class="leise">Die erste Reise erscheint hier, sobald der erste Tag vorbei ist.</p>` : ""}`;
  return rahmen(
    u,
    {
      titel: istRegio ? `Reisen – Wie weit? ${ligaTitel(liga)}` : "Reisen – Wie weit? das tägliche Bahn-Quiz",
      beschreibung: istRegio
        ? `Alle Tage der ${ligaTitel(liga)}: das Tagesdreieck, die Bahnhöfe, die Fragen und die häufigsten Antworten jedes Tages.`
        : "Alle Tage von Wie weit?: das Tagesdreieck, die Fragen und die häufigsten Antworten jedes Tages.",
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
  const inhalt = `<p class="caps">Reisen${istRegio ? ` · ${esc(ligaTitel(liga))}` : ""}</p><h1>Archiv</h1>${ligaPillen(liga, (s) => `${reisenBasis(s)}archiv/`)}${
    tage.length
      ? [...nachMonat.entries()].map(([m, ts]) => `<h2 id="m-${m}">${esc(monatName(m))}</h2><ol class="tage">${ts.map((t) => tagZeile(t, liga)).join("")}</ol>`).join("")
      : `<p class="leise">Noch keine abgeschlossenen Tage.</p>`
  }`;
  return rahmen(
    u,
    {
      titel: istRegio ? `Archiv – Wie weit? ${ligaTitel(liga)}` : "Archiv – Wie weit?",
      beschreibung: istRegio ? `Alle bisherigen Tage der ${ligaTitel(liga)} nach Monaten.` : "Alle bisherigen Tage von Wie weit? nach Monaten.",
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
    { titel: "Nicht gefunden – Wie weit?", beschreibung: text, pfad, index: false, aktiv: "reisen" },
    `<h1>Diese Reise gibt es (noch) nicht</h1><p>${esc(text)}</p><p><a class="knopf" href="/de/reisen/">Zu den Reisen</a> <a class="knopf zweit" href="/">Heute spielen</a></p>`
  );
}

// ---------- sitemap i robots ----------
export function sitemap(u: Umgebung, tageProLiga: { liga: Liga; tage: ArchivTag[] }[], bahnhoefe: { id: string; zuletzt: string }[] = []): string {
  const urls = [
    { loc: "/", prio: "1.0" },
    { loc: "/de/bahnhof/", prio: "0.6" },
    ...tageProLiga.flatMap(({ liga, tage }) => [
      { loc: reisenBasis(liga), prio: liga.art === "haupt" ? "0.8" : "0.6" },
      { loc: `${reisenBasis(liga)}archiv/`, prio: "0.5" },
      ...tage.filter((t) => t.index).map((t) => ({ loc: `${reisenBasis(liga)}${t.datum}/`, prio: "0.6", lastmod: t.datum })),
    ]),
    ...bahnhoefe.map((b) => ({ loc: `/de/bahnhof/${slug(b.id)}/`, prio: "0.7", lastmod: b.zuletzt })),
  ];
  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((x) => `<url><loc>${esc(u.origin + x.loc)}</loc>${"lastmod" in x && x.lastmod ? `<lastmod>${x.lastmod}</lastmod>` : ""}<priority>${x.prio}</priority></url>`).join("\n")}
</urlset>`;
}

export function robots(u: Umgebung): string {
  return u.indexieren ? `User-agent: *\nAllow: /\nSitemap: ${u.origin}/sitemap.xml\n` : `User-agent: *\nDisallow: /\n`;
}
