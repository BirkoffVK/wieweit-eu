"use client";
// 72-11 (8. 12. 2026): nazivi kolodvora u adminu – iz mreže u bazi (admin_netz, netz_orte), ne više iz tekstova „ort.<id>“
// (od Sprinta 64 nazivi žive u bazi, pa su Zaliha i Igrači pokazivali šifre „goettingen“). Jednom po igri, u memoriji stranice.
// 74-06d/e: i popis kolodvora s koordinatama te veze (izbor polazišta i cilja rute na karti u adminu › Rute).
import { useEffect, useState } from "react";
import { rpc } from "./admin";

export type Ort = { id: string; name: string; endpunkt: boolean; lat: number; lon: number };
export type Netz = { orte: Ort[]; kanten: [string, string, number][] };
const CACHE = new Map<string, Promise<Netz>>();

// 77-09: mreža je po KARTI – šifra igre nosi kartu (IG001-K-DE-L-de → DE); karta (DE/HR/GB) ostaje kakva jest
export const kartaAus = (spielOderKarta: string | null | undefined): string => {
  const s = spielOderKarta ?? "";
  const m = /^IG\d{3}-K-([A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})-L-/.exec(s); // 87-05: IR karta (IR-DACH); 87-14a: kontinent (KO-EU)
  return m ? m[1] : /^([A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})$/.test(s) ? s : /^[a-z]{2}$/.test(s) ? s.toUpperCase() : "DE";
};

// 87-14a: karta od više zemalja (Interrail ili kontinent) – obris, kolodvori i pozadina s karata zemalja
export const viseZemalja = (karta: string) => /^(IR|KO)-/.test(karta);

function laden(spielOderKarta: string): Promise<Netz> {
  const spiel = kartaAus(spielOderKarta);
  let p = CACHE.get(spiel);
  if (!p) {
    p = rpc<{ orte: Ort[]; kanten: [string, string, number][] }>("admin_netz", { p_spiel: spiel })
      .then((d) => ({
        orte: (d.orte ?? []).map((o) => ({ id: o.id, name: o.name, endpunkt: !!o.endpunkt, lat: Number(o.lat), lon: Number(o.lon) })),
        kanten: d.kanten ?? [],
      }))
      .catch(() => ({ orte: [], kanten: [] }));
    CACHE.set(spiel, p);
  }
  return p;
}

export function useNetz(spiel: string | null | undefined): Netz {
  const [netz, setNetz] = useState<Netz>({ orte: [], kanten: [] });
  useEffect(() => {
    let aktiv = true;
    laden(spiel ?? "").then((n) => aktiv && setNetz(n));
    return () => {
      aktiv = false;
    };
  }, [spiel]);
  return netz;
}

// naziv po šifri; dok se ne učita (ili nepoznata šifra) – šifra
export function useOrtNamen(spiel: string | null | undefined): (id: string) => string {
  const { orte } = useNetz(spiel);
  const namen = Object.fromEntries(orte.map((o) => [o.id, o.name]));
  return (id: string) => namen[id] ?? id;
}

// svi kolodvori igre, abecedno po nazivu
export function useOrtListe(spiel: string | null | undefined): Ort[] {
  return [...useNetz(spiel).orte].sort((a, b) => a.name.localeCompare(b.name));
}
