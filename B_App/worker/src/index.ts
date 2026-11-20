// Wie weit? – Cloudflare Worker (Sprint 04f; odluka Kresimira 19. 11. 2026: varijanta C)
// Statične datoteke igre (web/out) imaju prednost (wrangler.jsonc → assets); ovdje dolaze samo ostali zahtjevi:
//   /de/reisen/                 početna Reisen (reisen_uebersicht)
//   /de/reisen/YYYY-MM-DD/      javna stranica dana (reisen_tag; null → 404: dan ne postoji ili još nije zatvoren)
//   /de/reisen/archiv/          svi zatvoreni dani (reisen_archiv)
//   /de/reisen/stil.css, fahrt.js, karte-de.svg   statično iz Workera
//   /de/bahnhof/                svih 81 stanica (bahnhof_liste) – Sprint 05c
//   /de/bahnhof/{slug}/         stranica stanice (bahnhof_seite; slug = ID s „-“, nepoznat → 404)
//   /sitemap.xml, /robots.txt
//   /de/regio/<ime>/…          Regio igre (Sprint 10b): statično iz web/out/de/regio/<ime>/ (npm run build:alle u web/);
//                              ovdje dolazi samo ono čega nema – Regio igra koja još nije objavljena ili nepoznata stranica
// Baza: javni ključ (sb_publishable_…), samo funkcije reisen_* (zbirni podaci, pragovi u bazi). Tajni ključ nikad.
// Cache (caches.default, samo HTML bez osobnih podataka): dan koji se još mijenja 30 min, zamrznut dan 1 dan,
// početna 10 min, arhiva i sitemap 1 h, 404 2 min. Okvir „Deine Fahrt“ puni preglednik (fahrt.js).
import daten from "./daten.json";
import { KLIENT_JS } from "./klient";
import { stil } from "./stil";
import { istBahnhof, seiteBahnhof, seiteBahnhoefe, type BahnhofDaten, type BahnhofListe } from "./bahnhof";
import {
  karteSvg,
  robots,
  seiteArchiv,
  seiteNichtGefunden,
  seiteTag,
  seiteUebersicht,
  sitemap,
  type ArchivTag,
  type TagDaten,
  type Uebersicht,
  type Umgebung,
} from "./seiten";

export interface Env {
  ASSETS: Fetcher;
  SUPABASE_URL: string;
  SUPABASE_PUBLISHABLE_KEY?: string;
  INDEXIEREN?: string;
}

const TAG = /^\/de\/reisen\/(\d{4}-\d{2}-\d{2})(\/?)$/;
const BAHNHOF = /^\/de\/bahnhof\/([A-Za-z0-9_-]{2,40})(\/?)$/;
// Sprint 10a (odluke Kresimira 19. 11. 2026): izdanje igre iz putanje – /de/… = "de", /de/regio/<ime>/… = "de-regio-<ime>"
const REGIO = /^\/de\/regio(\/|$)/;
const SPIEL = "de";
// p_spiel ide u bazu samo za Regio igre → radi i prije i poslije migracije 10a
const mitSpiel = (args: Record<string, unknown>, spiel = SPIEL) => (spiel === "de" ? args : { ...args, p_spiel: spiel });
const MIN = 60;
const STUNDE = 60 * MIN;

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

