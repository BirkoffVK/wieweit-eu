// Sprint 107-16 (Kresimir 27. 12. 2026): kazalo „pojam → stranica“ – Pomoć (Gdje se što mijenja) i traženje u zaglavlju (Ctrl+K).
// Tekst (admin.kzl_<id>): „Pojam|druge riječi po kojima se traži“ – uređuje se u Jezici › Sučelje. Glavna mjesta po odluci P6 (107-15).
import { t, type TextKey } from "@web/lib/texte";

type Unos = { id: string; href: string; put: TextKey[] };
const P = {
  ko: ["admin.nv_carobnjaci", "admin.rsp_tab"],
  regeln: ["admin.app_betrieb", "admin.app_regeln"],
  abos: ["admin.app_betrieb", "admin.ab_tab"],
  sustav: ["admin.app_betrieb", "admin.app_system"],
  netz: ["admin.nv_karte", "admin.app_netz"],
  igre: ["admin.nv_igre", "admin.ig_titel"],
} satisfies Record<string, TextKey[]>;

export const KAZALO = [
  // igre i raspored
  { id: "pustanje", href: "/carobnjaci/pustanje/", put: ["admin.nv_carobnjaci", "admin.kal_tab"] },
  { id: "raspored", href: "/inhalte/spielplan/", put: P.ko },
  { id: "liga_nova", href: "/carobnjaci/nac/", put: ["admin.nv_carobnjaci", "admin.lg_nac_tab"] },
  { id: "aktivna", href: "/inhalte/igre/", put: P.igre },
  { id: "igra_naziv", href: "/inhalte/igre/", put: P.igre },
  { id: "spremnost", href: "/igre/", put: ["admin.nv_igre", "admin.igp_tab"] },
  { id: "regija_ir", href: "/igre/interrail/", put: ["admin.nv_igre", "admin.ir_tab"] },
  { id: "zakup", href: "/igre/zakup/", put: ["admin.nv_igre", "admin.zk_tab"] },
  { id: "partner", href: "/betrieb/partner/", put: ["admin.nv_igre", "admin.app_partner"] },
  // sadržaj
  { id: "pitanje", href: "/editor/katalog/", put: ["admin.nv_sadrzaj", "admin.ed_katalog"] },
  { id: "brojevi_pitanja", href: "/inhalte/fragen/", put: ["admin.nv_sadrzaj", "admin.app_fragen"] },
  { id: "izdanje", href: "/inhalte/izdanja/", put: ["admin.nv_sadrzaj", "admin.izd_titel"] },
  { id: "grupa", href: "/editor/gruppen/", put: ["admin.nv_sadrzaj", "admin.gr_titel"] },
  { id: "paketi", href: "/inhalte/pakete/", put: ["admin.nv_sadrzaj", "admin.pkt_tab"] },
  { id: "duel_jezik", href: "/carobnjaci/duel/", put: ["admin.nv_carobnjaci", "admin.dj_tab"] },
  // karte
  { id: "kolodvor", href: "/inhalte/netz/", put: P.netz },
  { id: "mreza_objava", href: "/inhalte/netz/", put: P.netz },
  { id: "pravila_rute", href: "/inhalte/netz/#pravila-rute", put: P.netz },
  { id: "rute", href: "/inhalte/rute/", put: ["admin.nv_karte", "admin.app_gen_strecken_titel"] },
  { id: "karta_nova", href: "/carobnjaci/karta/", put: ["admin.nv_carobnjaci", "admin.ka_tab"] },
  { id: "regije", href: "/inhalte/regije/", put: ["admin.nv_karte", "admin.sr_tab"] },
  // jezici i učenje
  { id: "jezik_izbornik", href: "/uebersetzung/sprachen/", put: ["admin.nv_jezici", "admin.sp_titel"] },
  { id: "tekst_sucelja", href: "/uebersetzung/oberflaeche/", put: ["admin.nv_jezici", "admin.ui_titel"] },
  { id: "jezik_novi", href: "/uebersetzung/jezik/", put: ["admin.nv_jezici", "admin.js_tab"] },
  { id: "ucenje_karta", href: "/lernen/karta/", put: ["admin.nv_lernen", "admin.lk_tab"] },
  // moderacija i igrači
  { id: "odgovori", href: "/inhalte/antworten/", put: ["admin.nv_moderacija", "admin.app_antworten"] },
  { id: "odgovori_dana", href: "/inhalte/tagesantworten/", put: ["admin.nv_moderacija", "admin.ta_titel"] },
  { id: "igrac", href: "/spieler/", put: ["admin.app_spieler", "admin.app_suche"] },
  // pravila
  { id: "pravila_igre", href: "/betrieb/regeln/#a-h-rg-", put: [...P.regeln, "admin.rg_titel"] },
  { id: "vozila", href: "/betrieb/regeln/#a-h-rg-fahrzeuge", put: [...P.regeln, "admin.rg_fahrzeuge"] },
  { id: "besplatne", href: "/betrieb/regeln/#a-h-regeln-frei", put: [...P.regeln, "admin.es_bereich_frei"] },
  { id: "vlakovi", href: "/betrieb/regeln/#a-h-regeln-fenster", put: [...P.regeln, "admin.es_bereich_fenster"] },
  { id: "pretplata", href: "/betrieb/regeln/#a-h-regeln-abo", put: [...P.regeln, "admin.es_bereich_abo"] },
  { id: "paket_karata", href: "/betrieb/regeln/#a-h-regeln-paket", put: [...P.regeln, "admin.es_bereich_paket"] },
  { id: "proba", href: "/betrieb/regeln/#a-h-regeln-probe", put: [...P.regeln, "admin.es_bereich_probe"] },
  { id: "duel", href: "/betrieb/regeln/#a-h-regeln-duell", put: [...P.regeln, "admin.es_bereich_duell"] },
  { id: "grupni", href: "/betrieb/regeln/#a-h-regeln-gruppe", put: [...P.regeln, "admin.es_bereich_gruppe"] },
  { id: "bodovi", href: "/betrieb/regeln/#a-h-regeln-bp", put: [...P.regeln, "admin.ef_quellen"] },
  { id: "postignuca", href: "/betrieb/regeln/#regeln-erfolge", put: [...P.regeln, "admin.app_regeln_erfolge"] },
  { id: "zemlje", href: "/betrieb/regeln/#a-h-regeln-laender", put: [...P.regeln, "admin.es_bereich_laender"] },
  { id: "eposta", href: "/betrieb/regeln/#a-h-regeln-betrieb", put: [...P.regeln, "admin.es_bereich_betrieb"] },
  { id: "nadimak", href: "/betrieb/regeln/#a-h-sperre", put: [...P.regeln, "admin.nk_titel"] },
  { id: "prijava_imena", href: "/spieler/namen/", put: ["admin.nv_moderacija", "admin.app_namen"] },
  { id: "upute", href: "/betrieb/regeln/#a-h-carobnjaci", put: [...P.regeln, "admin.car_titel"] },
  { id: "test_nacin", href: "/betrieb/regeln/#a-h-regeln-test", put: [...P.regeln, "admin.es_bereich_test"] },
  // rad
  { id: "otkaz", href: "/betrieb/abos/#vertraege", put: [...P.abos, "admin.vt_titel"] },
  { id: "povrat", href: "/betrieb/abos/#povrati", put: [...P.abos, "admin.app_er_titel"] },
  { id: "obitelj", href: "/betrieb/abos/#obitelji", put: [...P.abos, "admin.fam_titel"] },
  { id: "brisanje", href: "/betrieb/abos/#loeschfristen", put: [...P.abos, "admin.lf_titel"] },
  { id: "pravno", href: "/betrieb/recht/", put: ["admin.app_betrieb", "admin.re_tab"] },
  { id: "brojke", href: "/betrieb/zahlen/", put: ["admin.app_betrieb", "admin.app_zahlen"] },
  { id: "poslovi", href: "/betrieb/system/#poslovi", put: [...P.sustav, "admin.app_sys_jobs"] },
  { id: "baza", href: "/betrieb/system/", put: P.sustav },
  { id: "zapisnik", href: "/betrieb/system/#zapisnik", put: [...P.sustav, "admin.app_pk_titel"] },
  { id: "testni", href: "/betrieb/testdaten/", put: ["admin.app_betrieb", "admin.app_testdaten"] },
] as const satisfies readonly Unos[];

