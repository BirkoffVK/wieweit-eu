// 96-03 (Kresimir 17. 12. 2026): tijekom pitanja umjesto karte tanka linija s točkicom za svako pitanje – do 10 u jednom redu, više (Kontrolni
// kolodvor, 20) u dva reda spojena na kraju kao položeno slovo U. Točan odgovor = puna točkica, krivi = šuplja; prijeđeni dio linije deblji,
// u boji linije; kad su sva pitanja odgovorena, cijela linija je puna.
const SIRINA = 400;
const RUB = 10;
const RED = 22; // razmak redova

export function LernTraka({ odgovori, n, farbe, oznaka }: { odgovori: boolean[]; n: number; farbe: string; oznaka?: string }) {
  const redovi = n > 10 ? 2 : 1;
  const poRedu = Math.ceil(n / redovi);
  const korak = poRedu > 1 ? (SIRINA - 2 * RUB) / (poRedu - 1) : 0;
  // točka i: prvi red slijeva nadesno, drugi zdesna nalijevo (zavoj na desnom kraju)
  const tocka = (i: number): [number, number] => {
    const r = Math.floor(i / poRedu);
    const j = i % poRedu;
    return [r === 0 ? RUB + j * korak : SIRINA - RUB - j * korak, RUB + r * RED];
  };
  const visina = 2 * RUB + (redovi - 1) * RED;
  const gotovo = odgovori.length;
  const dijelovi = Array.from({ length: Math.max(0, n - 1) }, (_, i) => {
    const [x1, y1] = tocka(i);
    const [x2, y2] = tocka(i + 1);
    const d = y1 === y2 ? `M${x1} ${y1}L${x2} ${y2}` : `M${x1} ${y1}A${RED / 2} ${RED / 2} 0 0 1 ${x2} ${y2}`;
    return { d, prijedeno: i + 1 < gotovo };
  });
  return (
    <svg
      className="lernen-traka"
      viewBox={`0 0 ${SIRINA} ${visina}`}
      role="progressbar"
      aria-label={oznaka}
      aria-valuemin={0}
      aria-valuemax={n}
      aria-valuenow={gotovo}
      style={{ width: "100%", height: "auto", display: "block" }}
    >
      {dijelovi.map((x, i) => (
        <path key={i} d={x.d} fill="none" stroke={x.prijedeno ? farbe : "currentColor"} strokeOpacity={x.prijedeno ? 1 : 0.25} strokeWidth={x.prijedeno ? 5 : 2} strokeLinecap="round" />
      ))}
      {Array.from({ length: n }, (_, i) => {
        const [x, y] = tocka(i);
        const o = odgovori[i];
        const sada = i === gotovo;
        return o === undefined ? (
          <circle key={i} cx={x} cy={y} r={sada ? 5 : 3} fill="var(--flaeche, #fff)" stroke="currentColor" strokeOpacity={sada ? 0.9 : 0.35} strokeWidth={sada ? 2.5 : 1.5} />
        ) : (
          <circle key={i} cx={x} cy={y} r={5.5} fill={o ? farbe : "var(--flaeche, #fff)"} stroke={farbe} strokeWidth={2.5} />
        );
      })}
    </svg>
  );
}
