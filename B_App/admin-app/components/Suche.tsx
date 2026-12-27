"use client";
// Sprint 107-16 (Kresimir 27. 12. 2026): traženje u zaglavlju – područja, kartice i pojmovi iz kazala (lib/kazalo.ts); Ctrl+K stavlja pokazivač
// u polje, strelice biraju, Enter otvara stranicu i skače na odjeljak.
import { useRouter } from "next/navigation";
import { useEffect, useMemo, useRef, useState } from "react";
import { pojmovi, trazi, type Pojam } from "@/lib/kazalo";
import { springeZu } from "@/lib/sprung";
import { t } from "@web/lib/texte";

const MAX = 12;

export function Suche({ stranice }: { stranice: { naziv: string; put: string; href: string }[] }) {
  const router = useRouter();
  const [q, setQ] = useState("");
  const [auf, setAuf] = useState(false);
  const [i, setI] = useState(0);
  const feld = useRef<HTMLInputElement>(null);
  const sve = useMemo<Pojam[]>(() => {
    const s = stranice.map((x) => ({ id: `s:${x.href}`, naziv: x.naziv, put: x.put, href: x.href, trazi: "" }));
    const p = pojmovi();
    for (const x of s) x.trazi = `${x.naziv} ${x.put}`.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d").replace(/ß/g, "ss");
    return [...p, ...s];
  }, [stranice]);
  const l = trazi(sve, q).slice(0, MAX);

  useEffect(() => {
    const taste = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        feld.current?.focus();
        feld.current?.select();
      }
    };
    window.addEventListener("keydown", taste);
    return () => window.removeEventListener("keydown", taste);
  }, []);

  const otvori = (p: Pojam) => {
    setQ("");
    setAuf(false);
    feld.current?.blur();
    router.push(p.href);
    springeZu(p.href.split("#")[1] ?? "");
  };

  return (
    <div className="a-suche a-nur-computer" role="search" onBlur={(e) => !e.currentTarget.contains(e.relatedTarget) && setAuf(false)}>
      <input
        ref={feld}
        type="search"
        value={q}
        placeholder={t("admin.su_polje")}
        aria-label={t("admin.su_label")}
        aria-expanded={auf && !!q.trim()}
        aria-controls="a-suche-liste"
        role="combobox"
        aria-activedescendant={auf && l[i] ? `a-suche-${i}` : undefined}
        onFocus={() => setAuf(true)}
        onChange={(e) => (setQ(e.target.value), setI(0), setAuf(true))}
        onKeyDown={(e) => {
          if (e.key === "Escape") return setQ(""), feld.current?.blur();
          if (e.key === "ArrowDown") return e.preventDefault(), setI((n) => Math.min(n + 1, Math.max(l.length - 1, 0)));
          if (e.key === "ArrowUp") return e.preventDefault(), setI((n) => Math.max(n - 1, 0));
          if (e.key === "Enter" && l[i]) return e.preventDefault(), otvori(l[i]);
        }}
      />
      {auf && q.trim() && (
        <ul id="a-suche-liste" role="listbox" className="a-suche-liste">
          {l.map((p, n) => (
            <li
              key={`${p.id}`}
              id={`a-suche-${n}`}
              role="option"
              aria-selected={n === i}
              className={n === i ? "an" : undefined}
              onPointerDown={(e) => e.preventDefault()}
              onMouseEnter={() => setI(n)}
              onClick={() => otvori(p)}
            >
              <b>{p.naziv}</b> <span className="a-leise a-klein">{p.put}</span>
            </li>
          ))}
          {!l.length && <li className="a-leise">{t("admin.su_nista")}</li>}
        </ul>
      )}
    </div>
  );
}
