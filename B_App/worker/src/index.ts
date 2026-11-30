// Wie weit? – Cloudflare Worker (Sprint 04f; odluka Kresimira 19. 11. 2026: varijanta C)
// Statične datoteke igre (web/out) imaju prednost (wrangler.jsonc → assets); ovdje dolaze samo ostali zahtjevi:
//   /de/reisen/                 početna Reisen (reisen_uebersicht)
//   /de/reisen/YYYY-MM-DD/      javna stranica dana (reisen_tag; null → 404: dan ne postoji ili još nije zatvoren)
//   /de/reisen/archiv/          svi zatvoreni dani (reisen_archiv)
//   /de/regio/<ime>/reisen/, …/JJJJ-MM-TT/, …/archiv/   isto za Regio lige (Sprint 17, R1 iz 10a; javno za sve – R2)
//   /de/reisen/stil.css, fahrt.js, karte-de.svg   statično iz Workera
//   /de/bahnhof/                svih 81 stanica (bahnhof_liste) – Sprint 05c
//   /de/bahnhof/{slug}/         stranica stanice (bahnhof_seite; slug = ID s „-“, nepoznat → 404)
//   /de/erfolge/, /de/erfolge/<id>/   javna stranica Erfolga (Sprint 37-08; erfolge_oeffentlich – zbirno, bez podataka o igraču)
//   /sitemap.xml, /robots.txt
//   /de/regio/<ime>/…          Regio igre (Sprint 10b): statično iz web/out/de/regio/<ime>/ (npm run build:alle u web/);
//                              ovdje dolazi samo ono čega nema – Regio igra koja još nije objavljena ili nepoznata stranica
// Baza: javni ključ (sb_publishable_…), samo funkcije reisen_* (zbirni podaci, pragovi u bazi). Tajni ključ nikad.
// Cache (caches.default, samo HTML bez osobnih podataka): dan koji se još mijenja 30 min, zamrznut dan 1 dan,
// početna 10 min, arhiva i sitemap 1 h, 404 2 min. Okvir „Deine Fahrt“ puni preglednik (fahrt.js).
import daten from "./daten.json";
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
  HAUPT,
  LIGEN,
  karteSvg,
  ligaAusRegio,
  robots,
  seiteArchiv,
  seiteNichtGefunden,
  seiteTag,
  seiteUebersicht,
  sitemap,
  type ArchivTag,
  type Liga,
  type RegioHeute,
  type TagDaten,
  type Uebersicht,
  type Umgebung,
} from "./seiten";
import { t as T, aktuelleSprache, mitUiSprache, uiAusAnfrage } from "./texte";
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

const TAG = /^\/de\/reisen\/(\d{4}-\d{2}-\d{2})(\/?)$/;
const BAHNHOF = /^\/de\/bahnhof\/([A-Za-z0-9_-]{2,40})(\/?)$/;
const ERFOLG = /^\/de\/erfolge\/([a-z0-9_]{2,40})(\/?)$/; // Sprint 37-08
// Sprint 17 (R1): Reisen Regio lige – /de/regio/<ime>/reisen/[archiv/|JJJJ-MM-TT/]
const REGIO_REISEN = /^\/de\/regio\/([a-z]+)\/reisen(?:\/(archiv|\d{4}-\d{2}-\d{2}))?(\/?)$/;
// Reisen stranica (sve lige): liga + vrsta (početna, arhiva, dan)
type ReisenZiel = { liga: Liga; art: "start" | "archiv" | "tag"; datum?: string };
function reisenZiel(pfad: string): ReisenZiel | null {
  if (pfad === "/de/reisen/") return { liga: HAUPT, art: "start" };
  if (pfad === "/de/reisen/archiv/") return { liga: HAUPT, art: "archiv" };
  const t = pfad.match(TAG);
  if (t && t[2]) return { liga: HAUPT, art: "tag", datum: t[1] };
  const r = pfad.match(REGIO_REISEN);
  if (!r || !r[3]) return null;
  const liga = ligaAusRegio(r[1]);
  if (!liga) return null;
  return !r[2] ? { liga, art: "start" } : r[2] === "archiv" ? { liga, art: "archiv" } : { liga, art: "tag", datum: r[2] };
}
// Sprint 10a (odluke Kresimira 19. 11. 2026): izdanje igre iz putanje – /de/… = "de", /de/regio/<ime>/… = "de-regio-<ime>"
const REGIO = /^\/de\/regio(\/|$)/;
const SPIEL = "de";
// p_spiel ide u bazu samo za Regio igre → radi i prije i poslije migracije 10a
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

