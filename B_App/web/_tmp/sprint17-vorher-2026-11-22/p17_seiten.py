# Sprint 17: seiten.ts – Reisen za sve lige (zamjena po oznakama; svaki dio mora postojati točno jednom)
import sys
from pathlib import Path

P = Path(sys.argv[1])
s = P.read_text(encoding="utf-8")


def ersetzen(alt, neu):
    global s
    n = s.count(alt)
    if n != 1:
        sys.exit(f"FEHLER: {n}x: {alt[:80]!r}")
    s = s.replace(alt, neu)


def bereich(start, ende, neu):
    """zamijeni tekst od `start` (uključivo) do `ende` (isključivo)"""
    global s
    if s.count(start) != 1 or s.count(ende) != 1:
        sys.exit(f"FEHLER bereich: {start[:60]!r} / {ende[:60]!r}")
    i, j = s.index(start), s.index(ende)
    assert i < j
    s = s[:i] + neu + s[j:]


# 1) lige, mjesta po ligi, karte, mediji
ersetzen(
    '''const ORTE = daten.orte as unknown as Record<string, { n: string }>;
''',
    '''const ORTE = daten.orte as unknown as Record<string, { n: string }>;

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
''',
)

# 2) imena svih mjesta za okvir „Deine Fahrt“ (i Regio vožnje)
ersetzen(
    '''        st: Object.fromEntries(Object.entries(ST).map(([id, s]) => [id, s.n])),''',
    '''        st: Object.fromEntries(Object.entries(ORTE).map(([id, o]) => [id, o.n])),''',
)

# 3) karta trokuta po ligi
bereich(
    "// ---------- karta trokuta ----------",
    "// osnovna karta Njemačke",
    '''// ---------- karta trokuta (Sprint 17: po ligi – položaji i osnovna karta lige) ----------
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
  const re = /[.!?](?=\\s+[A-ZÄÖÜ„"])/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(t))) {
    const vor = t.slice(0, m.index).split(/\\s/).pop() ?? "";
    if (/\\d$/.test(vor) || KRATICE.has(vor)) continue; // „1. FC …“, „St. Michael“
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

''',
)

# 4) stranica dana po ligi
bereich(
    "// ---------- stranica dana: /de/reisen/YYYY-MM-DD/ ----------",
    "// ---------- početna: /de/reisen/ ----------",
    '''// ---------- stranica dana: /de/reisen/YYYY-MM-DD/ i /de/regio/<ime>/reisen/YYYY-MM-DD/ ----------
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
${t.endgueltig ? "" : `<p class="hinweis klein">Stand ${esc(new Date(t.stand).toLocaleTimeString("de-DE", { hour: "2-digit", minute: "2-digit", timeZone: "Europe/Berlin" }))} Uhr – bis heute Nacht können sich die Zahlen noch ändern (geprüfte Antworten werden nachberechnet).</p>`}
${orte.html}
<section class="kachel" id="deine-fahrt" data-datum="${t.datum}" data-spiel="${esc(liga.id)}" hidden></section>
<div class="raster">
  <div><section class="kachel">${karte(t, liga)}<h3>Die drei Strecken</h3>${strecken(t)}</section></div>
  <div>${statistik}${t.statistik_ok ? schwersteKarte(t.schwerste, "Schwerste Frage") : ""}</div>
</div>
<h2>Hinfahrt – die Fragen</h2><ol class="fragen">${hin.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>
<h2>Rückfahrt – die Fragen</h2><ol class="fragen">${rueck.map((f) => frageKarte(f, t.statistik_ok)).join("")}</ol>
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

''',
)

# 5) početna i arhiva po ligi, „Regio heute“ (R4)
bereich(
    "function tagZeile(t: ArchivTag): string {",
    "// ---------- 404 i greška ----------",
    '''function tagZeile(t: ArchivTag, liga: Liga = HAUPT): string {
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

''',
)

# 6) sitemap: dani i početne svih liga
bereich(
    "export function sitemap(",
    "export function robots(",
    '''export function sitemap(u: Umgebung, tageProLiga: { liga: Liga; tage: ArchivTag[] }[], bahnhoefe: { id: string; zuletzt: string }[] = []): string {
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
${urls.map((x) => `<url><loc>${esc(u.origin + x.loc)}</loc>${"lastmod" in x && x.lastmod ? `<lastmod>${x.lastmod}</lastmod>` : ""}<priority>${x.prio}</priority></url>`).join("\\n")}
</urlset>`;
}

''',
)

P.write_text(s, encoding="utf-8")
print("ok seiten.ts")
