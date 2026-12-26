// Sprint 105-01: tekst pravne stranice (Markdown iz baze, recht_texte) → HTML. Bez DOM-a: isti prikaz u Workeru (stranica) i u adminu (pregled).
// Podržano: # ## ###, **debelo**, [poveznica](…), - i 1. popisi, tablice; novi redak u odlomku ostaje novi redak. Sve ostalo se ispisuje kao tekst.
// Mjesta u tekstu: [[DATE]] = datum „vrijedi od“; [[PRICE]] u cjeniku redom PREIS_FOLGE. Nepoznato mjesto se nikad ne pokazuje igraču.
import type { PreisArt } from "./preis";

export const PREIS_FOLGE: PreisArt[] = ["monat", "familie_monat", "jahr", "familie_jahr"];
export const RECHT_SEITEN = ["impressum", "terms", "privacy", "refunds", "pricing"] as const;
export type RechtSeite = (typeof RECHT_SEITEN)[number];

const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c] as string);

export function rechtHtml(md: string, o: { datum: string; sprache: string; leser: string }): string {
  let preisNr = 0;
  const datum = o.datum ? new Intl.DateTimeFormat([o.sprache, "en-GB"], { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(new Date(`${o.datum}T12:00:00Z`)) : "…";
  // veza na našu pravnu stranicu zadržava jezik čitatelja (leser), i kad je tekst zasad samo engleski
  const adresa = (u: string) => (RECHT_SEITEN.some((s) => u === `/${s}/`) ? `${u}?sprache=${encodeURIComponent(o.leser)}` : u);
  const zeile = (s: string) =>
    esc(s)
      .replace(/\[\[PRICE\]\]/g, () => `<span class="preis" data-preis="${PREIS_FOLGE[preisNr++] ?? ""}">…</span>`)
      .replace(/\[\[DATE\]\]/g, esc(datum))
      .replace(/\[\[.*?\]\]/g, "")
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\[([^\]]+)\]\((https:\/\/[^\s)]+|\/[^\s)]*)\)/g, (_, text: string, u: string) =>
        u.startsWith("/") ? `<a href="${adresa(u)}">${text}</a>` : `<a href="${u}" target="_blank" rel="noopener noreferrer">${text}</a>`)
      .replace(/(^|[\s>(])([\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,})/g, '$1<a href="mailto:$2">$2</a>');
  const zellen = (s: string) => s.trim().replace(/^\||\|$/g, "").split("|").map((x) => zeile(x.trim()));

  const redci = md.replace(/\r\n?/g, "\n").split("\n");
  const out: string[] = [];
  let i = 0;
  while (i < redci.length) {
    const r = redci[i];
    const naslov = /^(#{1,3})\s+(.+)$/.exec(r);
    if (!r.trim()) {
      i++;
    } else if (naslov) {
      const n = naslov[1].length;
      out.push(`<h${n}>${zeile(naslov[2])}</h${n}>`);
      i++;
    } else if (r.startsWith("|") && /^\|[\s:|-]+\|\s*$/.test(redci[i + 1] ?? "")) {
      const glava = zellen(r);
      const tijelo: string[] = [];
      for (i += 2; i < redci.length && redci[i].startsWith("|"); i++) {
        const c = zellen(redci[i]);
        tijelo.push(`<tr><th scope="row">${c[0]}</th>${c.slice(1).map((x) => `<td>${x}</td>`).join("")}</tr>`);
      }
      out.push(`<div class="recht-tab" tabindex="0"><table><thead><tr>${glava.map((x) => (x ? `<th scope="col">${x}</th>` : "<td></td>")).join("")}</tr></thead><tbody>${tijelo.join("")}</tbody></table></div>`);
    } else if (/^(-|\d+\.)\s+/.test(r)) {
      const art = r.startsWith("-") ? "ul" : "ol";
      const re = art === "ul" ? /^-\s+/ : /^\d+\.\s+/;
      const li: string[] = [];
      for (; i < redci.length && re.test(redci[i]); i++) li.push(`<li>${zeile(redci[i].replace(re, ""))}</li>`);
      out.push(`<${art}>${li.join("")}</${art}>`);
    } else {
      const p: string[] = [];
      for (; i < redci.length && redci[i].trim() && !/^(#{1,3}\s|-\s|\d+\.\s|\|)/.test(redci[i]); i++) p.push(zeile(redci[i]));
      if (!p.length) p.push(zeile(redci[i++])); // „|“ bez tablice – običan redak
      out.push(`<p>${p.join("<br>")}</p>`);
    }
  }
  return out.join("\n");
}
