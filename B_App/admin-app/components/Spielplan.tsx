"use client";
// Sprint 62-01 (odluka Kresimira 4. 12. 2026: admin pregledniji): Inhalte › Spielplan – izdvojen iz Bestanda.
// 77-09: kartica Raspored (components/Raspored.tsx) – po igri: stanje, čarobnjak „Složi raspored“, tablica po danima.
// Plan pitanja (PlanPitanja.tsx) i Generator (Generator.tsx) više se ne koriste (stari model: skupine, tag_trassen, tag_pakete).
// Izabrana igra u zaglavlju → samo ona; inače 78-06 sve aktivne igre do istog datuma (RasporedSve) i 107-05 sažeta tablica (IgreSazetak) –
// raspored pojedine igre otvara se klikom.
import { useAdmin } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { IgreSazetak, useZaliha } from "./IgreSazetak";
import Raspored from "./Raspored";
import RasporedSve from "./RasporedSve";
import ZajednickiPlan from "./ZajednickiPlan";
import { t } from "@web/lib/texte";

export default function Spielplan() {
  const { ich, spiel } = useAdmin();
  const igra = spiel || (ich.spiele.length === 1 ? ich.spiele[0].id : "");
  const { zaliha, fehler, laden } = useZaliha(!igra);
  return (
    <Gruppe bereich="inhalte">
      {/* 87-08: plan zajedničke Vožnje (isti za sve zajedničke igre) */}
      <ZajednickiPlan />
      {igra ? (
        <Raspored key={igra} igra={igra} />
      ) : (
        <>
          {zaliha && <RasporedSve b={zaliha} laden={laden} />}
          <IgreSazetak titel={t("admin.sz_raspored")} zaliha={zaliha} fehler={fehler} detalj={(id) => <Raspored igra={id} />} />
        </>
      )}
    </Gruppe>
  );
}
