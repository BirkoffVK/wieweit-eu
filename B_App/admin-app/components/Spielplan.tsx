"use client";
// Sprint 62-01 (odluka Kresimira 4. 12. 2026: admin pregledniji): Inhalte › Spielplan – generator dana po glavnoj igri (components/Generator.tsx),
// izdvojen iz Bestanda. Izabrana igra u zaglavlju → samo ona; inače sve igre koje admin smije.
import { useState } from "react";
import { useAdmin } from "@/lib/admin";
import Generator from "./Generator";
import { Gruppe } from "./Gruppe";
import PlanPitanja from "./PlanPitanja";

export default function Spielplan() {
  const { ich, spiel } = useAdmin();
  const [, setNeu] = useState(0);
  const spiele = spiel ? ich.spiele.filter((s) => s.id === spiel) : ich.spiele;
  return (
    <Gruppe bereich="inhalte">
      {spiele.map((s) => (
        <div key={s.id} className="a-stapel">
          {spiele.length > 1 && <h2 className="a-zwischentitel">{s.name}</h2>}
          {/* 74-05: najprije čarobnjak Plan pitanja (svakodnevni posao), ispod stari generator (rute, dani, brisanje) */}
          <PlanPitanja spiel={s.id} geaendert={() => setNeu((n) => n + 1)} />
          <Generator spiel={s.id} geaendert={() => setNeu((n) => n + 1)} />
        </div>
      ))}
    </Gruppe>
  );
}
