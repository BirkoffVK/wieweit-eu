"use client";
// Tipp (odluka Kresimira 25. 11. 2026): objašnjenje pojma uz ⓘ – dodir/klik otvara oblačić s jednom rečenicom.
// Pravilo projekta: uvodi se na sva mjesta u igri i OBAVEZNO za nove stranice i opcije (B_App/CLAUDE.md, zlatno pravilo 1.9).
// - na mobitelu nema „prelaska mišem“, zato uvijek dodir/klik (isto ponašanje na računalu)
// - otvoren je najviše jedan; zatvara se dodirom izvan, tipkom Esc ili drugim ⓘ; pri pomicanju stranice ide za ⓘ (ne zatvara se –
//   na mobitelu se stranica pri dodiru zna malo pomaknuti, pa bi se oblačić odmah zatvorio)
// - oblačić se crta u <body> (portal) i sam se pomakne da ne izađe iz ekrana; čitač zaslona ga najavi (aria-live)
// - tekst i oznaka (aria-label) uvijek iz web/texte/<jezik>.json
import { useEffect, useId, useLayoutEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";

const TIPP_EVENT = "wieweit:tipp";

export function Tipp({ text, label }: { text: string; label: string }) {
  const id = useId();
  const knopf = useRef<HTMLButtonElement>(null);
  const blase = useRef<HTMLSpanElement>(null);
  const [offen, setOffen] = useState(false);
  const [pos, setPos] = useState<{ top: number; left: number; oben: boolean; pfeil: number } | null>(null);

  useEffect(() => {
    if (!offen) return;
    const anderer = (e: Event) => (e as CustomEvent<string>).detail !== id && setOffen(false);
    const aussen = (e: PointerEvent) => {
      const z = e.target as Node;
      if (!knopf.current?.contains(z) && !blase.current?.contains(z)) setOffen(false);
    };
    const taste = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      setOffen(false);
      knopf.current?.focus();
    };
    window.addEventListener(TIPP_EVENT, anderer);
    document.addEventListener("pointerdown", aussen);
    document.addEventListener("keydown", taste);
    window.addEventListener("scroll", setzen, { passive: true, capture: true });
    window.addEventListener("resize", setzen);
    return () => {
      window.removeEventListener(TIPP_EVENT, anderer);
      document.removeEventListener("pointerdown", aussen);
      document.removeEventListener("keydown", taste);
      window.removeEventListener("scroll", setzen, { capture: true });
      window.removeEventListener("resize", setzen);
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [offen, id]);

  // položaj: ispod ⓘ (iznad ako dolje nema mjesta), vodoravno unutar ekrana s rubom 8 px
  function setzen() {
    if (!knopf.current || !blase.current) return;
    const k = knopf.current.getBoundingClientRect();
    const bw = blase.current.offsetWidth;
    const bh = blase.current.offsetHeight;
    const rand = 8;
    const left = Math.max(rand, Math.min(window.innerWidth - bw - rand, k.left + k.width / 2 - bw / 2));
    const oben = k.bottom + 8 + bh > window.innerHeight - rand && k.top - 8 - bh > rand;
    setPos({ top: oben ? k.top - 8 - bh : k.bottom + 8, left, oben, pfeil: k.left + k.width / 2 - left });
  }
  useLayoutEffect(() => {
    if (offen) setzen();
    else setPos(null);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [offen]);

  return (
    <>
      <button
        ref={knopf}
        type="button"
        className="tipp-knopf"
        aria-label={label}
        aria-expanded={offen}
        aria-controls={offen ? id : undefined}
        onClick={(e) => {
          e.stopPropagation();
          if (!offen) window.dispatchEvent(new CustomEvent(TIPP_EVENT, { detail: id }));
          setOffen(!offen);
        }}
      >
        ⓘ
      </button>
      {offen &&
        createPortal(
          <span
            ref={blase}
            id={id}
            role="tooltip"
            aria-live="polite"
            className={pos?.oben ? "tipp-blase oben" : "tipp-blase"}
            style={pos ? ({ top: pos.top, left: pos.left, "--pfeil": `${pos.pfeil}px` } as React.CSSProperties) : { top: -9999, left: 0 }}
          >
            {text}
          </span>,
          document.body
        )}
    </>
  );
}