// Sprint 16 (O2): popisi kolodvora svih liga (Bundesliga + Regio); liga bez podataka (npr. prije migracije) → null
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
  if (pfad === "/de/bahnhof/") return antwort(seiteBahnhoefe(u, await alleListen(env), liga), "text/html", STUNDE);
  // Sprint 37-08: javna stranica Erfolga (zbirni podaci; udio igrača se mijenja polako – 1 h)
  // 44-09: tekstovi Erfolga na jeziku stranice (jezik sučelja iz kolačića, inače jezik igre)
  if (pfad === "/de/erfolge/") return antwort(seiteErfolge(u, await rpc<ErfolgeOeff>(env, "erfolge_oeffentlich", { p_sprache: aktuelleSprache() })), "text/html", STUNDE);
  const ef = pfad.match(ERFOLG);
  if (ef) {
    const f = (await rpc<ErfolgeOeff>(env, "erfolge_oeffentlich", { p_sprache: aktuelleSprache() })).familien.find((x) => x.id === ef[1]);
    if (!f) return antwort(seiteNichtGefunden(u, pfad, T("eseite.fehlt")), "text/html", 10 * MIN, 404);
    return antwort(seiteErfolg(u, f), "text/html", STUNDE);
  }
  const b = pfad.match(BAHNHOF);
  if (b) {
    const id = b[1].replace(/-/g, "_");
    if (!istBahnhof(id)) return antwort(seiteNichtGefunden(u, pfad, T("worker.bahnhof_fehlt")), "text/html", STUNDE, 404);
    // jedna stranica po mjestu: podaci iz svake lige u kojoj je mjesto (najviše 2 poziva: Bundesliga + jedna Regio liga)
    const ligen = ligenVon(id);
    const r = await Promise.all(ligen.map((s) => rpc<BahnhofDaten | null>(env, "bahnhof_seite", mitSpiel({ p_id: id }, s.id)).catch(() => null)));
    const proLiga = Object.fromEntries(ligen.map((s, i) => [s.id, r[i]]));
    if (!r.some(Boolean)) return antwort(seiteNichtGefunden(u, pfad, T("worker.bahnhof_fehlt")), "text/html", 2 * MIN, 404);
    return antwort(seiteBahnhof(u, id, proLiga), "text/html", STUNDE);
  }
  const z = reisenZiel(pfad);
  if (z?.art === "start") {
    // R4: na Bundesligi i današnji trokuti Regio liga („Regio heute“)
    const regio = z.liga.art === "haupt" ? LIGEN.filter((l) => l.art !== "haupt") : [];
    const [d, ...r] = await Promise.all([
      rpc<Uebersicht>(env, "reisen_uebersicht", mitSpiel({}, z.liga.id)),
      ...regio.map((l) => rpc<Uebersicht>(env, "reisen_uebersicht", mitSpiel({}, l.id)).catch(() => null)),
    ]);
    const regioHeute: RegioHeute = regio.map((liga, i) => ({ liga, heute: r[i]?.heute ?? null }));
    return antwort(seiteUebersicht(u, d, z.liga, regioHeute), "text/html", 10 * MIN);
  }
  if (z?.art === "archiv") return antwort(seiteArchiv(u, await rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({}, z.liga.id)), z.liga), "text/html", STUNDE);
  if (z?.art === "tag" && z.datum) {
    // R6: isti dan u ostalim ligama – arhiva toga mjeseca (mali upit) po ligi
    const andere = LIGEN.filter((l) => l.id !== z.liga.id);
    const [t, ...a] = await Promise.all([
      rpc<TagDaten | null>(env, "reisen_tag", mitSpiel({ p_datum: z.datum }, z.liga.id)),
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
  fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const ui = uiAusAnfrage(req);
    return mitUiSprache(ui, () => anfrage(req, env, ctx, ui));
  },
} satisfies ExportedHandler<Env>;

async function anfrage(req: Request, env: Env, ctx: ExecutionContext, ui: string): Promise<Response> {
    const url = new URL(req.url);
    const pfad = url.pathname;
    if (pfad === "/api/zone" && req.method === "POST") return zoneMelden(req, env); // Sprint 37-05
    if (req.method !== "GET" && req.method !== "HEAD") return env.ASSETS.fetch(req);
    // 44-04: poddomena-ulaz → glavna domena i putanja igre; „/“ → igra jezika (upit ostaje: ?duell=, ?einladung=, ?ansicht=, prijava)
    const ulaz = einstieg(url.hostname);
    if (ulaz) return umleiten(`https://${DOMAIN}${ulaz}${url.search}`);
    if (pfad === "/") return umleiten(`${url.origin}${startPfad(req)}${url.search}`);

    // kanonski oblik s kosom crtom na kraju (kao igra: trailingSlash)
    if (pfad === "/de/reisen" || pfad === "/de/reisen/archiv" || pfad === "/de/bahnhof" || pfad === "/de/erfolge") return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    // stanica: kanonski slug (mala slova, „-“, kosa crta na kraju)
    const bh = pfad.match(BAHNHOF);
    if (bh) {
      const kanon = bh[1].toLowerCase().replace(/_/g, "-");
      if (kanon !== bh[1] || !bh[2]) return Response.redirect(`${url.origin}/de/bahnhof/${kanon}/${url.search}`, 301);
    }
    const ef = pfad.match(ERFOLG);
    if (ef && !ef[2]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const tag = pfad.match(TAG);
    if (tag && !tag[2]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const rr = pfad.match(REGIO_REISEN);
    if (rr && !rr[3]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const reisenRegio = !!(rr && ligaAusRegio(rr[1]));

    // statično iz Workera
    if (pfad === "/de/reisen/stil.css") return antwort(stil(daten.cssVars, (daten as { kopfCss?: string }).kopfCss ?? ""), "text/css", 24 * STUNDE);
    if (pfad === "/de/reisen/fahrt.js") return antwort(KLIENT_JS, "text/javascript", STUNDE);
    if (pfad === "/de/reisen/karte-de.svg") return antwort(karteSvg(), "image/svg+xml", 7 * 24 * STUNDE);
    // Sprint 16: osnovne karte Regio liga za stranice kolodvora (/de/reisen/karte-de-regio-<ime>.svg)
    const ks = pfad.match(/^\/de\/reisen\/karte-(de-regio-[a-z]+)\.svg$/);
    if (ks) {
      const svg = karteSvgLiga(ks[1]);
      if (svg) return antwort(svg, "image/svg+xml", 7 * 24 * STUNDE);
    }

    // Regio (10b): objavljena Regio igra je u statičnim datotekama (assets); ovamo dolazi samo ono čega nema
    if (REGIO.test(pfad) && !reisenRegio) {
      const uR: Umgebung = { origin: url.origin, supabaseUrl: env.SUPABASE_URL, publishableKey: "", indexieren: false };
      return antwort(seiteNichtGefunden(uR, pfad, T("worker.region_bald")), "text/html", 10 * MIN, 404);
    }

    const istSeite = pfad.startsWith("/de/reisen/") || reisenRegio || pfad.startsWith("/de/bahnhof/") || pfad.startsWith("/de/erfolge/") || pfad === "/sitemap.xml" || pfad === "/robots.txt";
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
    // Sprint 16: filtar popisa kolodvora po ligi (?liga=de-regio-nord) – samo poznate lige, dio ključa cachea
    const ligaParam = url.searchParams.get("liga");
    const liga = pfad === "/de/bahnhof/" && ligaParam && SPIELE.some((s) => s.id === ligaParam) ? ligaParam : null;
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
