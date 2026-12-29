// Sprint 78-00b (Kresimir 10. 12. 2026: sav sadržaj u bazi, build samo za kod): podaci igre iz baze preko Workera, bez builda.
//   /daten/verzija.json   verzije sadržaja po području (inhalt_verzija – okidači u bazi ih povećaju pri svakoj promjeni)
//   /daten/<…>            opći posrednik: adresa → RPC u bazi; odgovor se čuva u Cache API-ju pod ključem verzije njegova područja,
//                         pa promjena u adminu odmah dobiva novi ključ (≤ 30 s, koliko se pamti verzija). Adrese dodaju koraci 78-00c … (POPIS).
// Sigurnost: samo RPC-ovi koje smije zvati anonimni igrač (javni ključ); nikad odgovori, zakupi s cijenama ni tekstovi admina.

export type DatenEnv = { SUPABASE_URL: string; SUPABASE_PUBLISHABLE_KEY?: string };
type Rpc = <T>(fn: string, args?: Record<string, unknown>) => Promise<T>;

// adresa → područje + RPC (m = rezultat regularnog izraza)
type Unos = {
  re: RegExp;
  bereich: string | string[]; // područje(a) čije verzije čine ključ predmemorije
  poziv: (m: RegExpMatchArray) => [fn: string, args: Record<string, unknown>];
  nach?: (d: unknown, m: RegExpMatchArray) => unknown; // dio odgovora (npr. index iz { index, alle })
  zu?: boolean; // 109-01: odgovor ovisi o popisu zatvorenih zemalja (laender_gesperrt)
};
// 109-01 (Krešimir 28. 12. 2026: UK se još mogao izabrati): nacionalna igra zatvorene zemlje ostaje u popisu (nazivi u Statistici i putnom
// dnevniku), s oznakom zu – igra je preskače u izboru zemlje. KO i IR igre ostaju zbog ostalih zemalja (Irska).
type IgraZu = { razina?: string; land?: string; karta?: string; zu?: true };
const igreZu = (d: unknown) => (Array.isArray(d) ? (d as IgraZu[]).map((s) => (landZu(s) ? { ...s, zu: true } : s)) : d);
const POPIS: Unos[] = [
  // 78-00c: tekstovi sučelja igre (isti oblik kao dosadašnje datoteke web/public/daten/texte/*.json) – samo bereich 'spiel'
  { re: /^\/daten\/texte\/(index|alle)\.json$/, bereich: "texte", poziv: () => ["ui_sprachen_menue", {}], nach: (d, m) => (d as Record<string, unknown>)[m[1]] },
  { re: /^\/daten\/texte\/([a-z]{2}-[A-Z]{2})\.json$/, bereich: "texte", poziv: (m) => ["ui_texte_sprache", { p_sprache: m[1] }] },
  // 78-00h1: podaci igre (isti oblik kao dosadašnje public/daten/<igra>.json, karte_<igra>.json, orte/<igra>_<jezik>.json)
  { re: /^\/daten\/igre\.json$/, bereich: ["igre", "karte", "postavke"], poziv: () => ["igre_liste", {}], nach: igreZu, zu: true },
  // 80-02: jezik igre 2–3 slova (chd); 87-05: IR karta u šifri igre i karte (IR-DACH)
  { re: /^\/daten\/igra\/(IG\d{3}-K-(?:[A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})-L-[a-z]{2,3})\.json$/, bereich: ["igre", "karte", "regeln"], poziv: (m) => ["igra_daten", { p_igra: m[1] }] },
  // 78-00k: zavičaj igrača (države, pokrajine, mjesta) – heimat_regionen / heimat_orte
  { re: /^\/daten\/heimat\/index\.json$/, bereich: "postavke", poziv: () => ["heimat_laender", {}] },
  { re: /^\/daten\/heimat\/([A-Z]{2})\.json$/, bereich: "postavke", poziv: (m) => ["heimat_land", { p_land: m[1] }] },
  { re: /^\/daten\/karta\/([A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})\.json$/, bereich: "karte", poziv: (m) => ["karta_obris", { p_karta: m[1] }] },
  // 86-02: pozadina karte (boje, područja krajolika, koji krajolici postoje)
  { re: /^\/daten\/pozadina\/([A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})\.json$/, bereich: "karte", poziv: (m) => ["karta_pozadina", { p_karta: m[1] }] },
  // 82-02: šifre kategorija s ikonom (/kategorien/<kod>.webp) – igra traži sliku samo za njih
  { re: /^\/daten\/kategorien\.json$/, bereich: "kategorien", poziv: () => ["kategorien_liste", {}] },
  { re: /^\/daten\/orte\/(IG\d{3}-K-(?:[A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})-L-[a-z]{2,3})_([a-z]{2,3})\.json$/, bereich: "karte", poziv: (m) => ["orte_sprache", { p_igra: m[1], p_jezik: m[2] }] },
];
/** Koraci 78-00c … dodaju adrese (npr. tekstovi sučelja, podaci igre, karte). */
export const datenAdresa = (u: Unos) => POPIS.push(u);