export type Pojam = { id: string; naziv: string; put: string; href: string; trazi: string; prva?: string };
const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d").replace(/ß/g, "ss");

export function pojmovi(): Pojam[] {
  return KAZALO.map((k) => {
    const [naziv, ...druge] = t(`admin.kzl_${k.id}`).split("|");
    const put = k.put.map((x) => t(x)).join(" › ");
    return { id: k.id, naziv: naziv.trim(), put, href: k.href, prva: norm(druge.join(" ")), trazi: norm(`${naziv} ${druge.join(" ")} ${put}`) };
  });
}
/** pogoci: sve riječi upisa u nazivu, drugim riječima ili putanji; redom: naziv tako počinje, naziv sadrži, prva druga riječ, ostalo */
export function trazi(liste: Pojam[], upis: string): Pojam[] {
  const r = norm(upis).trim().split(/\s+/).filter(Boolean);
  if (!r.length) return [];
  const ocjena = (p: Pojam) => {
    const n = norm(p.naziv);
    return n.startsWith(r[0]) ? 0 : n.includes(r[0]) ? 1 : p.prva?.startsWith(r[0]) ? 2 : 3;
  };
  return liste.filter((p) => r.every((x) => p.trazi.includes(x))).sort((a, b) => ocjena(a) - ocjena(b));
}
