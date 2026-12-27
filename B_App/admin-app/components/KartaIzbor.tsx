"use client";
// Sprint 107-09 (Kresimir 27. 12. 2026): jedan izbornik karte za sve stranice – polje za upis (šifra ili naziv, i na jeziku sučelja) i popis
// uvijek istim redom: kontinenti, Interrail, zemlje po nazivu. Enter u polju uzima prvu pogođenu kartu. Pamćenje izbora: lib/igre.tsx (useKarta).
import { useState } from "react";
import { karteRedom, kartaNaziv, kartaTrazi, RAZINE_RED, razinaKarte, type KartaOpcija } from "@/lib/igre";
import { t } from "@web/lib/texte";

export function KartaIzbor(p: { karten: readonly KartaOpcija[]; value: string; onChange: (k: string) => void; disabled?: boolean; prazno?: boolean }) {
  const [q, setQ] = useState("");
  const svi = karteRedom(p.karten);
  const rijeci = q.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const pogodak = rijeci.length ? svi.filter((k) => rijeci.every((r) => kartaTrazi(k).includes(r))) : svi;
  const vidljive = pogodak.some((k) => k.kod === p.value) ? pogodak : svi.filter((k) => k.kod === p.value || pogodak.includes(k));
  const uzmi = (k: string) => {
    setQ("");
    if (k !== p.value) p.onChange(k);
  };
  return (
    <>
      <label>
        <span>{t("admin.kiz_trazi")}</span>
        <input
          className="a-schmal"
          value={q}
          disabled={p.disabled}
          placeholder={t("admin.kiz_trazi_h")}
          onChange={(e) => setQ(e.target.value)}
          onKeyDown={(e) => {
            if (e.key !== "Enter") return;
            e.preventDefault();
            if (rijeci.length && pogodak.length) uzmi((pogodak.find((k) => k.kod.toLowerCase() === q.trim().toLowerCase()) ?? pogodak[0]).kod);
          }}
        />
      </label>
      <label>
        <span>{t("admin.kiz_karta")}</span>
        <select value={p.value} disabled={p.disabled} onChange={(e) => uzmi(e.target.value)}>
          {(p.prazno || !p.value) && <option value="">–</option>}
          {RAZINE_RED.map((r) => {
            const l = vidljive.filter((k) => razinaKarte(k.kod) === r);
            return l.length ? (
              <optgroup key={r} label={t(`admin.kiz_${r}`)}>
                {l.map((k) => (
                  <option key={k.kod} value={k.kod}>
                    {kartaNaziv(k.kod, k.naziv)} ({k.kod}){k.aktiv === false ? ` · ${t("admin.rt_karta_inaktiv")}` : ""}
                  </option>
                ))}
              </optgroup>
            ) : null;
          })}
        </select>
      </label>
      {rijeci.length > 0 && <span className="a-leise a-klein">{pogodak.length ? t("admin.kiz_pogodaka", { n: pogodak.length }) : t("admin.kiz_nema")}</span>}
    </>
  );
}
