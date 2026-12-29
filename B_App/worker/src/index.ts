// Wie weit? – Cloudflare Worker (Sprint 04f; odluka Kresimira 19. 11. 2026: varijanta C)
// Statične datoteke igre (web/out) imaju prednost (wrangler.jsonc → assets); ovdje dolaze samo ostali zahtjevi:
//   /de/reisen/                 početna Reisen (reisen_uebersicht); 57-05: isto /hr/reisen/, /gb/reisen/ … za svaku glavnu igru (spiele.pfad)
//   /de/reisen/YYYY-MM-DD/      javna stranica dana (reisen_tag; null → 404: dan ne postoji ili još nije zatvoren)
//   /de/reisen/archiv/          svi zatvoreni dani (reisen_archiv)
//   /de/regio/…                Sprint 60: Regio lige ukinute – 301 na /de/ (Reisen regije → /de/reisen/)
//   /de/reisen/stil.css, fahrt.js, karte-<igra>.svg   statično iz Workera (zajedničko za sve igre)
//   /de/bahnhof/                svih 81 stanica (bahnhof_liste) – Sprint 05c
//   /de/bahnhof/{slug}/         stranica stanice (bahnhof_seite; slug = ID s „-“, nepoznat → 404)
//   /de/bahnhof/…, /hr/kolodvor/…, /gb/station/…   77-07: stranice kolodvora na adresi karte, jezik iz kolačića (sprachpfad.ts); /en/station/… → adresa karte
//   /de/erfolge/, /de/erfolge/<id>/   javna stranica Erfolga (Sprint 37-08; erfolge_oeffentlich – zbirno, bez podataka o igraču)
//   /impressum/, /terms/, /privacy/, /refunds/, /pricing/   pravne stranice iz baze (Sprint 105-01; recht.ts)
//   /cancel/, /withdraw/       otkaz i odustanak bez prijave (Sprint 105-10; vertrag.ts, Edge funkcija „vertrag“)
//   /sitemap.xml, /robots.txt
//   /<karta>/                  78-00i: ljuska igre za aktivnu igru bez statične stranice (nova karta iz admina) – isti index kao /de/
// 78-00i: sadržaj (igre, kolodvori, obrisi, slike, vozila, adrese kolodvora) iz baze – src/inhalt.ts (worker_daten, po verziji); daten.json samo CSS i verzija koda
// Baza: javni ključ (sb_publishable_…), samo funkcije reisen_* (zbirni podaci, pragovi u bazi). Tajni ključ nikad.
// Cache (caches.default, samo HTML bez osobnih podataka): dan koji se još mijenja 30 min, zamrznut dan 1 dan,
// početna 10 min, arhiva i sitemap 1 h, 404 2 min. Okvir „Deine Fahrt“ puni preglednik (fahrt.js).
import daten from "./daten.json"; // 78-00i: samo izgled (cssVars, kopfCss) i verzija objave koda
import { datenAntwort, gesperrteLaender, landZu, verzija, zatvorene } from "./daten"; // 78-00b: sadržaj iz baze bez builda
import { hauptSpiel, hauptSpiele, inhalt, inhaltVorbereiten, karteMitObris, orteJezikLaden, spiele } from "./inhalt"; // 78-00i
import { KLIENT_JS } from "./klient";
import { stil } from "./stil";
import {
  bahnhoefeFuerSitemap,
  istBahnhof,
  karteSvgLiga,
  ligenVon,
  seiteBahnhof,
  seiteBahnhoefe,
  type BahnhofDaten,
  type BahnhofListe,
} from "./bahnhof";
import {
  esc,
  ligen,
  robots,
  seiteArchiv,
  seiteGesperrt,
  seiteNichtGefunden,
  seiteUnbekannt,
  seiteTag,
  seiteUebersicht,
  sitemap,
  type ArchivTag,
  type Liga,
  type TagDaten,
  type Uebersicht,
  type Umgebung,
} from "./seiten";
import { t as T, aktuelleSprache, intlCode, mitUiSprache, texteVorbereiten, uiAusAnfrage, uiAusBrowser, uiAusParam, uiFrancuski } from "./texte";
import { aktuelleIgra, bahnhofPfad, bahnhofBasis, basisKarta, kartaAusPfad, kartaVon, mitIgra, mitKarta, pfadHatKarta, uiFuerBahnhof, uiFuerKarta } from "./sprachpfad";
import { rechtTag, rechtVerzija, rechtZiel, seiteRecht, type RechtDaten } from "./recht"; // 105-01
import { vertragSeite, vertragZiel, type VertragEnv } from "./vertrag"; // 105-10
import { dolazakMelden, izvorDolaska } from "./dolasci";
import { hreflang, istNac, landTag, landText, landTitel, landUrls, startText, webSeite } from "./landseite"; // 109-02 / 109-03
import { erfolgPfad, seiteErfolg, seiteErfolge, type ErfolgeOeff } from "./erfolge";

export interface Env {
  ASSETS: Fetcher;
  SUPABASE_URL: string;
  SUPABASE_PUBLISHABLE_KEY?: string;
  INDEXIEREN?: string;
  CF_ANALYTICS_TOKEN?: string; // Sprint 22: Cloudflare Web Analytics (javni token, nije tajna); prazno = bez brojanja
  // Sprint 37-05: tajna za upis vremenske zone (ista kao public.server_geheimnisse 'zone_worker'); `npx wrangler secret put WIEWEIT_ZONE_GEHEIM`
  WIEWEIT_ZONE_GEHEIM?: string;
  VERTRAG_LIMIT?: VertragEnv["VERTRAG_LIMIT"]; // 105-10: slanja obrasca po IP-u (wrangler.jsonc ratelimits)
}

