// Edge Function „vertrag“ (Sprint 105-10): otkaz i odustanak bez prijave (§ 312k i § 356a BGB).
// POST /functions/v1/vertrag – šalje Worker (worker/src/vertrag.ts, obrasci /cancel/ i /withdraw/); verify_jwt = false.
// Redoslijed: 1. izjava u bazu, 2. pretplata po e-pošti, 3. otkaz u Paddleu (samo D5), 4. potvrda e-poštom, 5. dojava Kresimiru.
// D5 (Kresimir 24. 12. 2026): sam se provodi samo redovni otkaz kad e-pošta odgovara točno jednoj pretplati, i to na kraj plaćenog
// razdoblja; platitelj ga može poništiti. Sve ostalo (izvanredni otkaz, odustanak, određeni dan, nijedna ili više pretplata) radi Kresimir.
// Što je nađeno piše samo u e-pošti vlasniku, nikad u odgovoru stranici – inače bi se moglo provjeravati tko ima pretplatu.
// Ključ Paddlea treba customer.read, subscription.read i subscription.write; bez njih izjava ostaje otvorena u adminu.
import { createClient } from "npm:@supabase/supabase-js@2";
import { PaddleFehler, paddleApi } from "../_shared/paddle.ts";

const MAIL_VON = "noreply@mail.wieweit.com";
const MAIL_AN = "kontakt@wieweit.com";
const PLANE = ["solo_monat", "solo_jahr", "family_monat", "family_jahr", "unbekannt"];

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
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });

type Eingabe = {
  nr: string;
  art: "kuendigung" | "widerruf";
  weise: "ordentlich" | "ausserordentlich" | null;
  grund: string | null;
  name: string;
  email: string;
  plan: string;
  zum: "frueh" | "periode" | "datum" | null;
  zum_datum: string | null;
  sprache: string;
  zone: string;
};

// jedan redak bez upravljačkih znakova
const zeile = (x: unknown, max: number) => (typeof x === "string" ? x : "").replace(/[\p{Cc}\p{Cf}\u2028\u2029]+/gu, " ").replace(/\s+/g, " ").trim().slice(0, max);
const zoneOk = (z: string) => {
  try {
    new Intl.DateTimeFormat("en", { timeZone: z });
    return !!z;
  } catch {
    return false;
  }
};

