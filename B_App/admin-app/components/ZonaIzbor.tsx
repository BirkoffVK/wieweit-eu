"use client";
// Sprint 79 (Kresimir 11. 12. 2026: „izbornik za time zone treba biti padajući izbornik s predefiniranim zonama bez unosa teksta“ – nakon
// tipfelera „Europe/Wienna“): popis IANA zona iz preglednika (ciljano tržište: Europa, Amerike, Azija za TR/Kavkaz/KZ/RU, Australija, Pacifik),
// uz trenutni pomak od UTC. Baza i dalje odbija nepoznatu zonu (admin_karta_speichern: karta:zona_ungueltig).
import { useMemo } from "react";
import { abc } from "@/lib/abc";

// 107-11: Europa prva, zatim ostala područja (skupine u izborniku)
const RED = ["Europe", "Asia", "America", "Atlantic", "Australia", "Pacific"];
const PODRUCJA = /^(Europe|America|Asia|Australia|Pacific|Atlantic)\//;
function pomak(zona: string) {
  try {
    const d = new Intl.DateTimeFormat("en-GB", { timeZone: zona, timeZoneName: "shortOffset" }).formatToParts(new Date());
    return (d.find((x) => x.type === "timeZoneName")?.value ?? "").replace("GMT", "UTC");
  } catch {
    return "";
  }
}

export default function ZonaIzbor({ value, onChange, id }: { value: string; onChange: (z: string) => void; id?: string }) {
  const zone = useMemo(() => {
    let l: string[] = [];
    try {
      l = (Intl as unknown as { supportedValuesOf: (k: string) => string[] }).supportedValuesOf("timeZone").filter((z) => PODRUCJA.test(z));
    } catch {
      l = ["Europe/Berlin", "Europe/Vienna", "Europe/Zurich", "Europe/Zagreb", "Europe/London"];
    }
    if (value && !l.includes(value)) l = [value, ...l];
    return l.map((z) => ({ z, p: pomak(z) }));
  }, [value]);
  return (
    <select id={id} value={value} onChange={(e) => onChange(e.target.value)}>
      <option value="">–</option>
      {[...RED, ""].map((r) => {
        const l = zone.filter((x) => (r ? x.z.startsWith(`${r}/`) : !RED.includes(x.z.split("/")[0])));
        return l.length ? (
          <optgroup key={r || "–"} label={r || "–"}>
            {abc(l, (x) => x.z).map(({ z, p }) => (
              <option key={z} value={z}>
                {z.replace(/_/g, " ")}
                {p ? ` (${p})` : ""}
              </option>
            ))}
          </optgroup>
        ) : null;
      })}
    </select>
  );
}