// Sprint 37-05 (odluka Kresimira 26. 11. 2026): vremenska zona igrača prema IP adresi (Cloudflare, request.cf.timezone).
// Igra šalje POST /api/zone s tokenom igrača; Worker upisuje zonu uz tajnu koju igra ne zna. Bez tajne/zone/tokena – ništa (204).
async function zoneMelden(req: Request, env: Env): Promise<Response> {
  const leer = new Response(null, { status: 204, headers: { "Cache-Control": "no-store" } });
  const auth = req.headers.get("Authorization") ?? "";
  const zone = (req as Request & { cf?: { timezone?: string } }).cf?.timezone;
  if (!env.WIEWEIT_ZONE_GEHEIM || !env.SUPABASE_PUBLISHABLE_KEY || !zone || !/^Bearer [\w.-]+$/.test(auth)) return leer;
  try {
    await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/zeitzone_melden`, {
      method: "POST",
      headers: { apikey: env.SUPABASE_PUBLISHABLE_KEY, Authorization: auth, "Content-Type": "application/json" },
      body: JSON.stringify({ p_zone: zone, p_geheim: env.WIEWEIT_ZONE_GEHEIM }),
    });
  } catch (e) {
    console.error("zone", e);
  }
  return leer;
}

// 57-05: Reisen po glavnoj igri (prefiks = spiele.pfad); kolodvori i Erfolgi ostaju zajednički na /de/
// 87-09: i putanje igara s crticom – zajednička vožnja (/de-zaj/), Interrail (/ir-dach/)
const TAG = /^(\/[a-z]{2}(?:-[a-z0-9]{2,8})?\/)reisen\/(\d{4}-\d{2}-\d{2})(\/?)$/;
const REISEN = /^(\/[a-z]{2}(?:-[a-z0-9]{2,8})?\/)reisen(\/archiv)?(\/?)$/;
const ERFOLG = /^\/de\/erfolge\/([a-z0-9_]{2,40})(\/?)$/; // Sprint 37-08
// 78-00j: slike sadržaja (rub i „geheim“ ostaju datoteke igre – dizajn, ne sadržaj); 82-02: ikone kategorija (bucket kategorien); 90-10: znakovi igara (bucket znakovi)
const BILD = /^\/(erfolge|fahrzeuge|kategorien|znakovi)\/([a-z0-9_-]{1,60})\.webp$/;
// 86-02: krajolici su SVG (samo <path class="k1…ks"> – boje daje igra), ostalo WebP
const KRAJOLIK = /^\/krajolici\/([A-Z]{2}(?:-[a-z_]{1,30})?)\.svg$/;
async function bildAusStorage(env: Env, ctx: ExecutionContext, bucket: string, ime: string, endung: "webp" | "svg" = "webp"): Promise<Response> {
  const kljuc = new Request(`${env.SUPABASE_URL}/storage/v1/object/public/${bucket}/${ime}.${endung}`);
  const cache = caches.default;
  const stari = await cache.match(kljuc);
  if (stari) return stari;
  const r = await fetch(kljuc);
  if (!r.ok) return new Response("not found", { status: 404, headers: { "Cache-Control": "public, max-age=300" } });
  // sat vremena: zamijenjena slika u adminu vidi se najkasnije za sat
  const odgovor = new Response(r.body, {
    headers: { "Content-Type": endung === "svg" ? "image/svg+xml" : "image/webp", "Cache-Control": "public, max-age=3600", "X-Content-Type-Options": "nosniff" },
  });
  ctx.waitUntil(cache.put(kljuc, odgovor.clone()));
  return odgovor;
}
// Sprint 60: stare adrese Reisen bivših Regio liga (/de/regio/<ime>/reisen/[archiv/|JJJJ-MM-TT/]) – 301 na /de/reisen/
const REGIO_REISEN = /^\/de\/regio\/([a-z]+)\/reisen(?:\/(archiv|\d{4}-\d{2}-\d{2}))?(\/?)$/;
// Reisen stranica (sve lige): liga + vrsta (početna, arhiva, dan)
type ReisenZiel = { liga: Liga; art: "start" | "archiv" | "tag"; datum?: string };
const ligaVonPfad = (praefix: string) => ligen().find((l) => l.art === "haupt" && l.pfad === praefix);
function reisenZiel(pfad: string): ReisenZiel | null {
  const r = pfad.match(REISEN);
  const rl = r && r[3] ? ligaVonPfad(r[1]) : undefined;
  if (rl) return { liga: rl, art: r![2] ? "archiv" : "start" };
  const t = pfad.match(TAG);
  const tl = t && t[3] ? ligaVonPfad(t[1]) : undefined;
  if (tl) return { liga: tl, art: "tag", datum: t![2] };
  return null;
}
// Sprint 60: ostale stare adrese bivših Regio liga – 301 na /de/
const REGIO = /^\/de\/regio(\/|$)/;
// 77-07: zadana igra = prva igra (šifra IG001-K-DE-L-de); p_spiel (šifra igre) uvijek ide u bazu
// 78-00i: prva aktivna igra iz baze (redoslijed u adminu)
const mitSpiel = (args: Record<string, unknown>, spiel = spiele()[0]?.id ?? "") => ({ ...args, p_spiel: spiel });
const MIN = 60;
const STUNDE = 60 * MIN;

// Sprint 40c: HTML u Cloudflare cacheu ostaje (max-age u `antwort`), ali preglednik ga svaki put provjerava (no-cache) –
// nakon objave nitko ne gleda staru stranicu iz vlastitog preglednika. CSS/JS/SVG i dalje dugo u pregledniku (?v= u HTML-u).
function fuerBrowser(r: Response): Response {
  const n = new Response(r.body, r);
  n.headers.set("Cache-Control", "no-cache");
  return n;
}
function antwort(body: string, typ: string, sekunden: number, status = 200): Response {
  return new Response(body, {
    status,
    headers: {
      "Content-Type": `${typ}; charset=utf-8`,
      "Cache-Control": `public, max-age=${sekunden}`,
      "X-Content-Type-Options": "nosniff",
    },
  });
}

async function rpc<T>(env: Env, fn: string, args: Record<string, unknown> = {}): Promise<T> {
  if (!env.SUPABASE_PUBLISHABLE_KEY) throw new Error("SUPABASE_PUBLISHABLE_KEY fehlt");
  const r = await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/${fn}`, {
    method: "POST",
    headers: { apikey: env.SUPABASE_PUBLISHABLE_KEY, "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify(args),
  });
  if (!r.ok) throw new Error(`${fn}: ${r.status} ${(await r.text()).slice(0, 200)}`);
  return (await r.json()) as T;
}

// 109-03 (28. 12. 2026): kolodvori i dani svih igara jednim upitom. Prije je išao upit po igri (92 igre), a Cloudflare na besplatnom planu
// dopušta 50 po zahtjevu – ostali su tiho bili prazni. Zato: NIKAD upit po igri u petlji. Greška se ne skriva (stranica 503, ne ide u cache).
type AlleIgre = Record<string, BahnhofListe & { tage: string[] }>;
const alleIgre = (env: Env, datum?: string) => rpc<AlleIgre>(env, "reisen_alle_igre", datum ? { p_datum: datum } : {});

async function seite(req: Request, env: Env, u: Umgebung, pfad: string, liga: string | null): Promise<Response> {
  if (pfad === "/robots.txt") return antwort(robots(u), "text/plain", STUNDE);
  if (pfad === "/sitemap.xml") {
    const [listen, erf, recht] = await Promise.all([
      alleIgre(env),
      rpc<ErfolgeOeff>(env, "erfolge_oeffentlich").catch(() => null),
      rpc<Record<string, unknown>>(env, "recht_aktuell").catch(() => ({})), // 105-01: samo objavljene
    ]);
    const erfolgUrls = erf ? ["/de/erfolge/", ...erf.familien.map((f) => erfolgPfad(f.id))] : [];
    return antwort(sitemap(u, landUrls(), ligen().map((liga) => ({ liga, tage: listen[liga.id]?.tage ?? [] })), bahnhoefeFuerSitemap(listen), [...erfolgUrls, ...Object.keys(recht).map((s) => `/${s}/`)]), "application/xml", STUNDE);
  }
  const rz = rechtZiel(pfad);
  if (rz) {
    // 105-06: ?verzija=N – najavljena ili ranija verzija (obavijest u igri); inače ona koja vrijedi
    const nr = rechtVerzija(new URL(req.url));
    const d = nr
      ? await rpc<RechtDaten | null>(env, "recht_seite_verzija", { p_stranica: rz.seite, p_verzija: nr, p_sprache: aktuelleSprache() })
      : await rpc<RechtDaten | null>(env, "recht_seite", { p_stranica: rz.seite, p_sprache: aktuelleSprache() });
    return antwort(seiteRecht(u, rz.seite, d, nr), "text/html", d ? STUNDE : 2 * MIN, d ? 200 : 404);
  }
  // 77-07: popis i stranice kolodvora na adresi karte (/de/bahnhof/, /hr/kolodvor/, /gb/station/)
  const b = pfad.match(bahnhofPfad());
  if (b && !b[2]) return antwort(seiteBahnhoefe(u, await alleIgre(env), liga), "text/html", STUNDE);
  // Sprint 37-08: javna stranica Erfolga (zbirni podaci; udio igrača se mijenja polako – 1 h)
  // 44-09: tekstovi Erfolga na jeziku stranice (jezik sučelja iz kolačića, inače jezik igre)
  if (pfad === "/de/erfolge/") return antwort(seiteErfolge(u, await rpc<ErfolgeOeff>(env, "erfolge_oeffentlich", { p_sprache: aktuelleSprache() })), "text/html", STUNDE);
  const ef = pfad.match(ERFOLG);
  if (ef) {
    const f = (await rpc<ErfolgeOeff>(env, "erfolge_oeffentlich", { p_sprache: aktuelleSprache() })).familien.find((x) => x.id === ef[1]);
    if (!f) return antwort(seiteNichtGefunden(u, pfad, T("eseite.fehlt")), "text/html", 10 * MIN, 404);
    return antwort(seiteErfolg(u, f), "text/html", STUNDE);
  }
  if (b) {
    const id = b[2].replace(/-/g, "_");
    if (!istBahnhof(id)) return antwort(seiteNichtGefunden(u, pfad, T("worker.bahnhof_fehlt")), "text/html", STUNDE, 404);
    // jedna stranica po mjestu: podaci iz svake lige u kojoj je mjesto (jedan poziv po igri); 16. 12.: s ?igra= samo otvorena igra
    const sve = ligenVon(id);
    const ligen = sve.some((s) => s.id === aktuelleIgra()) ? sve.filter((s) => s.id === aktuelleIgra()) : sve;
    const r = await Promise.all(ligen.map((s) => rpc<BahnhofDaten | null>(env, "bahnhof_seite", mitSpiel({ p_id: id }, s.id)).catch(() => null)));
    const proLiga = Object.fromEntries(ligen.map((s, i) => [s.id, r[i]]));
    if (!r.some(Boolean)) return antwort(seiteNichtGefunden(u, pfad, T("worker.bahnhof_fehlt")), "text/html", 2 * MIN, 404);
    return antwort(seiteBahnhof(u, id, proLiga), "text/html", STUNDE);
  }
  const z = reisenZiel(pfad);
  if (z?.art === "start") {
    const d = await rpc<Uebersicht>(env, "reisen_uebersicht", mitSpiel({}, z.liga.id));
    return antwort(seiteUebersicht(u, d, z.liga), "text/html", 10 * MIN);
  }
  if (z?.art === "archiv") return antwort(seiteArchiv(u, await rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({}, z.liga.id)), z.liga), "text/html", STUNDE);
  if (z?.art === "tag" && z.datum) {
    // R6: isti dan u ostalim ligama – jedan upit za sve (109-03)
    const andere = ligen().filter((l) => l.id !== z.liga.id);
    const [t, taj] = await Promise.all([
      rpc<TagDaten | null>(env, "reisen_tag", mitSpiel({ p_datum: z.datum, p_sprache: aktuelleSprache() }, z.liga.id)), // 65-06: pitanja na jeziku stranice
      alleIgre(env, z.datum).catch(() => ({}) as AlleIgre),
    ]);
    if (!t) return antwort(seiteNichtGefunden(u, pfad, T("worker.tag_kommt")), "text/html", 2 * MIN, 404);
    const amSelbenTag = andere.filter((l) => l.id in taj);
    return antwort(seiteTag(u, t, z.liga, amSelbenTag), "text/html", t.endgueltig ? 24 * STUNDE : 30 * MIN);
  }
  return antwort(seiteNichtGefunden(u, pfad, T("worker.seite_fehlt")), "text/html", 2 * MIN, 404);
}

