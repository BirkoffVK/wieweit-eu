// Sprint 107-04 (27. 12. 2026): tekstovi sučelja admina pamte se u pregledniku s verzijom iz baze (inhalt_verzija „texte“). Pri otvaranju se
// odmah pokaže zapamćeno; u pozadini se provjeri verzija i samo promijenjeno dočita (texteOsvjezi). Bez pamćenja – kao prije, izravno iz baze.
import { sb } from "./admin";
import { texteErgaenzen } from "@web/lib/texte";

type Art = "spiel" | "admin";
type Paket = Record<string, string>;
const PREFIX = "wieweit-admin:texte:";
const kljuc = (art: Art, s: string) => `${PREFIX}${art}:${s}`;

let VERZIJA: Promise<string> | null = null;
// jednom po otvaranju; čita se PRIJE tekstova, pa zapamćena verzija nikad nije novija od sadržaja
const verzija = () =>
  (VERZIJA ??= Promise.resolve(sb().rpc("inhalt_verzija_lesen")).then(({ data }) => String((data as Record<string, unknown> | null)?.texte ?? "")).catch(() => ""));

function lies(art: Art, s: string): { v: string; d: Paket } | null {
  try {
    const x = JSON.parse(localStorage.getItem(kljuc(art, s)) ?? "null") as { v?: unknown; d?: unknown } | null;
    return x && typeof x.v === "string" && x.d && typeof x.d === "object" ? { v: x.v, d: x.d as Paket } : null;
  } catch {
    return null;
  }
}
async function holen(art: Art, s: string): Promise<Paket | null> {
  const v = await verzija();
  const { data } = await sb().rpc(art === "spiel" ? "ui_texte_sprache" : "admin_ui_texte", { p_sprache: s });
  if (data && v)
    try {
      localStorage.setItem(kljuc(art, s), JSON.stringify({ v, d: data }));
    } catch {}
  return (data as Paket | null) ?? null;
}

const AUS_SPEICHER: { art: Art; s: string; v: string; json: string }[] = [];
let adminDa = false; // tekstovi admina su stigli (prije prijave ih baza ne daje)
export const adminTexteDa = () => adminDa;

export async function texteHolen(art: Art, s: string): Promise<Paket | null> {
  const g = lies(art, s);
  if (g) AUS_SPEICHER.push({ art, s, v: g.v, json: JSON.stringify(g.d) });
  const d = g ? g.d : await holen(art, s);
  if (art === "admin" && d) adminDa = true;
  return d;
}

/** nakon prikaza: ako je u bazi novija verzija, dočitaj zapamćene pakete; true = neki tekst je drukčiji (treba ponovno iscrtati) */
export async function texteOsvjezi(): Promise<boolean> {
  const stari = AUS_SPEICHER.splice(0);
  if (!stari.length) return false;
  const v = await verzija();
  if (!v) return false;
  const promjene = await Promise.all(
    stari
      .filter((x) => x.v !== v)
      .map(async (x) => {
        const d = await holen(x.art, x.s).catch(() => null);
        if (!d || JSON.stringify(d) === x.json) return false;
        texteErgaenzen(x.s, d);
        return true;
      }),
  );
  return promjene.some(Boolean);
}

/** odjava: tekstovi admina ne ostaju u pregledniku */
export function texteVergessen() {
  try {
    for (const k of Object.keys(localStorage)) if (k.startsWith(`${PREFIX}admin:`)) localStorage.removeItem(k);
  } catch {}
}
