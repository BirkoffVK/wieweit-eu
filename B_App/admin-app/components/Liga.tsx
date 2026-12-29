"use client";
// Sprint 93 (Kresimir 16. 12. 2026: „to treba ići kroz wizard … jedan za KO ligu, jedan za IR lige i jedan za nacionalne lige“):
// Čarobnjaci › KO liga / IR lige / nacionalne lige – od pitanja do aktivne igre, bez skakanja po adminu. Jedna komponenta, koraci po vrsti:
// KO  (93-02): karta · izvori po jeziku · igra · zajednički plan · rute · raspored · postavke · aktiviranje
// IR  (93-03): karta · dopuna odgovora (O5) · izvor i jezici regije · igra · rute · paketi · raspored · postavke · aktiviranje
// 107-10: izvori, odobrenje i razlikovne riječi su jedan korak „Izvori“ (ista tablica); rute = sažetak + „Složi rute“ (cijela stranica: Karte › Rute).
// nac (93-04): kao IR bez dopune.
// Jedna liga, jezik po igraču (O1): KO – izvor po jeziku (admin_kontinent_izvori); IR / nac – jedan izvor, jezici = sprache + dodatni_jezici (81-03).
// Odobrenje cijelog izvora jednim klikom (O2, admin_liga_odobri). Stanje koraka računa baza (admin_karta_spremnost, admin_liga_izvori,
// admin_igra_spremnost); svaki korak se može otvoriti. Plan: A_Doku/AC_Sprint/Sprint-93/93_Sprint_Carobnjaci_objava_voznje.md
import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { kartaNaziv, useKarta, type KartaOpcija } from "@/lib/igre";
import { Carobnjak, useKorak, type KorakStanje, type Napredak } from "./Carobnjak";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { GlavnoMjesto } from "./GlavnoMjesto";
import { KartaIzbor } from "./KartaIzbor";
import { RuteSazetak } from "./Rute";
import ZajednickiPlan from "./ZajednickiPlan";
import { fmtDatum, fmtZahl, t, tn, type TextKey } from "@web/lib/texte";

export type LigaVrsta = "ko" | "ir" | "nac";
export type LigaKorak = K;
type K = "karta" | "dopuna" | "izvori" | "igra" | "plan" | "rute" | "paketi" | "raspored" | "postavke" | "aktiv";
const KORACI: Record<LigaVrsta, K[]> = {
  ko: ["karta", "izvori", "igra", "plan", "rute", "raspored", "postavke", "aktiv"],
  ir: ["karta", "dopuna", "izvori", "igra", "rute", "paketi", "raspored", "postavke", "aktiv"],
  nac: ["karta", "izvori", "igra", "rute", "paketi", "raspored", "postavke", "aktiv"],
};
const NASLOV: Record<K, TextKey> = {
  karta: "admin.start_s_karta", dopuna: "admin.lg_s_dopuna", izvori: "admin.lg_s_izvori",
  igra: "admin.start_s_igra", plan: "admin.zp_titel", rute: "admin.start_s_rute", paketi: "admin.start_s_pakete", raspored: "admin.rsp_tab",
  postavke: "admin.start_s_postavke", aktiv: "admin.lg_s_aktiv",
};
const TAB: Record<LigaVrsta, TextKey> = { ko: "admin.lg_ko_tab", ir: "admin.lg_ir_tab", nac: "admin.lg_nac_tab" };
const TITEL: Record<LigaVrsta, TextKey> = { ko: "admin.lg_ko_titel", ir: "admin.lg_ir_titel", nac: "admin.lg_nac_titel" };
const TIPP: Record<LigaVrsta, TextKey> = { ko: "admin.lg_ko_tipp", ir: "admin.lg_ir_tipp", nac: "admin.lg_nac_tipp" };

// 93-04: poveznica na čarobnjak lige karte (Igre › Pregled, Nova karta) – vrsta po karti, korak po imenu
export const ligaVrstaKarte = (karta: string): LigaVrsta => (karta.startsWith("KO-") ? "ko" : karta.startsWith("IR-") ? "ir" : "nac");
export const ligaTab = (karta: string): TextKey => TAB[ligaVrstaKarte(karta)];
export function ligaUrl(karta: string, korak?: K): string {
  const v = ligaVrstaKarte(karta);
  const n = korak ? KORACI[v].indexOf(korak) + 1 : 0;
  return `/carobnjaci/${v}/?karta=${encodeURIComponent(karta)}${n > 0 ? `&korak=${n}` : ""}`;
}

