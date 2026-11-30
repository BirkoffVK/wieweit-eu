// Stranice stanica – Sprint 05c, dovršeno u Sprintu 16 (odluke Kresimira 21. 11. 2026, A_Doku/AC_Sprint/16_Sprint_Bahnhoefe.md):
//   /de/bahnhof/          sva mjesta svih liga po saveznim zemljama, filtar po ligi (?liga=…), popis A–Z
//   /de/bahnhof/{slug}/   JEDNA stranica po mjestu za sve lige (O2): tekst i pozdrav, slika s atribucijom (O3),
//                         Steckbrief s činjenicama iz Wikidate (izvor + datum, O4), karta po ligi, „Heute im Spiel“ po ligi,
//                         statistika po ligi samo ako je kolodvor vožen (O6), dani u trokutu s poveznicom na dan (O6),
//                         lokalna pitanja s 3 najčešća odgovora (O5); indeksira se tek nakon prvog trokuta (O8, index iz baze)
// Napomena na stranici: brojke su iz igre, nisu putnici Deutsche Bahna.
import daten from "./daten.json";
import { t as T, aktuelleSprache, type TextKey } from "./texte";
import { kmHinweis, datumKurz, datumLang, esc, frageKarte, rahmen, reisenBasis, slug, zahl, zelle, type Frage, type Umgebung, type Zelle } from "./seiten";

type Ort = { n: string; t: string; l: string; lat: number; lon: number; w?: string; tx?: string; g?: string; s: Record<string, [number, number, number | null]> };
type SpielInfo = { id: string; name: string; kurz: string; art: string; pfad: string; sprache?: string; einstieg?: string }; // 44-04: sprache, einstieg
type Karte = { w: number; h: number; box: number[]; laender: string[]; seen: string[] };
type Medien = {
  wiki?: string;
  bild?: { src: string; autor: string; lizenz: string; lizenz_url: string | null; seite: string | null };
  fakten: { text: string; quelle: string; stand: string }[];
};

const O = daten.orte as unknown as Record<string, Ort>;
export const SPIELE = daten.spiele as SpielInfo[];
const KARTEN = daten.karten as unknown as Record<string, Karte>;
const KANTEN = daten.kantenSpiel as unknown as Record<string, [string, string, number][]>;
const MEDIEN = daten.medien as unknown as Record<string, Medien>;

export type BahnhofDaten = {
  id: string;
  heute: boolean;
  // Sprint 16 (migracija 16): uz dan broj polazaka/dolazaka (ispod 5 „<5“); befahren = barem jedna službena vožnja kroz kolodvor
  tage: { datum: string; tag: number; stationen: string[]; start?: Zelle; ziel?: Zelle }[];
  trokut: number;
  statistik: { start: Zelle; ziel: Zelle; durch: Zelle; endstation: Zelle };
  befahren?: boolean;
  heimat: Zelle;
  fragen: (Frage & { datum: string })[];
  index: boolean;
  stand: string;
};
export type BahnhofListe = { stationen: Record<string, { trokut: number; zuletzt: string }>; heute: string[] };

export const LAENDER: Record<string, string> = {
  BW: "Baden-Württemberg",
  BY: "Bayern",
  BE: "Berlin",
  BB: "Brandenburg",
  HB: "Bremen",
  HH: "Hamburg",
  HE: "Hessen",
  MV: "Mecklenburg-Vorpommern",
  NI: "Niedersachsen",
  NW: "Nordrhein-Westfalen",
  RP: "Rheinland-Pfalz",
  SL: "Saarland",
  SN: "Sachsen",
  ST: "Sachsen-Anhalt",
  SH: "Schleswig-Holstein",
  TH: "Thüringen",
};
const TYP: Record<string, TextKey> = { metropole: "bahnhof.typ_metropole", grossstadt: "bahnhof.typ_grossstadt", stadt: "bahnhof.typ_stadt", natur: "bahnhof.typ_natur" };
const typ = (k: string) => (TYP[k] ? T(TYP[k]) : k);

