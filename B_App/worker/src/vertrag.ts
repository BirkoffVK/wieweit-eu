// Sprint 105-10 (24. 12. 2026): otkaz (§ 312k BGB) i odustanak (§ 356a BGB) bez prijave.
//   /cancel/    „Verträge hier kündigen“      /withdraw/   „Vertrag widerrufen“   (poveznice na dnu svake stranice)
// GET = obrazac (radi i bez JavaScripta), POST = predaja Edge funkciji „vertrag“ (upis u bazu, Paddle, e-pošta) i potvrda na ekranu.
// Nikad u cache: svaki obrazac nosi svoju oznaku (nr), isti obrazac poslan dvaput = jedna izjava. IP adresa se nikamo ne sprema;
// ograničenje po IP-u broji Cloudflare u memoriji (VERTRAG_LIMIT), ograničenje po e-pošti baza (vertrag_neu).
import { aktuelleSprache, t as T, type TextKey } from "./texte";
import { esc, rahmen, type Umgebung } from "./seiten";

type Art = "kuendigung" | "widerruf";
type Felder = Record<string, string>;
export type VertragEnv = {
  SUPABASE_URL: string;
  SUPABASE_PUBLISHABLE_KEY?: string;
  VERTRAG_LIMIT?: { limit(o: { key: string }): Promise<{ success: boolean }> };
};

/** stranica adrese i kanonska adresa (null = nije obrazac) */
export function vertragZiel(pfad: string): { art: Art; kanon: string } | null {
  const m = /^\/(cancel|withdraw)\/?$/.exec(pfad);
  return m ? { art: m[1] === "cancel" ? "kuendigung" : "widerruf", kanon: `/${m[1]}/` } : null;
}
/** poveznice u podnožju svih stranica */
export const vertragLinks = () => `<a href="/cancel/">${esc(T("vertrag.link_k"))}</a> · <a href="/withdraw/">${esc(T("abo.widerrufen"))}</a>`;

const titel = (art: Art) => T(art === "widerruf" ? "abo.widerrufen" : "vertrag.link_k");
const seite = (u: Umgebung, art: Art, html: string, status = 200) =>
  new Response(rahmen(u, { titel: `${titel(art)} – WieWeit?`, beschreibung: titel(art), pfad: art === "widerruf" ? "/withdraw/" : "/cancel/", index: true }, html), {
    status,
    headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY", "Referrer-Policy": "same-origin" },
  });

const PLANE: [string, string, TextKey][] = [
  ["solo_monat", "Solo", "vertrag.monatlich"],
  ["solo_jahr", "Solo", "vertrag.jaehrlich"],
  ["family_monat", "Family", "vertrag.monatlich"],
  ["family_jahr", "Family", "vertrag.jaehrlich"],
];
const heute = (zone: string) => new Intl.DateTimeFormat("sv-SE", { timeZone: zone }).format(new Date());

function formular(u: Umgebung, art: Art, f: Felder, zone: string, meldung = "", status = 200): Response {
  const k = art === "kuendigung";
  const radio = (name: string, wert: string, text: TextKey, standard: boolean, mehr = "") =>
    `<label class="vt-wahl"><input type="radio" name="${name}" value="${wert}"${(f[name] ? f[name] === wert : standard) ? " checked" : ""}> <span>${esc(T(text))}</span>${mehr}</label>`;
  const plan = f.plan ?? "unbekannt";
  return seite(
    u,
    art,
    `<section class="kachel vertrag"><h1>${esc(titel(art))}</h1>
<p>${esc(T(k ? "vertrag.intro" : "vertrag.hinweis_w"))}</p>${k ? "" : `<p class="leise klein">${esc(T("vertrag.intro"))}</p>`}
${meldung ? `<p class="hinweis" role="alert">${esc(meldung)}</p>` : ""}
<form method="post" action="${k ? "/cancel/" : "/withdraw/"}?sprache=${encodeURIComponent(aktuelleSprache())}">
<input type="hidden" name="nr" value="${esc(f.nr || crypto.randomUUID())}">
${
  k
    ? `<fieldset><legend>${esc(T("vertrag.art"))}</legend>${radio("weise", "ordentlich", "vertrag.ordentlich", true)}${radio("weise", "ausserordentlich", "vertrag.ausserordentlich", false)}
<label class="vt-feld vt-grund"><span>${esc(T("vertrag.grund"))}</span><textarea name="grund" rows="3" maxlength="1000">${esc(f.grund ?? "")}</textarea></label></fieldset>`
    : ""
}
<label class="vt-feld"><span>${esc(T("vertrag.name"))}</span><input name="name" required maxlength="100" autocomplete="name" value="${esc(f.name ?? "")}"></label>
<label class="vt-feld"><span>${esc(T("vertrag.email"))}</span><input name="email" type="email" required maxlength="255" autocomplete="email" value="${esc(f.email ?? "")}"></label>
<label class="vt-feld"><span>${esc(T("abo.abo"))}</span><select name="plan"><option value="unbekannt">${esc(T("vertrag.plan_unbekannt"))}</option>${PLANE.map(
      ([w, n, i]) => `<option value="${w}"${plan === w ? " selected" : ""}>${n}, ${esc(T(i))}</option>`
    ).join("")}</select></label>
${
  k
    ? `<fieldset><legend>${esc(T("vertrag.zum"))}</legend>${radio("zum", "frueh", "vertrag.zum_frueh", true)}${radio("zum", "periode", "vertrag.zum_periode", false)}${radio("zum", "datum", "vertrag.zum_datum", false, ` <input type="date" name="zum_datum" min="${heute(zone)}" aria-label="${esc(T("vertrag.zum_datum"))}" value="${esc(f.zum_datum ?? "")}">`)}
<p class="leise klein">${esc(T("vertrag.zum_hinweis"))}</p></fieldset>`
    : ""
}
<button class="knopf" type="submit">${esc(T(k ? "vertrag.knopf_k" : "vertrag.knopf_w"))}</button>
</form></section>`,
    status
  );
}

