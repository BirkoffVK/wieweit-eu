"use client";
// Sprint 24: zvuk uključen / isključen (izbor se pamti u pregledniku; vidi lib/klang.ts)
import { useEffect, useState } from "react";
import { KLANG_EVENT, klang, klangAn, klangSetzen } from "@/lib/klang";

import { t } from "@/lib/texte";
// Test 24. 11. 2026: i kao tekstni gumb u Mehr („Ton: an / aus“)
export default function KlangSchalter({ text = false }: { text?: boolean }) {
  const [an, setAn] = useState(true);
  useEffect(() => {
    const lesen = () => setAn(klangAn());
    lesen();
    window.addEventListener(KLANG_EVENT, lesen);
    return () => window.removeEventListener(KLANG_EVENT, lesen);
  }, []);
  const umschalten = () => {
    klangSetzen(!an);
    if (!an) klang("duell_richtig"); // kratka potvrda da zvuk radi
  };
  if (text)
    return (
      <button className={an ? "knopf schalter an" : "knopf schalter"} onClick={umschalten} aria-pressed={an}>
        {an ? t("schalter.ton_an_text") : t("schalter.ton_aus_text")}
      </button>
    );
  return (
    <button
      className="thema klang"
      onClick={umschalten}
      aria-label={an ? t("schalter.ton_aus") : t("schalter.ton_an")}
      aria-pressed={an}
      title={an ? t("schalter.ton_aus") : t("schalter.ton_an")}
    >
      {an ? "🔊" : "🔇"}
    </button>
  );
}