// ---------- 44-04 (odluke Kresimira 28. 11. 2026, O1/O5): ulaz u igru ----------
// Glavne igre su na putanji jezika (/de/ …). „/“ i poddomene-ulazi dolaze ovamo prije statičnih datoteka (wrangler.jsonc run_worker_first).
// 78-00i: domena i igre iz baze (inhalt.ts) – funkcije, ne konstante
const domain = () => inhalt().domain;
const NIE_UMLEITEN = new Set(["test", "admin", "auth", "mail", "www"]);
/** <einstieg>.wieweit.com (npr. kakodaleko.wieweit.com) → putanja igre; samo igre koje postoje (O5), ostalo se ne dira. */
function einstieg(host: string): string | null {
  const d = domain();
  if (!host.endsWith(`.${d}`)) return null;
  const sub = host.slice(0, -d.length - 1);
  if (sub.includes(".") || NIE_UMLEITEN.has(sub)) return null;
  return hauptSpiele().find((s) => s.einstieg === sub)?.pfad ?? null;
}
/** „/“ → zapamćena igra (kolačić wieweit_start, postavlja igra). 106-05 (P3): bez nje null – ljuska igre na „/“ najprije nudi izbor zemlje. */
function startPfad(req: Request): string | null {
  const m = /(?:^|;\s*)wieweit_start=([a-z-]+)/.exec(req.headers.get("Cookie") ?? "");
  const gemerkt = m ? hauptSpiele().find((s) => s.pfad === `/${m[1]}/`) : undefined;
  return gemerkt?.pfad ?? null;
}
/** 106-05: ljuska igre na „/“ – naslov i opis na jeziku poveznice, kolačića ili preglednika; ovisi o kolačiću, ne pamti se */
async function ulazSeite(req: Request, env: Env, url: URL, keks: string): Promise<Response> {
  const r = await env.ASSETS.fetch(new Request(`${url.origin}/de/`, { method: "GET" }));
  const jezik = uiAusParam(url) || (/^[a-z]{2,3}-[A-Z]{2}$/.test(keks) ? keks : "") || (ausQuebec(req) ? uiFrancuski() : uiAusBrowser(req)) || "en-GB";
  await texteVorbereiten(env, jezik).catch(() => {});
  const n = mitUiSprache(jezik, () => ljuskaSeite(r, umgebung(env, url), jezik, { pfad: "/", titel: landTitel(), text: startText(), kopf: hreflang(url.origin) + webSeite(url.origin), index: true }));
  n.headers.set("Cache-Control", "no-store");
  n.headers.set("Vary", "Cookie, Accept-Language");
  return n;
}
// 105-12: zemlja i pokrajina po IP adresi (Cloudflare); lokalno ih nema
const ort = (req: Request) => (req as Request & { cf?: { country?: string; regionCode?: string } }).cf ?? {};
const ausQuebec = (req: Request) => ort(req).country === "CA" && ort(req).regionCode === "QC";
/** U zatvorenoj zemlji ostaje: pravne stranice, otkaz i odustanak, robots.txt, izgled tih stranica i podaci (D7: zatvara se stranica igre, ne API). */
const immerOffen = (pfad: string) =>
  !!rechtZiel(pfad) || !!vertragZiel(pfad) || pfad === "/robots.txt" || pfad === "/api/zone" || pfad.startsWith("/daten/") || /^\/de\/reisen\/[\w-]+\.(css|js|svg)$/.test(pfad);
