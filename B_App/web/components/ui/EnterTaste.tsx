"use client";
// 2. 12. 2026 (Kresimir, test na računalu): tipka Enter = gumb „dalje“ (Nächste Frage, Weiter …). Ugradi se uz gumb koji je trenutačno
// glavni na ekranu; ne reagira dok je fokus u polju za unos (tamo Enter šalje odgovor). Opcionalno tipke 1–4 / A–D za ABCD izbor.
import { useEffect, useRef } from "react";

export function EnterTaste({ onEnter, onWahl }: { onEnter?: () => void; onWahl?: (i: number) => void }) {
  const fn = useRef({ onEnter, onWahl });
  fn.current = { onEnter, onWahl };
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      const el = e.target as HTMLElement | null;
      if (el && (el.tagName === "INPUT" || el.tagName === "TEXTAREA" || el.tagName === "SELECT" || el.isContentEditable)) return;
      if (e.altKey || e.ctrlKey || e.metaKey) return;
      if (e.key === "Enter" && fn.current.onEnter) {
        e.preventDefault();
        fn.current.onEnter();
        return;
      }
      const i = "1234".indexOf(e.key) >= 0 ? "1234".indexOf(e.key) : "abcd".indexOf(e.key.toLowerCase());
      if (i >= 0 && e.key.length === 1 && fn.current.onWahl) {
        e.preventDefault();
        fn.current.onWahl(i);
      }
    };
    window.addEventListener("keydown", h);
    return () => window.removeEventListener("keydown", h);
  }, []);
  return null;
}
