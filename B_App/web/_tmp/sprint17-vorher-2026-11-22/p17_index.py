# Sprint 17: index.ts – rute Reisen za sve lige (R1), „Regio heute“ (R4), „Am selben Tag“ (R6), sitemap
import sys
from pathlib import Path

P = Path(sys.argv[1])
s = P.read_text(encoding="utf-8")


def ersetzen(alt, neu):
    global s
    n = s.count(alt)
    if n != 1:
        sys.exit(f"FEHLER: {n}x: {alt[:80]!r}")
    s = s.replace(alt, neu)


def bereich(start, ende, neu):
    global s
    if s.count(start) != 1 or s.count(ende) != 1:
        sys.exit(f"FEHLER bereich: {start[:60]!r} / {ende[:60]!r}")
    i, j = s.index(start), s.index(ende)
    assert i < j
    s = s[:i] + neu + s[j:]


ersetzen(
    '''//   /de/reisen/archiv/          svi zatvoreni dani (reisen_archiv)
''',
    '''//   /de/reisen/archiv/          svi zatvoreni dani (reisen_archiv)
//   /de/regio/<ime>/reisen/, …/JJJJ-MM-TT/, …/archiv/   isto za Regio lige (Sprint 17, R1 iz 10a; javno za sve – R2)
''',
)
ersetzen(
    '''import {
  karteSvg,
  robots,
  seiteArchiv,''',
    '''import {
  HAUPT,
  LIGEN,
  karteSvg,
  ligaAusRegio,
  robots,
  seiteArchiv,''',
)
ersetzen(
    '''  type ArchivTag,
  type TagDaten,''',
    '''  type ArchivTag,
  type Liga,
  type RegioHeute,
  type TagDaten,''',
)
ersetzen(
    '''const BAHNHOF = /^\\/de\\/bahnhof\\/([A-Za-z0-9_-]{2,40})(\\/?)$/;''',
    '''const BAHNHOF = /^\\/de\\/bahnhof\\/([A-Za-z0-9_-]{2,40})(\\/?)$/;
// Sprint 17 (R1): Reisen Regio lige – /de/regio/<ime>/reisen/[archiv/|JJJJ-MM-TT/]
const REGIO_REISEN = /^\\/de\\/regio\\/([a-z]+)\\/reisen(?:\\/(archiv|\\d{4}-\\d{2}-\\d{2}))?(\\/?)$/;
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
}''',
)

# seite(): sitemap svih liga + Reisen po ligi
ersetzen(
    '''    const [tage, listen] = await Promise.all([rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({})), alleListen(env)]);
    return antwort(sitemap(u, tage, bahnhoefeFuerSitemap(listen)), "application/xml", STUNDE);''',
    '''    const [tage, listen] = await Promise.all([
      Promise.all(LIGEN.map((l) => rpc<ArchivTag[]>(env, "reisen_archiv", mitSpiel({}, l.id)).catch(() => [] as ArchivTag[]))),
      alleListen(env),
    ]);
    return antwort(sitemap(u, LIGEN.map((liga, i) => ({ liga, tage: tage[i] })), bahnhoefeFuerSitemap(listen)), "application/xml", STUNDE);''',
)
bereich(
    '''  if (pfad === "/de/reisen/") return antwort(seiteUebersicht(''',
    '''  return antwort(seiteNichtGefunden(u, pfad, "Diese Seite gibt es nicht."), "text/html", 2 * MIN, 404);''',
    '''  const z = reisenZiel(pfad);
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
    if (!t) return antwort(seiteNichtGefunden(u, pfad, "Ein Tag erscheint hier, sobald er vorbei ist – kurz nach Mitternacht."), "text/html", 2 * MIN, 404);
    const amSelbenTag = andere.filter((_, i) => (a[i] ?? []).some((x) => x.datum === z.datum));
    return antwort(seiteTag(u, t, z.liga, amSelbenTag), "text/html", t.endgueltig ? 24 * STUNDE : 30 * MIN);
  }
''',
)

# fetch(): preusmjeravanje bez kose crte, Regio Reisen prije „kommt bald“, istSeite
ersetzen(
    '''    const tag = pfad.match(TAG);
    if (tag && !tag[2]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);''',
    '''    const tag = pfad.match(TAG);
    if (tag && !tag[2]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const rr = pfad.match(REGIO_REISEN);
    if (rr && !rr[3]) return Response.redirect(`${url.origin}${pfad}/${url.search}`, 301);
    const reisenRegio = !!(rr && ligaAusRegio(rr[1]));''',
)
ersetzen(
    '''    if (REGIO.test(pfad)) {''',
    '''    if (REGIO.test(pfad) && !reisenRegio) {''',
)
ersetzen(
    '''    const istSeite = pfad.startsWith("/de/reisen/") || pfad.startsWith("/de/bahnhof/") || pfad === "/sitemap.xml" || pfad === "/robots.txt";''',
    '''    const istSeite = pfad.startsWith("/de/reisen/") || reisenRegio || pfad.startsWith("/de/bahnhof/") || pfad === "/sitemap.xml" || pfad === "/robots.txt";''',
)

P.write_text(s, encoding="utf-8")
print("ok index.ts")
