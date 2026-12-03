// 56-04 dio 2 (3. 12. 2026): pločica s brojkom – broj gore, natpis dolje; jedan oblik u cijeloj igri (.kacheln / .kachel u globals.css).
// S onClick je gumb (npr. skok na odjeljak Statistike), bez njega samo prikaz. Spremnik: <div className="kacheln">.
import type { ReactNode } from "react";

export function Kachel({ wert, text, unter, onClick, className }: { wert: ReactNode; text: ReactNode; unter?: string; onClick?: () => void; className?: string }) {
  const klasse = className ? `kachel ${className}` : "kachel";
  const inhalt = (
    <>
      <b>{wert}</b>
      <span>{text}</span>
      {unter && <small className="st-unter-text">{unter}</small>}
    </>
  );
  return onClick ? (
    <button type="button" className={klasse} onClick={onClick}>
      {inhalt}
    </button>
  ) : (
    <div className={klasse}>{inhalt}</div>
  );
}
