"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): dio modula „Lernen“ izdvojen iz components/Lernen.tsx – vidi Sprint 52.
import { useMemo } from "react";
import Karte from "../Karte";
import { HAUPT } from "@/lib/liga";
import { pfadAusIds } from "@/lib/netz";
import { stationFertig, type LernStand, type LernStation } from "@/lib/lernen";

// linija na karti Njemačke, kadar zumiran na liniju (kao dnevni trokut): sve stanice linije s imenom, pređeni dio u boji
// linije, osvojene stanice = obojena polja, vlak na aktualnoj stanici
export function LinienKarte({ stationen, stand, akt, farbe }: { stationen: LernStation[]; stand: LernStand; akt: LernStation | null; farbe: string }) {
  const D = HAUPT.D;
  const schluessel = stationen.map((s) => s.ort.de!).join(",");
  const pfad = useMemo(() => pfadAusIds(D.netz, schluessel.split(",")), [D.netz, schluessel]);
  const i = akt ? stationen.indexOf(akt) : stationen.length - 1;
  const km = pfad[Math.max(0, i)]?.km ?? 0;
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
