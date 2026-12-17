"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
// 60-10 (odluka Kresimira 4. 12. 2026): vlak se vozi – od stanice `vonIdx` do aktualne (otvorena linija: od početka; nakon lekcije: od stare pozicije)
import { useEffect, useMemo, useState } from "react";
import Karte from "../Karte";
import { HAUPT } from "@/lib/liga";
import { pfadAusIds } from "@/lib/netz";
import { stationFertig, type LernStand, type LernStation } from "@/lib/lernen";

// linija na karti Njemačke, kadar zumiran na liniju (kao dnevni trokut): sve stanice linije s imenom, pređeni dio u boji
// linije, osvojene stanice = obojena polja, vlak na aktualnoj stanici
export function LinienKarte({
  stationen,
  stand,
  akt,
  farbe,
  vonIdx,
}: {
  stationen: LernStation[];
  stand: LernStand;
  akt: LernStation | null;
  farbe: string;
  vonIdx?: number;
}) {
  const D = HAUPT.D;
  const schluessel = stationen.map((s) => s.ort.de!).join(",");
  const pfad = useMemo(() => pfadAusIds(D.netz, schluessel.split(",")), [D.netz, schluessel]);
  const i = akt ? stationen.indexOf(akt) : stationen.length - 1;
  const zielKm = pfad[Math.max(0, i)]?.km ?? 0;
  const startKm = vonIdx != null ? (pfad[Math.max(0, Math.min(vonIdx, i))]?.km ?? 0) : zielKm;
  const [km, setKm] = useState(startKm);
  useEffect(() => {
    const ruhig = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (ruhig || startKm === zielKm) return setKm(zielKm);
    setKm(startKm);
    const dauer = Math.min(6000, 1200 + Math.max(0, i - (vonIdx ?? i)) * 450); // polako, stanica po stanica
    const t0 = performance.now();
    let raf = 0;
    const f = (t: number) => {
      const p = Math.min(1, (t - t0) / dauer);
      setKm(startKm + (zielKm - startKm) * (1 - Math.pow(1 - p, 2)));
      if (p < 1) raf = requestAnimationFrame(f);
    };
    raf = requestAnimationFrame(f);
    return () => cancelAnimationFrame(raf);
  }, [startKm, zielKm, i, vonIdx]);
  const erobert = stationen.filter((s) => stationFertig(stand, s)).map((s) => s.ort.de!);
  return (
    <Karte
      netz={D.netz}
      felder={D.felder}
      karte={HAUPT.karte}
      zustand={{ hin: erobert, moeglich: schluessel.split(",") }}
      pfad={pfad}
      km={km}
      segmente={km > 0 ? [{ von: 0, bis: km, farbe }] : []}
      dreieck={[pfad]}
      ich="🚆"
      kamera="dreieck"
    />
  );
}
