// Sprint 06b – Paddle (odluke Kresimira 20. 11. 2026): pomoćne funkcije za Edge funkcije `paddle` (webhook) i `fahrt`
// (abo_verwalten). Ova datoteka se uređuje ovdje (nije kopija iz web/lib).
// Tajne (samo Supabase secrets, nikad u chat ni u git):
//   PADDLE_API_KEY          – API ključ (sandbox: počinje s pdl_sdbx_…)
//   PADDLE_WEBHOOK_SECRET   – tajni ključ odredišta webhooka (Paddle → Developer tools → Notifications)
//   PADDLE_UMGEBUNG         – "live" za pravi račun; sve drugo = sandbox

export const PADDLE_LIVE = Deno.env.get("PADDLE_UMGEBUNG") === "live";
const API = PADDLE_LIVE ? "https://api.paddle.com" : "https://sandbox-api.paddle.com";

export class PaddleFehler extends Error {
  constructor(public status: number, msg: string, public werte?: Record<string, string | number>) {
    super(msg);
  }
}

// poziv Paddle API-ja (JSON); greška → PaddleFehler s kratkim opisom (bez tajni)
export async function paddleApi<T>(pfad: string, body?: unknown): Promise<T> {
  const key = Deno.env.get("PADDLE_API_KEY");
  if (!key) throw new PaddleFehler(503, "paddle_nicht_eingerichtet"); // Sprint 37: kod, tekst u igri
  const res = await fetch(`${API}${pfad}`, {
    method: body === undefined ? "GET" : "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const txt = await res.text();
  if (!res.ok) {
    console.error("paddle", res.status, txt.slice(0, 500));
    throw new PaddleFehler(502, "paddle_antwortet_nicht", { status: res.status });
  }
  return JSON.parse(txt) as T;
}

// Paddle-Signature: "ts=<unix>;h1=<hex>[;h1=<hex>…]"; potpisano je `${ts}:${sirovo tijelo}` (HMAC-SHA256, hex).
// Tolerancija 5 min (Paddle SDK: 5 s – kod nas idempotencija preko event_id ionako sprječava dvostruku primjenu).
export async function signaturPruefen(roh: string, kopf: string | null, geheim: string, toleranzS = 300): Promise<boolean> {
  if (!kopf) return false;
  let ts = "";
  const h1: string[] = [];
  for (const teil of kopf.split(";")) {
    const i = teil.indexOf("=");
    if (i < 0) continue;
    const k = teil.slice(0, i).trim();
    const v = teil.slice(i + 1).trim();
    if (k === "ts") ts = v;
    else if (k === "h1") h1.push(v.toLowerCase());
  }
  const t = Number(ts);
  if (!ts || !Number.isFinite(t) || !h1.length) return false;
  if (Math.abs(Date.now() / 1000 - t) > toleranzS) return false;
  const schluessel = await crypto.subtle.importKey("raw", new TextEncoder().encode(geheim), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = new Uint8Array(await crypto.subtle.sign("HMAC", schluessel, new TextEncoder().encode(`${ts}:${roh}`)));
  const soll = [...sig].map((b) => b.toString(16).padStart(2, "0")).join("");
  return h1.some((h) => gleich(h, soll));
}

function gleich(a: string, b: string) {
  if (a.length !== b.length) return false;
  let x = 0;
  for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return x === 0;
}

// poveznice portala za kupca (otkaz jednim klikom, način plaćanja, pregled); tokeni su privremeni – ne spremati
export type PortalLinks = { uebersicht: string; kuendigen: string | null; zahlungsart: string | null };
export async function portalLinks(kunde: string, abo: string | null): Promise<PortalLinks> {
  type Antwort = {
    data: {
      urls: {
        general: { overview: string };
        subscriptions: { id: string; cancel_subscription: string; update_subscription_payment_method: string }[];
      };
    };
  };
  const r = await paddleApi<Antwort>(`/customers/${encodeURIComponent(kunde)}/portal-sessions`, abo ? { subscription_ids: [abo] } : {});
  const s = r.data.urls.subscriptions?.find((x) => x.id === abo);
  return {
    uebersicht: r.data.urls.general.overview,
    kuendigen: s?.cancel_subscription ?? null,
    zahlungsart: s?.update_subscription_payment_method ?? null,
  };
}
