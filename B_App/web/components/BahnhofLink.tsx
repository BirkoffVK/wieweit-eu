// Sprint 16 (O6, odluka Kresimira 21. 11. 2026): poveznice iz igre na javne stranice kolodvora /de/bahnhof/<slug>/
// (slaže ih Worker; u `npm run mobil` daju 404). Ne usred vožnje – samo izbor (redak Von → Nach), Tagesbilanz i Fahrtenbuch.
// Otvara se u istoj kartici; stanje dana je spremljeno.
import { Fragment, type ReactNode } from "react";
import { SPIEL_ID } from "@/lib/liga";
import { uiSprache } from "@/lib/texte";

// 57-05: stranice kolodvora svih igara (de, hr, gb) su zajedničke (Worker zbraja igre kolodvora).
// 57-08: na jeziku sučelja igrača – /de/bahnhof/, /hr/kolodvor/, /en/station/ (ostali jezici: /de/bahnhof/, Worker po kolačiću)
// 16. 12. 2026 (Kresimir): ?igra=<otvorena igra> – kolodvor je u KO, IR i nacionalnoj igri; Worker pokazuje kartu i podatke te igre
const BASIS: Record<string, string> = { de: "/de/bahnhof/", hr: "/hr/kolodvor/", en: "/en/station/" };
export const bahnhofPfad = (id: string) =>
  `${BASIS[(uiSprache() ?? "").slice(0, 2)] ?? BASIS.de}${id.replace(/_/g, "-")}/${SPIEL_ID ? `?igra=${encodeURIComponent(SPIEL_ID)}` : ""}`;

export function BahnhofLink({ id, name }: { id: string; name: string }) {
  return (
    <a className="bahnhof-link" href={bahnhofPfad(id)}>
      {name}
    </a>
  );
}

// popis kolodvora s razdjelnikom („Kiel · Lübeck · Hamburg“)
export function BahnhofListe({ ids, name, trenner }: { ids: string[]; name: (id: string) => string; trenner: string }): ReactNode {
  return ids.map((id, i) => (
    <Fragment key={id + i}>
      {i > 0 ? trenner : null}
      <BahnhofLink id={id} name={name(id)} />
    </Fragment>
  ));
}
