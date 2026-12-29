// Sprint 109-02 / 109-03 (Krešimir 28. 12. 2026: „svaka zemlja ima svoju stranicu“): što tražilica dobiva na adresi igre.
// Ljuska igre je ista za sve zemlje (web/out/de); Worker joj upisuje naslov, opis, glavnu adresu, oznake jezika i tekst ispod igre
// (<section id="landseite"> u web/app/layout.tsx – React njezin sadržaj ne uspoređuje i ne dira). Naslov postavlja i igra (web/lib/liga.ts landTitel).
// Tekstovi: landseite.* (baza ui_texte). Zemlja i kolodvor stoje u prvom padežu – isti oblik radi na svim jezicima, bez sklonidbe.
// U tražilice idu samo „/“ i nacionalne igre otvorenih zemalja; KO i IR igre ne (odluka O2: igrač ih ne bira izravno).
import { rpcFuer, type DatenEnv } from "./daten";
import { rechtLinks } from "./recht";
import { hauptSpiele, type SpielInfo } from "./inhalt";
import { datumKurz, esc, name, reisenBasis, type Uebersicht } from "./seiten";
import { bahnhofBasen, bahnhofBasis } from "./sprachpfad";
import { landEigenName, t as T, uiJetzt } from "./texte";

export const istNac = (s: { razina?: string }) => (s.razina ?? "nac") === "nac";
/** zemlje koje se nude (bez zatvorenih – hauptSpiele) */
export const landSpiele = () => hauptSpiele().filter(istNac);
const zemlja = (s: SpielInfo) => s.land ?? s.karta ?? "";
/** naziv zemlje na jeziku stranice ako je to jezik te zemlje (Švicarska: Suisse), inače njezin izvorni naziv */
const landNaziv = (s: SpielInfo, sprache?: string) => landEigenName(zemlja(s), sprache) ?? s.kurz;

/** Naslov stranice: zemlja, inače („/“, KO, IR) opći */
export const landTitel = (s?: SpielInfo) => (s && istNac(s) ? T("landseite.titel", { land: landNaziv(s, uiJetzt()) }) : T("landseite.titel_start"));

/** Ista stranica za druge zemlje: jezik igre + zemlja (sr-ME, en-IE). Kosovo samo „sq“ – XK nije službena oznaka. „/“ = zadana. */
export function hreflang(origin: string): string {
  const m = new Map<string, string>();
  for (const s of landSpiele()) {
    const jezik = (s.sprache ?? "").split("-")[0];
    const kod = zemlja(s) === "XK" ? jezik : `${jezik}-${zemlja(s)}`;
    if (jezik && !m.has(kod)) m.set(kod, s.pfad);
  }
  return [...m, ["x-default", "/"]].map(([k, p]) => `<link rel="alternate" hreflang="${esc(k)}" href="${esc(origin + p)}">`).join("");
}

/** Današnji polazak i jučerašnja vožnja zemlje. Pamti se 10 min; baza koja ne odgovori za 1,2 s ne zadržava igru (tekst tada bez polaska). */
export async function landTag(env: DatenEnv, ctx: ExecutionContext, origin: string, s: SpielInfo): Promise<Uebersicht | null> {
  const kljuc = new Request(`${origin}/__daten/landseite/${s.id}`, { method: "GET" });
  const stari = await caches.default.match(kljuc).catch(() => undefined);
  if (stari) return (await stari.json()) as Uebersicht;
  const novi = rpcFuer(env)<Uebersicht>("reisen_uebersicht", { p_spiel: s.id })
    .then(async (d) => {
      await caches.default.put(kljuc, new Response(JSON.stringify(d), { headers: { "Content-Type": "application/json", "Cache-Control": "public, max-age=600" } }));
      return d;
    })
    .catch((e) => {
      console.error("landseite", s.id, e);
      return null;
    });
  ctx.waitUntil(novi);
  return Promise.race([novi, new Promise<null>((ok) => setTimeout(() => ok(null), 1200))]);
}

const link = (href: string, tekst: string) => `<a href="${esc(href)}">${esc(tekst)}</a>`;

/** Tekst ispod igre jedne zemlje (na jeziku zahtjeva) */
export function landText(s: SpielInfo, d: Uebersicht | null): string {
  const heute = d?.heute ? `<p><b>${esc(T("start.abfahrt_in", { ort: name(d.heute.stationen[0]) }))}</b> (${esc(datumKurz(d.heute.datum))})</p>` : "";
  const g = d?.gestern;
  const karta = zemlja(s).toLowerCase();
  const veze = [
    g ? `${esc(T("worker.zuletzt_unterwegs"))}: ${link(`${reisenBasis(s)}${g.datum}/`, g.stationen.map(name).join(" → "))}` : link(reisenBasis(s), T("navi.reisen")),
    bahnhofBasen()[karta] ? link(bahnhofBasis(karta), T("worker.bahnhoefe")) : "",
    link(`${s.pfad}?ansicht=regeln`, T("hilfe.so_funktionierts")),
  ].filter(Boolean);
  return `<h2>${esc(T("landseite.frage"))}</h2><p class="leise">${esc(landNaziv(s, uiJetzt()))}</p><p>${esc(T("landseite.text"))}</p>${heute}<p>${esc(T("landseite.mehr"))}</p><ul>${veze.map((v) => `<li>${v}</li>`).join("")}</ul>`;
}

/** Tekst na „/“: o igri i popis svih otvorenih zemalja (svaka na svom jeziku) */
export function startText(): string {
  const zemlje = landSpiele()
    .map((s) => ({ pfad: s.pfad, naziv: landNaziv(s, s.sprache) }))
    .sort((a, b) => a.naziv.localeCompare(b.naziv));
  return `<h2>${esc(T("landseite.frage"))}</h2><p>${esc(T("landseite.text"))}</p><p>${esc(T("landseite.mehr"))}</p><p class="leise">${esc(T("willkommen.zemlja"))}</p><ul>${zemlje.map((z) => `<li>${link(z.pfad, z.naziv)}</li>`).join("")}</ul><p class="leise klein">${rechtLinks()}</p>`; // 109-09: Google za potvrdu naziva traži poveznicu na pravila o privatnosti na naslovnici
}

/** Naziv stranice za Google („WieWeit?“ iznad naslova rezultata) – samo na „/“ */
export const webSeite = (origin: string) =>
  `<script type="application/ld+json">${JSON.stringify({ "@context": "https://schema.org", "@type": "WebSite", name: T("meta.seitenname"), alternateName: T("meta.titel"), url: `${origin}/` }).replace(/</g, "\\u003c")}</script>`;

/** za sitemap: „/“ i sve otvorene zemlje */
export const landUrls = () => ["/", ...landSpiele().map((s) => s.pfad)];