/** RPC prema bazi s javnim ključem (samo funkcije koje smije zvati anonimni igrač). */
export const rpcFuer = (env: DatenEnv): Rpc => async <T>(fn: string, args: Record<string, unknown> = {}) => {
  if (!env.SUPABASE_PUBLISHABLE_KEY) throw new Error("SUPABASE_PUBLISHABLE_KEY fehlt");
  const r = await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/${fn}`, {
    method: "POST",
    headers: { apikey: env.SUPABASE_PUBLISHABLE_KEY, "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify(args),
    signal: AbortSignal.timeout(8000), // 109: baza koja šuti ne smije zadržati stranicu
  });
  if (!r.ok) throw new Error(`${fn}: ${r.status} ${(await r.text()).slice(0, 200)}`);
  return (await r.json()) as T;
};

let VERZIJA: { t: number; d: Record<string, number> } | null = null;
/** Verzija jednog područja sadržaja (pamti se 30 s u ovom Workeru). */
export const verzija = async (env: DatenEnv, bereich: string): Promise<number> => (await verzijeLaden(rpcFuer(env)))[bereich] ?? 0;
let GESPERRT: { v: number; l: string[] } | null = null;
/** 105-12: zemlje u kojima se igra ne nudi (admin › Regeln, laender_gesperrt); baza se pita samo kad se postavke promijene. */
export async function gesperrteLaender(env: DatenEnv): Promise<string[]> {
  try {
    const v = await verzija(env, "postavke");
    if (GESPERRT?.v !== v) GESPERRT = { v, l: await rpcFuer(env)<string[]>("laender_gesperrt") };
  } catch (e) {
    console.error("laender", e); // baza ne odgovara: vrijedi zadnji poznati popis
  }
  return GESPERRT?.l ?? [];
}
/** 109-01: zadnji učitani popis zatvorenih zemalja (nakon gesperrteLaender) */
export const zatvorene = (): string[] => GESPERRT?.l ?? [];
/** 109-01: nacionalna igra zemlje u kojoj se igra ne nudi (KO i IR nikad) */
export const landZu = (s: { razina?: string; land?: string; karta?: string }) => (s.razina ?? "nac") === "nac" && zatvorene().includes(s.land ?? s.karta ?? "");
async function verzijeLaden(rpc: Rpc): Promise<Record<string, number>> {
  if (VERZIJA && Date.now() - VERZIJA.t < 30_000) return VERZIJA.d;
  try {
    VERZIJA = { t: Date.now(), d: await rpc<Record<string, number>>("inhalt_verzija_lesen") };
  } catch (e) {
    if (!VERZIJA) throw e; // baza trenutačno ne odgovara – stara verzija vrijedi još jedan krug
  }
  return VERZIJA.d;
}

const json = (body: string, sekunden: number) =>
  new Response(body, {
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": `public, max-age=${sekunden}`,
      "Access-Control-Allow-Origin": "*",
      "X-Content-Type-Options": "nosniff",
    },
  });

/** Odgovor za /daten/*; null = adresa nije posrednička (dalje radi ostatak Workera). */
export async function datenAntwort(req: Request, env: DatenEnv, ctx: ExecutionContext, pfad: string): Promise<Response | null> {
  const rpc = rpcFuer(env);

  if (pfad === "/daten/verzija.json") return json(JSON.stringify(await verzijeLaden(rpc)), 30);

  for (const u of POPIS) {
    const m = pfad.match(u.re);
    if (!m) continue;
    const sve = await verzijeLaden(rpc);
    const v = (Array.isArray(u.bereich) ? u.bereich : [u.bereich]).map((b) => sve[b] ?? 0).join(".");
    // popis i u ključu: ako ga baza nije dala, taj odgovor ne ostaje pod ključem ispravnog
    const zu = u.zu ? `&zu=${(await gesperrteLaender(env)).join("-")}` : "";
    const kljuc = new Request(`${new URL(req.url).origin}/__daten${pfad}?v=${v}${zu}`, { method: "GET" });
    const cache = caches.default;
    const stari = await cache.match(kljuc);
    // iz Cloudflare cachea: pregledniku opet kratko (spremljeni odgovor nosi 86400 – adrese bez ?v=, npr. tekstovi, ostale bi stare 24 h)
    if (stari) return json(await stari.text(), 60);
    const [fn, args] = u.poziv(m);
    const roh = await rpc<unknown>(fn, args);
    const daten = u.nach && roh != null ? u.nach(roh, m) : roh;
    if (daten == null) return new Response("null", { status: 404, headers: { "Content-Type": "application/json" } });
    // preglednik: kratko (provjeri verziju); Cloudflare cache: dugo – ključ se mijenja s verzijom
    const odgovor = json(JSON.stringify(daten), 60);
    ctx.waitUntil(cache.put(kljuc, new Response(odgovor.clone().body, { headers: { ...Object.fromEntries(odgovor.headers), "Cache-Control": "public, max-age=86400" } })));
    return odgovor;
  }
  return null;
}
