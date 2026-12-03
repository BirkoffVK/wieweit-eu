// 56-04 dio 2 (3. 12. 2026): odjeljak stranice – naslov (h2, jedna veličina za sve ekrane) + sadržaj. Uz naslov ⓘ (`tipp`) i
// sitni dodatak (`zusatz`, npr. „0 / 4“). Stranica ima jedan h1 (naslov prikaza), odjeljci su h2 (pravilo 56-05).
import type { ReactNode } from "react";

export function Abschnitt({
  titel,
  tipp,
  zusatz,
  id,
  className,
  children,
}: {
  titel: ReactNode;
  tipp?: ReactNode;
  zusatz?: ReactNode;
  id?: string;
  className?: string;
  children: ReactNode;
}) {
  return (
    <section id={id} className={className ? `abschnitt ${className}` : "abschnitt"}>
      <h2 className="abschnitt-titel">
        {titel}
        {zusatz && <span className="leise klein">{zusatz}</span>}
        {tipp}
      </h2>
      {children}
    </section>
  );
}