async function seite(req: Request, env: Env, u: Umgebung, pfad: string): Promise<Response> {
  if (pfad === "/robots.txt") return antwort(robots(u), "text/plain", STUNDE);
  if (pfad === "/sitemap.xml") {
    const [tage, liste] = await Promise.all([rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({})), rpc<BahnhofListe>(env, "bahnhof_liste", mitSpiel({}))]);
    const bahnhoefe = Object.entries(liste.stationen)
      .filter(([id]) => istBahnhof(id))
      .map(([id, x]) => ({ id, zuletzt: x.zuletzt }));
    return antwort(sitemap(u, tage, bahnhoefe), "application/xml", STUNDE);
  }
  if (pfad === "/de/bahnhof/") return antwort(seiteBahnhoefe(u, await rpc<BahnhofListe>(env, "bahnhof_liste", mitSpiel({}))), "text/html", STUNDE);
  const b = pfad.match(BAHNHOF);
  if (b) {
    const id = b[1].replace(/-/g, "_");
    if (!istBahnhof(id)) return antwort(seiteNichtGefunden(u, pfad, "Diesen Bahnhof gibt es bei Wie weit? nicht."), "text/html", STUNDE, 404);
    const d = await rpc<BahnhofDaten | null>(env, "bahnhof_seite", mitSpiel({ p_id: id }));
    if (!d) return antwort(seiteNichtGefunden(u, pfad, "Diesen Bahnhof gibt es bei Wie weit? nicht."), "text/html", 2 * MIN, 404);
    return antwort(seiteBahnhof(u, d), "text/html", STUNDE);
  }
  if (pfad === "/de/reisen/") return antwort(seiteUebersicht(u, await rpc<Uebersicht>(env, "reisen_uebersicht", mitSpiel({}))), "text/html", 10 * MIN);
  if (pfad === "/de/reisen/archiv/") return antwort(seiteArchiv(u, await rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({}))), "text/html", STUNDE);
  const m = pfad.match(TAG);
  if (m) {
    const t = await rpc<TagDaten | null>(env, "reisen_tag", mitSpiel({ p_datum: m[1] }));
    if (!t) return antwort(seiteNichtGefunden(u, pfad, "Ein Tag erscheint hier, sobald er vorbei ist – kurz nach Mitternacht."), "text/html", 2 * MIN, 404);
    return antwort(seiteTag(u, t), "text/html", t.endgueltig ? 24 * STUNDE : 30 * MIN);
  }
  return antwort(seiteNichtGefunden(u, pfad, "Diese Seite gibt es nicht."), "text/html", 2 * MIN, 404);
}

export default {
  async fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(req.url);
    const pfad = url.pathname;
    if (req.method !== "GET" && req.method !== "HEAD") return env.ASSETS.fetch(req);

    // kanonski oblik s kosom crtom na kraju (kao igra: trailingSlash)
    if (pfad === "/de/reisen" || pfad === "/de/reisen/archiv" || pfad === "/de/bahnhof") return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    // stanica: kanonski slug (mala slova, „-“, kosa crta na kraju)
    const bh = pfad.match(BAHNHOF);
    if (bh) {
      const kanon = bh[1].toLowerCase().replace(/_/g, "-");
      if (kanon !== bh[1] || !bh[2]) return Response.redirect(`${url.origin}/de/bahnhof/${kanon}/${url.search}`, 301);
    }
    const tag = pfad.match(TAG);
    if (tag && !tag[2]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);

    // statično iz Workera
    if (pfad === "/de/reisen/stil.css") return antwort(stil(daten.cssVars), "text/css", 24 * STUNDE);
    if (pfad === "/de/reisen/fahrt.js") return antwort(KLIENT_JS, "text/javascript", STUNDE);
    if (pfad === "/de/reisen/karte-de.svg") return antwort(karteSvg(), "image/svg+xml", 7 * 24 * STUNDE);

    // Regio (10b): objavljena Regio igra je u statičnim datotekama (assets); ovamo dolazi samo ono čega nema
    if (REGIO.test(pfad)) {
      const uR: Umgebung = { origin: url.origin, supabaseUrl: env.SUPABASE_URL, publishableKey: "", indexieren: false };
      return antwort(seiteNichtGefunden(uR, pfad, "Wie weit? Regio – diese Region kommt bald."), "text/html", 10 * MIN, 404);
    }

    const istSeite = pfad.startsWith("/de/reisen/") || pfad.startsWith("/de/bahnhof/") || pfad === "/sitemap.xml" || pfad === "/robots.txt";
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
    };
    const cache = caches.default;
    const kljuc = new Request(`${url.origin}${pfad}`, { method: "GET" });
    const pogodak = await cache.match(kljuc);
    if (pogodak) return pogodak;
    try {
      const r = await seite(req, env, u, pfad);
      ctx.waitUntil(cache.put(kljuc, r.clone()));
      return r;
    } catch (e) {
      console.error("reisen", pfad, e);
      return new Response("Die Reisen sind gerade nicht erreichbar – bitte später noch einmal versuchen.", {
        status: 503,
        headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store", "Retry-After": "60" },
      });
    }
  },
} satisfies ExportedHandler<Env>;
