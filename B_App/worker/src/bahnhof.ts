// Stranice stanica – Sprint 05c, dovršeno u Sprintu 16 (odluke Kresimira 21. 11. 2026, A_Doku/AC_Sprint/16_Sprint_Bahnhoefe.md):
//   /de/bahnhof/          sva mjesta svih liga po saveznim zemljama, filtar po ligi (?liga=…), popis A–Z
//   /de/bahnhof/{slug}/   JEDNA stranica po mjestu za sve lige (O2): tekst i pozdrav, slika s atribucijom (O3),
//                         Steckbrief s činjenicama iz Wikidate (izvor + datum, O4), karta po ligi, „Heute im Spiel“ po ligi,
//                         statistika po ligi samo ako je kolodvor vožen (O6), dani u trokutu s poveznicom na dan (O6),
//                         lokalna pitanja s 3 najčešća odgovora (O5); indeksira se tek nakon prvog trokuta (O8, index iz baze)
// Napomena na stranici: brojke su iz igre, nisu putnici Deutsche Bahna.
import { t as T, aktuelleSprache, sprachName, type TextKey } from "./texte";
import { aktuelleIgra, aktuelleKarta, bahnhofBasis, igraQuery, kartaVon } from "./sprachpfad";
import { zatvorene } from "./daten";
import { inhalt as sadrzaj, spiele as SPIELE, type Karte, type SpielInfo } from "./inhalt";
import { bildSrcset, bildUrl, kmHinweis, datumKurz, datumLang, esc, frageKarte, rahmen, reisenBasis, slug, zahl, zelle, type Frage, type Umgebung, type Zelle } from "./seiten";

// 78-00i: sadržaj iz baze (src/inhalt.ts) – funkcije umjesto konstanti (mijenja se u radu, bez deploya)
const O = () => sadrzaj().orte;
const KARTEN = () => sadrzaj().karten;
const KANTEN = () => sadrzaj().kantenSpiel;
const MEDIEN = () => sadrzaj().medien;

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

// 65-06: nazivi saveznih zemalja iz tekstova (region.DE_<kod>) – na jeziku stranice; nema teksta → kod
function landName(k: string): string {
  return regionName("DE", k) ?? k;
}
// 109-08 (A7): regija po zemlji kolodvora (region.HR_SL, region.AT_01) – prije se za sve zemlje tražio njemački naziv („SL“ u Hrvatskoj =
// Saarland, „BE“ u Švicarskoj = Berlin); null = zemlja nema nazive regija
function regionName(land: string, k: string): string | null {
  const key = `region.${land}_${land === "AT" ? k.padStart(2, "0") : k}` as TextKey;
  const n = T(key);
  return n === key ? null : n;
}
function landName2(k: string): string {
  const key = `land.${k}` as TextKey;
  const n = T(key);
  return n === key ? k : n;
}
const TYP: Record<string, TextKey> = { metropole: "bahnhof.typ_metropole", grossstadt: "bahnhof.typ_grossstadt", stadt: "bahnhof.typ_stadt", natur: "bahnhof.typ_natur" };
const typ = (k: string) => (TYP[k] ? T(TYP[k]) : k);

export const istBahnhof = (id: string) => !!O()[id];
// 73-04 (odluka Kresimira 8. 12. 2026): jedna liga bez imena – gdje se igre razlikuju (više od jedne), razlikuju se po jeziku
// 16. 12. 2026: igre se razlikuju po NAZIVU kao kartice u igri – zemlja (Kosovo), KO-EU, IR-EXYU (prije jezik: „British English“ za KO-EU)
export const ligaName = (s: SpielInfo) => {
  const z = s.land ?? s.karta; // 96-13: nacionalna liga na karti IR lige (Malta na IR-APEN) – naziv zemlje
  if ((s.razina ?? "nac") === "nac" && z) {
    const k = `land.${z}` as TextKey;
    const n = T(k);
    return n === k ? z : n;
  }
  if (s.kurz && s.kurz !== s.id) return s.kurz; // 106-03: KO / IR – naziv igre (Europe, DACH), ne šifra karte
  return s.karta ?? sprachName(s.sprache ?? "de-DE");
};
// lige u kojima je mjesto (Bundesliga prva)
export const ligenVon = (id: string) => SPIELE().filter((s) => O()[id]?.s[s.id]);
const nachbarn = (id: string, spiel: string) =>
  (KANTEN()[spiel] ?? [])
    .filter(([a, b]) => a === id || b === id)
    .map(([a, b, km]) => ({ id: a === id ? b : a, km }))
    .filter((x) => O()[x.id])
    .sort((x, y) => x.km - y.km);
