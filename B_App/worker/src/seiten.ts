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
export type Umgebung = { origin: string; supabaseUrl: string; publishableKey: string; indexieren: boolean };

const ST = daten.stationen as Record<string, { n: string; x: number; y: number }>;

export const esc = (t: unknown) =>
  String(t ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c] as string);
export const name = (id: string) => ST[id]?.n ?? id;
export const zahl = (n: number) => n.toLocaleString("de-DE");
const proz = (x: number | null | undefined) => (x == null ? "–" : `${Math.round(x)} %`);
export const zelle = (z: Zelle | undefined) => (typeof z === "number" ? zahl(z) : esc(z ?? "–"));
// 05c: poveznica na stranicu stanice (slug = ID s „-“)
export const slug = (id: string) => id.replace(/_/g, "-");
export const bahnhofLink = (id: string) => (ST[id] ? `<a href="/de/bahnhof/${slug(id)}/">${esc(name(id))}</a>` : esc(name(id)));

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
type Kopf = { titel: string; beschreibung: string; pfad: string; index: boolean; aktiv?: "reisen" };

export function rahmen(u: Umgebung, k: Kopf, inhalt: string, mitFahrt = false): string {
  const robots = u.indexieren && k.index ? "index, follow" : "noindex, follow";
  const kanon = `${u.origin}${k.pfad}`;
  const cfg = mitFahrt
    ? `<script type="application/json" id="wieweit-cfg">${JSON.stringify({
        url: u.supabaseUrl,
        key: u.publishableKey,
        st: Object.fromEntries(Object.entries(ST).map(([id, s]) => [id, s.n])),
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
<meta name="theme-color" content="#F5F6F3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0A0A" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/wieweit-logo.svg" type="image/svg+xml">
<script>try{document.documentElement.dataset.theme=localStorage.getItem("wieweit:theme")||"hell"}catch(e){}</script>
<link rel="stylesheet" href="/de/reisen/stil.css">
</head>
<body>
<header class="kopf">
  <a class="marke" href="/"><img src="/wieweit-logo.svg" alt="" width="20" height="25"><span>Wie weit<span class="gelb">?</span></span></a>
  <nav class="navi" aria-label="Navigation">
    <a href="/"><span class="e" aria-hidden="true">🎫</span><span>Heute</span></a>
    <a href="/de/reisen/" class="${k.aktiv === "reisen" ? "an" : ""}" aria-current="${k.aktiv === "reisen" ? "page" : "false"}"><span class="e" aria-hidden="true">🚆</span><span>Reisen</span></a>
    <a href="/?ansicht=karte"><span class="e" aria-hidden="true">🗺️</span><span>Karte</span></a>
    <a href="/?ansicht=mehr"><span class="e" aria-hidden="true">⚙️</span><span>Mehr</span></a>
  </nav>
  <div class="kopf-rechts">
    <a class="rund" href="/?ansicht=regeln" title="So funktioniert's" aria-label="So funktioniert's">?</a>
    <a class="rund" href="/?ansicht=fahrgast" title="Fahrgast" aria-label="Fahrgast">👤</a>
  </div>
</header>
<main class="inhalt">
${inhalt}
</main>
<footer class="fuss">Wie weit? – das tägliche Bahn-Quiz · <a href="/de/reisen/archiv/">Archiv</a> · ein Spiel von <a href="https://dabrory.games">Dabrory Games</a></footer>
${cfg}
</body>
</html>`;
}