export const istBahnhof = (id: string) => !!O[id];
export const ligaName = (s: SpielInfo) => (s.art === "haupt" ? T("liga.bundesliga") : T("liga.regio_name", { kurz: s.kurz }));
// kratka oznaka lige (kao Fahrtenbuch u igri): B = Bundesliga, N/O/W/S/By = Regio
const kuerzel = (s: SpielInfo) => (s.art === "haupt" ? "B" : s.kurz === "Bayern" ? "By" : s.kurz.slice(0, 1));
// lige u kojima je mjesto (Bundesliga prva)
export const ligenVon = (id: string) => SPIELE.filter((s) => O[id]?.s[s.id]);
const nachbarn = (id: string, spiel: string) =>
  (KANTEN[spiel] ?? [])
    .filter(([a, b]) => a === id || b === id)
    .map(([a, b, km]) => ({ id: a === id ? b : a, km }))
    .filter((x) => O[x.id])
    .sort((x, y) => x.km - y.km);
const wikiUrl = (id: string) => `https://de.wikipedia.org/wiki/${encodeURIComponent((O[id].w ?? O[id].n).replace(/ /g, "_"))}`;
const link = (id: string) => (O[id] ? `<a href="/de/bahnhof/${slug(id)}/">${esc(O[id].n)}</a>` : esc(id));
// dan u trokutu: stranica dana lige (Sprint 17: i Regio – /de/regio/<ime>/reisen/<datum>/)
const tagLink = (s: SpielInfo, datum: string): string | null => `${reisenBasis(s)}${datum}/`;

// karta lige: cijela mreža blijedo, veze mjesta naglašene, mjesto žuto
function karte(id: string, s: SpielInfo): string {
  const k = KARTEN[s.id];
  const p = O[id].s[s.id];
  if (!k || !p) return "";
  const xy = (x: string) => O[x]?.s[s.id];
  const nb = new Set(nachbarn(id, s.id).map((x) => x.id));
  const linien = (KANTEN[s.id] ?? [])
    .filter(([a, b]) => xy(a) && xy(b))
    .map(([a, b]) => {
      const [ax, ay] = xy(a)!;
      const [bx, by] = xy(b)!;
      return `<line class="${a === id || b === id ? "netz eigen" : "netz"}" x1="${ax}" y1="${ay}" x2="${bx}" y2="${by}"/>`;
    })
    .join("");
  const punkte = Object.keys(O)
    .filter((x) => x !== id && xy(x))
    .map((x) => {
      const [cx, cy] = xy(x)!;
      return `<circle class="${nb.has(x) ? "halt" : "punkt"}" cx="${cx}" cy="${cy}" r="${nb.has(x) ? 5 : 3}"/>`;
    })
    .join("");
  const links = p[0] > k.box[0] + k.box[2] * 0.62;
  return `<svg class="tag-karte" viewBox="${k.box.join(" ")}" role="img" aria-label="Karte ${esc(ligaName(s))}: ${esc(O[id].n)} im Netz">
<image href="/de/reisen/karte-${s.id}.svg" x="0" y="0" width="${k.w}" height="${k.h}"/>${linien}${punkte}<circle class="bahnhof" cx="${p[0]}" cy="${p[1]}" r="10"/><text x="${
    p[0] + (links ? -15 : 15)
  }" y="${p[1] + 7}" text-anchor="${links ? "end" : "start"}">${esc(O[id].n)}</text></svg>`;
}

