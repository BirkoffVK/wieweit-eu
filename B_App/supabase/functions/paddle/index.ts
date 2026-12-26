// Edge Function „paddle“ (Sprint 06b, odluke Kresimira 20. 11. 2026): webhook Paddlea → prava pristupa (entitlements).
// POST /functions/v1/paddle – šalje samo Paddle (bez JWT-a; verify_jwt = false u config.toml), zaglavlje Paddle-Signature.
// Potpis se provjerava s PADDLE_WEBHOOK_SECRET; događaj obrađuje baza (public.paddle_ereignis): svaki event_id samo
// jednom, stariji događaj od već primijenjenog se preskače, abo → entitlement_key 'abo' (source abo).
// Korisnik dolazi iz custom_data.user_id (igra ga šalje u checkout) ili iz već postojeće pretplate.
// Sprint 105-02: odobren povrat (adjustment.created / .updated) – prije baze se dohvaća naplata, da se zna razdoblje; pun povrat za tekuće
// razdoblje gasi pristup u bazi, a pretplatu odmah otkazujemo ovdje. Ne uspije li otkaz → 500, Paddle šalje ponovno i pokušava se opet.
// Odgovor 200 = primljeno (i 'doppelt'/'ignoriert'); 5xx = Paddle pokušava ponovno.
import { createClient } from "npm:@supabase/supabase-js@2";
import { PaddleFehler, paddleApi, signaturPruefen } from "../_shared/paddle.ts";

function geheimerSchluessel(): string {
  const roh = Deno.env.get("SUPABASE_SECRET_KEYS");
  if (roh) {
    try {
      const k = JSON.parse(roh) as Record<string, string>;
      const v = k.default ?? Object.values(k)[0];
      if (v) return v;
    } catch {
      // pada na stari ključ
    }
  }
  return Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
}
const admin = createClient(Deno.env.get("SUPABASE_URL")!, geheimerSchluessel(), {
  auth: { persistSession: false, autoRefreshToken: false },
});

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });

async function aboBeenden(abo: string) {
  const pfad = `/subscriptions/${encodeURIComponent(abo)}`;
  try {
    await paddleApi(`${pfad}/cancel`, { effective_from: "immediately" });
  } catch (e) {
    // već otkazana pretplata nije greška
    const s = await paddleApi<{ data: { status: string } }>(pfad).catch(() => null);
    if (s?.data.status !== "canceled") throw e;
  }
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ fehler: "Nur POST" }, 405);
  const geheim = Deno.env.get("PADDLE_WEBHOOK_SECRET");
  if (!geheim) return json({ fehler: "nicht eingerichtet" }, 503);
  const roh = await req.text(); // sirovo tijelo – potpis vrijedi samo za neizmijenjen tekst
  if (!(await signaturPruefen(roh, req.headers.get("Paddle-Signature"), geheim))) return json({ fehler: "Signatur" }, 401);
  // deno-lint-ignore no-explicit-any
  let ev: any;
  try {
    ev = JSON.parse(roh);
  } catch {
    return json({ fehler: "JSON" }, 400);
  }
  if (typeof ev?.event_id !== "string" || typeof ev?.event_type !== "string" || typeof ev?.occurred_at !== "string")
    return json({ fehler: "Ereignis unvollständig" }, 400);
  const anpassung = ev.event_type === "adjustment.created" || ev.event_type === "adjustment.updated";
  const d = ev.data ?? {};
  let tx: unknown = null;
  if (anpassung && d.action === "refund" && d.status === "approved" && d.subscription_id && d.transaction_id) {
    try {
      tx = (await paddleApi<{ data: unknown }>(`/transactions/${encodeURIComponent(d.transaction_id)}`)).data;
    } catch (e) {
      console.error("paddle transaktion", ev.event_id, e instanceof PaddleFehler ? e.message : String(e));
      return json({ fehler: "Paddle" }, 500);
    }
  }
  const { data, error } = await admin.rpc("paddle_ereignis", { p: ev, p_tx: tx });
  if (error) {
    console.error("paddle_ereignis", ev.event_id, error.message);
    return json({ fehler: "Datenbank" }, 500);
  }
  if (anpassung && typeof d.id === "string") {
    const { data: abo, error: e1 } = await admin.rpc("paddle_kuendigung_offen", { p_adjustment: d.id });
    if (e1) return json({ fehler: "Datenbank" }, 500);
    if (abo) {
      try {
        await aboBeenden(abo as string);
      } catch (e) {
        console.error("paddle kuendigung", ev.event_id, e instanceof PaddleFehler ? e.message : String(e));
        return json({ fehler: "Kündigung" }, 500);
      }
      const { error: e2 } = await admin.rpc("paddle_kuendigung_fertig", { p_adjustment: d.id });
      if (e2) return json({ fehler: "Datenbank" }, 500);
    }
  }
  console.log("paddle", ev.event_type, ev.event_id, data);
  return json({ ok: true, ergebnis: data });
});
