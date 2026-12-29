"use client";
// Sprint 90-10: znak igre – zastava zemlje igre ili, kad igra ima polje znak (IR regija, zajednička vožnja), slika
// /znakovi/<znak>.webp (Worker iz spremnika „znakovi“). Slika se ne učita → ništa (pravilo: bez znaka se ne pokazuje ništa, ne zamjenski emoji).
import { useState } from "react";
import { zastavaZemlje } from "@/lib/liga";
import type { SpielInfo } from "@/lib/typen";

// 87-14 (Kresimir 15. 12. 2026): igra kontinenta bez znaka – zastava kontinenta iz šifre karte (KO-EU → 🇪🇺), ne zastava jezika igre (en → 🇬🇧)
// 106-04 (Kresimir 26. 12. 2026: „zastave moraju odgovarati“): nacionalna igra – zastava ZEMLJE (Moldavija 🇲🇩), ne jezika igre (ro-RO → 🇷🇴)
type Znak = Pick<SpielInfo, "sprache" | "znak" | "karta" | "land">;
// 28. 12. 2026: samo Europa ima zastavu kontinenta; KO-SA je kao šifra zemlje davao 🇸🇦 (Saudijska Arabija), KO-NA 🇳🇦 (Namibija) → globus
const KONTINENT: Record<string, string> = { "KO-EU": "🇪🇺", "KO-NA": "🌎", "KO-SA": "🌎", "KO-OC": "🌏" }; // texte:ignore (znak, ne tekst)
const zastava = (s: Znak) => (s.karta?.startsWith("KO-") ? (KONTINENT[s.karta] ?? "") : zastavaZemlje(s.land ?? s.karta ?? ""));

export function SpielZnak({ s, groesse = 20 }: { s: Znak | undefined; groesse?: number }) {
  const [fehler, setFehler] = useState(false);
  if (!s) return null;
  if (!s.znak) return <>{zastava(s)}</>;
  if (fehler) return null;
  // eslint-disable-next-line @next/next/no-img-element
  return <img className="spiel-znak" src={`/znakovi/${s.znak}.webp`} alt="" width={groesse} height={groesse} onError={() => setFehler(true)} />;
}

/** za mjesta gdje je moguć samo tekst (<option>): zastava, a igra sa znakom – ništa */
export const spielZnakText = (s: Znak | undefined) => (!s || s.znak ? "" : zastava(s));