// ---------- /de/bahnhof/{slug}/ ----------
export function seiteBahnhof(u: Umgebung, id: string, proLiga: Record<string, BahnhofDaten | null>): string {
  const o = O[id];
  const land = LAENDER[o.l] ?? o.l;
  const ligen = ligenVon(id).filter((s) => proLiga[s.id]);
  const md = MEDIEN[id];
  const regio = ligenVon(id).find((s) => s.art === "regio");
  const titel = T("bahnhof.titel", { ort: o.n, land });
  const beschreibung = T("bahnhof.beschreibung", { ort: o.n, text: o.tx ?? T("bahnhof.typ_in_land", { typ: TYP[o.t] ? typ(o.t) : T("bahnhof.ort"), land }) }).slice(0, 300);
  const erste = ligen.map((s) => proLiga[s.id]!).find(Boolean);

  // „Heute im Spiel“ po ligi
  const heute = ligen
    .filter((s) => proLiga[s.id]?.heute)
    .map(
      (s) =>
        `<section class="kachel hinweis-heute"><p class="caps">${esc(T("bahnhof.heute_im_spiel"))} · ${esc(ligaName(s))}</p><p>${T("bahnhof.heute_im_dreieck", { ort: `<b>${esc(o.n)}</b>` })}</p><a class="knopf" href="${esc(
          s.pfad
        )}">${esc(T("worker.jetzt_spielen"))}</a></section>`
    )
    .join("");

  // slika (O3) s atribucijom
  const bild = md?.bild
    ? `<figure class="bild"><img src="${esc(md.bild.src)}" alt="${esc(o.n)}" loading="lazy" decoding="async" width="640" height="427">
<figcaption class="leise klein">${esc(T("bahnhof.foto"))} ${esc(md.bild.autor)} · ${
        md.bild.lizenz_url ? `<a href="${esc(md.bild.lizenz_url)}" rel="noopener license" target="_blank">${esc(md.bild.lizenz)}</a>` : esc(md.bild.lizenz)
      }${md.bild.seite ? ` · <a href="${esc(md.bild.seite)}" rel="noopener" target="_blank">Wikimedia Commons</a>` : ""}</figcaption></figure>`
    : "";

  // Steckbrief
  const felder = ligen
    .map((s) => ({ s, a: o.s[s.id][2] }))
    .filter((x) => x.a != null)
    .map((x) => `${esc(T("einheit.km2", { n: zahl(x.a!) }))}${ligen.length > 1 ? ` <span class="leise klein">(${esc(ligaName(x.s))})</span>` : ""}`)
    .join(" · ");
  // Sprint 25 (K3): izvor i datum jednom, sitno ispod tablice (ne uz svaki podatak); visina se ne mijenja – bez „Stand“
  const quellen = new Set<string>();
  const ohneStand = new Set<string>();
  const fakten = (md?.fakten ?? [])
    .map((f) => {
      const d = /^(\d{4})-(\d{2})-(\d{2})$/.exec(f.stand);
      const q = f.quelle.replace(/\s+Q\d+$/, ""); // „Wikidata Q16085“ → „Wikidata“
      if (/über dem Meer/.test(f.text)) ohneStand.add(q);
      else quellen.add(`${q}, ${T("bahnhof.stand", { datum: d ? T("datum.tag_monat_jahr", { t: d[3], m: d[2], j: d[1] }) : f.stand })}`);
      return `<tr><td colspan="2">${esc(f.text)}</td></tr>`;
    })
    .join("");
  for (const q of ohneStand) if (![...quellen].some((x) => x.startsWith(`${q},`))) quellen.add(q);
  const quellenZeile = quellen.size ? `<p class="leise klein">${esc(T("bahnhof.daten"))} ${[...quellen].map(esc).join(" · ")}</p>` : "";
  const steckbrief = `<section class="kachel"><h2>${esc(T("bahnhof.steckbrief"))}</h2><table class="tabelle">
<tr><td>${esc(T("bahnhof.bundesland"))}</td><td>${esc(land)}</td></tr>
${regio ? `<tr><td>${esc(T("stat.region"))}</td><td>${esc(regio.kurz)}</td></tr>` : ""}
<tr><td>${esc(T("bahnhof.im_spiel"))}</td><td>${ligenVon(id).map((s) => esc(ligaName(s))).join(" · ")}</td></tr>
<tr><td>${esc(T("bahnhof.art"))}</td><td>${esc(typ(o.t))}</td></tr>
${felder ? `<tr><td>${esc(T("bahnhof.feld"))}</td><td>${felder}</td></tr>` : ""}
${fakten}
</table>
${quellenZeile}
${ligenVon(id)
  .map((s) => {
    const nb = nachbarn(id, s.id);
    return nb.length
      ? `<h3>${esc(T("bahnhof.nachbarn"))}${ligenVon(id).length > 1 ? ` · ${esc(ligaName(s))}` : ""}</h3><p>${nb.map((x) => `${link(x.id)} <span class="leise klein">${esc(T("einheit.km", { n: zahl(x.km) }))}</span>`).join(" · ")}</p>`
      : "";
  })
  .join("")}
<p class="leise klein">${esc(kmHinweis())}</p>
<p class="klein"><a href="${esc(wikiUrl(id))}" rel="noopener" target="_blank">${esc(T("bahnhof.bei_wikipedia", { name: o.w ?? o.n }))}</a></p></section>`;

  // statistika po ligi (O6: brojke samo ako je kolodvor vožen)
  const statistik = ligen
    .map((s) => {
      const d = proLiga[s.id]!;
      const st = d.statistik;
      const kopf = `<h2>${esc(T("bahnhof.statistik"))}${ligen.length > 1 ? ` · ${esc(ligaName(s))}` : ""}</h2>`;
      if (d.befahren === false)
        return `<section class="kachel">${kopf}<p class="leise">${esc(T("bahnhof.nicht_befahren"))}</p></section>`;
      return `<section class="kachel">${kopf}<div class="zahlen">
<div><b>${zahl(d.trokut)}${d.heute ? ` <span class="leise klein">${esc(T("bahnhof.plus_heute"))}</span>` : ""}</b><span>${esc(T("bahnhof.mal_im_dreieck"))}</span></div>
<div><b>${d.trokut ? zelle(st.start) : "0"}</b><span>${esc(T("bahnhof.fahrten_ab"))}</span></div>
<div><b>${d.trokut ? zelle(st.ziel) : "0"}</b><span>${esc(T("bahnhof.fahrten_hierher"))}</span></div>
<div><b>${zelle(st.durch)}</b><span>${esc(T("bahnhof.durchgefahren"))}</span></div>
<div><b>${zelle(st.endstation)}</b><span>${esc(T("bahnhof.endstation"))}</span></div>
</div></section>`;
    })
    .join("");
  const statHinweis = erste
    ? `<p class="leise klein">${T("bahnhof.zahlen_hinweis", { n: zelle(erste.heimat) }) /* zelle je već escapiran */}</p>`
    : "";

  // dani u trokutu po ligi (O6)
  const tage = ligen
    .map((s) => {
      const d = proLiga[s.id]!;
      const kopf = `<h2>${esc(T("bahnhof.im_dreieck"))}${ligen.length > 1 ? ` · ${esc(ligaName(s))}` : ""}</h2>`;
      if (!d.tage.length) return `${kopf}<p class="leise">${esc(T("bahnhof.noch_nicht_im_dreieck", { ort: o.n }))}</p>`;
      return `${kopf}<ol class="tage">${d.tage
        .map((t) => {
          const andere = t.stationen.filter((x) => x !== id).map((x) => O[x]?.n ?? x).join(" · ");
          const zahlen = t.start != null || t.ziel != null ? T("bahnhof.ab_hierher", { ab: zelle(t.start), her: zelle(t.ziel) }) : "";
          const inner = `<span><b>${esc(datumKurz(t.datum))}</b> <span class="leise klein">· ${esc(T("spiel.tag_nr", { n: t.tag }))}</span><br><span class="klein">${esc(T("bahnhof.mit", { andere }))}${zahlen /* zelle je već escapiran */}</span></span>`;
          const href = tagLink(s, t.datum);
          return `<li>${href ? `<a href="${href}">${inner}</a>` : `<div class="tag-ohne">${inner}</div>`}</li>`;
        })
        .join("")}</ol>`;
    })
    .join("");

  // lokalna pitanja (O5: 3 najčešća)
  const alleFragen = ligen.flatMap((s) => proLiga[s.id]!.fragen.map((f) => ({ ...f, top: f.top ? f.top.slice(0, 3) : f.top, s })));
  const fragen = alleFragen.length
    ? `<h2>${esc(T("bahnhof.fragen_rund_um", { ort: o.n }))}</h2><ol class="fragen">${alleFragen
        .map((f) => {
          const h = frageKarte(f, f.top != null);
          const i = h.lastIndexOf("</li>");
          const href = tagLink(f.s, f.datum);
          const datum = href ? `<a href="${href}">${esc(datumLang(f.datum))}</a>` : esc(datumLang(f.datum));
          return `${h.slice(0, i)}<p class="klein" style="margin:6px 0 0">${datum}${ligen.length > 1 ? ` · ${esc(ligaName(f.s))}` : ""}</p></li>`;
        })
        .join("")}</ol>`
    : "";

  const kartenHtml = ligen.map((s) => `<section class="kachel">${ligen.length > 1 ? `<p class="caps">${esc(ligaName(s))}</p>` : ""}${karte(id, s)}</section>`).join("");

  const inhalt = `<p class="caps"><a href="/de/bahnhof/">${esc(T("worker.bahnhoefe"))}</a> · ${esc(land)}</p>
<h1>${esc(o.n)}</h1>
${o.g ? `<p class="gruss">${esc(T("antwort.zitat", { text: o.g }))}</p>` : ""}
${o.tx ? `<p>${esc(o.tx)}</p>` : ""}
${heute}
${bild}
<div class="raster">
  <div>${kartenHtml}</div>
  <div>${steckbrief}${statistik}${statHinweis}</div>
</div>
${tage}
${fragen}`;

  // SEO (H): schema.org Place (ne TrainStation – „Bahnhof“ u igri je mjesto/grad, ne zgrada kolodvora)
  const jsonld = {
    "@context": "https://schema.org",
    "@type": "Place",
    name: o.n,
    url: `${u.origin}/de/bahnhof/${slug(id)}/`,
    ...(o.tx ? { description: o.tx } : {}),
    geo: { "@type": "GeoCoordinates", latitude: o.lat, longitude: o.lon },
    address: { "@type": "PostalAddress", addressRegion: land, addressCountry: "DE" },
    sameAs: [wikiUrl(id)],
    ...(md?.bild ? { image: `${u.origin}${md.bild.src}` } : {}),
  };
  return rahmen(
    u,
    {
      titel,
      beschreibung,
      pfad: `/de/bahnhof/${slug(id)}/`,
      index: ligen.some((s) => proLiga[s.id]?.index),
      aktiv: "reisen",
      bild: md?.bild ? md.bild.src : undefined,
      jsonld,
      fotos: !!md?.bild,
    },
    inhalt
  );
}

