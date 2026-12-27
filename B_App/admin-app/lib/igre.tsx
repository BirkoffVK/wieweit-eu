"use client";
// Sprint 107-08 / 107-09 (Kresimir 27. 12. 2026): nazivi igara i karata u adminu na jednom mjestu – samo prikaz, u bazi se ništa ne mijenja.
// Igra: nacionalna = naziv zemlje na jeziku sučelja admina (Austrija), KO i IR = njihov naziv (Europe, DACH); šifra sitno uz naziv.
// Karta: zemlja na svom jeziku (Ελλάδα) + šifra. Redoslijed svugdje isti: KO, IR, zemlje po nazivu.
// Izabrana karta pamti se u pregledniku i vrijedi na svim stranicama koje rade po karti; izbor igre u zaglavlju postavlja i kartu.
import { useCallback, useEffect, useRef, useState } from "react";
import { useAdmin } from "./admin";
import { abc } from "./abc";
import { landEigenName, t, textDa } from "@web/lib/texte";

export type Razina = "ko" | "ir" | "nac";
export const RAZINE_RED: Razina[] = ["ko", "ir", "nac"];
/** karta iz šifre igre (IG004-K-AT-L-at → AT, IG002-K-IR-DACH-L-de → IR-DACH); nacionalna liga na IR karti → njezina zemlja (MT) */
export const kartaIgre = (igra: string): string => /^IG\d+-K-(.+)-L-[a-z]+$/.exec(igra)?.[1] ?? "";
export const razinaKarte = (karta: string): Razina => (karta.startsWith("KO-") ? "ko" : karta.startsWith("IR-") ? "ir" : "nac");
const landName = (land: string) => (textDa(`land.${land}`) ? t(`land.${land}` as Parameters<typeof t>[0]) : land);

const IMENA = new Map<string, string>();
/** nazivi iz admin_ich – da stranica koja zna samo šifru igre pokaže i njezin naziv */
export function igreMerken(liste: { id: string; name: string }[]) {
  for (const s of liste) IMENA.set(s.id, s.name);
}
export function igraNaziv(igra: string, naziv?: string | null): string {
  const k = kartaIgre(igra);
  if (/^[A-Z]{2}$/.test(k)) return landName(k);
  return naziv || IMENA.get(igra) || k || igra;
}
/** naziv i sitna šifra (ćelija tablice, naslov) */
export function IgraIme({ id, naziv }: { id: string; naziv?: string | null }) {
  const n = igraNaziv(id, naziv);
  return (
    <>
      {n} {n !== id && <span className="a-leise a-klein a-nw">{id}</span>}
    </>
  );
}
/** za <option> i rečenice: „Austrija (IG004-K-AT-L-at)“ */
export const igraTekst = (igra: string, naziv?: string | null) => {
  const n = igraNaziv(igra, naziv);
  return n === igra ? igra : `${n} (${igra})`;
};
/** KO, IR, nacionalne – svaka skupina po nazivu */
export const igreRedom = <T,>(liste: readonly T[] | null | undefined, id: (x: T) => string, naziv?: (x: T) => string | null | undefined): T[] =>
  RAZINE_RED.flatMap((r) =>
    abc(
      (liste ?? []).filter((x) => razinaKarte(kartaIgre(id(x))) === r),
      (x) => igraNaziv(id(x), naziv?.(x)),
    ),
  );

// ---------- karte ----------
export type KartaOpcija = { kod: string; naziv?: string | null; aktiv?: boolean };
export const kartaNaziv = (kod: string, naziv?: string | null) => (/^[A-Z]{2}$/.test(kod) ? (landEigenName(kod) ?? naziv ?? kod) : naziv || kod);
/** po čemu se karta traži: šifra, naziv na svom jeziku, naziv iz baze i naziv na jeziku sučelja */
export const kartaTrazi = (k: KartaOpcija) => `${k.kod} ${kartaNaziv(k.kod, k.naziv)} ${k.naziv ?? ""} ${/^[A-Z]{2}$/.test(k.kod) ? landName(k.kod) : ""}`.toLowerCase();
export const karteRedom = <T extends KartaOpcija>(liste: readonly T[]): T[] =>
  RAZINE_RED.flatMap((r) =>
    abc(
      liste.filter((x) => razinaKarte(x.kod) === r),
      (x) => kartaNaziv(x.kod, x.naziv),
    ),
  );

const KARTA_SPEICHER = "wieweit-admin:karta";
export function gemerkteKarta(): string {
  try {
    return localStorage.getItem(KARTA_SPEICHER) ?? "";
  } catch {
    return "";
  }
}
export function karteMerken(karta: string) {
  try {
    if (karta) localStorage.setItem(KARTA_SPEICHER, karta);
  } catch {}
}

/** izabrana karta stranice: adresa (?karta=AT) → zapamćena → prva s popisa; druga igra u zaglavlju postavlja njezinu kartu (ako je na popisu) */
export function useKarta(karten: readonly KartaOpcija[]): [string, (k: string) => void] {
  const { spiel } = useAdmin();
  const [karta, setKarta] = useState("");
  const prije = useRef(spiel);
  const adresa = useRef(true); // adresa vrijedi samo pri otvaranju
  const popis = karteRedom(karten).map((k) => k.kod);
  const kljuc = popis.join(" ");
  useEffect(() => {
    const kodovi = kljuc ? kljuc.split(" ") : [];
    if (!kodovi.length) return;
    const drugaIgra = prije.current !== spiel;
    prije.current = spiel;
    const izAdrese = adresa.current ? new URLSearchParams(window.location.search).get("karta")?.toUpperCase() : undefined;
    adresa.current = false;
    if (izAdrese && kodovi.includes(izAdrese)) {
      karteMerken(izAdrese);
      return setKarta(izAdrese);
    }
    const g = gemerkteKarta();
    setKarta((alt) => (alt && kodovi.includes(alt) && !drugaIgra ? alt : kodovi.includes(g) ? g : alt && kodovi.includes(alt) ? alt : kodovi[0]));
  }, [kljuc, spiel]);
  const postavi = useCallback((k: string) => {
    setKarta(k);
    karteMerken(k);
    const u = new URL(window.location.href);
    if (u.searchParams.has("karta")) {
      if (k) u.searchParams.set("karta", k);
      else u.searchParams.delete("karta");
      window.history.replaceState(window.history.state, "", u.toString());
    }
  }, []);
  return [karta, postavi];
}
