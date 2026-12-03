"use client";
// 56-01 (odluka Kresimira 2. 12. 2026): zajednički ABCD popis odgovora – Duell i Lernen (prije isti kod na dva mjesta).
// Samo prikaz: četiri gumba s oznakom ✓/✗ (CSS .duell-antworten); stanje i provjeru odgovora vodi pozivatelj.
import { t } from "@/lib/texte";

export const ABC = ["A", "B", "C", "D"];

export function AbcdAntworten({
  optionen,
  richtige,
  gewaehlt,
  gesperrt,
  onWaehlen,
  zusatz,
  buchstaben,
}: {
  optionen: string[];
  richtige: number | null; // null = još nije odgovoreno (bez oznaka)
  gewaehlt: number | null;
  gesperrt: boolean;
  onWaehlen: (i: number) => void;
  zusatz?: (i: number) => React.ReactNode; // npr. gumb ⓘ objašnjenja u retku odgovora (Duell)
  buchstaben?: boolean; // slova A–D u oznaci (Lernen, paralelni prikaz – usporedba slova)
}) {
  const beantwortet = richtige !== null;
  return (
    <ol className={beantwortet ? "duell-antworten beantwortet" : "duell-antworten"}>
      {optionen.map((o, i) => {
        const richtig = beantwortet && richtige === i;
        const falsch = beantwortet && gewaehlt === i && !richtig;
        return (
          <li key={i}>
            <button className={richtig ? "richtig" : falsch ? "falsch" : gewaehlt === i ? "gewaehlt" : ""} disabled={gesperrt} onClick={() => onWaehlen(i)}>
              <span className="duell-marke" aria-hidden>
                {richtig ? "✓" : falsch ? "✗" : buchstaben ? ABC[i] : ""}
              </span>
              <span>
                {o}
                {richtig && <span className="sr">{t("duell.sr_richtig")}</span>}
                {falsch && <span className="sr">{t("duell.sr_falsch")}</span>}
              </span>
            </button>
            {zusatz?.(i)}
          </li>
        );
      })}
    </ol>
  );
}