const umleiten = (ziel: string) =>
  new Response(null, { status: 302, headers: { Location: ziel, "Cache-Control": "no-store", Vary: "Cookie, Accept-Language" } });

export default {
  fetch: async (req: Request, env: Env, ctx: ExecutionContext): Promise<Response> => mitSchutz(req, await bearbeiten(req, env, ctx)),
} satisfies ExportedHandler<Env>;

// 109-11 (29. 12. 2026): sigurnosna zaglavlja. Namjerno bez popisa dopuštenih skripti (Paddle, Turnstile, Google, Apple, skripte Nexta u HTML-u):
// samo ono što ne može pokvariti plaćanje ni prijavu. Zaglavlje koje stranica već ima (vertrag.ts) ostaje.
const SCHUTZ: [string, string][] = [
  ["Content-Security-Policy", "frame-ancestors 'self'; base-uri 'self'; object-src 'none'"],
  ["X-Frame-Options", "SAMEORIGIN"],
  ["X-Content-Type-Options", "nosniff"],
  ["Referrer-Policy", "strict-origin-when-cross-origin"],
  ["Permissions-Policy", "camera=(), microphone=(), geolocation=()"],
];
function mitSchutz(req: Request, r: Response): Response {
  const url = new URL(req.url);
  const html = (r.headers.get("Content-Type") ?? "").startsWith("text/html");
  const https = url.protocol === "https:" && url.hostname.endsWith(JAVNA_DOMENA);
  if (!html && !https) return r;
  const neu = new Response(r.body, r);
  if (https) neu.headers.set("Strict-Transport-Security", "max-age=31536000");
  if (html) for (const [k, v] of SCHUTZ) if (!neu.headers.has(k)) neu.headers.set(k, v);
  return neu;
}

