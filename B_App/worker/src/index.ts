// Wie weit? – Cloudflare Worker (Sprint 04f; odluka Kresimira 19. 11. 2026: varijanta C)
// Statične datoteke igre (web/out) imaju prednost (wrangler.jsonc → assets); ovdje dolaze samo ostali zahtjevi:
//   /de/reisen/                 početna Reisen (reisen_uebersicht); 57-05: isto /hr/reisen/, /gb/reisen/ … za svaku glavnu igru (spiele.pfad)
//   /de/reisen/YYYY-MM-DD/      javna stranica dana (reisen_tag; null → 404: dan ne postoji ili još nije zatvoren)
//   /de/reisen/archiv/          svi zatvoreni dani (reisen_archiv)
//   /de/regio/…                Sprint 60: Regio lige ukinute – 301 na /de/ (Reisen regije → /de/reisen/)
//   /de/reisen/stil.css, fahrt.js, karte-<igra>.svg   statično iz Workera (zajedničko za sve igre)
//   /de/bahnhof/                svih 81 stanica (bahnhof_liste) – Sprint 05c
//   /de/bahnhof/{slug}/         stranica stanice (bahnhof_seite; slug = ID s „-“, nepoznat → 404)
//   /hr/kolodvor/…, /en/station/…   57-08: iste stranice na hrvatskom i engleskom (sprachpfad.ts)
//   /de/erfolge/, /de/erfolge/<id>/   javna stranica Erfolga (Sprint 37-08; erfolge_oeffentlich – zbirno, bez podataka o igraču)
//   /sitemap.xml, /robots.txt
// Baza: javni ključ (sb_publishable_…), samo funkcije reisen_* (zbirni podaci, pragovi u bazi). Tajni ključ nikad.
// Cache (caches.default, samo HTML bez osobnih podataka): dan koji se još mijenja 30 min, zamrznut dan 1 dan,
// početna 10 min, arhiva i sitemap 1 h, 404 2 min. Okvir „Deine Fahrt“ puni preglednik (fahrt.js).
import daten from "./daten.json";
import "./orteSprache"; // 64-03d: nazivi i tekstovi kolodvora na jeziku zahtjeva
import { KLIENT_JS } from "./klient";
import { stil } from "./stil";
import {
  SPIELE,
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
  LIGEN,
  karteSvg,
  robots,
  seiteArchiv,
  seiteNichtGefunden,
  seiteTag,
  seiteUebersicht,
  sitemap,
  type ArchivTag,
  type Liga,
  type TagDaten,
  type Uebersicht,
  type Umgebung,
} from "./seiten";
import { t as T, aktuelleSprache, mitUiSprache, uiAusAnfrage } from "./texte";
import { BAHNHOF_BASIS, BAHNHOF_PFAD, bahnhofUmleitung, basisSprache, uiFuerBahnhof } from "./sprachpfad";
import { erfolgPfad, seiteErfolg, seiteErfolge, type ErfolgeOeff } from "./erfolge";