type St = { stanje: Exclude<KorakStanje, null> };
type KartaSp = {
  aktiv: boolean;
  mreza: St & { kolodvori: number };
  objava: St & { objavljeno: string | null };
  jezici: Record<string, { nazivi: number; tekstovi: number }>;
};
type Izvor = {
  quelle: string; izdanje: string; sprache: string; jezici: string[];
  pitanja: number; s_tekstom: number; odobreno: number; po_jeziku: Record<string, number>;
  kurz: Record<string, { odgovora: number; generirano: number; snimljeno: string }>;
};
type LigaIzvori = { razina: string; karta_jezik: string; fali: string[]; izvori: Izvor[]; regija_jezici: string[] | null; dopuna: string | null };
type Igra = { kod: string; naziv: string | null; kurz: string | null; jezik: string; aktiv: boolean; quellen: { quelle: string; izdanje: string }[] | null; prvi_dan_nr: number | null };
type Spremnost = {
  heute: string;
  n: number;
  izvori: St;
  duel: St & { pitanja: number };
  rute: St & { n: number };
  paketi: St & { n: number; runde: number; frei: number };
  raspored: St & { do: string | null; dana: number };
  postavke: St;
  aktivna: St;
};
type Plan = { do: string | null; dana: number; slobodno?: number }; // 108-02: slobodno = složeni dani plana bez datuma

const TAG_MS = 86_400_000;
/** dokle seže KO plan od dana `od`: zadnji dan s datumom, zatim još toliko dana koliko je slobodnih dana plana */
const planDo = (p: Plan, od: string) => plus(p.do && p.do >= plus(od, -1) ? p.do : plus(od, -1), p.slobodno ?? 0);
const DIO = 10; // dana po pozivu admin_raspored_anwenden
const ZALIHA = 30; // prijedlog: rute / paketi za 30 dana unaprijed
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const ZNAK: Record<string, string> = { gotovo: "✅", nedostaje: "⚠️", ceka: "⏳" };
const odobrenOk = (i: Izvor) => i.pitanja > 0 && i.odobreno >= i.s_tekstom;
const kurzOk = (i: Izvor, j: string) => !!i.kurz[j] && i.kurz[j].generirano >= i.kurz[j].odgovora && i.kurz[j].odgovora > 0;
const tekstOk = (i: Izvor, j: string) => (i.po_jeziku[j] ?? 0) >= i.pitanja;

async function fahrt<T>(body: Record<string, unknown>): Promise<T> {
  const { data, error } = await sb().functions.invoke("fahrt", { body });
  if (error) {
    const ctx = (error as { context?: Response }).context;
    const grund = ctx ? await ctx.json().then((x: { fehler?: string }) => x.fehler).catch(() => null) : null;
    throw new Error(grund ?? error.message);
  }
  return data as T;
}

// lige vrste: KO – kontinenti, IR – regije s kartom, nac – karte zemalja s nacionalnim pitanjima
async function ligeLaden(vrsta: LigaVrsta): Promise<KartaOpcija[]> {
  if (vrsta === "nac") {
    const { data, error } = await sb().from("karte").select("kod, naziv, aktiv").order("kod");
    if (error) throw new Error(error.message);
    return ((data ?? []) as KartaOpcija[]).filter((k) => /^[A-Z]{2}$/.test(k.kod));
  }
  const [r, k] = await Promise.all([
    sb().from("ir_regije").select("sifra").eq("vrsta", vrsta === "ko" ? "kontinent" : "ir").order("reihenfolge"),
    sb().from("karte").select("kod, naziv, aktiv"),
  ]);
  if (r.error) throw new Error(r.error.message);
  if (k.error) throw new Error(k.error.message);
  const regije = new Set(((r.data ?? []) as { sifra: string }[]).map((x) => x.sifra));
  return ((k.data ?? []) as KartaOpcija[]).filter((x) => regije.has(x.kod));
}

// 16. 12. 2026 (Kresimir): nacionalne lige po IR ligi – zemlja pripada IR ligi u kojoj je cijela (dijelovi s 2 slova; CH-GE i sl. ne);
// diaspora IR-TR (DE, FR, NL, AT, BE) ide svojoj matičnoj IR ligi (ondje je ranije u popisu dijelova). Karte bez IR lige → „bez IR lige“ ("").
type IrZemlje = { sifra: string; zemlje: string[] };
async function irZemljeLaden(): Promise<IrZemlje[]> {
  const { data, error } = await sb().from("ir_regije").select("sifra, dijelovi").eq("vrsta", "ir").order("reihenfolge");
  if (error) throw new Error(error.message);
  const regije = ((data ?? []) as { sifra: string; dijelovi: string[] | null }[]).map((r) => ({ sifra: r.sifra, d: (r.dijelovi ?? []).filter((x) => /^[A-Z]{2}$/.test(x)) }));
  const doma = new Map<string, { sifra: string; i: number }>();
  for (const r of regije) r.d.forEach((z, i) => (!doma.has(z) || i < doma.get(z)!.i) && doma.set(z, { sifra: r.sifra, i }));
  return regije.map((r) => ({ sifra: r.sifra, zemlje: r.d.filter((z) => doma.get(z)?.sifra === r.sifra) })).filter((r) => r.zemlje.length);
}

