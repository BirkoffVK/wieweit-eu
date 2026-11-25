// Fahrgast (Sprint 02e, odluke Kresimira 18. 11. 2026): provjera Spitznamea i mjesta na serveru.
// Pravo ime ne pitamo nikad; bez Spitznamea javno ime je „Fahrgast-“ + 8 znamenki (profiles.fahrgast_nr).
// Ova datoteka se uređuje ovdje (nije kopija iz web/lib).
import { ORTE, REGIONEN } from "./orte.ts";

export const SPITZNAME_MIN = 3;
export const SPITZNAME_MAX = 20;

// rezervirano (zamjena za službene uloge) i grube riječi; provjera na normaliziranom tekstu (umlauti → ae/oe/ue,
// brojke kao slova: 0→o, 1→i, 3→e, 4→a, 5→s, 7→t). Popisi se mogu dopunjavati.
const RESERVIERT = ["fahrgast", "wieweit", "dabrory", "admin", "moderator", "support", "kontakt", "offiziell", "system"];
// bilo gdje u imenu (i spojeno preko razmaka/točaka)
const SPERRE_IRGENDWO = [
  "fick", "fuck", "fotze", "wichs", "schlampe", "schwuchtel", "missgeburt", "nutte", "hitler", "siegheil",
  "heilhitler", "ss88", "hh88", "kanake", "nigg", "zigeuner", "kinderf", "paedo", "vagina", "muschi", "pussy", "kokain",
];
// samo na početku riječi – inače bi blokirali Marschall, Churer, Torpedo …
const SPERRE_ANFANG = ["arsch", "hure", "pedo", "neger", "spast", "nazi", "porn", "penis", "titten", "bitch", "cunt", "whore", "retard"];
// namjerno NE: „sieg“, „heil“, „jude“, „sex“, „dick“ – blokirali bi Siegen, Heilbronn, Judenburg, Sexten, Dickens

function normal(s: string): string {
  return s
    .toLowerCase()
    .replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
    .normalize("NFD").replace(/\p{M}/gu, "")
    .replace(/0/g, "o").replace(/1/g, "i").replace(/3/g, "e").replace(/4/g, "a").replace(/5/g, "s").replace(/7/g, "t")
    .replace(/[^a-z]/g, "");
}

// vraća očišćeni Spitzname, null (= natrag na Fahrgast-broj) ili baca poruku za igrača
export function spitznamePruefen(roh: unknown): string | null {
  if (roh == null) return null;
  if (typeof roh !== "string") throw new Error("Ungültiger Spitzname");
  const s = roh.normalize("NFC").replace(/\s+/g, " ").trim();
  if (!s) return null;
  if (s.length < SPITZNAME_MIN || s.length > SPITZNAME_MAX)
    throw new Error(`Der Spitzname braucht ${SPITZNAME_MIN} bis ${SPITZNAME_MAX} Zeichen.`);
  if (!/^[\p{L}\p{N}](?:[\p{L}\p{N} ._-]*[\p{L}\p{N}])?$/u.test(s))
    throw new Error("Erlaubt sind Buchstaben, Ziffern, Leerzeichen, Punkt, Bindestrich und Unterstrich.");
  const n = normal(s);
  const woerter = s.split(/[\s._-]+/).map(normal).filter(Boolean);
  if (RESERVIERT.some((w) => n.startsWith(w))) throw new Error("Dieser Spitzname ist reserviert.");
  // Sprint 29: zadano ime je „Gast-123456“ – Spitzname ne smije izgledati tako
  if (/^gast[\s._-]*\d/i.test(s)) throw new Error("Dieser Spitzname ist reserviert.");
  if (SPERRE_IRGENDWO.some((w) => n.includes(w)) || woerter.some((t) => SPERRE_ANFANG.some((w) => t.startsWith(w))))
    throw new Error("Bitte wähle einen anderen Spitznamen.");
  return s;
}

// Ort: oba prazna (Zuhause) ili postojeće mjesto iz popisa (GeoNames); region „DE|BW“
export function ortPruefen(ort: unknown, region: unknown): { ort: string | null; region: string | null } {
  if ((ort == null || ort === "") && (region == null || region === "")) return { ort: null, region: null };
  if (typeof ort !== "string" || typeof region !== "string") throw new Error("Ungültiger Ort");
  const [land, r] = region.split("|");
  if (!REGIONEN[land]?.[r] || !ORTE.has(`${land}|${r}|${ort}`)) throw new Error("Diesen Ort kennen wir nicht.");
  return { ort, region: `${land}|${r}` };
}
