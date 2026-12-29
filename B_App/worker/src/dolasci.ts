// 109-10 (Krešimir 29. 12. 2026): dolasci po izvoru. Baza (dolasci_tag) dobiva samo: dan, izvor, putanju zemlje i zbroj.
// Ne čitaju se kolačići, a IP adresa, preglednik i puna adresa s koje je netko došao se ne spremaju. Za oglase: ?von=tiktok-ep25.
type Env = { SUPABASE_URL: string; SUPABASE_PUBLISHABLE_KEY?: string; WIEWEIT_ZONE_GEHEIM?: string };

const IZVORI: [RegExp, string][] = [
  [/(^|\.)google\./, "google"],
  [/(^|\.)bing\.com$/, "bing"],
  [/(^|\.)duckduckgo\.com$/, "duckduckgo"],
  [/(^|\.)ecosia\.org$/, "ecosia"],
  [/(^|\.)yahoo\./, "yahoo"],
  [/(^|\.)yandex\./, "yandex"],
  [/(^|\.)tiktok\.com$/, "tiktok"],
  [/(^|\.)(facebook\.com|fb\.com|fb\.me|messenger\.com)$/, "facebook"],
  [/(^|\.)instagram\.com$/, "instagram"],
  [/(^|\.)(youtube\.com|youtu\.be)$/, "youtube"],
  [/^(t\.co|(.*\.)?(twitter|x)\.com)$/, "x"],
  [/(^|\.)reddit\.com$/, "reddit"],
  [/(^|\.)(linkedin\.com|lnkd\.in)$/, "linkedin"],
  [/(^|\.)pinterest\./, "pinterest"],
  [/(^|\.)(whatsapp\.com|wa\.me)$/, "whatsapp"],
  [/(^|\.)(t\.me|telegram\.org)$|^org\.telegram\./, "telegram"],
  [/(^|\.)(chatgpt\.com|openai\.com)$/, "chatgpt"],
];
// povratak s prijave ili plaćanja i kretanje unutar igre nisu dolazak
const NIJE_DOLAZAK = /(^|\.)(wieweit\.com|paddle\.com|paypal\.com)$|^accounts\.google\.|^appleid\.apple\.com$/;
const ROBOT = /bot|crawl|spider|slurp|preview|facebookexternalhit|whatsapp\/|headless|lighthouse|monitor|curl|python/i;

/** Izvor dolaska ili null kad se ne broji (robot, osvježavanje, kretanje unutar igre, predučitavanje). */
export function izvorDolaska(req: Request, url: URL): string | null {
  const h = (n: string) => req.headers.get(n) ?? "";
  if (req.method !== "GET" || h("Sec-Fetch-Mode") !== "navigate" || h("Sec-Fetch-Dest") !== "document") return null;
  if (/prefetch|prerender/i.test(h("Sec-Purpose") + h("Purpose")) || /max-age=0|no-cache/.test(h("Cache-Control"))) return null;
  if (ROBOT.test(h("User-Agent"))) return null;
  if (["code", "error", "_ptxn"].some((k) => url.searchParams.has(k))) return null;
  let host = "";
  try {
    host = h("Referer") ? new URL(h("Referer")).hostname.toLowerCase() : "";
  } catch {}
  if (NIJE_DOLAZAK.test(host)) return null;
  const von = (url.searchParams.get("von") ?? "").toLowerCase();
  if (/^[a-z0-9][a-z0-9-]{0,29}$/.test(von)) return von;
  if (!host) return "izravno";
  return IZVORI.find(([r]) => r.test(host))?.[1] ?? "druge";
}

/** +1 u dnevni zbroj; greška nikad ne smije dirati stranicu. */
export async function dolazakMelden(env: Env, izvor: string, zemlja: string): Promise<void> {
  if (!env.WIEWEIT_ZONE_GEHEIM || !env.SUPABASE_PUBLISHABLE_KEY) return;
  try {
    const r = await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/dolazak_melden`, {
      method: "POST",
      headers: { apikey: env.SUPABASE_PUBLISHABLE_KEY, "Content-Type": "application/json" },
      body: JSON.stringify({ p_izvor: izvor, p_zemlja: zemlja, p_geheim: env.WIEWEIT_ZONE_GEHEIM }),
    });
    if (!r.ok) console.error("dolazak", r.status);
  } catch (e) {
    console.error("dolazak", e);
  }
}