function pruefen(x: Record<string, unknown>): Eingabe | string {
  const nr = zeile(x.nr, 40);
  if (!/^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(nr)) return "nr";
  const art = x.art === "kuendigung" || x.art === "widerruf" ? x.art : null;
  if (!art) return "art";
  const name = zeile(x.name, 100);
  if (!name) return "name";
  const email = zeile(x.email, 255);
  // bez zareza i razmaka: Paddle zarez čita kao popis adresa
  if (!/^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>"]{2,}$/.test(email)) return "email";
  const plan = PLANE.includes(x.plan as string) ? (x.plan as string) : "unbekannt";
  const k = art === "kuendigung";
  const weise = !k ? null : x.weise === "ausserordentlich" ? "ausserordentlich" : "ordentlich";
  const grund = weise === "ausserordentlich" ? zeile(x.grund, 1000) : "";
  if (weise === "ausserordentlich" && !grund) return "grund";
  const zum = !k ? null : x.zum === "periode" || x.zum === "datum" ? x.zum : "frueh";
  const datum = zeile(x.zum_datum, 10);
  if (zum === "datum" && (!/^20\d\d-\d\d-\d\d$/.test(datum) || Number.isNaN(Date.parse(datum)) || new Date(datum).toISOString().slice(0, 10) !== datum)) return "datum";
  const sprache = /^[a-z]{2,3}-[A-Z]{2}$/.test(String(x.sprache)) ? String(x.sprache) : "en-GB";
  const zone = zeile(x.zone, 60);
  return { nr, art, weise, grund: grund || null, name, email, plan, zum, zum_datum: zum === "datum" ? datum : null, sprache, zone: zoneOk(zone) ? zone : "Europe/Berlin" };
}

// ───────────── pretplate ─────────────
type Abo = {
  id: string;
  status: string;
  first_billed_at: string | null;
  current_billing_period: { starts_at: string; ends_at: string } | null;
  billing_cycle: { interval: string; frequency: number } | null;
  scheduled_change: { action: string; effective_at: string } | null;
};
async function aboSuchen(email: string): Promise<Abo[]> {
  const adressen = [...new Set([email, email.toLowerCase()])].map(encodeURIComponent).join(",");
  const kunden = (await paddleApi<{ data: { id: string }[] }>(`/customers?email=${adressen}`)).data.map((k) => k.id);
  const abos = kunden.length
    ? (await paddleApi<{ data: Abo[] }>(`/subscriptions?customer_id=${kunden.map(encodeURIComponent).join(",")}&status=active,past_due,paused,trialing&per_page=50`)).data
    : [];
  const { data, error } = await admin.rpc("vertrag_abos", { p_email: email });
  if (error) throw new Error(error.message);
  for (const id of data as string[]) {
    if (abos.some((a) => a.id === id)) continue;
    const a = (await paddleApi<{ data: Abo }>(`/subscriptions/${encodeURIComponent(id)}`)).data;
    if (a.status !== "canceled") abos.push(a);
  }
  return abos;
}
const plusMonat = (d: Date) => {
  const n = new Date(d);
  n.setUTCMonth(n.getUTCMonth() + 1);
  if (n.getUTCDate() !== d.getUTCDate()) n.setUTCDate(0); // 31. 1. → 28. 2.
  return n;
};
type Ergebnis = { abos: string[]; paddle_abo?: string; ende?: string; ergebnis: string; erledigt?: boolean };
async function ausfuehren(e: Eingabe, am: string): Promise<Ergebnis> {
  let abos: Abo[] = [];
  try {
    abos = await aboSuchen(e.email);
    const ids = abos.map((a) => a.id);
    if (!abos.length) return { abos: ids, ergebnis: "kein_abo" };
    if (abos.length > 1) return { abos: ids, ergebnis: "mehrere" };
    const a = abos[0];
    const erg = { abos: ids, paddle_abo: a.id };
    if (e.art === "widerruf" || e.weise !== "ordentlich" || e.zum === "datum" || !["active", "trialing"].includes(a.status)) return { ...erg, ergebnis: "von_hand" };
    // godišnja nakon produljenja: najraniji dan je mjesec dana nakon izjave, uz povrat ostatka (uvjeti 6)
    const beginn = a.current_billing_period ? Date.parse(a.current_billing_period.starts_at) : NaN;
    const verlaengert = a.billing_cycle?.interval === "year" && !!a.first_billed_at && beginn - Date.parse(a.first_billed_at) > 86400e3;
    const schon = a.scheduled_change?.action === "cancel" ? a.scheduled_change.effective_at : null;
    const neu = schon
      ? null
      : (await paddleApi<{ data: Abo }>(`/subscriptions/${encodeURIComponent(a.id)}/cancel`, { effective_from: "next_billing_period" })).data;
    const ende = schon ?? neu?.scheduled_change?.effective_at ?? a.current_billing_period?.ends_at;
    const frist = plusMonat(new Date(am)).toISOString();
    if (e.zum === "frueh" && verlaengert && ende && Date.parse(frist) < Date.parse(ende)) return { ...erg, ende: frist, ergebnis: "monatsfrist" };
    return { ...erg, ende, ergebnis: schon ? "schon_beendet" : "beendet", erledigt: true };
  } catch (x) {
    console.error("vertrag paddle", x instanceof PaddleFehler ? x.message : String(x));
    return { abos: abos.map((a) => a.id), paddle_abo: abos.length === 1 ? abos[0].id : undefined, ergebnis: "paddle_fehler" };
  }
}

// ───────────── potvrda ─────────────
// tekstovi igre (ui_texte) na jeziku obrasca, inače engleski, inače njemački
async function texte(sprache: string) {
  const { data, error } = await admin.from("ui_texte").select("schluessel,sprache,wert").eq("bereich", "spiel").eq("aktiv", true).like("schluessel", "vertrag.%").in("sprache", [sprache, "en-GB", "de-DE"]);
  if (error) throw new Error(error.message);
  const z = (data ?? []) as { schluessel: string; sprache: string; wert: unknown }[];
  return (k: string, v: Record<string, string> = {}) => {
    const w = [sprache, "en-GB", "de-DE"].map((s) => z.find((r) => r.schluessel === `vertrag.${k}` && r.sprache === s)?.wert).find((x) => typeof x === "string") as string | undefined;
    return (w ?? k).replace(/\{(\w+)\}/g, (m, n) => v[n] ?? m);
  };
}
// upisani tekst u e-pošti ne smije postati poveznica (tuđa adresa + naša pošta = mamac)
const ohneLink = (s: string) => s.replace(/([\p{L}\p{N}])([.:])(?=[\p{L}\p{N}/])/gu, "$1$2 ").replace(/\/\//g, "/ /").replace(/@/g, " (at) ");
// srpski tekstovi su latinicom, Intl bi inače pisao ćirilicu
const intl = (e: Eingabe) => [e.sprache.replace(/^sr-/, "sr-Latn-"), "en-GB"];
const datum = (iso: string, e: Eingabe) => new Intl.DateTimeFormat(intl(e), { dateStyle: "long", timeZone: e.zone }).format(new Date(iso));

function bestaetigung(t: Awaited<ReturnType<typeof texte>>, e: Eingabe, id: number, am: string, f: (s: string) => string) {
  const uhr = new Intl.DateTimeFormat(intl(e), { dateStyle: "long", timeStyle: "long", timeZone: e.zone }).format(new Date(am));
  const plan = e.plan === "unbekannt" ? t("plan_unbekannt") : `${e.plan.startsWith("family") ? "Family" : "Solo"}, ${t(e.plan.endsWith("jahr") ? "jaehrlich" : "monatlich")}`;
  const z: [string, string][] = [
    [t("b_nr"), String(id)],
    [t("b_eingang"), uhr],
    [t("b_erklaerung"), t(e.art === "widerruf" ? "b_widerruf" : e.weise === "ausserordentlich" ? "ausserordentlich" : "ordentlich")],
    [t("b_vertrag"), `WieWeit? ${plan}`],
    [t("name"), f(e.name)],
    [t("email"), e.email],
  ];
  if (e.grund) z.push([t("grund"), f(e.grund)]);
  if (e.art === "kuendigung")
    z.push([t("zum"), e.zum === "datum" ? new Intl.DateTimeFormat(intl(e), { dateStyle: "long", timeZone: "UTC" }).format(new Date(e.zum_datum!)) : t(e.zum === "periode" ? "zum_periode" : "zum_frueh")]);
  return z;
}
function ausgang(t: Awaited<ReturnType<typeof texte>>, e: Eingabe, r: Ergebnis): string[] {
  // datum u nekim jezicima već završava točkom (hr „2027.“, bg „г.“)
  const ende = () => t("m_ende", { datum: datum(r.ende!, e) }).replace(/\.\.(?=\s|$)/g, ".");
  if (r.ergebnis === "beendet" || r.ergebnis === "schon_beendet") return [ende(), t("m_nicht_du")];
  if (r.ergebnis === "monatsfrist") return [ende(), t("m_frist"), t("m_nicht_du")];
  if (r.ergebnis === "kein_abo") return [t("m_kein_abo")];
  return [t("m_von_hand")];
}

async function mail(an: string, betreff: string, text: string) {
  const key = Deno.env.get("SCW_SECRET_KEY");
  const projekt = Deno.env.get("SCW_PROJECT_ID");
  if (!key || !projekt) throw new Error("SCW_SECRET_KEY / SCW_PROJECT_ID fehlt");
  const res = await fetch("https://api.scaleway.com/transactional-email/v1alpha1/regions/fr-par/emails", {
    method: "POST",
    headers: { "X-Auth-Token": key, "Content-Type": "application/json" },
    body: JSON.stringify({ from: { email: MAIL_VON, name: "WieWeit?" }, to: [{ email: an }], subject: betreff, text, project_id: projekt }),
  });
  if (!res.ok) throw new Error(`Scaleway ${res.status}: ${(await res.text()).slice(0, 200)}`);
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ fehler: "methode" }, 405);
  const roh = await req.text();
  if (roh.length > 10000) return json({ fehler: "zu_lang" }, 413);
  let e: Eingabe | string;
  try {
    e = pruefen(JSON.parse(roh));
  } catch {
    return json({ fehler: "json" }, 400);
  }
  if (typeof e === "string") return json({ fehler: "feld", feld: e }, 400);

  // 1. izjava je primljena čim je u bazi
  const { data: v, error } = await admin.rpc("vertrag_neu", { p: e });
  if (error) {
    console.error("vertrag_neu", error.message);
    return json({ fehler: "datenbank" }, 500);
  }
  if (v.fehler) return json({ fehler: v.fehler }, 429);
  const id = v.id as number;
  // isti obrazac poslan ponovno: potvrda onoga što je prvi put upisano
  if (!v.neu) for (const k of ["art", "weise", "grund", "name", "email", "plan", "zum", "zum_datum", "sprache", "zone"] as const) (e as Record<string, unknown>)[k] = v[k];

  let versandt = !!v.mail_am;
  let zeilen: [string, string][] = [];
  try {
    if (v.neu) {
      // 2. + 3.
      const r = await ausfuehren(e, v.am);
      // 105-11: kod mjesec dana baza gasi pristup i vraća dan koji stvarno vrijedi (ranija izjava ne pomiče se)
      const { data: tag, error: e1 } = await admin.rpc("vertrag_ergebnis", { p_id: id, p: r });
      if (e1) console.error("vertrag_ergebnis", e1.message);
      else if (r.ergebnis === "monatsfrist" && typeof tag === "string") r.ende = tag;
      // 4.
      const t = await texte(e.sprache);
      if (v.mail) {
        const dank = t(e.art === "widerruf" ? "dank_w" : "dank_k");
        const text = [dank, bestaetigung(t, e, id, v.am, ohneLink).map(([a, b]) => `${a}: ${b}`).join("\n"), ...ausgang(t, e, r), t("m_fragen")].join("\n\n");
        try {
          await mail(e.email, `WieWeit? – ${dank}`, text);
          versandt = true;
          await admin.rpc("vertrag_ergebnis", { p_id: id, p: { mail: true } });
        } catch (x) {
          console.error("vertrag mail", id, String(x));
        }
      }
      // 5. bez imena i adrese
      if (v.mail)
        await mail(MAIL_AN, `Wie weit? ${e.art === "widerruf" ? "Widerruf" : "Kündigung"} #${id}: ${r.erledigt ? "automatisch erledigt" : "bitte bearbeiten"}`, `Ergebnis: ${r.ergebnis}\nBestätigung per E-Mail: ${versandt ? "gesendet" : "NICHT gesendet"}\n\nhttps://admin.wieweit.com/betrieb/system/`).catch((x) => console.error("vertrag dojava", id, String(x)));
    }
    zeilen = bestaetigung(await texte(e.sprache), e, id, v.am, (s) => s);
  } catch (x) {
    console.error("vertrag", id, String(x)); // izjava je u bazi – stranica ipak dobiva broj i vrijeme
  }
  return json({ ok: true, id, am: v.am, zeilen, mail: versandt });
});
