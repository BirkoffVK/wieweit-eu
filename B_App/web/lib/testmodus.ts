// Sprint 39 (odluka Kresimira 27. 11. 2026): Testmodus samo za prijavljene račune s popisa `testmodus_emails`
// (Admin → Einstellungen; server odlučuje – bin_tester u lib/server.ts). Živa vrijednost + događaj za komponente
// (hook useTestmodus u components/spiel/allgemein.ts). Bez servera (lokalni razvoj) uvijek uključen.
export let TESTMODUS = false;
export const TESTMODUS_EVENT = "wieweit:testmodus";
export function testmodusSetzen(an: boolean) {
  if (TESTMODUS === an) return;
  TESTMODUS = an;
  if (typeof window !== "undefined") window.dispatchEvent(new Event(TESTMODUS_EVENT));
}