export interface Env {
  ASSETS: Fetcher;
  SUPABASE_URL: string;
  SUPABASE_PUBLISHABLE_KEY?: string;
  INDEXIEREN?: string;
  CF_ANALYTICS_TOKEN?: string; // Sprint 22: Cloudflare Web Analytics (javni token, nije tajna); prazno = bez brojanja
  // Sprint 37-05: tajna za upis vremenske zone (ista kao public.server_geheimnisse 'zone_worker'); `npx wrangler secret put WIEWEIT_ZONE_GEHEIM`
  WIEWEIT_ZONE_GEHEIM?: string;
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
const TAG = /^(\/[a-z]{2}\/)reisen\/(\d{4}-\d{2}-\d{2})(\/?)$/;
const REISEN = /^(\/[a-z]{2}\/)reisen(\/archiv)?(\/?)$/;
const ERFOLG = /^\/de\/erfolge\/([a-z0-9_]{2,40})(\/?)$/; // Sprint 37-08
// Sprint 60: stare adrese Reisen bivših Regio liga (/de/regio/<ime>/reisen/[archiv/|JJJJ-MM-TT/]) – 301 na /de/reisen/
const REGIO_REISEN = /^\/de\/regio\/([a-z]+)\/reisen(?:\/(archiv|\d{4}-\d{2}-\d{2}))?(\/?)$/;
// Reisen stranica (sve lige): liga + vrsta (početna, arhiva, dan)
type ReisenZiel = { liga: Liga; art: "start" | "archiv" | "tag"; datum?: string };
const ligaVonPfad = (praefix: string) => LIGEN.find((l) => l.art === "haupt" && l.pfad === praefix);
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
const SPIEL = "de";
// p_spiel ide u bazu samo za igre osim "de" (zadano u funkcijama baze)
const mitSpiel = (args: Record<string, unknown>, spiel = SPIEL) => (spiel === "de" ? args : { ...args, p_spiel: spiel });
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

// Sprint 16 (O2): popisi kolodvora svih igara; liga bez podataka (npr. prije migracije) → null
async function alleListen(env: Env): Promise<Record<string, BahnhofListe | null>> {
  const r = await Promise.all(SPIELE.map((s) => rpc<BahnhofListe>(env, "bahnhof_liste", mitSpiel({}, s.id)).catch(() => null)));
  return Object.fromEntries(SPIELE.map((s, i) => [s.id, r[i]]));
}

async function seite(req: Request, env: Env, u: Umgebung, pfad: string, liga: string | null): Promise<Response> {
  if (pfad === "/robots.txt") return antwort(robots(u), "text/plain", STUNDE);
  if (pfad === "/sitemap.xml") {
    const [tage, listen, erf] = await Promise.all([
      Promise.all(LIGEN.map((l) => rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({}, l.id)).catch(() => [] as ArchivTag[]))),
      alleListen(env),
      rpc<ErfolgeOeff>(env, "erfolge_oeffentlich").catch(() => null),
    ]);
    const erfolgUrls = erf ? ["/de/erfolge/", ...erf.familien.map((f) => erfolgPfad(f.id))] : [];
    return antwort(sitemap(u, LIGEN.map((liga, i) => ({ liga, tage: tage[i] })), bahnhoefeFuerSitemap(listen), erfolgUrls), "application/xml", STUNDE);
  }
  // 57-08: popis i stranice kolodvora na adresi jezika (/de/bahnhof/, /hr/kolodvor/, /en/station/)
  const b = pfad.match(BAHNHOF_PFAD);
  if (b && !b[2]) return antwort(seiteBahnhoefe(u, await alleListen(env), liga), "text/html", STUNDE);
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
    // jedna stranica po mjestu: podaci iz svake lige u kojoj je mjesto (jedan poziv po igri)
    const ligen = ligenVon(id);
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
    // R6: isti dan u ostalim ligama – arhiva toga mjeseca (mali upit) po ligi
    const andere = LIGEN.filter((l) => l.id !== z.liga.id);
    const [t, ...a] = await Promise.all([
      rpc<TagDaten | null>(env, "reisen_tag", mitSpiel({ p_datum: z.datum, p_sprache: aktuelleSprache() }, z.liga.id)), // 65-06: pitanja na jeziku stranice
      ...andere.map((l) => rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({ p_monat: z.datum!.slice(0, 7) }, l.id)).catch(() => [] as ArchivTag[])),
    ]);
    if (!t) return antwort(seiteNichtGefunden(u, pfad, T("worker.tag_kommt")), "text/html", 2 * MIN, 404);
    const amSelbenTag = andere.filter((_, i) => (a[i] ?? []).some((x) => x.datum === z.datum));
    return antwort(seiteTag(u, t, z.liga, amSelbenTag), "text/html", t.endgueltig ? 24 * STUNDE : 30 * MIN);
  }
  return antwort(seiteNichtGefunden(u, pfad, T("worker.seite_fehlt")), "text/html", 2 * MIN, 404);
}

