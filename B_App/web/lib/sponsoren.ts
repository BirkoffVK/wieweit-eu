// Sprint 23 – sponzori na vozilima (odluke Kresimira 23. 11. 2026, A_Doku/AC_Sprint/23_Sprint_Sponzori_Vozila.md).
// Zakupi dolaze iz baze (public.sponsoren) po ligi; igra sama bira zakup po DATUMU vožnje i vozilu – zato stara vožnja
// (Fahrtenbuch) uvijek pokazuje sponzora toga dana. Prikaze broji baza iz vožnji; ovdje se samo javlja klik (+1 po danu).
// Bez servera (lokalni prototip) nema sponzora.
import { useEffect, useState } from "react";
import { SERVER_AKTIV, sponsorenLaden, sponsorKlickMelden, type SponsorDaten, type SponsorBuchung } from "./server";

export type { SponsorDaten, SponsorBuchung };

const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";
// 37-09: logo iz admina leži u Supabase Storageu (logo_url); stari / testni zakupi u web/public/sponsoren/
export const logoUrl = (b: SponsorBuchung) => b.logo_url || `${BASIS}/sponsoren/${encodeURIComponent(b.logo)}`;

// jedan upit po ligi i otvaranju stranice (zakupa je malo; mijenjaju se najviše jednom mjesečno)
const CACHE = new Map<string, Promise<SponsorDaten | null>>();
function laden(spiel: string): Promise<SponsorDaten | null> {
  if (!SERVER_AKTIV) return Promise.resolve(null);
  if (!CACHE.has(spiel))
    CACHE.set(
      spiel,
      sponsorenLaden(spiel).catch(() => {
        CACHE.delete(spiel); // sljedeći put ponovno (npr. bez mreže)
        return null;
      })
    );
  return CACHE.get(spiel)!;
}

export function useSponsoren(spiel: string | null | undefined): SponsorDaten | null {
  const [d, setD] = useState<SponsorDaten | null>(null);
  useEffect(() => {
    if (!spiel) return;
    let aktiv = true;
    laden(spiel).then((x) => aktiv && setD(x));
    return () => {
      aktiv = false;
    };
  }, [spiel]);
  return d;
}

// zakup koji je na taj dan vrijedio za to vozilo (datum JJJJ-MM-TT)
export function sponsorAm(d: SponsorDaten | null, fahrzeug: string | null | undefined, datum: string): SponsorBuchung | null {
  if (!d || !fahrzeug) return null;
  return d.buchungen.find((b) => b.fahrzeug === fahrzeug && b.von <= datum && datum <= b.bis) ?? null;
}

export function sponsorKlick(b: SponsorBuchung) {
  sponsorKlickMelden(b.id).catch(() => {}); // ne smije smetati otvaranju stranice sponzora
}