export default function Liga({ vrsta }: { vrsta: LigaVrsta }) {
  const koraci = KORACI[vrsta];
  const { spielSetzen } = useAdmin();
  const [lige, setLige] = useState<KartaOpcija[]>([]);
  const [karta, setKarta] = useKarta(lige); // 107-09: isti izbor karte na svim stranicama
  const kartaRef = useRef(karta);
  kartaRef.current = karta;
  const [irZemlje, setIrZemlje] = useState<IrZemlje[]>([]);
  const irOd = (k: string) => irZemlje.find((r) => r.zemlje.includes(k))?.sifra ?? "";
  const [voznja, setVoznja] = useState<string | null>(null); // 96-13: nac – karta IR lige na kojoj liga vozi (null = vlastita)
  const kartaIgre = voznja ?? karta;
  const [korak, setKorak] = useKorak(koraci.length);
  const [ks, setKs] = useState<KartaSp | null>(null);
  const [iz, setIz] = useState<LigaIzvori | null>(null);
  const [igra, setIgra] = useState<Igra | null | undefined>(undefined);
  const [sp, setSp] = useState<Spremnost | null>(null);
  const [plan, setPlan] = useState<Plan | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [napredak, setNapredak] = useState<Napredak | null>(null);
  const stopp = useRef(false);
  const [nKrug, setNKrug] = useState<number | null>(null);
  const [ab, setAb] = useState("");
  const [tage, setTage] = useState(30);
  const [post, setPost] = useState<{ fuer: string; naziv: string; kurz: string; prvi: string } | null>(null);

  useEffect(() => {
    Promise.all([ligeLaden(vrsta), vrsta === "nac" ? irZemljeLaden() : Promise.resolve([])])
      .then(([l, irz]) => {
        setLige(l);
        setIrZemlje(irz);
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [vrsta]);

  const laden = useCallback(
    async (k: string) => {
      // 107-11: usporedno sve što ne ovisi jedno o drugom; svaki dio se pokaže čim stigne (zakašnjeli odgovor druge karte se odbaci)
      const vrijedi = () => kartaRef.current === k;
      // 96-13: nacionalna liga male zemlje vozi na karti IR lige (karte.nac_karta) – karta, rute i igra s te karte (igre.zemlja = k)
      const nkP: Promise<string | null> =
        vrsta === "nac"
          ? Promise.resolve(sb().from("karte").select("nac_karta").eq("kod", k).maybeSingle()).then((r) => (r.data as { nac_karta: string | null } | null)?.nac_karta ?? null)
          : Promise.resolve(null);
      const igraLaden = async () => {
        const nk = await nkP;
        let q = sb().from("igre").select("kod, naziv, kurz, jezik, aktiv, quellen, prvi_dan_nr").eq("karta", nk ?? k).eq("razina", vrsta);
        if (nk) q = q.eq("zemlja", k);
        const c = await q.order("nr").limit(1);
        if (c.error) throw new Error(c.error.message);
        const g = ((c.data ?? []) as Igra[])[0] ?? null;
        if (vrijedi()) setIgra(g);
        const s = g ? await rpc<Spremnost>("admin_igra_spremnost", { p_igra: g.kod }) : null;
        if (vrijedi()) setSp(s);
      };
      await Promise.all([
        nkP.then(async (nk) => {
          if (vrijedi()) setVoznja(nk);
          const a = await rpc<KartaSp>("admin_karta_spremnost", { p_karta: nk ?? k });
          if (vrijedi()) setKs(a);
        }),
        rpc<LigaIzvori>("admin_liga_izvori", { p_vrsta: vrsta, p_liga: k }).then((b) => vrijedi() && setIz(b)),
        igraLaden(),
        vrsta === "ko" ? rpc<Plan>("admin_zajednicki_plan").then((d) => vrijedi() && setPlan(d)) : null,
      ]);
    },
    [vrsta],
  );
  const osvjezi = useCallback(() => {
    if (karta) laden(karta).catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [karta, laden]);
  useEffect(() => {
    setKs(null);
    setIz(null);
    setIgra(undefined);
    setSp(null);
    setNKrug(null);
    setAb("");
    osvjezi();
  }, [osvjezi]);

  async function radnja(f: () => Promise<string | null>) {
    setLaeuft(true);
    setMeldung(null);
    stopp.current = false;
    try {
      const text = await f();
      if (text) setMeldung({ text });
    } catch (e) {
      setMeldung({ text: e instanceof Error && e.message === "__stopp" ? t("admin.app_td_angehalten") : aktionFehler(e), fehler: true });
    } finally {
      setNapredak(null);
      setLaeuft(false);
      if (kartaRef.current) await laden(kartaRef.current).catch(() => {});
    }
  }
  const halt = () => {
    if (stopp.current) throw new Error("__stopp");
  };

  // ---- stanja
  const izvori = iz?.izvori ?? [];
  const heute = sp?.heute ?? new Date().toISOString().slice(0, 10);
  const kolodvori = ks?.mreza.kolodvori ?? 0;
  const jeziciKarte = ks ? Object.entries(ks.jezici) : [];
  const jeziciBezTeksta = jeziciKarte.filter(([, v]) => v.tekstovi < kolodvori).map(([j]) => j);
  const dopunaOk = vrsta !== "ir" || !!iz?.dopuna;
  const bezIgre = igra === null;
  const izIgre = (s: KorakStanje | undefined): KorakStanje => (bezIgre ? "nedostaje" : (s ?? null));
  const kurzFali = izvori.flatMap((i) => i.jezici.filter((j) => !kurzOk(i, j)).map((j) => ({ i, j })));
  const igraQ = new Set((igra?.quellen ?? []).map((q) => `${q.quelle}|${q.izdanje}`));
  const izvoriUIgri = izvori.filter((i) => igraQ.has(`${i.quelle}|${i.izdanje}`)).length;
  // 107-10: karta spremna za igru (uvjet aktiviranja kao prije); korak pokazuje ⚠️ i kad samo fale tekstovi kolodvora
  const kartaSpremna: KorakStanje = !ks
    ? null
    : !ks.aktiv || ks.mreza.stanje !== "gotovo" || ks.objava.stanje === "nedostaje"
      ? "nedostaje"
      : ks.objava.stanje === "ceka"
        ? "ceka"
        : "gotovo";
  const sveOdobreno = izvori.length > 0 && izvori.every(odobrenOk);
  const stanjeOd: Record<K, KorakStanje> = {
    karta: ks && jeziciBezTeksta.length ? "nedostaje" : kartaSpremna,
    dopuna: !iz ? null : iz.dopuna ? "gotovo" : "nedostaje",
    izvori: !iz
      ? null
      : sveOdobreno && !kurzFali.length && izvori.every((i) => i.pitanja > 0 && (vrsta === "ko" ? i.s_tekstom === i.pitanja : i.jezici.every((j) => tekstOk(i, j))))
        ? "gotovo"
        : "nedostaje",
    igra: igra === undefined ? null : !igra || izvoriUIgri < izvori.length ? "nedostaje" : (sp?.izvori.stanje ?? null),
    // 108-02: plan seže do zadnjeg dana s datumom + slobodni dani plana (bez datuma)
    plan: !plan ? null : planDo(plan, heute) >= plus(heute, 13) ? "gotovo" : "nedostaje",
    rute: izIgre(sp?.rute.stanje),
    paketi: izIgre(sp?.paketi.stanje),
    raspored: izIgre(sp?.raspored.stanje),
    postavke: izIgre(sp?.postavke.stanje),
    aktiv: izIgre(sp?.aktivna.stanje),
  };
  const stanja = koraci.map((k) => stanjeOd[k]);
  const sveSpremno = koraci.filter((k) => k !== "aktiv").every((k) => (k === "karta" ? kartaSpremna : stanjeOd[k]) === "gotovo");
  const k = koraci[korak - 1] ?? "karta";

  // ---- dopuna (IR)
  async function dopunaSetzen(da: boolean) {
    if (!(await frage(t(da ? "admin.lg_dp_frage" : "admin.lg_dp_ponisti_frage", { liga: karta }), t(da ? "admin.lg_dp_knopf" : "admin.lg_dp_ponisti")))) return;
    await radnja(async () => {
      await rpc("admin_ir_dopuna_setzen", { p_sifra: karta, p_gotovo: da });
      return null;
    });
  }

  // ---- karta vožnje (nac, 96-13)
  const voznjaSetzen = (nk: string) =>
    radnja(async () => {
      await rpc("admin_karta_nac_karta", { p_karta: karta, p_nac: nk || null });
      return null;
    });

  // ---- odobrenje
  const odobri = (lista: Izvor[], da: boolean) =>
    radnja(async () => {
      let n = 0;
      for (const [x, i] of lista.entries()) {
        halt();
        setNapredak({ text: t("admin.lg_od_laeuft", { izvor: i.quelle, n: x + 1, von: lista.length }), anteil: x / lista.length });
        n += await rpc<number>("admin_liga_odobri", { p_vrsta: vrsta, p_liga: karta, p_quelle: i.quelle, p_izdanje: i.izdanje, p_freigabe: da });
      }
      return t(da ? "admin.lg_od_ok" : "admin.lg_od_povuceno", { n: fmtZahl(n) });
    });
  async function povuci(i: Izvor) {
    if (!(await frage(t("admin.lg_od_povuci_frage", { izvor: i.quelle }), t("admin.lg_od_povuci")))) return;
    await odobri([i], false);
  }

  // ---- razlikovne riječi (izvor × jezik, po 40 pitanja po pozivu)
  const generiraj = (lista: { i: Izvor; j: string }[]) =>
    radnja(async () => {
      for (const [x, { i, j }] of lista.entries()) {
        let od = "";
        for (;;) {
          halt();
          setNapredak({ text: t("admin.lg_rr_laeuft", { izvor: i.quelle, sprache: j, n: x + 1, von: lista.length }), anteil: x / lista.length });
          const d = await fahrt<{ weiter: string; kraj: boolean }>({ aktion: "razlikovne", zielgruppe: i.quelle, sprache: j, od, limit: 40 });
          if (d.kraj || d.weiter === od) break;
          od = d.weiter;
        }
        await rpc("admin_stanje_snimi_izvor", { p_zielgruppe: i.quelle, p_sprache: j });
      }
      return t("admin.lg_rr_ok", { n: fmtZahl(lista.length) });
    });

  // ---- igra (KO: izvori svih jezika kontinenta; IR / nac: izvor(i) razine, jezik igre = jezik prvog izvora)
  const jezikIgre = vrsta === "ko" ? iz?.karta_jezik : izvori[0]?.sprache;
  const igraSlozi = () =>
    radnja(async () => {
      let kod = igra?.kod;
      if (!kod) kod = await rpc<string>("admin_igra_neu", { p_karta: karta, p_jezik: jezikIgre, p_naziv: null, p_razina: vrsta });
      const quellen =
        vrsta === "ko"
          ? (await rpc<{ quellen: { quelle: string; izdanje: string }[] }>("admin_kontinent_izvori", { p_karta: karta, p_jezik: jezikIgre })).quellen
          : izvori.map((i) => ({ quelle: i.quelle, izdanje: i.izdanje }));
      await rpc("admin_igra_speichern", { p_igra: kod, p: { quellen } });
      return t("admin.lg_ig_ok", { kod: kod ?? "", n: fmtZahl(quellen.length) });
    });

  // ---- rute
  // ---- paketi (IR / nac): jedan krug = svako odobreno pitanje jednom
  const proKrug = sp?.n ? Math.floor(izvori.reduce((a, i) => a + i.odobreno, 0) / sp.n) : 0;
  const krugovi = nKrug ?? (proKrug > 0 ? Math.min(20, Math.ceil(Math.max(0, ZALIHA - (sp?.paketi.frei ?? 0)) / proKrug)) : 0);
  const paketeSlozi = () =>
    radnja(async () => {
      if (!igra) return null;
      let n = 0;
      for (let x = 0; x < krugovi; x++) {
        halt();
        setNapredak({ text: t("admin.lg_pk_laeuft", { n: x + 1, von: krugovi }), anteil: x / krugovi });
        const r = await rpc<{ krugovi: { pakete: number }[] }>("admin_pakete_igra", { p_igra: igra.kod });
        n += (r?.krugovi ?? []).reduce((a, q) => a + (q.pakete ?? 0), 0);
      }
      setNKrug(null);
      return t("admin.lg_pk_ok", { n: fmtZahl(n) });
    });

  // ---- raspored (od dana iza zadnjeg; KO ne dalje od zajedničkog plana)
  const od = ab || (sp?.raspored.do && sp.raspored.do >= heute ? plus(sp.raspored.do, 1) : heute);
  const rasporedDo = plus(od, tage - 1);
  const doPlana = plan ? planDo(plan, od) : null;
  const rasporedOk = !!igra && tage >= 1 && tage <= 400 && (vrsta !== "ko" || (!!doPlana && rasporedDo <= doPlana));
  const rasporedSlozi = () =>
    radnja(async () => {
      if (!igra) return null;
      for (let n = 0; n < tage; n += DIO) {
        halt();
        setNapredak({ text: t("admin.pl_laeuft", { n: fmtZahl(n), von: fmtZahl(tage) }), anteil: n / tage });
        await rpc("admin_raspored_anwenden", { p_igra: igra.kod, p_ab: plus(od, n), p_tage: Math.min(DIO, tage - n), p_rute: null, p_pakete: null, p_ersetzen: false });
      }
      setAb("");
      return t("admin.lg_rs_ok", { n: fmtZahl(tage), od: datum(od), do: datum(rasporedDo) });
    });

  // ---- postavke
  const po = post && igra && post.fuer === igra.kod ? post : igra ? { fuer: igra.kod, naziv: igra.naziv ?? "", kurz: igra.kurz ?? "", prvi: String(igra.prvi_dan_nr ?? "") } : null;
  const postavkeSpremi = () =>
    radnja(async () => {
      if (!po || !igra) return null;
      await rpc("admin_igra_speichern", { p_igra: igra.kod, p: { naziv: po.naziv, kurz: po.kurz, prvi_dan_nr: po.prvi ? Number(po.prvi) : null } });
      setPost(null);
      return t("admin.start_post_gespeichert");
    });

  // ---- aktiviranje
  const aktiv = (da: boolean) =>
    radnja(async () => {
      if (!igra) return null;
      if (!da && !(await frage(t("admin.lg_ak_aus_frage", { kod: igra.kod }), t("admin.lg_ak_aus")))) return null;
      await rpc("admin_igra_speichern", { p_igra: igra.kod, p: { aktiv: da } });
      return t(da ? "admin.lg_ak_ok" : "admin.lg_ak_aus_ok", { kod: igra.kod });
    });

  // ---- prikaz
  const laedt = <p className="a-leise">{t("allgemein.laedt")}</p>;
  const bezIgreHinweis = <p className="a-hinweisbox">{t("admin.lg_bez_igre", { n: koraci.indexOf("igra") + 1 })}</p>;
  const zeile = (s: KorakStanje, text: string) => (
    <li>
      {s ? `${ZNAK[s]} ` : ""}
      {text}
    </li>
  );
  const sviJezici = (i: Izvor) => [...new Set([...i.jezici, ...(iz?.regija_jezici ?? [])])];

  function tablica() {
    return (
      <div className="a-tab-scroll">
        <table className="a-tab a-links">
          <thead>
            <tr>
              <th>{t("admin.lg_t_izvor")}</th>
              <th>{t("admin.lg_t_pitanja")}</th>
              <th>{vrsta === "ko" ? t("admin.lg_t_tekst") : t("admin.lg_t_tekst_jezik")}</th>
              <th>{t("admin.lg_t_odobreno")}</th>
              <th>{t("admin.rr_titel")}</th>
              <th />
            </tr>
          </thead>
          <tbody>
            {izvori.map((i) => (
              <tr key={i.quelle}>
                <td>
                  {i.quelle}
                  {vrsta === "ko" && <span className="a-leise a-klein"> ({i.jezici.join(", ")})</span>}
                </td>
                <td>{fmtZahl(i.pitanja)}</td>
                <td>
                  {vrsta === "ko"
                    ? i.s_tekstom === i.pitanja
                      ? "✅"
                      : `⚠️ ${fmtZahl(i.s_tekstom)}`
                    : sviJezici(i)
                        .map((j) => `${j} ${!i.jezici.includes(j) ? "⚠️ –" : tekstOk(i, j) ? "✅" : `⚠️ ${fmtZahl(i.po_jeziku[j] ?? 0)}`}`)
                        .join(" · ")}
                </td>
                <td>{odobrenOk(i) ? `✅ ${fmtZahl(i.odobreno)}` : `⚠️ ${fmtZahl(i.odobreno)}`}</td>
                <td>{i.jezici.map((j) => `${j} ${kurzOk(i, j) ? "✅" : "⚠️"}`).join(" ")}</td>
                <td>
                  {odobrenOk(i) ? (
                    <button type="button" className="a-knopf klein" disabled={laeuft || !i.odobreno} onClick={() => povuci(i)}>
                      {t("admin.lg_od_povuci")}
                    </button>
                  ) : (
                    <button type="button" className="a-knopf klein" disabled={laeuft || !dopunaOk} onClick={() => odobri([i], true)}>
                      {t("admin.lg_od_jedan")}
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    );
  }

  function sadrzaj() {
    switch (k) {
      case "karta":
        return !ks ? (
          laedt
        ) : (
          <ul className="a-stapel">
            {zeile(ks.aktiv ? "gotovo" : "nedostaje", t("admin.lg_ka_aktiv"))}
            {zeile(ks.mreza.stanje, t("admin.lg_ka_mreza", { n: fmtZahl(kolodvori) }))}
            {zeile(ks.objava.stanje, t("admin.lg_ka_objava", { datum: ks.objava.objavljeno ? fmtDatum(ks.objava.objavljeno) : "–" }))}
            {zeile(
              jeziciBezTeksta.length ? "nedostaje" : "gotovo",
              jeziciBezTeksta.length ? t("admin.lg_ka_tekstovi_fali", { liste: jeziciBezTeksta.join(", ") }) : t("admin.lg_ka_tekstovi", { n: fmtZahl(jeziciKarte.length) }),
            )}
            <li>
              <Link href={`/carobnjaci/karta/?karta=${kartaIgre}`}>{t("admin.lg_ka_link")}</Link>
            </li>
            {vrsta === "nac" && irOd(karta) && (
              <li className="a-werkzeuge">
                <label>
                  <span>{t("admin.lg_ka_voznja")}</span>{" "}
                  <select value={voznja ?? ""} disabled={laeuft} onChange={(e) => voznjaSetzen(e.target.value)}>
                    <option value="">{t("admin.lg_ka_vlastita", { karta })}</option>
                    <option value={irOd(karta)}>{irOd(karta)}</option>
                  </select>
                </label>
                <Tipp text={t("admin.lg_ka_voznja_tipp")} label={t("tipp.was_ist", { name: t("admin.lg_ka_voznja") })} />
              </li>
            )}
          </ul>
        );
      case "dopuna":
        return !iz ? (
          laedt
        ) : (
          <>
            <ul className="a-stapel">
              {zeile(iz.dopuna ? "gotovo" : "nedostaje", iz.dopuna ? t("admin.lg_dp_gotova", { datum: fmtDatum(iz.dopuna) }) : t("admin.lg_dp_nije"))}
            </ul>
            <div className="a-werkzeuge">
              {iz.dopuna ? (
                <button type="button" className="a-knopf" disabled={laeuft} onClick={() => dopunaSetzen(false)}>
                  {t("admin.lg_dp_ponisti")}
                </button>
              ) : (
                <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => dopunaSetzen(true)}>
                  {t("admin.lg_dp_knopf")}
                </button>
              )}
              <Tipp text={t("admin.lg_dp_tipp")} label={t("tipp.was_ist", { name: t("admin.lg_s_dopuna") })} />
            </div>
          </>
        );
      case "izvori":
        return !iz ? (
          laedt
        ) : (
          <>
            {iz.fali.length > 0 && <p className="a-hinweisbox">{t("admin.lg_iz_fali", { liste: iz.fali.join(", ") })}</p>}
            {!izvori.length && <p className="a-hinweisbox">{t("admin.lg_iz_nema")}</p>}
            {!dopunaOk && <p className="a-hinweisbox">{t("admin.lg_od_bez_dopune")}</p>}
            {/* 107-10: odobrenje i razlikovne riječi uz istu tablicu */}
            <div className="a-werkzeuge">
              <b className="a-klein">{t("admin.lg_s_odobrenje")}</b>
              <button
                type="button"
                className="a-knopf haupt"
                disabled={laeuft || !dopunaOk || !izvori.length || sveOdobreno}
                onClick={() => odobri(izvori.filter((i) => !odobrenOk(i)), true)}
              >
                {t("admin.lg_od_sve")}
              </button>
              <Tipp text={t("admin.lg_od_tipp")} label={t("tipp.was_ist", { name: t("admin.lg_s_odobrenje") })} />
            </div>
            <div className="a-werkzeuge">
              <b className="a-klein">{t("admin.rr_titel")}</b>
              <button type="button" className="a-knopf haupt" disabled={laeuft || !kurzFali.length} onClick={() => generiraj(kurzFali)}>
                {t("admin.lg_rr_fali", { n: fmtZahl(kurzFali.length) })}
              </button>
              <button type="button" className="a-knopf" disabled={laeuft || !izvori.length} onClick={() => generiraj(izvori.flatMap((i) => i.jezici.map((j) => ({ i, j }))))}>
                {t("admin.lg_rr_sve")}
              </button>
              <Tipp text={t("admin.rr_hinweis")} label={t("tipp.was_ist", { name: t("admin.rr_titel") })} />
            </div>
            {tablica()}
          </>
        );
      case "igra":
        return igra === undefined || !iz ? (
          laedt
        ) : (
          <>
            <ul className="a-stapel">
              {zeile(igra ? "gotovo" : "nedostaje", igra ? t("admin.lg_ig_postoji", { kod: igra.kod, jezik: igra.jezik }) : t("admin.lg_ig_nema", { jezik: jezikIgre ?? "–" }))}
              {igra && zeile(izvoriUIgri < izvori.length ? "nedostaje" : "gotovo", t("admin.lg_ig_izvori", { n: fmtZahl(izvoriUIgri), von: fmtZahl(izvori.length) }))}
              {sp && zeile(sp.izvori.stanje, t("admin.lg_ig_odobreno"))}
              {sp && zeile(sp.duel.stanje, t("admin.lg_ig_duel", { n: fmtZahl(sp.duel.pitanja) }))}
            </ul>
            <div className="a-werkzeuge">
              <button type="button" className="a-knopf haupt" disabled={laeuft || !jezikIgre || !izvori.length} onClick={igraSlozi}>
                {igra ? t("admin.lg_ig_osvjezi") : t("admin.lg_ig_neu")}
              </button>
              <Tipp text={t(vrsta === "ko" ? "admin.lg_ig_tipp" : "admin.lg_ig_tipp_ir")} label={t("tipp.was_ist", { name: t("admin.start_s_igra") })} />
            </div>
          </>
        );
      case "plan":
        return <ZajednickiPlan />; // 108-02: samo stanje, dani se slažu u Sadržaj › Paketi
      case "rute":
        // 95-01: rute su karte (ne igre); 107-10: sažetak + „Složi rute“, sve ostalo u Karte › Rute
        return <RuteSazetak key={karta} plan={karta} onChange={osvjezi} />;
      case "paketi":
        return bezIgre ? (
          bezIgreHinweis
        ) : !sp ? (
          laedt
        ) : (
          <>
            <p>
              {tn("admin.lg_pk_n", sp.paketi.n, { n: fmtZahl(sp.paketi.n) })}, {tn("admin.lg_pk_frei", sp.paketi.frei, { n: fmtZahl(sp.paketi.frei) })},{" "}
              {tn("admin.lg_pk_runde", sp.paketi.runde, { n: fmtZahl(sp.paketi.runde) })} - {t("admin.lg_pk_pro", { n: fmtZahl(proKrug) })}
            </p>
            <div className="a-filter">
              <label>
                <span>{t("admin.lg_pk_krugova")}</span>
                <input className="a-schmal" type="number" min={0} max={50} value={krugovi} onChange={(e) => setNKrug(Math.max(0, Math.min(50, Math.floor(Number(e.target.value) || 0))))} />
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf haupt" disabled={laeuft || krugovi < 1 || !proKrug} onClick={paketeSlozi}>
                  {t("admin.lg_pk_knopf", { n: fmtZahl(krugovi * proKrug) })}
                </button>
              </div>
            </div>
            {!proKrug && <p className="a-leise a-klein">{t("admin.lg_pk_bez_odobrenih")}</p>}
            <div className="a-zeile">
              <GlavnoMjesto href="/inhalte/pakete/" put={["admin.nv_sadrzaj", "admin.pkt_tab"]} onClick={() => igra && spielSetzen(igra.kod)} />
            </div>
          </>
        );
      case "raspored":
        return bezIgre ? (
          bezIgreHinweis
        ) : !sp ? (
          laedt
        ) : (
          <>
            <ul className="a-stapel">
              <li>{t("admin.lg_rs_stand", { do: datum(sp.raspored.do), dana: fmtZahl(sp.raspored.dana) })}</li>
              {vrsta === "ko" && <li>{t("admin.lg_rs_plan", { do: datum(doPlana) })}</li>}
              {vrsta !== "ko" && <li>{t("admin.lg_rs_paketi", { frei: fmtZahl(sp.paketi.frei), rute: fmtZahl(sp.rute.n) })}</li>}
            </ul>
            <div className="a-filter">
              <label>
                <span>{t("admin.zp_f_ab")}</span>
                <input type="date" value={od} onChange={(e) => setAb(e.target.value)} />
              </label>
              <label>
                <span>{t("admin.zp_f_tage")}</span>
                <input className="a-schmal" type="number" min={1} max={400} value={tage} onChange={(e) => setTage(Math.max(1, Math.min(400, Math.floor(Number(e.target.value) || 1))))} />
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf haupt" disabled={laeuft || !rasporedOk} onClick={rasporedSlozi}>
                  {t("admin.lg_rs_knopf", { od: datum(od), do: datum(rasporedDo) })}
                </button>
              </div>
            </div>
            {vrsta === "ko" && !rasporedOk && <p className="a-leise a-klein">{t("admin.lg_rs_preko_plana", { n: koraci.indexOf("plan") + 1 })}</p>}
            <div className="a-zeile">
              <GlavnoMjesto href="/inhalte/spielplan/" put={["admin.nv_carobnjaci", "admin.rsp_tab"]} onClick={() => igra && spielSetzen(igra.kod)} />
            </div>
          </>
        );
      case "postavke":
        return bezIgre ? (
          bezIgreHinweis
        ) : !po ? (
          laedt
        ) : (
          <>
            <div className="a-filter">
              <label>
                <span>{t("admin.ig_f_naziv")}</span>
                <input value={po.naziv} onChange={(e) => setPost({ ...po, naziv: e.target.value })} />
              </label>
              <label>
                <span>{t("admin.start_post_kurz")}</span>
                <input className="a-schmal" value={po.kurz} onChange={(e) => setPost({ ...po, kurz: e.target.value })} />
              </label>
              <label>
                <span>{t("admin.ig_f_prvi_dan")}</span>
                <input className="a-schmal" inputMode="numeric" value={po.prvi} onChange={(e) => setPost({ ...po, prvi: e.target.value.replace(/\D/g, "").slice(0, 4) })} />
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf haupt" disabled={laeuft || !po.naziv.trim()} onClick={postavkeSpremi}>
                  {t("admin.start_post_spremi")}
                </button>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.start_post_prvi_h")}</p>
          </>
        );
      default:
        return (
          <>
            <ul className="a-stapel">
              {koraci.slice(0, -1).map((x, n) => (
                <li key={x}>
                  {stanja[n] ? `${ZNAK[stanja[n] as string]} ` : ""}
                  <button type="button" className="a-schritt-knopf" onClick={() => setKorak(n + 1)}>
                    {n + 1}. {t(NASLOV[x])}
                  </button>
                </li>
              ))}
            </ul>
            {bezIgre
              ? bezIgreHinweis
              : igra && (
                  <div className="a-werkzeuge">
                    {igra.aktiv ? (
                      <button type="button" className="a-knopf a-gefahr-rand" disabled={laeuft} onClick={() => aktiv(false)}>
                        {t("admin.lg_ak_aus")}
                      </button>
                    ) : (
                      <button type="button" className="a-knopf haupt" disabled={laeuft || !sveSpremno} onClick={() => aktiv(true)}>
                        {t("admin.lg_ak_knopf")}
                      </button>
                    )}
                    {!igra.aktiv && !sveSpremno && <span className="a-leise a-klein">{t("admin.lg_ak_fali")}</span>}
                    {!igra.aktiv && sveSpremno && stanjeOd.karta !== "gotovo" && <span className="a-leise a-klein">{t("admin.lg_ak_tekstovi")}</span>}
                  </div>
                )}
          </>
        );
    }
  }

  // 16. 12. 2026: u Gruppe – bez nje nema kartica čarobnjaka (KO / IR / nacionalne / Nova karta / Raspored), pa se vidio samo KO
  return (
    <Gruppe>
    <div className="a-stapel">
      <div className="a-filter">
        <KartaIzbor karten={lige} value={karta} onChange={setKarta} disabled={laeuft} />
        <Tipp text={t(TIPP[vrsta])} label={t("tipp.was_ist", { name: t(TAB[vrsta]) })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {!karta && !meldung && laedt}
      {karta && (
        <Carobnjak
          titel={t(TITEL[vrsta], { karta: `${kartaNaziv(karta, lige.find((x) => x.kod === karta)?.naziv)} (${karta})` })}
          koraci={koraci.map((x, n) => ({ naslov: t(NASLOV[x]), stanje: stanja[n] }))}
          korak={korak}
          setKorak={setKorak}
          izbor={igra && iz ? tn("admin.lg_izbor", izvori.length, { kod: igra.kod, jezika: fmtZahl(izvori.length) }) : undefined}
          slobodno
          laeuft={laeuft}
          napredak={napredak}
          onStopp={() => (stopp.current = true)}
        >
          {sadrzaj()}
        </Carobnjak>
      )}
    </div>
    </Gruppe>
  );
}