// ---------- 44-04 (odluke Kresimira 28. 11. 2026, O1/O5): ulaz u igru ----------
// Glavne igre su na putanji jezika (/de/ …). „/“ i poddomene-ulazi dolaze ovamo prije statičnih datoteka (wrangler.jsonc run_worker_first).
const DOMAIN = (daten as { domain?: string }).domain ?? "wieweit.com";
const HAUPTSPIELE = SPIELE.filter((s) => s.art === "haupt");
const NIE_UMLEITEN = new Set(["test", "admin", "auth", "mail", "www"]);
/** <einstieg>.wieweit.com (npr. kakodaleko.wieweit.com) → putanja igre; samo igre koje postoje (O5), ostalo se ne dira. */
function einstieg(host: string): string | null {
  if (!host.endsWith(`.${DOMAIN}`)) return null;
  const sub = host.slice(0, -DOMAIN.length - 1);
  if (sub.includes(".") || NIE_UMLEITEN.has(sub)) return null;
  return HAUPTSPIELE.find((s) => s.einstieg === sub)?.pfad ?? null;
}
/** „/“ → zapamćena igra (kolačić wieweit_start, postavlja igra) > jezik preglednika > prva glavna igra. */
function startPfad(req: Request): string {
  const m = /(?:^|;\s*)wieweit_start=([a-z-]+)/.exec(req.headers.get("Cookie") ?? "");
  const gemerkt = m ? HAUPTSPIELE.find((s) => s.pfad === `/${m[1]}/`) : undefined;
  if (gemerkt) return gemerkt.pfad;
  const wunsch = (req.headers.get("Accept-Language") ?? "")
    .split(",")
    .map((x) => {
      const [tag, ...p] = x.trim().split(";");
      const q = p.map((s) => s.trim()).find((s) => s.startsWith("q="));
      return { tag: tag.toLowerCase(), q: q ? Number(q.slice(2)) || 0 : 1 };
    })
    .filter((x) => x.tag && x.tag !== "*" && x.q > 0)
    .sort((a, b) => b.q - a.q);
  for (const { tag } of wunsch) {
    const s =
      HAUPTSPIELE.find((h) => h.sprache?.toLowerCase() === tag) ??
      HAUPTSPIELE.find((h) => h.sprache?.toLowerCase().split("-")[0] === tag.split("-")[0]);
    if (s) return s.pfad;
  }
  return HAUPTSPIELE[0]?.pfad ?? "/de/";
}
const umleiten = (ziel: string) =>
  new Response(null, { status: 302, headers: { Location: ziel, "Cache-Control": "no-store", Vary: "Cookie, Accept-Language" } });

export default {
  // 44-01: jezik sučelja iz kolačića vrijedi za cijeli zahtjev (i nakon await)
  // 57-08: stranica kolodvora je na jeziku svoje adrese (sprachpfad.ts); kolačić ostaje za preusmjeravanje na adresu jezika posjetitelja
  fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const keks = uiAusAnfrage(req);
    const bp = new URL(req.url).pathname.match(BAHNHOF_PFAD);
    const ui = bp ? uiFuerBahnhof(basisSprache(`/${bp[1]}/`), keks) : keks;
    return mitUiSprache(ui, () => anfrage(req, env, ctx, ui, keks));
  },
} satisfies ExportedHandler<Env>;