// ---------- /de/bahnhof/ ----------
export function seiteBahnhoefe(u: Umgebung, listen: Record<string, BahnhofListe | null>, filter: string | null): string {
  const sichtbar = Object.keys(O).filter((id) => !filter || O[id].s[filter]);
  const heuteMap = new Map<string, SpielInfo[]>();
  for (const s of SPIELE) for (const id of listen[s.id]?.heute ?? []) if (O[id]) heuteMap.set(id, [...(heuteMap.get(id) ?? []), s]);
  const trokut = (id: string) => SPIELE.reduce((n, s) => n + (listen[s.id]?.stationen[id]?.trokut ?? 0), 0);
  const nachLand = new Map<string, string[]>();
  for (const id of sichtbar) nachLand.set(O[id].l, [...(nachLand.get(O[id].l) ?? []), id]);
  const laender = [...nachLand.keys()].sort((a, b) => (LAENDER[a] ?? a).localeCompare(LAENDER[b] ?? b, aktuelleSprache()));
  const abz = (id: string) =>
    `<span class="liga-abz" aria-label="${esc(ligenVon(id).map(ligaName).join(", "))}">${ligenVon(id)
      .map((s) => `<i title="${esc(ligaName(s))}">${kuerzel(s)}</i>`)
      .join("")}</span>`;
  const eintrag = (id: string) => {
    const n = trokut(id);
    return `<li><a href="/de/bahnhof/${slug(id)}/">${heuteMap.has(id) ? "🎫 " : ""}${esc(O[id].n)}</a> ${abz(id)}${n ? ` <span class="leise klein">${esc(T("bahnhof.n_mal_dreieck", { n }))}</span>` : ""}</li>`;
  };
  const filterLinks = `<nav class="dp-chips" aria-label="${esc(T("fahrgast.liga_aria"))}">${[
    `<a href="/de/bahnhof/"${!filter ? ' class="an" aria-current="page"' : ""}>${esc(T("bahnhof.alle"))} <span class="leise">${Object.keys(O).length}</span></a>`,
    ...SPIELE.map(
      (s) =>
        `<a href="/de/bahnhof/?liga=${esc(s.id)}"${filter === s.id ? ' class="an" aria-current="page"' : ""}>${esc(ligaName(s))} <span class="leise">${
          Object.values(O).filter((o) => o.s[s.id]).length
        }</span></a>`
    ),
  ].join("")}</nav>`;
  const heute = [...heuteMap.entries()].filter(([id]) => sichtbar.includes(id));
  const az = [...sichtbar].sort((a, b) => O[a].n.localeCompare(O[b].n, aktuelleSprache()));
  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}</p><h1>${esc(T("worker.bahnhoefe"))}</h1>