// 57-08: Wikipedia na jeziku stranice preko Wikidate (članak na tom jeziku; bez njega Wikidata pokaže stavku); bez Q-broja kao dosad (de)
const wikiUrl = (id: string) =>
  O()[id].q
    ? `https://www.wikidata.org/wiki/Special:GoToLinkedPage/${aktuelleSprache().slice(0, 2)}wiki/${O()[id].q}`
    : `https://de.wikipedia.org/wiki/${encodeURIComponent((O()[id].w ?? O()[id].n).replace(/ /g, "_"))}`;
const link = (id: string) => (O()[id] ? `<a href="${bahnhofBasis(kartaVon(id))}${slug(id)}/${igraQuery()}">${esc(O()[id].n)}</a>` : esc(id));
// dan: stranica dana lige (/de/reisen/<datum>/)
const tagLink = (s: SpielInfo, datum: string): string | null => `${reisenBasis(s)}${datum}/`;

// karta lige: cijela mreža blijedo, veze mjesta naglašene, mjesto žuto
function karte(id: string, s: SpielInfo): string {
  const k = KARTEN()[s.id];
  const p = O()[id].s[s.id];
  if (!k || !p) return "";
  const xy = (x: string) => O()[x]?.s[s.id];
  const nb = new Set(nachbarn(id, s.id).map((x) => x.id));
  const linien = (KANTEN()[s.id] ?? [])
    .filter(([a, b]) => xy(a) && xy(b))
    .map(([a, b]) => {
      const [ax, ay] = xy(a)!;
      const [bx, by] = xy(b)!;
      return `<line class="${a === id || b === id ? "netz eigen" : "netz"}" x1="${ax}" y1="${ay}" x2="${bx}" y2="${by}"/>`;
    })
    .join("");
  const punkte = Object.keys(O())
    .filter((x) => x !== id && xy(x))
    .map((x) => {
      const [cx, cy] = xy(x)!;
      return `<circle class="${nb.has(x) ? "halt" : "punkt"}" cx="${cx}" cy="${cy}" r="${nb.has(x) ? 5 : 3}"/>`;
    })
    .join("");
  const links = p[0] > k.box[0] + k.box[2] * 0.62;
  return `<svg class="tag-karte" viewBox="${k.box.join(" ")}" role="img" aria-label="${esc(O()[id].n)}">
<image href="/de/reisen/karte-${s.id}.svg?v=${esc(sadrzaj().v)}" x="0" y="0" width="${k.w}" height="${k.h}"/>${linien}${punkte}<circle class="bahnhof" cx="${p[0]}" cy="${p[1]}" r="10"/><text x="${
    p[0] + (links ? -15 : 15)
  }" y="${p[1] + 7}" text-anchor="${links ? "end" : "start"}">${esc(O()[id].n)}</text></svg>`;
}

