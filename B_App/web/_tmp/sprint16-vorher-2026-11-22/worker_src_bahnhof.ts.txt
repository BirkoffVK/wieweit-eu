// Stranice stanica (Sprint 05c, odluke Kresimira 19. 11. 2026, A_Doku/AC_Sprint/05_…):
//   /de/bahnhof/          svih 81 stanica po saveznim zemljama (oznaka „heute im Spiel“, koliko puta u trokutu)
//   /de/bahnhof/{slug}/   tekst i pozdrav iz igre, karta s vezama, činjenice iz naših podataka, Wikipedia,
//                         „Heute im Tagesdreieck“ (bez pitanja), statistika iz igre (pragovi u bazi), dani u trokutu,
//                         lokalna pitanja koja su se već pojavila; indeksira se tek nakon prvog trokuta (index iz baze)
// Napomena na stranici: brojke su iz igre, nisu putnici Deutsche Bahna.
import daten from "./daten.json";
import { bahnhofLink, datumKurz, datumLang, esc, frageKarte, rahmen, slug, zahl, zelle, type Frage, type Umgebung, type Zelle } from "./seiten";

type Station = { n: string; x: number; y: number; t: string; l: string; a: number | null; w?: string; tx?: string; g?: string };
const ST = daten.stationen as Record<string, Station>;
const KANTEN = daten.kanten as [string, string, number][];