// ---------- karta trokuta ----------
function karte(t: { stationen: string[]; trassen: TagDaten["trassen"] }): string {
  const tr = t.trassen ?? {};
  const [a, b, c] = t.stationen;
  const paare = [
    [a, b],
    [a, c],
    [b, c],
  ];
  const linien = paare
    .map(([x, y]) => tr[`${x}>${y}`]?.ids ?? tr[`${y}>${x}`]?.ids ?? [x, y])
    .map((ids) => ids.map((id) => ST[id]).filter(Boolean))
    .filter((p) => p.length > 1);
  const halte = new Set(linien.flat());
  const pfade = linien.map((p) => `<polyline class="route" points="${p.map((s) => `${s.x},${s.y}`).join(" ")}"/>`).join("");
  const punkte = [...halte]
    .filter((s) => !t.stationen.some((id) => ST[id] === s))
    .map((s) => `<circle class="halt" cx="${s.x}" cy="${s.y}" r="4"/>`)
    .join("");
  const bahnhoefe = t.stationen
    .map((id) => ST[id])
    .filter(Boolean)
    .map((s) => {
      const links = s.x > daten.box[0] + daten.box[2] * 0.62;
      return `<circle class="bahnhof" cx="${s.x}" cy="${s.y}" r="9"/><text x="${s.x + (links ? -14 : 14)}" y="${s.y + 7}" text-anchor="${links ? "end" : "start"}">${esc(s.n)}</text>`;
    })
    .join("");
  return `<svg class="tag-karte" viewBox="${daten.box.join(" ")}" role="img" aria-label="Karte: ${esc(dreieck(t.stationen))}">
<image href="/de/reisen/karte-de.svg" x="0" y="0" width="${daten.w}" height="${daten.h}"/>${pfade}${punkte}${bahnhoefe}</svg>`;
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
  const nr = `${f.richtung === "hin" ? "H" : "R"}${f.position}${f.lokal && f.ort ? ` · ${esc(f.ort)}` : ""}`;
  const quote =
    mitStat && f.treffer != null
      ? f.treffer_prozent != null
        ? `${zahl(f.treffer_prozent)} % fanden eine Antwort`
        : `${zahl(f.treffer)} von ${zahl(f.fahrten)} fanden eine Antwort`
      : "";
  const top =
    mitStat && f.top?.length
      ? `<p class="leise klein" style="margin:6px 0 0">Am häufigsten genannt:</p><ol class="top">${f.top
          .map((a) => `<li>${esc(a.antwort)}${a.prozent != null ? ` <span class="p">· ${zahl(a.prozent)} %</span>` : ""}</li>`)
          .join("")}</ol>`
      : "";
  return `<li><div class="frage-kopf"><span class="frage-text">${esc(f.frage)}</span><span class="frage-nr">${nr}</span></div>
${f.grenzen ? `<p class="leise klein" style="margin:2px 0 0">${esc(f.grenzen)}</p>` : ""}
<p class="leise klein" style="margin:4px 0 0">${zahl(f.anzahl_antworten)} gültige Antworten${quote ? ` · ${quote}` : ""}</p>${top}</li>`;
}

function schwersteKarte(f: Frage | null, titel: string): string {
  if (!f || f.treffer == null) return "";
  const wert = f.treffer_prozent != null ? `nur ${zahl(f.treffer_prozent)} %` : `nur ${zahl(f.treffer)} von ${zahl(f.fahrten)}`;
  return `<section class="kachel"><p class="caps">${esc(titel)}</p><p class="frage-text" style="margin:4px 0">${esc(f.frage)}</p>
<p class="leise klein">${wert} der Fahrgäste fanden eine gültige Antwort (${zahl(f.anzahl_antworten)} wären möglich gewesen).</p></section>`;
}

