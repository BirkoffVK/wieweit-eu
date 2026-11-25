"use client";
import { useEffect, useState } from "react";

// Svijetla / tamna tema; izbor se pamti u pregledniku (layout ga postavlja prije prvog crtanja).
// Test 24. 11. 2026: i kao tekstni gumb u Mehr („Dunkel: an / aus“); oba prekidača (zaglavlje i Mehr) ostaju usklađena
const THEMA_EVENT = "wieweit:thema";

export default function ThemeSchalter({ text = false }: { text?: boolean }) {
  const [thema, setThema] = useState<"hell" | "dunkel">("hell");
  useEffect(() => {
    const lesen = () => setThema(document.documentElement.dataset.theme === "dunkel" ? "dunkel" : "hell");
    lesen();
    window.addEventListener(THEMA_EVENT, lesen);
    return () => window.removeEventListener(THEMA_EVENT, lesen);
  }, []);
  function wechseln() {
    const neu = thema === "hell" ? "dunkel" : "hell";
    document.documentElement.dataset.theme = neu;
    try {
      localStorage.setItem("wieweit:theme", neu);
    } catch {}
    setThema(neu);
    window.dispatchEvent(new Event(THEMA_EVENT));
  }
  if (text)
    return (
      <button className={thema === "dunkel" ? "knopf schalter an" : "knopf schalter"} onClick={wechseln} aria-pressed={thema === "dunkel"}>
        {thema === "dunkel" ? "🌙 Dunkel: an" : "☀️ Dunkel: aus"}
      </button>
    );
  return (
    <button className="thema" onClick={wechseln} aria-label={thema === "hell" ? "Dunkles Design" : "Helles Design"} title="Design wechseln">
      {thema === "hell" ? "🌙" : "☀️"}
    </button>
  );
}
