// Sprint 88-07 (Kresimir 14. 12. 2026): sustav čarobnjaka – svaki se pokazuje pri prvom ulasku u svoju funkciju, jednom;
// ponovno iz ❓ „Kako se igra“. Admin samo uključuje / isključuje cijeli čarobnjak (tablica carobnjaci).
// Viđeni: preglednik (wieweit:carobnjaci) + profil prijavljenog igrača (profiles.carobnjaci) – unija, da se ne ponavlja na drugom uređaju.
// Aktivni čarobnjak i korak: wieweit:carobnjak = {"id","k"}.
import { carobnjaciAktivLaden, carobnjaciProfilLaden, carobnjakProfilSetzen } from "./server";

export type CarobnjakId =
  | "willkommen" | "igra" | "duel" | "weiche" | "lernen" | "freunde" | "napredak" | "statistika" | "igre" | "odgovor" | "racun"
  | "hilfe"; // „hilfe“ = samo završni korak „❓“ (npr. nakon uvoda u Lernen)

const VIDJENI = "wieweit:carobnjaci";
const AKTIVAN = "wieweit:carobnjak";
export const CAROBNJAK_EVENT = "wieweit:carobnjak";

let aktivAdmin: Record<string, boolean> = {}; // iz baze; čarobnjak bez retka = uključen
let profilGeladen = false;

function lesen<T>(k: string, ersatz: T): T {
  try {
    const v = localStorage.getItem(k);
    return v == null ? ersatz : (JSON.parse(v) as T);
  } catch {
    return ersatz;
  }
}
function schreiben(k: string, v: unknown) {
  try {
    if (v == null) localStorage.removeItem(k);
    else localStorage.setItem(k, JSON.stringify(v));
  } catch {}
}
const melden = () => window.dispatchEvent(new Event(CAROBNJAK_EVENT));

/** stari zapisi (Sprint 27 uvod, vodič 88-02, Lernen 88-06, dobrodošlica 88-05) → viđeni čarobnjaci */
function preuzmiStaro(v: Set<string>) {
  try {
    const vodic = localStorage.getItem("wieweit:vodic");
    if (vodic === "gotov" || localStorage.getItem("wieweit:intro:gesehen")) v.add("igra");
    if (localStorage.getItem("wieweit:lernen_uvod")) v.add("lernen");
    if (localStorage.getItem("wieweit:willkommen") || localStorage.getItem("wieweit:intro:gesehen")) v.add("willkommen");
    if (vodic != null && vodic !== "gotov" && !localStorage.getItem(AKTIVAN)) schreiben(AKTIVAN, { id: "igra", k: Number(vodic) || 0 });
    localStorage.removeItem("wieweit:vodic");
  } catch {}
}

export function vidjeni(): Set<string> {
  const v = new Set(lesen<string[]>(VIDJENI, []));
  const prije = v.size;
  preuzmiStaro(v);
  if (v.size !== prije) schreiben(VIDJENI, [...v]);
  return v;
}
export const ukljucen = (id: CarobnjakId) => id === "hilfe" || aktivAdmin[id] !== false;
export const vidjen = (id: CarobnjakId) => vidjeni().has(id);
/** čarobnjak još treba pokazati: uključen i nije viđen */
export const otvoren = (id: CarobnjakId) => ukljucen(id) && !vidjen(id);

function vidjenUpisi(id: CarobnjakId) {
  const v = vidjeni();
  if (v.has(id)) return;
  v.add(id);
  schreiben(VIDJENI, [...v]);
  if (id !== "hilfe") carobnjakProfilSetzen(id, true); // „hilfe“ (oblačić kod ❓) pamti samo preglednik
}
export function oznaciVidjen(id: CarobnjakId) {
  vidjenUpisi(id);
  melden();
}

export type Stanje = { id: CarobnjakId; k: number } | null;
let sada: Stanje | undefined; // stanje ovog otvaranja igre; u pregledniku samo dok čarobnjak nije gotov
export const aktivan = (): Stanje => (sada !== undefined ? sada : lesen<Stanje>(AKTIVAN, null));
export function aktivanSetzen(s: Stanje) {
  sada = s;
  schreiben(AKTIVAN, s);
  melden();
}
/** 106-15 (P6): zadnji korak je na zaslonu – čarobnjak i oblačić ❓ su viđeni i kad ih igrač ne zatvori (pri sljedećem otvaranju se ne vraćaju) */
export function zadnjiPokazan(s: NonNullable<Stanje>, hilfe: boolean) {
  sada = s;
  vidjenUpisi(s.id);
  if (hilfe) vidjenUpisi("hilfe");
  schreiben(AKTIVAN, null);
}

/** ❓: čarobnjak ispočetka (makne „viđen“ – i iz profila) */
export function carobnjakNeu(id: CarobnjakId) {
  const v = vidjeni();
  v.delete(id);
  schreiben(VIDJENI, [...v]);
  carobnjakProfilSetzen(id, false);
  if (id === "lernen") schreiben("wieweit:lernen_uvod", null);
  aktivanSetzen(id === "lernen" ? null : { id, k: 0 });
}

/** pri pokretanju igre: uključeni iz baze, viđeni iz profila (unija s preglednikom; što profil nema, upisuje se) */
export async function carobnjaciLaden() {
  const a = await carobnjaciAktivLaden().catch(() => null);
  if (a) aktivAdmin = a;
  if (!profilGeladen) {
    const p = await carobnjaciProfilLaden().catch(() => null);
    if (p) {
      profilGeladen = true;
      const v = vidjeni();
      for (const id of v) if (id !== "hilfe" && !p.includes(id)) carobnjakProfilSetzen(id, true);
      for (const id of p) v.add(id);
      schreiben(VIDJENI, [...v]);
    }
  }
  melden();
}
