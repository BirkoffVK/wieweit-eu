"use client";
// Sprint 24: zvuk uključen / isključen (izbor se pamti u pregledniku; vidi lib/klang.ts)
import { useEffect, useState } from "react";
import { KLANG_EVENT, klang, klangAn, klangSetzen } from "@/lib/klang";

export default function KlangSchalter() {
  const [an, setAn] = useState(true);
  useEffect(() => {
    const lesen = () => setAn(klangAn());
    lesen();
    window.addEventListener(KLANG_EVENT, lesen);
    return () => window.removeEventListener(KLANG_EVENT, lesen);
  }, []);
  return (
    <button
      className="thema klang"
      onClick={() => {
        klangSetzen(!an);
        if (!an) klang("duell_richtig"); // kratka potvrda da zvuk radi
      }}
      aria-label={an ? "Ton aus" : "Ton an"}
      aria-pressed={an}
      title={an ? "Ton aus" : "Ton an"}
    >
      {an ? "🔊" : "🔇"}
    </button>
  );
}
