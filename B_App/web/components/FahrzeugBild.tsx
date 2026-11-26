"use client";
// Vizualni identitet (odluke Kresimira 26. 11. 2026): vozila u odgovorima kao 3D ikone iz Blendera (A_Doku/AB_Art/blender/,
// web/public/fahrzeuge/<id>.webp) umjesto emojija. Tekst za dijeljenje i karta ostaju s emojijima.
// Nepoznato vozilo ili slika koja se ne učita → emoji kao prije.
// Odluka Kresimira 26. 11. 2026 (19:25): vozila se prodaju po razdobljima (tjednima) – kad je vozilo toga dana prodano, umjesto
// naše ikone stoji LOGO PARTNERA (isti krug, ista veličina). Zato uz spiel + datum komponenta sama traži zakup (sponsoren).
// Oznaka „Anzeige“ i poveznica ostaju u retku (SponsorFuer).
import { useState } from "react";
import type { Fahrzeug } from "@/lib/typen";
import { logoUrl, sponsorAm, useSponsoren } from "@/lib/sponsoren";
import { t, tId } from "@/lib/texte";

const BILDER = new Set(["zu_fuss", "fahrrad", "bus", "auto", "zug", "schnellzug", "flugzeug", "rakete"]);

export function FahrzeugBild({
  f,
  groesse = 22,
  titel = true,
  spiel,
  datum,
}: {
  f: Fahrzeug | null | undefined;
  groesse?: number;
  titel?: boolean;
  spiel?: string | null; // s datumom: logo partnera umjesto ikone, kad je vozilo toga dana prodano
  datum?: string | null;
}) {
  const [fehler, setFehler] = useState(false);
  const [logoFehler, setLogoFehler] = useState(false);
  const sp = useSponsoren(spiel && datum ? spiel : null);
  if (!f) return null;
  const name = tId("fahrzeug.", f.id, f.name);
  const b = datum && !logoFehler ? sponsorAm(sp, f.id, datum) : null;
  if (b)
    return (
      <span className="fz-logo" style={{ width: groesse, height: groesse }} title={t("sponsor.titel", { name: b.name })}>
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src={logoUrl(b)} alt={`${name} · ${b.name}`} onError={() => setLogoFehler(true)} />
      </span>
    );
  if (fehler || !BILDER.has(f.id))
    return (
      <span className="fz-emoji" role="img" aria-label={name} title={titel ? name : undefined}>
        {f.emoji}
      </span>
    );
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img
      className="fz-bild"
      src={`/fahrzeuge/${f.id}.webp`}
      alt={name}
      title={titel ? name : undefined}
      width={groesse}
      height={groesse}
      style={{ width: groesse, height: groesse }}
      onError={() => setFehler(true)}
    />
  );
}
