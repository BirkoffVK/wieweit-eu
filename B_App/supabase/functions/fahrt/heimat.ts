// Sprint 79-07 (Kresimir 10. 12. 2026: „ja radim sam“): zavičaj igrača (Fahrgast › Heimat) za novu zemlju iz admina – isto kao dosad
// tools/orte_plz.py: GeoNames Postal Codes (CC BY 4.0) <LAND>.zip → mjesta s PLZ-om po pokrajini → heimat_regionen + heimat_orte.
// Pokrajine: DE, AT, CH njemački nazivi (kao u alatu), ostale zemlje naziv iz GeoNamesa (admin name1, izvorni jezik).
// 81-10 (Kresimir 11. 12. 2026): bez pokrajine u GeoNamesu (Srbija) pokrajina iz obrisa karte po koordinatama; drugi izvor „orte“ = opći popis
// naselja GeoNames (export/dump, bez poštanskih brojeva – BiH nema Postal Codes), pokrajina iz obrisa. Greške kao kodovi (heimat_*).
import type { SupabaseClient } from "npm:@supabase/supabase-js@2";
import { obrisRegije, type ObrisRegije } from "./obrisRegija.ts";
import { izZipa } from "./orte.ts";

const SPERRE = new RegExp(
  "GmbH|mbH|\\bAG\\b|\\bKG\\b|\\beG\\b|e\\.V|Agentur|Deutsche|Versicherung|Bank|[Kk]asse|Amt\\b|[Aa]mt |Universit|Klinik|" +
    "Verwaltung|Verlag|Stadtwerke|Ministerium|Institut|Gericht|Bundes|Landes|Zentrale|Service|Post|Krankenhaus|" +
    "Hochschule|Behörde|Direktion|Werk|Versand|Center|Gruppe|Gesellschaft|Genossenschaft|Verband|Verein|Kreis\\b|" +
    "Landkreis|Bezirk|Praxis|Radio|Fernseh|Zeitung|Lotterie|Gewerkschaft|Bistum|Kirche|Stiftung|Akademie|Schule|" +
    "Kaserne|Bundeswehr|Polizei|Messe|Flughafen|Hospital|Rundfunk|Dr\\.|Fa\\.|Firma|Aktiengesellschaft",
);
const KLEIN_OK = new Set(["am", "an", "der", "die", "den", "dem", "im", "in", "bei", "ob", "auf", "vor", "zum", "zur", "unter", "über",
  "a.", "d.", "i.", "b.", "v.", "u.", "a.d.", "i.d.", "und", "ober"]);
const REGIONEN: Record<string, Record<string, string>> = {
  DE: { BW: "Baden-Württemberg", BY: "Bayern", BE: "Berlin", BB: "Brandenburg", HB: "Bremen", HH: "Hamburg", HE: "Hessen", MV: "Mecklenburg-Vorpommern",
    NI: "Niedersachsen", NW: "Nordrhein-Westfalen", RP: "Rheinland-Pfalz", SL: "Saarland", SN: "Sachsen", ST: "Sachsen-Anhalt", SH: "Schleswig-Holstein", TH: "Thüringen" },
  CH: {"AG": "Aargau", "AR": "Appenzell Ausserrhoden", "AI": "Appenzell Innerrhoden", "BL": "Basel-Landschaft", "BS": "Basel-Stadt", "BE": "Bern", "FR": "Freiburg", "GE": "Genf", "GL": "Glarus", "GR": "Graubünden", "JU": "Jura", "LU": "Luzern", "NE": "Neuenburg", "NW": "Nidwalden", "OW": "Obwalden", "SH": "Schaffhausen", "SZ": "Schwyz", "SO": "Solothurn", "SG": "St. Gallen", "TI": "Tessin", "TG": "Thurgau", "UR": "Uri", "VD": "Waadt", "VS": "Wallis", "ZG": "Zug", "ZH": "Zürich" },
  AT: { "01": "Burgenland", "02": "Kärnten", "03": "Niederösterreich", "04": "Oberösterreich", "05": "Salzburg", "06": "Steiermark", "07": "Tirol", "08": "Vorarlberg", "09": "Wien" },
};

