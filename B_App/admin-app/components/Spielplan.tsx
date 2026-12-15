"use client";
// Sprint 62-01 (odluka Kresimira 4. 12. 2026: admin pregledniji): Inhalte › Spielplan – izdvojen iz Bestanda.
// 77-09: kartica Raspored (components/Raspored.tsx) – po igri: stanje, čarobnjak „Složi raspored“, tablica po danima.
// Plan pitanja (PlanPitanja.tsx) i Generator (Generator.tsx) više se ne koriste (stari model: skupine, tag_trassen, tag_pakete).
// Izabrana igra u zaglavlju → samo ona; inače sve igre koje admin smije, a iznad njih 78-06: sve aktivne igre do istog datuma (RasporedSve).
import { useAdmin } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import Raspored from "./Raspored";
import RasporedSve from "./RasporedSve";
import ZajednickiPlan from "./ZajednickiPlan";

export default function Spielplan() {
  const { ich, spiel } = useAdmin();
  const spiele = spiel ? ich.spiele.filter((s) => s.id === spiel) : ich.spiele;
  return (
    <Gruppe bereich="inhalte">
      {/* 87-08: plan zajedničke Vožnje (isti za sve zajedničke igre) */}
      <ZajednickiPlan />
      {spiele.length > 1 && <RasporedSve />}
      {spiele.map((s) => (
        <div key={s.id} className="a-stapel">
          {spiele.length > 1 && <h2 className="a-zwischentitel">{s.name}</h2>}
          <Raspored igra={s.id} />
        </div>
      ))}
    </Gruppe>
  );
}