// ---------- /de/bahnhof/{slug}/ ----------
export function seiteBahnhof(u: Umgebung, id: string, proLiga: Record<string, BahnhofDaten | null>): string {
  const o = O()[id];
  // 16. 12. 2026: područje = zemlja kolodvora (Kosovo); Njemačka i dalje savezna zemlja (o.l s karte DE) – prije sirova oznaka („X21~“)
  const land = o.k && o.k !== "DE" ? landName2(o.k) : landName(o.l);
  // 16. 12. 2026: s ?igra= samo otvorena igra (karta, susjedi, statistika te igre)
  const sve = ligenVon(id).filter((s) => proLiga[s.id]);
  const ligen = sve.some((s) => s.id === aktuelleIgra()) ? sve.filter((s) => s.id === aktuelleIgra()) : sve;
  const md = MEDIEN()[id];
  const titel = T("bahnhof.titel", { ort: o.n, land });
  const beschreibung = T("bahnhof.beschreibung", { ort: o.n, text: o.tx ?? T("bahnhof.typ_in_land", { typ: TYP[o.t] ? typ(o.t) : T("bahnhof.ort"), land }) }).slice(0, 300);
  const erste = ligen.map((s) => proLiga[s.id]!).find(Boolean);

  // „Heute im Spiel“ po ligi
  const heute = ligen
    .filter((s) => proLiga[s.id]?.heute)
    .map(
      (s) =>
        `<section class="kachel hinweis-heute"><p class="caps">${esc(T("bahnhof.heute_im_spiel"))}</p><p>${T("bahnhof.heute_im_dreieck", { ort: `<b>${esc(o.n)}</b>` })}</p><a class="knopf" href="${esc(
          s.pfad
        )}">${esc(T("worker.jetzt_spielen"))}</a></section>`
    )
    .join("");

  // slika (O3) s atribucijom
  const bild = md?.bild
    ? // 73-04: smanjena inačica po zaslonu; slika je na prvom zaslonu – bez lazy, s prednošću
      `<figure class="bild"><img src="${esc(bildUrl(md.bild.src, 800))}" srcset="${esc(bildSrcset(md.bild.src))}" sizes="(min-width: 900px) 948px, 100vw" alt="${esc(o.n)}" fetchpriority="high" decoding="async" width="640" height="427">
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
  // Sprint 25 (K3): izvor i datum jednom, sitno ispod tablice (ne uz svaki podatak); visina se ne mijenja – bez „Stand“.
  // 64-04a: činjenice su brojevi – rečenica na jeziku zahtjeva (bahnhof.einwohner / bahnhof.hoehe), izvor Wikidata
  const fk = md?.fakten ?? {};
  const d = fk.stand ? /^(\d{4})-(\d{2})-(\d{2})$/.exec(fk.stand) : null;
  // 73-04: natpis u lijevom stupcu kao u ostalim redovima (prije rečenica preko oba stupca – desno samo broj)
  const fakten = [
    fk.ew != null ? `<tr><td>${esc(T("bahnhof.einwohner_label"))}</td><td>${esc(zahl(fk.ew))}</td></tr>` : "",
    fk.hoehe != null ? `<tr><td>${esc(T("bahnhof.hoehe_label"))}</td><td>${esc(T("bahnhof.hoehe", { m: zahl(fk.hoehe) }))}</td></tr>` : "",
  ].join("");
  const quellenZeile =
    fk.ew != null || fk.hoehe != null
      ? `<p class="leise klein">${esc(T("bahnhof.daten"))} ${esc(fk.ew != null && d ? `Wikidata, ${T("bahnhof.stand", { datum: T("datum.tag_monat_jahr", { t: d[3], m: d[2], j: d[1] }) })}` : "Wikidata")}</p>`
      : "";
  const steckbrief = `<section class="kachel"><h2>${esc(T("bahnhof.steckbrief"))}</h2><table class="tabelle">
<tr><td>${esc(T("bahnhof.bundesland"))}</td><td>${esc(land)}</td></tr>
<tr><td>${esc(T("bahnhof.art"))}</td><td>${esc(typ(o.t))}</td></tr>
${felder ? `<tr><td>${esc(T("bahnhof.feld"))}</td><td>${felder}</td></tr>` : ""}
${fakten}
</table>
${quellenZeile}
${ligen
  .map((s) => {
    const nb = nachbarn(id, s.id);
    return nb.length
      ? `<h3>${esc(T("bahnhof.nachbarn"))}${ligen.length > 1 ? ` · ${esc(ligaName(s))}` : ""}</h3><p>${nb.map((x) => `${link(x.id)} <span class="leise klein">${esc(T("einheit.km", { n: zahl(x.km) }))}</span>`).join(" · ")}</p>`
      : "";
  })
  .join("")}
<p class="leise klein">${esc(kmHinweis())}</p>
<p class="klein"><a href="${esc(wikiUrl(id))}" rel="noopener" target="_blank">${esc(T("bahnhof.bei_wikipedia", { name: o.q ? o.n : (o.w ?? o.n) }))}</a></p></section>`;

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
          // 73-04: trasa dana Von → cilj (prije „mit {andere}“ iz trokuta – prijedlog ispred imena)
          const strecke = t.stationen.map((x) => O()[x]?.n ?? x).join(" → ");
          const zahlen = t.start != null || t.ziel != null ? T("bahnhof.ab_hierher", { ab: zelle(t.start), her: zelle(t.ziel) }) : "";
          const inner = `<span><b>${esc(datumKurz(t.datum))}</b><br><span class="klein">${esc(strecke)}${zahlen /* zelle je već escapiran */}</span></span>`;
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

  const inhalt = `<p class="caps"><a href="${bahnhofBasis(kartaVon(id))}">${esc(T("worker.bahnhoefe"))}</a> · ${esc(land)}</p>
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
    url: `${u.origin}${bahnhofBasis(kartaVon(id))}${slug(id)}/`,
    ...(o.tx ? { description: o.tx } : {}),
    geo: { "@type": "GeoCoordinates", latitude: o.lat, longitude: o.lon },
    address: { "@type": "PostalAddress", addressRegion: land, addressCountry: o.k ?? ligenVon(id)[0]?.land ?? "DE" },
    sameAs: [wikiUrl(id)],
    ...(md?.bild ? { image: md.bild.src.startsWith("http") ? md.bild.src : `${u.origin}${md.bild.src}` } : {}),
  };
  return rahmen(
    u,
    {
      titel,
      beschreibung,
      pfad: `${bahnhofBasis(kartaVon(id))}${slug(id)}/`,
      index: !zatvorene().includes(kartaVon(id).toUpperCase()) && ligen.some((s) => proLiga[s.id]?.index), // 109-01: ne kolodvori zatvorene zemlje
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
  // 77-07: popis na adresi karte = kolodvori te karte
  const sichtbar = Object.keys(O()).filter((id) => kartaVon(id) === aktuelleKarta() && (!filter || O()[id].s[filter]));
  const heuteMap = new Map<string, SpielInfo[]>();
  for (const s of SPIELE()) for (const id of listen[s.id]?.heute ?? []) if (O()[id]) heuteMap.set(id, [...(heuteMap.get(id) ?? []), s]);
  const trokut = (id: string) => SPIELE().reduce((n, s) => n + (listen[s.id]?.stationen[id]?.trokut ?? 0), 0);
  // 109-08 (A7): naslovi po regijama samo kad svaka regija ima naziv; inače jedan popis pod nazivom zemlje (nikad sirova šifra)
  const zemlja = aktuelleKarta().toUpperCase();
  const regije = sichtbar.every((id) => regionName(O()[id].k ?? zemlja, O()[id].l));
  const nachLand = new Map<string, string[]>();
  for (const id of sichtbar) {
    const n = regije ? regionName(O()[id].k ?? zemlja, O()[id].l)! : landName2(zemlja);
    nachLand.set(n, [...(nachLand.get(n) ?? []), id]);
  }
  const laender = [...nachLand.keys()].sort((a, b) => a.localeCompare(b, aktuelleSprache()));
  // 73-04: bez oznaka i filtra lige (jedna liga – „Alle 81 / Bundesliga 81“); ?liga=… iz starih poveznica i dalje radi
  const eintrag = (id: string) => {
    const n = trokut(id);
    return `<li><a href="${bahnhofBasis(kartaVon(id))}${slug(id)}/">${heuteMap.has(id) ? "🎫 " : ""}${esc(O()[id].n)}</a>${n ? ` <span class="leise klein">${esc(T("bahnhof.n_mal_dreieck", { n }))}</span>` : ""}</li>`;
  };
  const filterLinks = SPIELE().length > 1
    ? `<nav class="dp-chips" aria-label="${esc(T("fahrgast.liga_aria"))}">${[
        `<a href="${bahnhofBasis()}"${!filter ? ' class="an" aria-current="page"' : ""}>${esc(T("bahnhof.alle"))} <span class="leise">${Object.keys(O()).length}</span></a>`,
        ...SPIELE().map(
          (s) =>
            `<a href="${bahnhofBasis()}?liga=${esc(s.id)}"${filter === s.id ? ' class="an" aria-current="page"' : ""}>${esc(ligaName(s))} <span class="leise">${
              Object.values(O()).filter((o) => o.s[s.id]).length
            }</span></a>`
        ),
      ].join("")}</nav>`
    : "";
  const heute = [...heuteMap.entries()].filter(([id]) => sichtbar.includes(id));
  const az = [...sichtbar].sort((a, b) => O()[a].n.localeCompare(O()[b].n, aktuelleSprache()));
  const inhalt = `<p class="caps">${esc(T("navi.reisen"))}</p><h1>${esc(T("worker.bahnhoefe"))}</h1>
<p class="leise">${esc(T("bahnhof.liste_intro", { n: sichtbar.length, filter: filter && SPIELE().length > 1 ? ` – ${ligaName(SPIELE().find((s) => s.id === filter)!)}` : "" }))}</p>
${filterLinks}
${/* Sprint 32 (K1, odluka Kresimira 24. 11. 2026): Tagesdreieck po ligi (jedan redak po ligi) + tražilica */ ""}
${heute.length ? `<h2>${esc(T("bahnhof.heute_im_tagesdreieck"))}</h2><ul class="heute-ligen">${SPIELE().map((s) => {
    const ids = heute.filter(([, ls]) => ls.some((x) => x.id === s.id)).map(([id]) => id);
    return ids.length ? `<li>${SPIELE().length > 1 ? `<b>${esc(ligaName(s))}</b>: ` : ""}${ids.map(link).join(" · ")}</li>` : "";
  }).join("")}</ul>` : ""}
<p><label class="bhf-suche"><span class="sr">${esc(T("bahnhof.suchen"))}</span><input type="search" id="bhf-suche" placeholder="${esc(T("bahnhof.suchen"))}" autocomplete="off"></label></p>
<script>(function(){var f=document.getElementById("bhf-suche");if(!f)return;var n=function(s){return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/ß/g,"ss")};f.addEventListener("input",function(){var q=n(f.value.trim());var az=document.querySelector("details.az");if(az&&q)az.open=true;document.querySelectorAll(".bahnhof-liste li").forEach(function(li){li.hidden=!!q&&n(li.textContent||"").indexOf(q)<0});document.querySelectorAll("main h2").forEach(function(h){var ul=h.nextElementSibling;if(ul&&ul.classList&&ul.classList.contains("bahnhof-liste")){h.hidden=!!q&&!ul.querySelector("li:not([hidden])")}})});})();</script>
<details class="az"><summary>${esc(T("bahnhof.a_bis_z"))}</summary><ul class="bahnhof-liste">${az.map(eintrag).join("")}</ul></details>
${laender.map((k) => `<h2>${esc(k)}</h2><ul class="bahnhof-liste">${nachLand.get(k)!.sort((a, b) => O()[a].n.localeCompare(O()[b].n, aktuelleSprache())).map(eintrag).join("")}</ul>`).join("")}`;
  return rahmen(
    u,
    {
      titel: T("bahnhof.liste_titel"),
      beschreibung: T("bahnhof.liste_beschreibung"),
      pfad: bahnhofBasis(),
      // gefilterte Ansichten nicht indexieren (kanonisch bleibt /de/bahnhof/)
      index: !filter && !zatvorene().includes(aktuelleKarta().toUpperCase()),
      aktiv: "reisen",
    },
    inhalt
  );
}

// sitemap (H, O8): mjesto ide u sitemap kad je bilo u trokutu u bilo kojoj ligi
export function bahnhoefeFuerSitemap(listen: Record<string, BahnhofListe | null>): { id: string; zuletzt: string }[] {
  const z = new Map<string, string>();
  for (const s of SPIELE())
    for (const [id, x] of Object.entries(listen[s.id]?.stationen ?? {})) if (O()[id] && (!z.has(id) || x.zuletzt > z.get(id)!)) z.set(id, x.zuletzt);
  // 109-01: kolodvori zatvorene zemlje (UK) rade zbog KO i IR igara, ali ne idu u tražilice
  return [...z.entries()].filter(([id]) => !zatvorene().includes(kartaVon(id).toUpperCase())).map(([id, zuletzt]) => ({ id, zuletzt }));
}

// osnovna karta lige (statično, keširano dugo) – neutralne boje jer <image> ne vidi varijable teme
export function karteSvgLiga(k: Karte | null): string | null {
  if (!k) return null;
  const l = k.laender.map((d) => `<path d="${d}"/>`).join("");
  const s = k.seen.map((d) => `<path d="${d}"/>`).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${k.w} ${k.h}"><g fill="#8A949A" fill-opacity="0.16" stroke="#8A949A" stroke-opacity="0.55" stroke-width="1.2">${l}</g><g fill="#5AA9C8" fill-opacity="0.35">${s}</g></svg>`;
}
