"use client";
// Sprint 82-03 (Kresimir 12. 12. 2026): vlastite ikone kategorija iz Blendera umjesto emojija – jedna ikona po kategoriji
// (grupe 01–24, stara područja), ista za sve jezike. Storage bucket „kategorien“, Worker /kategorien/<kod>.webp.
// Bez rezerve: kategorija bez ikone ili slika koja se ne učita → ništa (nedostatak se mora vidjeti).
import { useEffect, useState } from "react";
import { kategorienLaden } from "@/lib/liga";

let BEKANNT: Set<string> | null = null;

export function KategorieIkona({ kod, groesse = 22 }: { kod: string | null | undefined; groesse?: number }) {
  const [mit, setMit] = useState<Set<string> | null>(BEKANNT);
  const [fehler, setFehler] = useState(false);
  useEffect(() => {
    if (mit) return;
    let aktiv = true;
    kategorienLaden().then((s) => {
      BEKANNT = s;
      if (aktiv) setMit(s);
    });
    return () => {
      aktiv = false;
    };
  }, [mit]);
  if (!kod || !mit?.has(kod) || fehler) return null;
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img
      className="kat-ikona"
      src={`/kategorien/${kod}.webp`}
      alt=""
      aria-hidden="true"
      width={groesse}
      height={groesse}
      style={{ width: groesse, height: groesse }}
      onError={() => setFehler(true)}
    />
  );
}