/** 109-11: opis aplikacije (početni zaslon) na jeziku igrača; id = dosadašnji start_url, pa instalirana aplikacija ostaje ista */
const MANIFEST = /^\/manifest\/([a-z]{2}-[A-Z]{2})\.webmanifest$/;
const manifestAntwort = (jezik: string) =>
  new Response(
    JSON.stringify({
      id: "/", name: "WieWeit? – Quiz", short_name: "WieWeit?", description: T("meta.og_beschreibung"), lang: intlCode(jezik),
      start_url: "/", scope: "/", display: "standalone", background_color: "#F5F6F3", theme_color: "#1C6E8C",
      icons: ["any", "maskable"].flatMap((purpose) =>
        [192, 512].map((n) => ({ src: `/icon-${n}${purpose === "any" ? "" : "-maskable"}.png`, sizes: `${n}x${n}`, type: "image/png", purpose }))
      ),
    }),
    { headers: { "Content-Type": "application/manifest+json; charset=utf-8", "Cache-Control": "public, max-age=86400", "X-Content-Type-Options": "nosniff" } }
  );

// 44-01: jezik sučelja iz kolačića vrijedi za cijeli zahtjev (i nakon await)
// 77-07 (O3): adresa nosi kartu (sprachpfad.ts); stranica kolodvora na jeziku sučelja posjetitelja, bez kolačića na jeziku karte
async function bearbeiten(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(req.url);
    const pfad = url.pathname;
    // 109-04: jedna adresa igre – www vodi na wieweit.com (put i upit ostaju; 308 čuva POST obrazaca)
    if (url.hostname === `www.${JAVNA_DOMENA}`) return Response.redirect(`https://${JAVNA_DOMENA}${pfad}${url.search}`, req.method === "GET" || req.method === "HEAD" ? 301 : 308);
    // Sprint 100-03: slike iz Storagea ne trebaju ni tekstove ni sadržaj – odmah (prije čekale worker_daten, 2–3,4 s)
    if (req.method === "GET" || req.method === "HEAD") {
      const bild = pfad.match(BILD);
      if (bild) return bildAusStorage(env, ctx, bild[1], bild[2]);
      const krajolik = pfad.match(KRAJOLIK);
      if (krajolik) return bildAusStorage(env, ctx, "krajolici", krajolik[1], "svg");
    }
    // 78-00i: sadržaj iz baze (po verziji) – posrednik /daten/* i /api/zone ga ne trebaju
    const mf = pfad.match(MANIFEST);
    const ohneInhalt = !!mf || pfad.startsWith("/daten/") || pfad === "/api/zone" || pfad === "/robots.txt"; // 100-03: i robots.txt
    const [zu] = await Promise.all([
      immerOffen(pfad) ? false : gesperrteLaender(env).then((l) => l.includes(ort(req).country ?? "")), // 109-01: popis treba i bez zemlje posjetitelja
      texteVorbereiten(env).catch(() => {}), // 78-00d: popis jezika i tekstovi iz baze (po verziji)
      ohneInhalt ? null : inhaltVorbereiten(env, url.origin, ctx).catch((e) => console.error("inhalt", e)),
    ]);
    if (mf && req.method === "GET") {
      const u = new URL("/", url);
      u.searchParams.set("sprache", mf[1]);
      const jezik = uiAusParam(u) || "en-GB"; // nepoznat jezik → engleski
      await texteVorbereiten(env, jezik).catch(() => {});
      return mitUiSprache(jezik, () => manifestAntwort(jezik));
    }
    const keks = uiAusAnfrage(req);
    if (zu) {
      const jezik = keks || uiAusBrowser(req) || (ort(req).country === "BR" ? "pt-BR" : "en-GB");
      await texteVorbereiten(env, jezik).catch(() => {});
      return mitUiSprache(jezik, () => new Response(req.method === "HEAD" ? null : seiteGesperrt(umgebung(env, url)), { status: 451, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" } }));
    }
    // 109-01 (O7): igra zatvorene zemlje (/gb/, /gb/reisen/ …) nije dostupna nikome; njezini kolodvori ostaju (KO i IR igre voze kroz njih)
    if (!immerOffen(pfad) && spiele().some((s) => landZu(s) && `${pfad}/`.startsWith(s.pfad)) && !bahnhofPfad().test(pfad)) {
      const jezik = keks || uiAusBrowser(req) || "en-GB";
      await texteVorbereiten(env, jezik).catch(() => {});
      return mitUiSprache(jezik, () => new Response(req.method === "HEAD" ? null : seiteGesperrt(umgebung(env, url), true), { status: 451, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" } }));
    }
    const karta = kartaAusPfad(pfad);
    // 84-03: stranice karte (Reisen, kolodvori, ljuska igre) samo na jezicima te zemlje; ostale (impressum …) po kolačiću
    // 16. 12. 2026: kolodvor prvi – /de/bahnhof/… počinje kartom pa je padao u „samo jezici karte“ (hr-HR igrač dobivao njemački);
    // stranica kolodvora je na jeziku posjetitelja (77-07 O3: karta HR, sučelje en – može)
    // 105-01: pravne stranice – izbor na stranici, kolačić, jezik preglednika, inače engleski
    // 105-12: Québec – pravna stranica najprije na francuskom, drugi jezik tek izborom na samoj stranici (?wahl=1)
    const rechtUi = () => {
      const wunsch = uiAusParam(url) || keks;
      if (ausQuebec(req) && !(rechtZiel(pfad) && url.searchParams.get("wahl") === "1" && uiAusParam(url)) && (rechtZiel(pfad) || !wunsch)) return wunsch.startsWith("fr-") ? wunsch : uiFrancuski();
      return wunsch || uiAusBrowser(req) || "en-GB";
    };
    const ui = rechtZiel(pfad) || vertragZiel(pfad) ? rechtUi() : bahnhofPfad().test(pfad) ? uiFuerBahnhof(karta, keks) : pfadHatKarta(pfad) ? uiFuerKarta(karta, keks) : keks;
    await texteVorbereiten(env, ui).catch(() => {});
    // 16. 12. 2026: otvorena igra iz poveznice igre (?igra=) – samo poznata igra
    const igraParam = url.searchParams.get("igra") ?? "";
    const igra = igraParam && spiele().some((s) => s.id === igraParam) ? igraParam : "";
    const antw = await mitUiSprache(ui, () => mitKarta(karta, () => mitIgra(igra, () => anfrage(req, env, ctx, ui, keks))));
    // 109-10: dolazak po izvoru, samo dnevni zbroj (dolasci.ts); nakon odgovora, igrač ne čeka
    const izvor = url.hostname === JAVNA_DOMENA && antw.status === 200 && (antw.headers.get("Content-Type") ?? "").startsWith("text/html") ? izvorDolaska(req, url) : null;
    // kolodvori svih zemalja su na /de/bahnhof/ – broje se pod „ostalo“, ne kao Njemačka
    const stranica = izvor && !bahnhofPfad().test(pfad) ? hauptSpiele().find((s) => `${pfad}/`.startsWith(s.pfad))?.pfad : "";
    if (izvor) ctx.waitUntil(dolazakMelden(env, izvor, (stranica ?? "").replaceAll("/", "")));
    return antw;
}

// 23. 12. 2026 (Kresimir: „natpis mora biti na jeziku na kojem je igra pošiljatelja“): pregled poveznice (WhatsApp …) radi telefon
// pošiljatelja – naslov i opis ljuske igre na jeziku iz poveznice; slika ostaje /og.png, igra se primatelju otvara na njegovu jeziku.
// Sprint 101-02: i svaka ljuska igre (lang, opis, og:) na jeziku igrača – ljuska je iz builda na njemačkom. 23. 12. 2026: <title> i
// „Lädt …“ se NE diraju – React pri pokretanju uspoređuje tekst s buildom (razlika = greška #418, igra pada); naslov postavlja igra sama
// Sprint 109-02 (28. 12. 2026): i naslov, glavna adresa, oznake jezika i tekst ispod igre (landseite.ts). <title> React 19 pri pokretanju ne
// uspoređuje nego preuzima (hydrateHoistable), a sadržaj #landseite ne gleda (dangerouslySetInnerHTML); „Lädt …“ se i dalje NE dira.
// Poziva se unutar mitUiSprache(jezik); slika pregleda uvijek s domene poveznice (24. 12. 2026: wieweit.com prije otvaranja ne postoji).
type Ljuska = { pfad: string; titel: string; text: string; kopf: string; index: boolean };
function ljuskaSeite(r: Response, u: Umgebung, jezik: string, s: Ljuska): Response {
  const { titel, text, kopf } = s;
  const [opis, opisDug] = [T("meta.og_beschreibung"), T("meta.beschreibung")];
  const adresa = u.origin + s.pfad;
  const sadrzaj = (v: string) => ({ element: (e: Element) => void e.setAttribute("content", v) });
  const h = new Headers(r.headers);
  h.delete("ETag");
  return new HTMLRewriter()
    .on("html", { element: (e) => void e.setAttribute("lang", intlCode(jezik)) })
    // 29. 12. 2026: robots i description piše samo Worker – iz builda (layout.tsx) React bi ih pri pokretanju dodao još jednom
    .on('meta[name="robots"], meta[name="description"]', { element: (e) => void e.remove() })
    .on("head", {
      element: (e) =>
        void e.append(
          `<link rel="manifest" href="/manifest/${jezik}.webmanifest"><meta name="robots" content="${u.indexieren && s.index ? "index, follow" : "noindex, nofollow"}"><meta name="description" content="${esc(opisDug)}"><link rel="canonical" href="${esc(adresa)}"><meta property="og:url" content="${esc(adresa)}">${kopf}`,
          { html: true }
        ),
    })
    .on("head > title", { element: (e) => void e.setInnerContent(titel) })
    .on("section#landseite", {
      element: (e) => {
        e.setAttribute("data-pfad", s.pfad);
        e.setInnerContent(text, { html: true });
      },
    })
    .on('meta[property="og:image"]', sadrzaj(`${u.origin}/og.png`))
    .on('meta[name="twitter:image"]', sadrzaj(`${u.origin}/og.png`))
    .on('meta[property="og:title"]', sadrzaj(titel))
    .on('meta[name="twitter:title"]', sadrzaj(titel))
    .on('meta[property="og:description"]', sadrzaj(opis))
    .on('meta[name="twitter:description"]', sadrzaj(opis))
    .on('meta[property="og:locale"]', sadrzaj(jezik.replace("-", "_")))
    .transform(new Response(r.body, { status: r.ok ? 200 : r.status, headers: h }));
}

// 109-04 (O3/O6, Krešimir 28. 12. 2026): tražilice samo na javnoj domeni – test.wieweit.com ostaje skriven i kad je INDEXIEREN "1". Domena je
// ovdje, ne iz baze: robots.txt se daje i bez učitanog sadržaja.
const JAVNA_DOMENA = "wieweit.com";
const umgebung = (env: Env, url: URL): Umgebung => ({
  origin: url.origin,
  supabaseUrl: env.SUPABASE_URL,
  publishableKey: env.SUPABASE_PUBLISHABLE_KEY ?? "",
  indexieren: env.INDEXIEREN === "1" && url.hostname === JAVNA_DOMENA,
  analyticsToken: env.CF_ANALYTICS_TOKEN ?? "",
});

async function anfrage(req: Request, env: Env, ctx: ExecutionContext, ui: string, keks: string): Promise<Response> {
    const url = new URL(req.url);
    const pfad = url.pathname;
    if (pfad === "/api/zone" && req.method === "POST") return zoneMelden(req, env); // Sprint 37-05
    // 105-10: obrasci otkaza i odustanka – prije cachea, i POST
    const vz = vertragZiel(pfad);
    if (vz && (req.method === "GET" || req.method === "HEAD" || req.method === "POST")) {
      if (vz.kanon !== pfad && req.method !== "POST") return Response.redirect(`${url.origin}${vz.kanon}${url.search}`, 301);
      return vertragSeite(req, env, umgebung(env, url), vz.art);
    }
    if (req.method !== "GET" && req.method !== "HEAD") return env.ASSETS.fetch(req);
    // 78-00j: ikone Erfolga i slike vozila iz Storagea (bucketi erfolge / fahrzeuge, upis u adminu) – ista adresa kao dosadašnje datoteke igre
    const bild = pfad.match(BILD);
    if (bild) return bildAusStorage(env, ctx, bild[1], bild[2]);
    const krajolik = pfad.match(KRAJOLIK);
    if (krajolik) return bildAusStorage(env, ctx, "krajolici", krajolik[1], "svg");
    // 44-04: poddomena-ulaz → glavna domena i putanja igre; „/“ → igra jezika (upit ostaje: ?duell=, ?einladung=, ?ansicht=, prijava)
    const ulaz = einstieg(url.hostname);
    if (ulaz) return umleiten(`https://${domain()}${ulaz}${url.search}`);
    if (pfad === "/") {
      const start = startPfad(req);
      return start ? umleiten(`${url.origin}${start}${url.search}`) : ulazSeite(req, env, url, keks);
    }

    // kanonski oblik s kosom crtom na kraju (kao igra: trailingSlash)
    const rs = pfad.match(REISEN);
    if ((rs && !rs[3] && ligaVonPfad(rs[1])) || pfad === "/de/erfolge") return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const rz = rechtZiel(pfad); // 105-01: kosa crta na kraju, stara /datenschutz/ → /privacy/
    if (rz && rz.kanon !== pfad) return Response.redirect(`${url.origin}${rz.kanon}${url.search}`, 301);
    // stanica (77-07): adresa karte kolodvora (stara /en/station/… i kolodvor na tuđoj karti → adresa njegove karte);
    // kanonski slug (mala slova, „-“, kosa crta na kraju)
    const bh = pfad.match(bahnhofPfad());
    if (bh) {
      const basis = `/${bh[1]}/`;
      const kanon = bh[2] ? `${bh[2].toLowerCase().replace(/_/g, "-")}/` : "";
      const ziel = bh[2] ? bahnhofBasis(kartaVon(kanon.slice(0, -1).replace(/-/g, "_"))) : (basisKarta(basis) ? basis : bahnhofBasis());
      if (ziel !== basis || (bh[2] ? kanon !== `${bh[2]}/` || !bh[3] : !pfad.endsWith("/")))
        return Response.redirect(`${url.origin}${ziel}${kanon}${url.search}`, 301);
    }
    const ef = pfad.match(ERFOLG);
    if (ef && !ef[2]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const tag = pfad.match(TAG);
    if (tag && !tag[3] && ligaVonPfad(tag[1])) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    // Sprint 60 (odluka Kresimira 4. 12. 2026): Regio lige ukinute – stare adrese vode na glavnu igru
    const rr = pfad.match(REGIO_REISEN);
    if (rr) return Response.redirect(`${url.origin}/de/reisen/${rr[2] ? `${rr[2]}/` : ""}`, 301);
    if (REGIO.test(pfad)) return Response.redirect(`${url.origin}/de/`, 301);

    // 78-00b: sadržaj iz baze bez builda (/daten/verzija.json, posrednik /daten/* – src/daten.ts)
    if (pfad.startsWith("/daten/")) {
      const d = await datenAntwort(req, env, ctx, pfad).catch((e) => {
        console.error("daten", pfad, e);
        return new Response(JSON.stringify({ fehler: "daten" }), { status: 503, headers: { "Content-Type": "application/json" } });
      });
      if (d) return d;
    }

    // statično iz Workera
    if (pfad === "/de/reisen/stil.css") return antwort(stil(daten.cssVars, (daten as { kopfCss?: string }).kopfCss ?? ""), "text/css", 24 * STUNDE);
    if (pfad === "/de/reisen/fahrt.js") return antwort(KLIENT_JS, "text/javascript", STUNDE);
    // 78-00i: osnovna karta zadane igre (obris iz baze); ?v= verzija sadržaja u adresi slike (bahnhof.ts, seiten.ts)
    const hauptSvg = pfad === "/de/reisen/karte-de.svg" ? karteSvgLiga(await karteMitObris(env, url.origin, hauptSpiel()?.id ?? "")) : null;
    if (hauptSvg) return antwort(hauptSvg, "image/svg+xml", 7 * 24 * STUNDE);
    // 57-05: osnovna karta ostalih igara (karte-hr.svg, karte-gb.svg …) – na stranicama kolodvora i Reisen
    const ks = pfad.match(/^\/de\/reisen\/karte-([A-Za-z0-9_-]{2,30})\.svg$/); // 77-07: šifra igre (IG001-K-DE-L-de)
    const ksSvg = ks ? karteSvgLiga(await karteMitObris(env, url.origin, ks[1])) : null;
    if (ksSvg) return antwort(ksSvg, "image/svg+xml", 7 * 24 * STUNDE);

    // 78-00i: ljuska igre za aktivnu igru – igra sama čita kartu iz adrese. Sprint 101-01 (23. 12. 2026): jedna ljuska iz builda (/de/) za
    // SVE karte, i /de/ dolazi ovamo (wrangler run_worker_first); bez učitanog sadržaja ljuska se ipak daje (nikad 404 za igru).
    // 101-02: jezik ljuske – podijeljena poveznica (?sprache=, jezik pošiljatelja) → kolačić igrača → jezik igre karte
    const ljuska = hauptSpiele().find((s) => pfad === s.pfad || `${pfad}/` === s.pfad);
    if (ljuska || (!hauptSpiele().length && /^\/[a-z]{2}(?:-[a-z0-9-]+)?\/$/.test(pfad))) {
      if (ljuska && pfad !== ljuska.pfad) return Response.redirect(`${url.origin}${ljuska.pfad}${url.search}`, 301);
      const jezik = uiAusParam(url) || (/^[a-z]{2,3}-[A-Z]{2}$/.test(keks) ? keks : "") || ljuska?.sprache || "de-DE"; // bez pseudo-jezika xx
      const nac = ljuska && istNac(ljuska) ? ljuska : undefined;
      const [r, dan] = await Promise.all([
        env.ASSETS.fetch(new Request(`${url.origin}/de/`, { method: "GET" })),
        nac ? landTag(env, ctx, url.origin, nac) : null,
        texteVorbereiten(env, jezik).catch(() => {}),
      ]);
      return mitUiSprache(jezik, () =>
        ljuskaSeite(r, umgebung(env, url), jezik, { pfad: ljuska?.pfad ?? pfad, titel: landTitel(nac), text: nac ? landText(nac, dan) : "", kopf: nac ? hreflang(url.origin) : "", index: !!nac })
      );
    }

    const istSeite = !!rz || hauptSpiele().some((s) => pfad.startsWith(`${s.pfad}reisen/`)) || pfad.startsWith("/de/reisen/") || bahnhofPfad().test(pfad) || pfad.startsWith("/de/erfolge/") || pfad === "/sitemap.xml" || pfad === "/robots.txt";
    if (!istSeite) {
      // nije datoteka igre (inače bi je assets već poslao). 109-08 (B1): stranica na jeziku posjetitelja s povratkom u igru (prije Nextova
      // crna engleska); nestala skripta, slika i sl. samo kratki tekst
      const kopf = { "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" };
      if (!(req.headers.get("Accept") ?? "").includes("text/html")) return new Response("not found", { status: 404, headers: { ...kopf, "Content-Type": "text/plain; charset=utf-8" } });
      const jezik = ui || uiAusBrowser(req) || "en-GB";
      await texteVorbereiten(env, jezik).catch(() => {});
      return mitUiSprache(jezik, () => new Response(req.method === "HEAD" ? null : seiteUnbekannt(umgebung(env, url)), { status: 404, headers: { ...kopf, "Content-Type": "text/html; charset=utf-8" } }));
    }

    const u = umgebung(env, url);
    // Sprint 16: filtar popisa kolodvora po ligi (?liga=<id>) – samo poznate lige, dio ključa cachea
    const ligaParam = url.searchParams.get("liga");
    const liga = basisKarta(pfad) && ligaParam && spiele().some((s) => s.id === ligaParam) ? ligaParam : null;
    const cache = caches.default;
    // Sprint 40c: verzija objave u ključu – svaki deploy počinje s praznim cacheom
    // 44-01: drugi jezik sučelja (kolačić) = druga stranica u cacheu
    // 78-00i: i verzija sadržaja (karte.igre.regeln + tekstovi + Erfolgi) – promjena u adminu ne ostaje iza starog cachea
    const iv = `${inhalt().v}.${await verzija(env, "texte").catch(() => 0)}.${await verzija(env, "erfolge").catch(() => 0)}.${zatvorene().join("-")}`; // 109-01: i popis zatvorenih zemalja
    const rv = rz ? `&recht=${await verzija(env, "recht").catch(() => 0)}.${rechtTag()}.${rechtVerzija(url)}` : ""; // 105-01: nova verzija teksta ili novi dan
    const kljuc = new Request(`${url.origin}${pfad}?v=${daten.version}&i=${iv}${rv}${liga ? `&liga=${liga}` : ""}${ui ? `&ui=${encodeURIComponent(ui)}` : ""}${aktuelleIgra() ? `&igra=${encodeURIComponent(aktuelleIgra())}` : ""}`, { method: "GET" });
    const pogodak = await cache.match(kljuc);
    if (pogodak) return fuerBrowser(pogodak);
    try {
      if (!rz && pfad !== "/sitemap.xml") await orteJezikLaden(env, url.origin, aktuelleSprache()); // 109: nazivi kolodvora samo za jezik ove stranice
      const r = await seite(req, env, u, pfad, liga);
      if (inhalt().v) ctx.waitUntil(cache.put(kljuc, r.clone())); // 78-00i: bez učitanog sadržaja (baza nije odgovorila) – ne pamti
      return fuerBrowser(r);
    } catch (e) {
      console.error("reisen", pfad, e);
      return new Response(T("worker.nicht_erreichbar"), {
        status: 503,
        headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store", "Retry-After": "60" },
      });
    }
}