export type BahnhofDaten = {
  id: string;
  heute: boolean;
  tage: { datum: string; tag: number; stationen: string[] }[];
  trokut: number;
  statistik: { start: Zelle; ziel: Zelle; durch: Zelle; endstation: Zelle };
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
const TYP: Record<string, string> = { metropole: "Metropole", grossstadt: "Großstadt", stadt: "Stadt", natur: "Ausflugsziel" };

export const istBahnhof = (id: string) => !!ST[id];
const nachbarn = (id: string) =>
  KANTEN.filter(([a, b]) => a === id || b === id)
    .map(([a, b, km]) => ({ id: a === id ? b : a, km }))
    .filter((x) => ST[x.id])
    .sort((x, y) => x.km - y.km);
const wikiUrl = (s: Station) => `https://de.wikipedia.org/wiki/${encodeURIComponent((s.w ?? s.n).replace(/ /g, "_"))}`;

// karta: cijela mreža blijedo, veze stanice naglašene, stanica žuto
function karte(id: string): string {
  const s = ST[id];
  const nb = new Set(nachbarn(id).map((x) => x.id));
  const linien = KANTEN.filter(([a, b]) => ST[a] && ST[b])
    .map(([a, b]) => {
      const eigen = a === id || b === id;
      return `<line class="${eigen ? "netz eigen" : "netz"}" x1="${ST[a].x}" y1="${ST[a].y}" x2="${ST[b].x}" y2="${ST[b].y}"/>`;
    })
    .join("");
  const punkte = Object.entries(ST)
    .filter(([k]) => k !== id)
    .map(([k, p]) => `<circle class="${nb.has(k) ? "halt" : "punkt"}" cx="${p.x}" cy="${p.y}" r="${nb.has(k) ? 5 : 3}"/>`)
    .join("");
  const links = s.x > daten.box[0] + daten.box[2] * 0.62;
  return `<svg class="tag-karte" viewBox="${daten.box.join(" ")}" role="img" aria-label="Karte: ${esc(s.n)} im Netz von Wie weit?">
<image href="/de/reisen/karte-de.svg" x="0" y="0" width="${daten.w}" height="${daten.h}"/>${linien}${punkte}<circle class="bahnhof" cx="${s.x}" cy="${s.y}" r="10"/><text x="${
    s.x + (links ? -15 : 15)
  }" y="${s.y + 7}" text-anchor="${links ? "end" : "start"}">${esc(s.n)}</text></svg>`;
}

// ---------- /de/bahnhof/{slug}/ ----------
export function seiteBahnhof(u: Umgebung, d: BahnhofDaten): string {
  const s = ST[d.id];
  const land = LAENDER[s.l] ?? s.l;
  const nb = nachbarn(d.id);
  const titel = `${s.n} – Bahnhof bei Wie weit? (${land})`;
  const beschreibung = `${s.n} im Bahn-Quiz Wie weit?: ${s.tx ?? `${TYP[s.t] ?? "Ort"} in ${land}.`}`.slice(0, 300);
  const st = d.statistik;
  const heute = d.heute
    ? `<section class="kachel hinweis-heute"><p class="caps">Heute im Spiel</p><p><b>${esc(s.n)}</b> ist heute im Tagesdreieck.</p><a class="knopf" href="/">Jetzt spielen</a></section>`
    : "";
  const fakten = `<table class="tabelle">
<tr><td>Bundesland</td><td>${esc(land)}</td></tr>
<tr><td>Art</td><td>${esc(TYP[s.t] ?? s.t)}</td></tr>
${s.a != null ? `<tr><td>Feld auf der Spielkarte</td><td>${zahl(s.a)} km²</td></tr>` : ""}
<tr><td>Verbindungen im Netz</td><td>${nb.length}</td></tr>
</table>
<h3>Nachbarbahnhöfe</h3><p>${nb.map((x) => `${bahnhofLink(x.id)} <span class="leise klein">${zahl(x.km)} km</span>`).join(" · ")}</p>
<p class="klein"><a href="${esc(wikiUrl(s))}" rel="noopener" target="_blank">${esc(s.w ?? s.n)} bei Wikipedia ↗</a></p>`;

  const statistik = `<section class="kachel"><h2>Wie weit?-Statistik</h2>
<div class="zahlen">
<div><b>${zahl(d.trokut)}</b><span>× im Tagesdreieck</span></div>
<div><b>${zelle(st.start)}</b><span>Fahrten ab hier</span></div>
<div><b>${zelle(st.ziel)}</b><span>Fahrten hierher</span></div>
<div><b>${zelle(st.durch)}</b><span>durchgefahren</span></div>
<div><b>${zelle(st.endstation)}</b><span>Endstation der Hinfahrt</span></div>
<div><b>${zelle(d.heimat)}</b><span>Heimatbahnhof von Fahrgästen</span></div>
</div>
<p class="leise klein">Zahlen aus dem Spiel: offizielle Fahrten abgeschlossener Tage – keine Fahrgastzahlen der Bahn. „Durchgefahren“: der Zug kam ins Feld dieses Bahnhofs, ohne dass er Start oder Ziel war. Kleine Zahlen zeigen wir als „&lt;5“. Stand ${esc(
    new Date(d.stand).toLocaleString("de-DE", { day: "numeric", month: "numeric", hour: "2-digit", minute: "2-digit", timeZone: "Europe/Berlin" })
  )} Uhr.</p></section>`;

  const tage = d.tage.length
    ? `<h2>Im Tagesdreieck</h2><ol class="tage">${d.tage
        .map(
          (t) =>
            `<li><a href="/de/reisen/${t.datum}/"><span><b>${esc(datumKurz(t.datum))}</b> <span class="leise klein">· Tag ${t.tag}</span><br><span class="klein">${esc(
              t.stationen.map((x) => ST[x]?.n ?? x).join(" · ")
            )}</span></span></a></li>`
        )
        .join("")}</ol>`
    : `<p class="leise">${esc(s.n)} war noch nicht im Tagesdreieck – sobald es so weit ist, erscheint der Tag hier.</p>`;

  const fragen = d.fragen.length
    ? `<h2>Fragen rund um ${esc(s.n)}</h2><ol class="fragen">${d.fragen
        .map((f) => {
          const h = frageKarte(f, f.top != null);
          const i = h.lastIndexOf("</li>");
          return `${h.slice(0, i)}<p class="klein" style="margin:6px 0 0"><a href="/de/reisen/${f.datum}/">${esc(datumLang(f.datum))}</a></p></li>`;
        })
        .join("")}</ol>`
    : "";

  const inhalt = `<p class="caps"><a href="/de/bahnhof/">Bahnhöfe</a> · ${esc(land)}</p>
<h1>${esc(s.n)}</h1>
${s.g ? `<p class="gruss">„${esc(s.g)}“</p>` : ""}
${s.tx ? `<p>${esc(s.tx)}</p>` : ""}
${heute}
<div class="raster">
  <div><section class="kachel">${karte(d.id)}</section></div>
  <div><section class="kachel"><h2>Steckbrief</h2>${fakten}</section>${statistik}</div>
</div>
${tage}
${fragen}`;
  return rahmen(u, { titel, beschreibung, pfad: `/de/bahnhof/${slug(d.id)}/`, index: d.index, aktiv: "reisen" }, inhalt);
}

// ---------- /de/bahnhof/ ----------
export function seiteBahnhoefe(u: Umgebung, l: BahnhofListe): string {
  const heute = new Set(l.heute);
  const nachLand = new Map<string, string[]>();
  for (const [id, s] of Object.entries(ST)) nachLand.set(s.l, [...(nachLand.get(s.l) ?? []), id]);
  const laender = [...nachLand.keys()].sort((a, b) => (LAENDER[a] ?? a).localeCompare(LAENDER[b] ?? b, "de"));
  const inhalt = `<p class="caps">Reisen</p><h1>Bahnhöfe</h1>
<p class="leise">Alle ${Object.keys(ST).length} Bahnhöfe im Netz von Wie weit? – ${heute.size ? `🎫 heute im Tagesdreieck: ${l.heute.map(bahnhofLink).join(" · ")}` : "mit Geschichten und Statistik aus dem Spiel"}.</p>
${laender
  .map(
    (k) =>
      `<h2>${esc(LAENDER[k] ?? k)}</h2><ul class="bahnhof-liste">${nachLand
        .get(k)!
        .sort((a, b) => ST[a].n.localeCompare(ST[b].n, "de"))
        .map((id) => {
          const x = l.stationen[id];
          return `<li><a href="/de/bahnhof/${slug(id)}/">${heute.has(id) ? "🎫 " : ""}${esc(ST[id].n)}</a>${
            x ? ` <span class="leise klein">${x.trokut}× im Dreieck</span>` : ""
          }</li>`;
        })
        .join("")}</ul>`
  )
  .join("")}`;
  return rahmen(
    u,
    {
      titel: "Bahnhöfe – Wie weit? das tägliche Bahn-Quiz",
      beschreibung: "Alle Bahnhöfe von Wie weit? nach Bundesländern – mit Geschichten, Statistik aus dem Spiel und den Tagen im Tagesdreieck.",
      pfad: "/de/bahnhof/",
      index: true,
      aktiv: "reisen",
    },
    inhalt
  );
}
