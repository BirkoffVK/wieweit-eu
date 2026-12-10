// Fahrgast (Sprint 02e, odluke Kresimira 18. 11. 2026): provjera Spitznamea i mjesta na serveru.
// Pravo ime ne pitamo nikad; bez Spitznamea javno ime je „Fahrgast-“ + 8 znamenki (profiles.fahrgast_nr).
// Ova datoteka se uređuje ovdje (nije kopija iz web/lib).
// 78-00k (Kresimir 10. 12. 2026: sadržaj bez builda): zabranjene riječi (spitzname_sperre) i mjesta zavičaja (heimat_orte) iz baze –
// dopuna u bazi djeluje bez deploya Edgea (popis riječi 60 s cache).
import type { SupabaseClient } from "npm:@supabase/supabase-js@2";

export const SPITZNAME_MIN = 3;
export const SPITZNAME_MAX = 20;

// rezervirano (zamjena za službene uloge) i grube riječi; provjera na normaliziranom tekstu (umlauti → ae/oe/ue,
// brojke kao slova: 0→o, 1→i, 3→e, 4→a, 5→s, 7→t). Popisi u bazi (spitzname_sperre): reserviert (početak imena),
// irgendwo (bilo gdje, i spojeno), anfang (samo početak riječi – inače bi blokirali Marschall, Churer, Torpedo …).
// Namjerno NE: „sieg“, „heil“, „jude“, „sex“, „dick“ – blokirali bi Siegen, Heilbronn, Judenburg, Sexten, Dickens.
type Sperre = { reserviert: string[]; irgendwo: string[]; anfang: string[] };
let SPERRE: { t: number; d: Sperre } | null = null;
async function sperreLaden(db: SupabaseClient): Promise<Sperre> {
  if (SPERRE && Date.now() - SPERRE.t < 60000) return SPERRE.d;
  const { data, error } = await db.from("spitzname_sperre").select("wort, art");
  if (error) {
    if (SPERRE) return SPERRE.d;
    throw new Error(error.message);
  }
  const d: Sperre = { reserviert: [], irgendwo: [], anfang: [] };
  for (const r of (data ?? []) as { wort: string; art: keyof Sperre }[]) d[r.art]?.push(r.wort);
  SPERRE = { t: Date.now(), d };
  return d;
}

function normal(s: string): string {
  return s
    .toLowerCase()
    .replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
    .normalize("NFD").replace(/\p{M}/gu, "")
    .replace(/0/g, "o").replace(/1/g, "i").replace(/3/g, "e").replace(/4/g, "a").replace(/5/g, "s").replace(/7/g, "t")
    .replace(/[^a-z]/g, "");
}

// Sprint 37: greška za igrača kao KOD (+ vrijednosti); tekst je u igri (web/texte/<jezik>.json → server.<kod>)
export class FgFehler extends Error {
  constructor(code: string, public werte?: Record<string, string | number>) {
    super(code);
  }
}

// vraća očišćeni Spitzname, null (= natrag na Fahrgast-broj) ili baca kod greške za igrača
export async function spitznamePruefen(db: SupabaseClient, roh: unknown): Promise<string | null> {
  if (roh == null) return null;
  if (typeof roh !== "string") throw new FgFehler("spitzname_ungueltig");
  const s = roh.normalize("NFC").replace(/\s+/g, " ").trim();
  if (!s) return null;
  if (s.length < SPITZNAME_MIN || s.length > SPITZNAME_MAX)
    throw new FgFehler("spitzname_laenge", { min: SPITZNAME_MIN, max: SPITZNAME_MAX });
  if (!/^[\p{L}\p{N}](?:[\p{L}\p{N} ._-]*[\p{L}\p{N}])?$/u.test(s))
    throw new FgFehler("spitzname_zeichen");
  const n = normal(s);
  const woerter = s.split(/[\s._-]+/).map(normal).filter(Boolean);
  const S = await sperreLaden(db);
  if (S.reserviert.some((w) => n.startsWith(w))) throw new FgFehler("spitzname_reserviert");
  // Sprint 29: zadano ime je „Gast-123456“ – Spitzname ne smije izgledati tako
  if (/^gast[\s._-]*\d/i.test(s)) throw new FgFehler("spitzname_reserviert");
  if (S.irgendwo.some((w) => n.includes(w)) || woerter.some((t) => S.anfang.some((w) => t.startsWith(w))))
    throw new FgFehler("spitzname_anderer");
  return s;
}

// Ort: oba prazna (Zuhause) ili postojeće mjesto iz popisa (GeoNames); region „DE|BW“
export async function ortPruefen(db: SupabaseClient, ort: unknown, region: unknown): Promise<{ ort: string | null; region: string | null }> {
  if ((ort == null || ort === "") && (region == null || region === "")) return { ort: null, region: null };
  if (typeof ort !== "string" || typeof region !== "string") throw new FgFehler("ort_ungueltig");
  const [land, r] = region.split("|");
  const { data, error } = await db.from("heimat_orte").select("name").eq("land", land ?? "").eq("region", r ?? "").eq("name", ort).maybeSingle();
  if (error) throw new Error(error.message);
  if (!data) throw new FgFehler("ort_unbekannt");
  return { ort, region: `${land}|${r}` };
}