<p class="leise">${esc(T("bahnhof.liste_intro", { n: sichtbar.length, filter: filter ? ` – ${ligaName(SPIELE.find((s) => s.id === filter)!)}` : "" }))}</p>
${filterLinks}
${/* Sprint 32 (K1, odluka Kresimira 24. 11. 2026): Tagesdreieck po ligi (jedan redak po ligi) + tražilica */ ""}
${heute.length ? `<h2>${esc(T("bahnhof.heute_im_tagesdreieck"))}</h2><ul class="heute-ligen">${SPIELE.map((s) => {
    const ids = heute.filter(([, ls]) => ls.some((x) => x.id === s.id)).map(([id]) => id);
    return ids.length ? `<li><b>${esc(ligaName(s))}</b>: ${ids.map(link).join(" · ")}</li>` : "";
  }).join("")}</ul>` : ""}
<p><label class="bhf-suche"><span class="sr">${esc(T("bahnhof.suchen"))}</span><input type="search" id="bhf-suche" placeholder="${esc(T("bahnhof.suchen"))}" autocomplete="off"></label></p>
<script>(function(){var f=document.getElementById("bhf-suche");if(!f)return;var n=function(s){return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/ß/g,"ss")};f.addEventListener("input",function(){var q=n(f.value.trim());var az=document.querySelector("details.az");if(az&&q)az.open=true;document.querySelectorAll(".bahnhof-liste li").forEach(function(li){li.hidden=!!q&&n(li.textContent||"").indexOf(q)<0});document.querySelectorAll("main h2").forEach(function(h){var ul=h.nextElementSibling;if(ul&&ul.classList&&ul.classList.contains("bahnhof-liste")){h.hidden=!!q&&!ul.querySelector("li:not([hidden])")}})});})();</script>
<details class="az"><summary>${esc(T("bahnhof.a_bis_z"))}</summary><ul class="bahnhof-liste">${az.map(eintrag).join("")}</ul></details>
${laender.map((k) => `<h2>${esc(LAENDER[k] ?? k)}</h2><ul class="bahnhof-liste">${nachLand.get(k)!.sort((a, b) => O[a].n.localeCompare(O[b].n, aktuelleSprache())).map(eintrag).join("")}</ul>`).join("")}`;
  return rahmen(
    u,
    {
      titel: T("bahnhof.liste_titel"),
      beschreibung: T("bahnhof.liste_beschreibung"),
      pfad: "/de/bahnhof/",
      // gefilterte Ansichten nicht indexieren (kanonisch bleibt /de/bahnhof/)
      index: !filter,
      aktiv: "reisen",
    },
    inhalt
  );
}

// sitemap (H, O8): mjesto ide u sitemap kad je bilo u trokutu u bilo kojoj ligi
export function bahnhoefeFuerSitemap(listen: Record<string, BahnhofListe | null>): { id: string; zuletzt: string }[] {
  const z = new Map<string, string>();
  for (const s of SPIELE)
    for (const [id, x] of Object.entries(listen[s.id]?.stationen ?? {})) if (O[id] && (!z.has(id) || x.zuletzt > z.get(id)!)) z.set(id, x.zuletzt);
  return [...z.entries()].map(([id, zuletzt]) => ({ id, zuletzt }));
}

// osnovna karta lige (statično, keširano dugo) – neutralne boje jer <image> ne vidi varijable teme
export function karteSvgLiga(spiel: string): string | null {
  const k = KARTEN[spiel];
  if (!k) return null;
  const l = k.laender.map((d) => `<path d="${d}"/>`).join("");
  const s = k.seen.map((d) => `<path d="${d}"/>`).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${k.w} ${k.h}"><g fill="#8A949A" fill-opacity="0.16" stroke="#8A949A" stroke-opacity="0.55" stroke-width="1.2">${l}</g><g fill="#5AA9C8" fill-opacity="0.35">${s}</g></svg>`;
}
