// AUTOMATSKI GENERIRANO (python tools/orte_plz.py) – ne uređivati ovdje.
// Pokrajine za Fahrgast → Heimat → Ort (DE Bundesland, AT Bundesland, CH Kanton); ključ u bazi „LAND|KOD“.
import { tId } from "./texte";
export const REGIONEN: Record<string, Record<string, string>> = {"DE": {"BW": "Baden-Württemberg", "BY": "Bayern", "BE": "Berlin", "BB": "Brandenburg", "HB": "Bremen", "HH": "Hamburg", "HE": "Hessen", "MV": "Mecklenburg-Vorpommern", "NI": "Niedersachsen", "NW": "Nordrhein-Westfalen", "RP": "Rheinland-Pfalz", "SL": "Saarland", "SN": "Sachsen", "ST": "Sachsen-Anhalt", "SH": "Schleswig-Holstein", "TH": "Thüringen"}, "AT": {"01": "Burgenland", "02": "Kärnten", "03": "Niederösterreich", "04": "Oberösterreich", "05": "Salzburg", "06": "Steiermark", "07": "Tirol", "08": "Vorarlberg", "09": "Wien"}, "CH": {"AG": "Aargau", "AR": "Appenzell Ausserrhoden", "AI": "Appenzell Innerrhoden", "BL": "Basel-Landschaft", "BS": "Basel-Stadt", "BE": "Bern", "FR": "Freiburg", "GE": "Genf", "GL": "Glarus", "GR": "Graubünden", "JU": "Jura", "LU": "Luzern", "NE": "Neuenburg", "NW": "Nidwalden", "OW": "Obwalden", "SH": "Schaffhausen", "SZ": "Schwyz", "SO": "Solothurn", "SG": "St. Gallen", "TI": "Tessin", "TG": "Thurgau", "UR": "Uri", "VD": "Waadt", "VS": "Wallis", "ZG": "Zug", "ZH": "Zürich"}};
export const LAENDER: Record<string, string> = { DE: "Deutschland", AT: "Österreich", CH: "Schweiz" };
// 65-07a: naziv na jeziku igrača iz tekstova (region.<LAND>_<kod>, land.<LAND>); gornji popisi = rezerva i redoslijed
export function regionName(code: string | null | undefined): string {
  if (!code) return "";
  const [land, r] = code.split("|");
  return tId("region.", `${land}_${r}`, REGIONEN[land]?.[r] ?? "");
}
export const landName = (land: string): string => tId("land.", land, LAENDER[land] ?? land);