const siehtAusWieOrt = (name: string) => {
  if (SPERRE.test(name) || /[0-9&+"/@]/.test(name) || name.length > 40) return false;
  const teile = name.replace(/[()]/g, " ").split(/\s+/).filter(Boolean);
  return teile.length > 0 && teile.length <= 5 && teile.every((t) => t[0] === t[0].toUpperCase() && t[0] !== t[0].toLowerCase() || KLEIN_OK.has(t.toLowerCase()));
};

// opći popis naselja: samo naseljena mjesta (P) – bez dijelova naselja (PPLX), povijesnih, napuštenih i razorenih (PPLH, PPLQ, PPLW, PPLCH)
const NASELJE = new Set(["PPL", "PPLA", "PPLA2", "PPLA3", "PPLA4", "PPLA5", "PPLC", "PPLF", "PPLG", "PPLL", "PPLR", "PPLS"]);

async function geonames(pfad: string, land: string, nema: string): Promise<string> {
  const r = await fetch(`https://download.geonames.org/export/${pfad}/${land}.zip`, { headers: { "User-Agent": "wieweit-admin/1.0 (https://wieweit.com)" } });
  if (r.status === 404) throw new Error(nema);
  if (!r.ok) throw new Error("heimat_geonames_fehler");
  return await izZipa(new Uint8Array(await r.arrayBuffer()), `${land}.txt`);
}

async function obrisLaden(admin: SupabaseClient, land: string) {
  const { data, error } = await admin.from("karte").select("obris").eq("kod", land).maybeSingle();
  if (error) throw new Error(error.message);
  const o = data?.obris as ObrisRegije | null | undefined;
  return o?.proj && Array.isArray(o.laender) && o.laender.length ? obrisRegije(o) : null;
}

async function upisati(admin: SupabaseClient, land: string, namen: Record<string, string>, liste: { land: string; region: string; name: string; plz: string }[]) {
  const reg = Object.entries(namen).map(([kod, naziv]) => ({ land, kod, naziv }));
  if (!reg.length) throw new Error("heimat_keine_regionen");
  const e1 = await admin.from("heimat_regionen").upsert(reg, { onConflict: "land,kod" });
  if (e1.error) throw new Error(e1.error.message);
  for (let i = 0; i < liste.length; i += 1000) {
    const e = await admin.from("heimat_orte").upsert(liste.slice(i, i + 1000), { onConflict: "land,region,name" });
    if (e.error) throw new Error(e.error.message);
  }
  return reg.length;
}

/** quelle „plz“ = GeoNames Postal Codes (dosad); „orte“ = opći popis naselja (bez poštanskih brojeva), pokrajina iz obrisa karte. */
export async function heimatLaden(admin: SupabaseClient, land: string, quelle: "plz" | "orte" = "plz") {
  if (quelle === "orte") return await naseljaLaden(admin, land);
  const tekst = await geonames("zip", land, "heimat_keine_plz");
  const namen: Record<string, string> = { ...(REGIONEN[land] ?? {}) };
  const zeilen: [string, string, string, string][] = []; // plz, name, region, genau
  const ohne: [string, string, string, number, number][] = []; // 81-10: bez pokrajine – plz, name, genau, lat, lon
  for (const z of tekst.split("\n")) {
    const f = z.split("\t");
    if (f.length < 12) continue;
    const plz = f[1].trim(), region = f[4].trim(), genau = f[11].trim();
    let name = f[2].trim();
    if (!name || !plz) continue;
    name = name.replace(/\s+\d+$/, ""); // CH: „Aarau 1“ → Aarau
    if (!region && !REGIONEN[land]) {
      ohne.push([plz, name, genau, Number(f[9]), Number(f[10])]);
      continue;
    }
    if (!REGIONEN[land] && region && f[3].trim()) namen[region] ??= f[3].trim();
    if (!(region in namen)) continue;
    zeilen.push([plz, name, region, genau]);
  }
  // 81-10: GeoNames bez pokrajina (Srbija) – pokrajina iz obrisa karte po koordinatama
  if (ohne.length && !Object.keys(namen).length) {
    const o = await obrisLaden(admin, land);
    if (!o) throw new Error("heimat_kein_obris");
    Object.assign(namen, o.regionen);
    for (const [plz, name, genau, lat, lon] of ohne) {
      const region = Number.isFinite(lat) && Number.isFinite(lon) ? o.fuer(lon, lat) : null;
      if (region) zeilen.push([plz, name, region, genau]);
    }
  }
  const sicher = new Set(zeilen.filter((z) => z[3]).map((z) => z[1]));
  const orte = new Map<string, { name: string; region: string; plz: Set<string> }>();
  let verworfen = 0;
  for (const [plz, name, region, genau] of zeilen) {
    if (!genau) {
      if (land === "CH" || !siehtAusWieOrt(name)) {
        verworfen++;
        continue;
      }
      const teile = name.split(" ");
      if (teile.length >= 2 && sicher.has(teile[0]) && !KLEIN_OK.has(teile[1].toLowerCase())) {
        verworfen++;
        continue;
      }
    } else if (SPERRE.test(name)) {
      verworfen++;
      continue;
    }
    const k = `${name}\u0000${region}`;
    if (!orte.has(k)) orte.set(k, { name, region, plz: new Set() });
    orte.get(k)!.plz.add(plz);
  }
  const liste = [...orte.values()].map((o) => ({ land, region: o.region, name: o.name, plz: [...o.plz].sort().join(" ") }));
  if (!liste.length) throw new Error("heimat_keine_orte");
  const regionen = await upisati(admin, land, namen, liste);
  return { land, regionen, orte: liste.length, verworfen };
}

// 81-10: opći popis naselja GeoNames (export/dump/<LAND>.zip) – naziv na jeziku zemlje, pokrajina iz obrisa karte, bez poštanskog broja
async function naseljaLaden(admin: SupabaseClient, land: string) {
  const o = await obrisLaden(admin, land);
  if (!o) throw new Error("heimat_kein_obris");
  const tekst = await geonames("dump", land, "heimat_keine_orte_quelle");
  const orte = new Map<string, { name: string; region: string }>();
  let verworfen = 0;
  for (const z of tekst.split("\n")) {
    const f = z.split("\t");
    if (f.length < 15 || f[6] !== "P") continue;
    const name = f[1].trim(), lat = Number(f[4]), lon = Number(f[5]);
    if (!NASELJE.has(f[7]) || !name || name.length > 60 || !Number.isFinite(lat) || !Number.isFinite(lon)) {
      verworfen++;
      continue;
    }
    const region = o.fuer(lon, lat);
    if (!region) {
      verworfen++;
      continue;
    }
    orte.set(`${name}\u0000${region}`, { name, region });
  }
  const liste = [...orte.values()].map((x) => ({ land, region: x.region, name: x.name, plz: "" }));
  if (!liste.length) throw new Error("heimat_keine_orte");
  const regionen = await upisati(admin, land, o.regionen, liste);
  return { land, regionen, orte: liste.length, verworfen };
}
