// Sprint 37-08 (odluke Kresimira 26. 11. 2026): javna stranica Erfolga za objavu – „bez DSGVO podataka“.
//   /de/erfolge/        svi Erfolgi po skupinama i zbirka Andenken
//   /de/erfolge/<id>/   jedan Erfolg: 8 razina (Holz … Diamant), cilj, Bahnpunkte, udio igrača; zbirka i njezine stavke
// Podaci: erfolge_oeffentlich() – katalog i udio igrača po razini (zbirno, bez imena igrača). Tajne stavke bez imena i teksta.
// „Teilen“ iz proslave u igri vodi ovamo; slika za pregled = ikona Erfolga.
import { esc, rahmen, type Umgebung } from "./seiten";
import { aktuelleSprache, t as T, type TextKey } from "./texte";

export type ErfolgTeil = { id: string; ikona: string; geheim: boolean; name: string | null; text: string | null; hinweis: string | null; anteil: number };
export type ErfolgOeff = {
  id: string;
  gruppe: string;
  name: string;
  text: string;
  text_eins: string | null;
  ikona: string;
  stufen: number[];
  punkte: number[];
  anteil: Record<string, number> | null;
  teile: ErfolgTeil[] | null;
};
export type ErfolgeOeff = { familien: ErfolgOeff[] };

const GRUPPEN = ["fahren", "wissen", "karte", "duell", "gemeinsam", "zuege", "geheim"];
const zahl = (n: number) => n.toLocaleString(aktuelleSprache());
const proz = (p: number | undefined) => T("allgemein.prozent", { n: (p ?? 0).toLocaleString(aktuelleSprache(), { maximumFractionDigits: 1 }) });
const material = (n: number) => T(`stufe_mat.${Math.min(Math.max(n, 1), 8)}` as TextKey);
const gruppeName = (g: string) => T(`erfolg_gruppe.${g}` as TextKey);
// isto kao u igri: {n} = prag; prag 1 → text_eins; 999 = „alle“
const ziel = (f: ErfolgOeff, i: number) => {
  const n = f.stufen[i];
  const tx = n === 1 && f.text_eins ? f.text_eins : f.text;
  return tx.replace("{n}", n === 999 ? T("erfolge.alle") : zahl(n));
};
export const erfolgPfad = (id: string) => `/de/erfolge/${id}/`;

function abz(ikona: string, stufe: number, groesse: number): string {
  const r = Math.min(Math.max(stufe, 1), 8);
  return `<span class="abz" style="width:${groesse}px;height:${groesse}px" aria-hidden="true"><img src="/erfolge/rand/${r}.webp" alt="" width="${groesse}" height="${groesse}" loading="lazy"><img src="/erfolge/${esc(ikona)}.webp" alt="" width="${groesse}" height="${groesse}" loading="lazy"></span>`;
}

const knoepfe = (alle: boolean) =>
  `<p class="liga-links"><a class="knopf" href="/">${esc(T("worker.jetzt_spielen"))}</a>${alle ? ` <a class="knopf zweit" href="/de/erfolge/">${esc(T("eseite.alle"))}</a>` : ""}</p>`;

export function seiteErfolge(u: Umgebung, d: ErfolgeOeff): string {
  const bloecke = GRUPPEN.map((g) => {
    const fs = d.familien.filter((f) => f.gruppe === g);
    if (!fs.length) return "";
    return `<h2>${esc(gruppeName(g))}</h2><div class="erf-raster">${fs
      .map(
        (f) =>
          `<a class="kachel erf-karte" href="${erfolgPfad(f.id)}">${abz(f.ikona, 6, 56)}<span><b>${esc(f.name)}</b><span class="klein leise">${esc(ziel(f, 0))} … ${esc(
            ziel(f, f.stufen.length - 1)
          )}</span></span></a>`
      )
      .join("")}</div>`;
  }).join("");
  return rahmen(
    u,
    { titel: T("eseite.titel"), beschreibung: T("eseite.beschreibung"), pfad: "/de/erfolge/", index: true, bild: "/og.png" },
    `<h1>${esc(T("eseite.h1"))}</h1><p class="leise">${esc(T("eseite.intro"))}</p>${bloecke}${knoepfe(false)}`
  );
}

export function seiteErfolg(u: Umgebung, f: ErfolgOeff): string {
  const zeilen = f.stufen
    .map(
      (_, i) =>
        `<tr><td class="erf-stufe">${abz(f.ikona, i + 1, 32)} ${esc(material(i + 1))}</td><td>${esc(ziel(f, i))}</td><td class="zahl">+${zahl(f.punkte[i] ?? 0)}</td><td class="zahl">${esc(
          proz(f.anteil?.[String(i + 1)])
        )}</td></tr>`
    )
    .join("");
  const tabelle = `<div class="kachel"><table class="erf-tabelle"><thead><tr><th>${esc(T("eseite.col_stufe"))}</th><th>${esc(T("eseite.col_ziel"))}</th><th class="zahl">${esc(
    T("eseite.col_bp")
  )}</th><th class="zahl">${esc(T("eseite.col_spieler"))}</th></tr></thead><tbody>${zeilen}</tbody></table><p class="klein leise">${esc(T("eseite.anteil_hinweis"))}</p></div>`;
  const teile = f.teile?.length
    ? `<h2>${esc(T("eseite.teile_h"))}</h2><ul class="erf-teile">${f.teile
        .map(
          (x) =>
            `<li>${abz(x.ikona, 6, 32)}<span><b>${esc(x.geheim ? T("erfolge.verdeckt") : x.name)}</b><span class="klein leise">${esc(x.geheim ? x.hinweis : x.text)}</span></span><span class="klein leise zahl">${esc(
              proz(x.anteil)
            )}</span></li>`
        )
        .join("")}</ul>`
    : "";
  return rahmen(
    u,
    {
      titel: T("eseite.erfolg_titel", { name: f.name }),
      beschreibung: T("eseite.erfolg_beschreibung", { name: f.name }),
      pfad: erfolgPfad(f.id),
      index: true,
      bild: "/og.png", // 23. 12. 2026 (Kresimir): uvijek zajednička slika
    },
    `<p class="caps"><a href="/de/erfolge/">${esc(T("eseite.h1"))}</a> · ${esc(gruppeName(f.gruppe))}</p>
<div class="erf-kopf">${abz(f.ikona, 6, 112)}<div><h1>${esc(f.name)}</h1><p class="leise">${esc(T("eseite.intro"))}</p></div></div>
${tabelle}${teile}${knoepfe(true)}`
  );
}
