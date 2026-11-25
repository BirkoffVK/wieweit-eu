// Sprint 23 – prikaz sponzora uz vozilo (odluke Kresimira 23. 11. 2026): vozilo ostaje neutralno (emoji + ime),
// uz njega mali logo, ime i oznaka „Anzeige“; klik otvara stranicu sponzora (rel="sponsored"). Slobodno mjesto:
// „Dein Logo hier? Sponsor werden“ – samo u Tagesbilanzu i legendi (prekidač u content/sponsoren.yaml).
"use client";
import { logoUrl, sponsorAm, sponsorKlick, useSponsoren, type SponsorBuchung, type SponsorDaten } from "@/lib/sponsoren";

import { t } from "@/lib/texte";
export function SponsorMarke({ b, kurz = false }: { b: SponsorBuchung; kurz?: boolean }) {
  const inhalt = (
    <>
      {!kurz && <span className="sp-praes">{t("sponsor.praesentiert_von")}</span>}
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img className="sp-logo" src={logoUrl(b)} alt={b.name} loading="lazy" />
      {!kurz && <span className="sp-name">{b.name}</span>}
      {/* Sprint 31 (G7): u legendi umjesto sitnog loga ime (CSS) */}
      {kurz && <span className="sp-name-kurz">{b.name}</span>}
      <span className="sp-anzeige">{t("sponsor.anzeige")}</span>
    </>
  );
  if (!b.url)
    return (
      <span className={`sponsor${kurz ? " kurz" : ""}`} title={t("sponsor.titel", { name: b.name })}>
        {inhalt}
      </span>
    );
  return (
    <a
      className={`sponsor${kurz ? " kurz" : ""}`}
      href={b.url}
      target="_blank"
      rel="sponsored noopener noreferrer"
      title={t("sponsor.titel", { name: b.name })}
      onClick={(ev) => {
        ev.stopPropagation(); // ne otvara/zatvara redak u Tagesbilanzu
        sponsorKlick(b);
      }}
    >
      {inhalt}
    </a>
  );
}

// sponzor vozila na dan vožnje (nakon odgovora, Tagesbilanz, Fahrtenbuch)
export function SponsorFuer({ spiel, fahrzeug, datum, kurz = false }: { spiel: string; fahrzeug: string | null | undefined; datum: string; kurz?: boolean }) {
  const d = useSponsoren(spiel);
  const b = sponsorAm(d, fahrzeug, datum);
  return b ? <SponsorMarke b={b} kurz={kurz} /> : null;
}

// „Dein Logo hier?“ – kad barem jedno od navedenih vozila taj dan nema sponzora
export function SponsorFrei({ d, fahrzeuge, datum }: { d: SponsorDaten | null; fahrzeuge: (string | null | undefined)[]; datum: string }) {
  if (!d?.frei_hinweis || !d.kontakt_url) return null;
  if (!fahrzeuge.some((f) => f && !sponsorAm(d, f, datum))) return null;
  return (
    <p className="sp-frei">
      <a href={d.kontakt_url} target="_blank" rel="noopener noreferrer">
        {t("sponsor.frei")}
      </a>
    </p>
  );
}