const FELD: Record<string, TextKey> = { name: "vertrag.name", email: "vertrag.email", grund: "vertrag.grund", datum: "vertrag.zum_datum" };

export async function vertragSeite(req: Request, env: VertragEnv, u: Umgebung, art: Art): Promise<Response> {
  const zone = (req as Request & { cf?: { timezone?: string } }).cf?.timezone || "Europe/Berlin";
  if (req.method !== "POST") return formular(u, art, {}, zone);
  if (Number(req.headers.get("Content-Length") ?? 0) > 20000) return formular(u, art, {}, zone, T("vertrag.fehler"), 413);
  const f: Felder = {};
  try {
    for (const [k, v] of await req.formData()) if (typeof v === "string") f[k] = v.slice(0, 1000);
  } catch {
    return formular(u, art, {}, zone, T("vertrag.fehler"), 400);
  }
  const ip = req.headers.get("CF-Connecting-IP") ?? "";
  if (ip && env.VERTRAG_LIMIT && !(await env.VERTRAG_LIMIT.limit({ key: ip }).catch(() => ({ success: true }))).success) return formular(u, art, f, zone, T("vertrag.fehler"), 429);

  type Antwort = { ok?: boolean; id?: number; am?: string; zeilen?: [string, string][]; mail?: boolean; fehler?: string; feld?: string };
  let r: Antwort = {};
  try {
    const x = await fetch(`${env.SUPABASE_URL}/functions/v1/vertrag`, {
      method: "POST",
      headers: { apikey: env.SUPABASE_PUBLISHABLE_KEY ?? "", "Content-Type": "application/json" },
      body: JSON.stringify({ ...f, art, sprache: aktuelleSprache(), zone }),
    });
    r = (await x.json()) as Antwort;
  } catch (e) {
    console.error("vertrag", e);
  }
  if (!r.ok) {
    if (r.fehler === "feld" && r.feld === "nr") return formular(u, art, { ...f, nr: "" }, zone, T("vertrag.fehler"), 400);
    if (r.fehler === "feld") return formular(u, art, f, zone, T("vertrag.fehler_feld", { feld: FELD[r.feld ?? ""] ? T(FELD[r.feld!]) : "" }), 400);
    return formular(u, art, f, zone, T(r.fehler === "zu_viele" ? "vertrag.fehler_viele" : "vertrag.fehler"), r.fehler === "zu_viele" ? 429 : 503);
  }
  const dank = T(art === "widerruf" ? "vertrag.dank_w" : "vertrag.dank_k");
  const zeilen = r.zeilen?.length ? r.zeilen : ([[T("vertrag.b_nr"), String(r.id)], [T("vertrag.b_eingang"), r.am ?? ""]] as [string, string][]);
  const datei = `WieWeit?\n${dank}\n\n${zeilen.map(([a, b]) => `${a}: ${b}`).join("\n")}\n\n${T("vertrag.m_fragen")}\n`;
  return seite(
    u,
    art,
    `<section class="kachel vertrag"><h1>${esc(dank)}</h1>
<table class="tabelle vt-beleg"><tbody>${zeilen.map(([a, b]) => `<tr><th scope="row">${esc(a)}</th><td>${esc(b)}</td></tr>`).join("")}</tbody></table>
<p>${esc(r.mail ? `${T("vertrag.per_mail")}${art === "kuendigung" ? ` ${T("vertrag.per_mail_ende")}` : ""}` : T("vertrag.mail_fehlt"))}</p>
<p><a class="knopf" download="WieWeit-${r.id}.txt" href="data:text/plain;charset=utf-8,${encodeURIComponent(datei).replace(/'/g, "%27")}">${esc(T("vertrag.speichern"))}</a></p>
<p class="leise klein">${esc(T("vertrag.m_fragen"))}</p></section>`
  );
}