// ---------- stranica dana: /de/reisen/YYYY-MM-DD/ ----------
export function seiteTag(u: Umgebung, t: TagDaten): string {
  const titel = `Wie weit? am ${datumKurz(t.datum)} ${t.datum.slice(0, 4)} – ${dreieck(t.stationen)}`;
  const beschreibung = `Tag ${t.tag}: ${dreieck(t.stationen)}. ${t.statistik_ok ? `${zahl(t.fahrten)} offizielle Fahrten, ` : ""}die Fragen des Tages und die häufigsten Antworten.`;
  const st = t.statistik;
  // pitanje koje taj dan nitko nije dobio (zadano mjesto zamijenila su lokalna pitanja) se ne prikazuje (19. 11. 2026)
  const gestellt = (f: Frage) => t.fahrten === 0 || f.fahrten > 0;
  const hin = t.fragen.filter((f) => f.richtung === "hin" && gestellt(f));
  const rueck = t.fragen.filter((f) => f.richtung === "rueck" && gestellt(f));
  const statistik =
    t.statistik_ok && st
      ? `<section class="kachel"><h2>Unterwegs an diesem Tag</h2>
<div class="zahlen"><div><b>${zahl(t.fahrten)}</b><span>offizielle Fahrten</span></div><div><b>${zahl(st.rueck)}</b><span>mit Rückfahrt</span></div><div><b>${zelle(st.meister)}</b><span>🏅 Streckenmeister</span></div></div>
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

  const blaettern = `<nav class="blaettern">${t.vortag ? `<a class="knopf zweit" href="/de/reisen/${t.vortag}/">‹ ${esc(datumKurz(t.vortag))}</a>` : "<span></span>"}<a class="knopf zweit" href="/de/reisen/archiv/">Archiv</a>${
    t.folgetag ? `<a class="knopf zweit" href="/de/reisen/${t.folgetag}/">${esc(datumKurz(t.folgetag))} ›</a>` : `<a class="knopf" href="/">Heute spielen</a>`
  }</nav>`;

  const inhalt = `<p class="caps">Reisen · Tag ${t.tag}</p>
<h1>${esc(datumLang(t.datum))}</h1>
<p class="leise">Tagesdreieck: <b>${dreieckLinks(t.stationen)}</b></p>
${t.endgueltig ? "" : `<p class="hinweis klein">Stand ${esc(new Date(t.stand).toLocaleTimeString("de-DE", { hour: "2-digit", minute: "2-digit", timeZone: "Europe/Berlin" }))} Uhr – bis heute Nacht können sich die Zahlen noch ändern (geprüfte Antworten werden nachberechnet).</p>`}
<section class="kachel" id="deine-fahrt" data-datum="${t.datum}" hidden></section>
<div class="raster">
  <div><section class="kachel">${karte(t)}<h3>Die drei Strecken</h3>${strecken(t)}</section></div>
  <div>${statistik}${t.statistik_ok ? schwersteKarte(t.schwerste, "Schwerste Frage") : ""}</div>
</div>
<h2>Hinfahrt – die Fragen</h2><ol class="fragen">${hin.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>
<h2>Rückfahrt – die Fragen</h2><ol class="fragen">${rueck.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>
<p class="leise klein" style="margin-top:12px">Öffentlich zeigen wir nur die häufigsten Antworten. Wer an diesem Tag gefahren ist, sieht oben alle gültigen Antworten seiner Fragen.</p>
${blaettern}`;
  return rahmen(u, { titel, beschreibung, pfad: `/de/reisen/${t.datum}/`, index: t.statistik_ok, aktiv: "reisen" }, inhalt, true);
}

// ---------- početna: /de/reisen/ ----------
function gesternBerlin(): string {
  const heute = new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date());
  const d = new Date(`${heute}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() - 1);
  return d.toISOString().slice(0, 10);
}

function tagZeile(t: ArchivTag): string {
  return `<li><a href="/de/reisen/${t.datum}/"><span><b>${esc(datumKurz(t.datum))}</b> <span class="leise klein">· Tag ${t.tag}</span><br><span class="klein">${esc(
    dreieck(t.stationen)
  )}</span></span><span class="leise klein">${t.fahrten != null ? `${zahl(t.fahrten)} Fahrten` : ""}</span></a></li>`;
}

export function seiteUebersicht(u: Umgebung, d: Uebersicht): string {
  const heute = d.heute
    ? `<section class="kachel"><p class="caps">Heute · Tag ${d.heute.tag}</p><h1>${esc(dreieck(d.heute.stationen))}</h1>
<p class="leise">Wähle deinen Start, fahre los – je seltener deine Antwort, desto weiter kommst du.</p><a class="knopf" href="/">Jetzt spielen</a></section>`
    : "";
  const g = d.gestern;
  const gestern = g
    ? `<section class="kachel"><p class="caps">${g.datum === gesternBerlin() ? "Gestern" : "Zuletzt"} unterwegs · Tag ${g.tag}</p><h2 style="margin-top:4px"><a href="/de/reisen/${g.datum}/">${esc(dreieck(g.stationen))}</a></h2>
<p class="leise">${esc(datumLang(g.datum))}${g.fahrten != null ? ` · ${zahl(g.fahrten)} offizielle Fahrten` : ""}</p>
<div id="deine-fahrt" data-datum="${g.datum}" data-kompakt data-link="/de/reisen/${g.datum}/" hidden></div>
<a class="knopf zweit" href="/de/reisen/${g.datum}/">Zum Tag</a></section>${schwersteKarte(g.schwerste, "Schwerste Frage gestern")}`
    : "";
  const letzte = d.letzte.length ? `<h2>Letzte Tage</h2><ol class="tage">${d.letzte.map(tagZeile).join("")}</ol>` : "";
  const monate = d.monate.length
    ? `<h2>Archiv</h2><p>${d.monate
        .map((m) => `<a href="/de/reisen/archiv/#m-${m.monat}">${esc(monatName(m.monat))}</a> <span class="leise klein">(${m.tage})</span>`)
        .join(" · ")}</p>`
    : "";
  const bahnhoefe = `<h2>Bahnhöfe</h2><p>Alle 81 Bahnhöfe von Wie weit? – mit Geschichten, Statistik und den Tagen im Tagesdreieck. <a href="/de/bahnhof/">Zu den Bahnhöfen</a></p>`;
  const inhalt = `<p class="caps">Reisen</p>${heute}${gestern}${letzte}${monate}${bahnhoefe}${!d.gestern ? `<p class="leise">Die erste Reise erscheint hier, sobald der erste Tag vorbei ist.</p>` : ""}`;
  return rahmen(
    u,
    {
      titel: "Reisen – Wie weit? das tägliche Bahn-Quiz",
      beschreibung: "Alle Tage von Wie weit?: das Tagesdreieck, die Fragen und die häufigsten Antworten jedes Tages.",
      pfad: "/de/reisen/",
      index: true,
      aktiv: "reisen",
    },
    inhalt,
    true
  );
}

// ---------- arhiva: /de/reisen/archiv/ ----------
export function seiteArchiv(u: Umgebung, tage: ArchivTag[]): string {
  const nachMonat = new Map<string, ArchivTag[]>();
  for (const t of tage) nachMonat.set(t.datum.slice(0, 7), [...(nachMonat.get(t.datum.slice(0, 7)) ?? []), t]);
  const inhalt = `<p class="caps">Reisen</p><h1>Archiv</h1>${
    tage.length
      ? [...nachMonat.entries()].map(([m, ts]) => `<h2 id="m-${m}">${esc(monatName(m))}</h2><ol class="tage">${ts.map(tagZeile).join("")}</ol>`).join("")
      : `<p class="leise">Noch keine abgeschlossenen Tage.</p>`
  }`;
  return rahmen(
    u,
    { titel: "Archiv – Wie weit?", beschreibung: "Alle bisherigen Tage von Wie weit? nach Monaten.", pfad: "/de/reisen/archiv/", index: true, aktiv: "reisen" },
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
export function sitemap(u: Umgebung, tage: ArchivTag[], bahnhoefe: { id: string; zuletzt: string }[] = []): string {
  const urls = [
    { loc: "/", prio: "1.0" },
    { loc: "/de/reisen/", prio: "0.8" },
    { loc: "/de/reisen/archiv/", prio: "0.5" },
    { loc: "/de/bahnhof/", prio: "0.6" },
    ...tage.filter((t) => t.index).map((t) => ({ loc: `/de/reisen/${t.datum}/`, prio: "0.6", lastmod: t.datum })),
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