async function anfrage(req: Request, env: Env, ctx: ExecutionContext, ui: string, keks: string): Promise<Response> {
    const url = new URL(req.url);
    const pfad = url.pathname;
    if (pfad === "/api/zone" && req.method === "POST") return zoneMelden(req, env); // Sprint 37-05
    if (req.method !== "GET" && req.method !== "HEAD") return env.ASSETS.fetch(req);
    // 44-04: poddomena-ulaz → glavna domena i putanja igre; „/“ → igra jezika (upit ostaje: ?duell=, ?einladung=, ?ansicht=, prijava)
    const ulaz = einstieg(url.hostname);
    if (ulaz) return umleiten(`https://${DOMAIN}${ulaz}${url.search}`);
    if (pfad === "/") return umleiten(`${url.origin}${startPfad(req)}${url.search}`);

    // kanonski oblik s kosom crtom na kraju (kao igra: trailingSlash)
    const rs = pfad.match(REISEN);
    if ((rs && !rs[3] && ligaVonPfad(rs[1])) || pfad === "/de/erfolge") return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    // stanica: posjetitelj s jezikom de / hr / en ide na adresu svog jezika (57-08); kanonski slug (mala slova, „-“, kosa crta na kraju)
    const bh = pfad.match(BAHNHOF_PFAD);
    if (bh) {
      const basis = `/${bh[1]}/`;
      const kanon = bh[2] ? `${bh[2].toLowerCase().replace(/_/g, "-")}/` : "";
      const drugi = bahnhofUmleitung(basisSprache(basis), keks);
      if (drugi) return umleiten(`${url.origin}${drugi}${kanon}${url.search}`);
      if (bh[2] ? kanon !== `${bh[2]}/` || !bh[3] : !pfad.endsWith("/")) return Response.redirect(`${url.origin}${basis}${kanon}${url.search}`, 301);
    }
    const ef = pfad.match(ERFOLG);
    if (ef && !ef[2]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const tag = pfad.match(TAG);
    if (tag && !tag[3] && ligaVonPfad(tag[1])) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    // Sprint 60 (odluka Kresimira 4. 12. 2026): Regio lige ukinute – stare adrese vode na glavnu igru
    const rr = pfad.match(REGIO_REISEN);
    if (rr) return Response.redirect(`${url.origin}/de/reisen/${rr[2] ? `${rr[2]}/` : ""}`, 301);
    if (REGIO.test(pfad)) return Response.redirect(`${url.origin}/de/`, 301);

    // statično iz Workera
    if (pfad === "/de/reisen/stil.css") return antwort(stil(daten.cssVars, (daten as { kopfCss?: string }).kopfCss ?? ""), "text/css", 24 * STUNDE);
    if (pfad === "/de/reisen/fahrt.js") return antwort(KLIENT_JS, "text/javascript", STUNDE);
    if (pfad === "/de/reisen/karte-de.svg") return antwort(karteSvg(), "image/svg+xml", 7 * 24 * STUNDE);
    // 57-05: osnovna karta ostalih igara (karte-hr.svg, karte-gb.svg …) – na stranicama kolodvora i Reisen
    const ks = pfad.match(/^\/de\/reisen\/karte-([a-z0-9_]{2,20})\.svg$/);
    const ksSvg = ks ? karteSvgLiga(ks[1]) : null;
    if (ksSvg) return antwort(ksSvg, "image/svg+xml", 7 * 24 * STUNDE);

    const istSeite = HAUPTSPIELE.some((s) => pfad.startsWith(`${s.pfad}reisen/`)) || pfad.startsWith("/de/reisen/") || BAHNHOF_PFAD.test(pfad) || pfad.startsWith("/de/erfolge/") || pfad === "/sitemap.xml" || pfad === "/robots.txt";
    if (!istSeite) {
      // nije datoteka igre (inače bi je assets već poslao): 404 stranica igre
      const r = await env.ASSETS.fetch(new Request(`${url.origin}/404.html`));
      return new Response(r.body, { status: 404, headers: r.headers });
    }

    const u: Umgebung = {
      origin: url.origin,
      supabaseUrl: env.SUPABASE_URL,
      publishableKey: env.SUPABASE_PUBLISHABLE_KEY ?? "",
      indexieren: env.INDEXIEREN === "1",
      analyticsToken: env.CF_ANALYTICS_TOKEN ?? "",
    };
    // Sprint 16: filtar popisa kolodvora po ligi (?liga=<id>) – samo poznate lige, dio ključa cachea
    const ligaParam = url.searchParams.get("liga");
    const liga = Object.values(BAHNHOF_BASIS).includes(pfad) && ligaParam && SPIELE.some((s) => s.id === ligaParam) ? ligaParam : null;
    const cache = caches.default;
    // Sprint 40c: verzija objave u ključu – svaki deploy počinje s praznim cacheom
    // 44-01: drugi jezik sučelja (kolačić) = druga stranica u cacheu
    const kljuc = new Request(`${url.origin}${pfad}?v=${daten.version}${liga ? `&liga=${liga}` : ""}${ui ? `&ui=${encodeURIComponent(ui)}` : ""}`, { method: "GET" });
    const pogodak = await cache.match(kljuc);
    if (pogodak) return fuerBrowser(pogodak);
    try {
      const r = await seite(req, env, u, pfad, liga);
      ctx.waitUntil(cache.put(kljuc, r.clone()));
      return fuerBrowser(r);
    } catch (e) {
      console.error("reisen", pfad, e);
      return new Response(T("worker.nicht_erreichbar"), {
        status: 503,
        headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store", "Retry-After": "60" },
      });
    }
}
