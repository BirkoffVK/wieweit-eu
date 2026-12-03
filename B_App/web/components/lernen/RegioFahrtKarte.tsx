"use client";
// Sprint 52 (odluke Kresimira 2. 12. 2026): svaki set pitanja (vožnja učenja) otvara malu Regio kartu – regiju koja sadrži kolodvor na kojem
// je igrač na velikoj karti (aktualna stanica linije), vožnja kreće odande; bez takve regije (linija Brojevi, grad ni na jednoj Regio karti)
// nasumična regija i stanica. Trasa kroz Regio mrežu (onoliko stanica koliko ima pitanja). Točan odgovor = vlak stanicu naprijed, netočan = stanicu
// natrag (ne ispred polazne); kratka animacija, karta prati vlak, pređene stanice su obojena polja. Bez Regio podataka → glavna karta.
import { useEffect, useMemo, useRef, useState } from "react";
import Karte from "../Karte";
import { HAUPT, LIGEN, ligaLaden, type Liga } from "@/lib/liga";
import { pfadAusIds } from "@/lib/netz";
import type { Netz } from "@/lib/typen";

let regioP: Promise<Liga[]> | null = null;
const regioLigen = () => (regioP ??= Promise.all(LIGEN.filter((l) => l.art === "regio").map((l) => ligaLaden(l.id).catch(() => null))).then((x) => x.filter((l): l is Liga => !!l)));

/** trasa od startne stanice: neposjećeni susjed što ravnije; kad ga nema, najkraćim putem do najbližeg neposjećenog */
function trasse(netz: Netz, start: string, n: number): string[] {
  const st = Object.fromEntries(netz.orte.map((o) => [o.id, o]));
  const nb: Record<string, string[]> = {};
  for (const [a, b] of netz.kanten) (nb[a] ??= []).push(b), (nb[b] ??= []).push(a);
  const weg = [start];
  const besucht = new Set(weg);
  while (weg.length < n) {
    const akt = weg[weg.length - 1];
    const vor = weg[weg.length - 2] ?? akt;
    const rx = st[akt].x - st[vor].x, ry = st[akt].y - st[vor].y;
    const frei = (nb[akt] ?? []).filter((x) => !besucht.has(x));
    if (frei.length) {
      const wert = (x: string) => ((st[x].x - st[akt].x) * rx + (st[x].y - st[akt].y) * ry) / (Math.hypot(st[x].x - st[akt].x, st[x].y - st[akt].y) || 1);
      const x = frei.sort((a, b) => wert(b) - wert(a))[0];
      weg.push(x), besucht.add(x);
      continue;
    }
    // BFS do najbližeg neposjećenog
    const prev: Record<string, string | null> = { [akt]: null };
    const q = [akt];
    let ziel: string | null = null;
    while (q.length && !ziel) {
      const x = q.shift()!;
      for (const y of nb[x] ?? [])
        if (!(y in prev)) {
          prev[y] = x;
          if (!besucht.has(y)) {
            ziel = y;
            break;
          }
          q.push(y);
        }
    }
    if (!ziel) break;
    const put: string[] = [];
    for (let x: string | null = ziel; x && x !== akt; x = prev[x]) put.unshift(x);
    for (const x of put) if (weg.length < n) weg.push(x), besucht.add(x);
  }
  return weg;
}

export function RegioFahrtKarte({ startOrt: wunsch, schritte, position }: { startOrt?: string; schritte: number; position: number }) {
  const [liga, setLiga] = useState<Liga | null>(null);
  const [zufall] = useState(() => [Math.random(), Math.random()]); // nova vožnja = nova regija i nova polazna stanica
  useEffect(() => {
    let aktiv = true;
    regioLigen().then((ligen) => {
      if (!aktiv) return;
      const passend = wunsch ? ligen.find((l) => l.D.netz.orte.some((o) => o.id === wunsch)) : undefined;
      setLiga(passend ?? (ligen.length ? ligen[Math.floor(zufall[0] * ligen.length)] : HAUPT));
    });
    return () => {
      aktiv = false;
    };
  }, [zufall, wunsch]);
  const startOrt = !liga ? "" : wunsch && liga.D.netz.orte.some((o) => o.id === wunsch) ? wunsch : liga.D.netz.orte[Math.floor(zufall[1] * liga.D.netz.orte.length)].id;
  const route = useMemo(() => (liga ? trasse(liga.D.netz, startOrt, schritte + 1) : []), [liga, startOrt, schritte]);
  const richtig = Math.max(0, position);
  const pfad = useMemo(() => (liga && route.length ? pfadAusIds(liga.D.netz, route) : null), [liga, route]);
  // vlak klizi do nove stanice (~0,8 s)
  const ziel = pfad ? (pfad[Math.min(richtig, pfad.length - 1)]?.km ?? 0) : 0;
  const [km, setKm] = useState(0);
  const kmRef = useRef(0);
  useEffect(() => {
    const von = kmRef.current;
    if (von === ziel) return;
    const t0 = performance.now();
    let raf = 0;
    const schritt = (t: number) => {
      const q = Math.min(1, (t - t0) / 800);
      const wert = von + (ziel - von) * (1 - Math.pow(1 - q, 3));
      kmRef.current = wert;
      setKm(wert);
      if (q < 1) raf = requestAnimationFrame(schritt);
    };
    raf = requestAnimationFrame(schritt);
    return () => cancelAnimationFrame(raf);
  }, [ziel]);
  if (!liga || !pfad) return null;
  return (
    <Karte
      netz={liga.D.netz}
      felder={liga.D.felder}
      karte={liga.karte}
      zustand={{ hin: route.slice(0, Math.min(richtig, route.length - 1) + 1), moeglich: route }}
      pfad={pfad}
      km={km}
      ich="🚆"
      kamera="folgt"
      fuellen
    />
  );
}
