"use client";
// Sprint 90-10: znak igre – zastava iz jezika sučelja igre (flagge) ili, kad igra ima polje znak (IR regija, zajednička vožnja), slika
// /znakovi/<znak>.webp (Worker iz spremnika „znakovi“). Slika se ne učita → ništa (pravilo: bez znaka se ne pokazuje ništa, ne zamjenski emoji).
import { useState } from "react";
import { flagge } from "@/lib/liga";
import type { SpielInfo } from "@/lib/typen";

export function SpielZnak({ s, groesse = 20 }: { s: Pick<SpielInfo, "sprache" | "znak"> | undefined; groesse?: number }) {
  const [fehler, setFehler] = useState(false);
  if (!s) return null;
  if (!s.znak) return <>{flagge(s.sprache)}</>;
  if (fehler) return null;
  // eslint-disable-next-line @next/next/no-img-element
  return <img className="spiel-znak" src={`/znakovi/${s.znak}.webp`} alt="" width={groesse} height={groesse} onError={() => setFehler(true)} />;
}

/** za mjesta gdje je moguć samo tekst (<option>): zastava, a igra sa znakom – ništa */
export const spielZnakText = (s: Pick<SpielInfo, "sprache" | "znak"> | undefined) => (!s || s.znak ? "" : flagge(s.sprache));
