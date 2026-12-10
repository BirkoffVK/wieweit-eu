// Sprint 57-08 (Kresimir 9. 12. 2026: „trebaju nam i /hr/ kolodvori stranica i /en/ …“): stranice kolodvora po jeziku – adresa nosi jezik.
//   /de/bahnhof/…  njemački (i jezici bez vlastite adrese – oni i dalje po kolačiću wieweit_ui)
//   /hr/kolodvor/… hrvatski   /en/station/… engleski
// Tko što gleda ostaje kao dosad (jezik sučelja iz kolačića): posjetitelj s kolačićem de/hr/en na tuđoj adresi ide na adresu svog jezika;
// bez kolačića (npr. tražilica) stranica je na jeziku adrese. Varijanta jezika (de-AT, en-US …) ostaje iz kolačića.
import { PSEUDO, uiJetzt } from "./texte";

export const BAHNHOF_BASIS: Record<string, string> = { de: "/de/bahnhof/", hr: "/hr/kolodvor/", en: "/en/station/" };
const STANDARD: Record<string, string> = { de: "de-DE", hr: "hr-HR", en: "en-GB" };
export const BAHNHOF_PFAD = /^\/(de\/bahnhof|hr\/kolodvor|en\/station)(?:\/(?:([A-Za-z0-9_-]{2,40})(\/?))?)?$/;

const familie = (ui: string) => (ui && ui !== PSEUDO ? ui.slice(0, 2) : "");
/** adresa popisa kolodvora na jeziku ove stranice */
export const bahnhofBasis = (ui = uiJetzt()) => BAHNHOF_BASIS[familie(ui)] ?? BAHNHOF_BASIS.de;
/** jezik (de / hr / en) adrese kolodvora */
export const basisSprache = (basis: string) => basis.split("/")[1];

/** jezik sučelja za stranicu kolodvora: kolačić iste obitelji jezika ostaje (de-AT …), inače jezik adrese; jezici bez vlastite adrese na /de/ po kolačiću */
export function uiFuerBahnhof(sprache: string, ui: string): string {
  const f = familie(ui);
  if (f === sprache) return ui;
  if (sprache === "de" && f && !BAHNHOF_BASIS[f]) return ui;
  return STANDARD[sprache];
}
/** posjetitelj s kolačićem de / hr / en na adresi drugog jezika → adresa njegova jezika (null = ostaje) */
export function bahnhofUmleitung(sprache: string, ui: string): string | null {
  const f = familie(ui);
  return f && f !== sprache && BAHNHOF_BASIS[f] ? BAHNHOF_BASIS[f] : null;
}
