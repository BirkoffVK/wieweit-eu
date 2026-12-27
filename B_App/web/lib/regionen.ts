// Pokrajine za Fahrgast → Heimat → Ort (DE Bundesland, AT Bundesland, CH Kanton …); ključ u bazi „LAND|KOD“.
// 78-00k (Kresimir 10. 12. 2026: sadržaj bez builda): države, pokrajine i mjesta iz baze (heimat_regionen, heimat_orte) preko Workera –
// /daten/heimat/index.json (države), /daten/heimat/<LAND>.json ({ regionen, orte: [[mjesto, pokrajina, „PLZ PLZ …“]] }). Nova zemlja bez builda.
import { landEigenName, tId } from "./texte";

const BASIS = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";
/** pokrajine po državi – puni ih heimatLaden (rezerva za naziv; prijevod iz tekstova region.<LAND>_<kod>) */
export const REGIONEN: Record<string, Record<string, string>> = {};
let LAENDER: string[] = ["DE", "AT", "CH"]; // dok popis iz baze ne stigne
export const laender = () => LAENDER;

let LAENDER_LADEN: Promise<string[]> | null = null;
/** države sa zavičajem (redoslijed iz baze) */
export function laenderLaden(): Promise<string[]> {
  LAENDER_LADEN ??= fetch(`${BASIS}/daten/heimat/index.json`)
    .then((r) => (r.ok ? r.json() : Promise.reject(new Error(String(r.status)))))
    .then((d: string[]) => (LAENDER = Array.isArray(d) && d.length ? d : LAENDER))
    .catch(() => {
      LAENDER_LADEN = null;
      return LAENDER;
    });
  return LAENDER_LADEN;
}

export type OrtEintrag = [string, string, string]; // [Ort, Region, „PLZ PLZ …“]
/** mjesta i pokrajine jedne države */
export async function heimatLaden(land: string): Promise<OrtEintrag[]> {
  const r = await fetch(`${BASIS}/daten/heimat/${land.toUpperCase()}.json`);
  if (!r.ok) throw new Error(String(r.status));
  const d = (await r.json()) as { regionen: Record<string, string>; orte: OrtEintrag[] };
  REGIONEN[land.toUpperCase()] = d.regionen ?? {};
  return d.orte ?? [];
}

// 65-07a: naziv na jeziku igrača iz tekstova (region.<LAND>_<kod>, land.<LAND>)
export function regionName(code: string | null | undefined): string {
  if (!code) return "";
  const [land, r] = code.split("|");
  return tId("region.", `${land}_${r}`, REGIONEN[land]?.[r] ?? "");
}
export const landName = (land: string): string => tId("land.", land, land);
/** 106-03: izbornik zemalja – naziv na jeziku te zemlje (Hrvatska, Ελλάδα), rezerva naziv na jeziku sučelja */
export const landNameIzvorno = (land: string, sprache?: string): string => landEigenName(land, sprache) ?? landName(land);
