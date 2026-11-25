"use client";
import { useEffect, useState } from "react";

// Svijetla / tamna tema; izbor se pamti u pregledniku (layout ga postavlja prije prvog crtanja).
export default function ThemeSchalter() {
  const [thema, setThema] = useState<"hell" | "dunkel">("hell");
  useEffect(() => {
    setThema(document.documentElement.dataset.theme === "dunkel" ? "dunkel" : "hell");
  }, []);
  function wechseln() {
    const neu = thema === "hell" ? "dunkel" : "hell";
    document.documentElement.dataset.theme = neu;
    try {
      localStorage.setItem("wieweit:theme", neu);
    } catch {}
    setThema(neu);
  }
  return (
    <button className="thema" onClick={wechseln} aria-label={thema === "hell" ? "Dunkles Design" : "Helles Design"} title="Design wechseln">
      {thema === "hell" ? "🌙" : "☀️"}
    </button>
  );
}
