"use client";
// Sprint 77-10 (Kresimir 10. 12. 2026: „poslovi u adminu grupirani u smislene čarobnjake; svi parametri vidljivi i promjenjivi;
// pregled prije pokretanja“): Inhalte › Pokretanje igre – jedan tok umjesto više kartica.
// 78-04 (Č1, okvir Carobnjak + spremnost iz baze admin_igra_spremnost): stanje svakog koraka računa baza (✅ / ⚠️ / ⏳), svaki korak
// se može otvoriti (popis za provjeru), korak je u adresi – čarobnjak se može zatvoriti i nastaviti.
// 1 igra (postojeća ili nova: karta + jezik → admin_igra_neu) · 2 karta (mreža, objava, tekstovi kolodvora na jeziku igre) ·
// 3 izvori pitanja (gotova izdanja na jeziku igre) i duel · 4 pravila (vlastita ili kopija od druge igre) · 5 raspon · 6 rute (Edge „rute“) ·
// 7 paketi (admin_pakete_igra = jedan krug po izvoru) · 8 postavke i aktiviranje · 9 pregled → pokretanje · 10 napredak i rezultat.
// Prijedlozi: raspored uzima sljedeću rutu / paket po šifri iza zadnjeg dana prije raspona (raspored_naechste_ruta / _paket),
// pa su „neiskorištene“ rute i paketi oni sa šifrom iza tog dana; kad ponestane, kreće ispočetka (ponavljanje).
import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { Carobnjak, useKorak, type KorakStanje } from "./Carobnjak";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import { ebeneText } from "./EditorKatalog";
import { aktionFehler } from "./Protokoll";
import { imIzvoru } from "./Raspored";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, textDa, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Quelle = { quelle: string; izdanje: string };
type Igra = { kod: string; naziv: string; kurz: string | null; karta: string; jezik: string; aktiv: boolean; quellen: Quelle[] | null; domain: string | null; prvi_dan_nr: number | null; einstieg: string | null };
type Karta = { kod: string; naziv: string; zeitzone: string | null; aktiv: boolean };
type Jezik = { kod: string; naziv: string };
type Tag = { datum: string; ruta: string | null; paket: string | null; fahrten: number };
type Paket = { kod: string; quelle: string; izdanje: string; runde: number; razine: string[] };
type QuelleStand = Quelle & { fragen: number; pakete: number; runden: number; proKrug: number; geschaetzt: boolean };
// 13. 12.: paket s pitanjem bez teksta na jeziku igre (pitanje obrisano iz izvora) – raspored na njemu staje; tage = dani + vožnje koji ga koriste
// 87-13: krivo = pitanja druge razine (igra prima samo pitanja svoje razine)
type PaketNeisp = { kod: string; fehlt: number; krivo: number; tage: number };
type Osnova = { fuer: string; heute: string; orte: number; kanten: number; rute: string[]; tage: Tag[]; pakete: Paket[]; quellen: QuelleStand[]; neisp: PaketNeisp[]; n: number };
type St = { stanje: Exclude<KorakStanje, null> };
type Spremnost = {
  igra: string;
  razina: string; razine: string[]; prijelaz: boolean; n: number; // 87-13
  karta_stanje: St & { aktiv: boolean; objava: string; kolodvori: number; nazivi: number; tekstovi: number; trasa: string };
  izvori: St & { popis: (Quelle & { status: string; pitanja: number; odobreno: number; ukupno: number })[]; moguci: (Quelle & { pitanja: number; dana: number })[] };
  duel: St & { pitanja: number };
  pravila: St;
  rute: St & { n: number };
  paketi: St & { n: number; runde: number };
  raspored: St & { do: string | null; dana: number };
  postavke: St;
  sucelje: St & { ui: string | null; im_menue: boolean };
  aktivna: St;
};
type Phase = "rute" | "pakete" | "raspored" | "aktiv";
type PhaseStand = { status: "offen" | "laeuft" | "gotov" | "fehler" | "aus"; text?: string };
type Ergebnis = {
  rute: string[];
  rutenWeniger: boolean;
  pakete: Record<string, number>;
  tage: Record<string, number>;
  aktiv: boolean | null;
  fehler: { phase: Phase; text: string } | null;
  angehalten: boolean;
};

const TAG_MS = 86_400_000;
const MAX_TAGE = 400;
const DIO = 10; // dana po pozivu admin_raspored_anwenden (kao Raspored.tsx)
const RUTE_DIO = 100; // ruta po pozivu Edge „rute“ (Edge dopušta najviše 500)
const MAX_RUTE = 2000;
const MAX_KRUGOVA = 50;
const PHASEN: Phase[] = ["rute", "pakete", "raspored", "aktiv"];
const SCHRITTE: TextKey[] = [
  "admin.start_s_igra",
  "admin.start_s_karta",
  "admin.start_s_izvori",
  "admin.start_s_pravila",
  "admin.start_s_raspon",
  "admin.start_s_rute",
  "admin.start_s_pakete",
  "admin.start_s_postavke",
  "admin.start_s_pregled",
  "admin.start_s_ergebnis",
];
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const datum = (iso: string | null) => (iso ? fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" }) : "–");
const qKey = (q: Quelle) => `${q.quelle}|${q.izdanje}`;
const qText = (q: Quelle) => `${q.quelle} · ed_${q.izdanje}`;
const ZNAK: Record<string, string> = { gotovo: "✅", nedostaje: "⚠️", ceka: "⏳" };
// današnji dan igre u zoni karte (kao game_today u bazi; isto kao u Raspored.tsx)
function heuteIn(zone: string | null): string {
  try {
    return new Intl.DateTimeFormat("en-CA", { timeZone: zone || "Europe/Berlin", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
  } catch {
    return new Date().toISOString().slice(0, 10);
  }
}
// adresa igre: domena igre + putanja karte (admin_netz: pfad = '/' || lower(karta) || '/')
const igraUrl = (g: Igra) => `https://${g.domain || "wieweit.com"}/${g.karta.toLowerCase()}/`;
// najlošije stanje više provjera (⚠️ > ⏳ > ✅)
const schlechteste = (...s: (string | undefined)[]): KorakStanje =>
  s.includes("nedostaje") ? "nedostaje" : s.includes("ceka") ? "ceka" : s.every((x) => x === "gotovo") ? "gotovo" : null;

// poziv Edge Function fahrt; greška dolazi kao JSON { fehler } (kao Rute.tsx)
async function fahrt<T>(body: Record<string, unknown>): Promise<T> {
  const { data, error } = await sb().functions.invoke("fahrt", { body });
  if (error) {
    const ctx = (error as { context?: Response }).context;
    const grund = ctx ? await ctx.json().then((x: { fehler?: string }) => x.fehler).catch(() => null) : null;
    throw new Error(grund ?? error.message);
  }
  return data as T;
}
function fehlerText(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  if (textDa(`admin.rt_fehler_${m}`)) return t(`admin.rt_fehler_${m}` as TextKey);
  if (/admin:zeitraum/.test(m)) return t("admin.rsp_fehler_zeitraum");
  return aktionFehler(e);
}

// broj pitanja izvora s tekstom na jeziku igre (kao pakete_erzeugen_jezik / katalog_fragen_spiel: status 'bereit', freigabe, aktiv; 87-13: samo razine igre)
async function fragenMitText(q: Quelle, jezik: string, razine: string[]): Promise<number> {
  const [kf, tx] = await Promise.all([
    sb().from("katalog_fragen").select("code").eq("zielgruppe", q.quelle).eq("edition", q.izdanje).eq("status", "bereit").eq("freigabe", true).eq("aktiv", true).in("razina", razine).range(0, 49999),
    sb().from("katalog_fragen_text").select("code, frage").eq("zielgruppe", q.quelle).eq("edition", q.izdanje).eq("sprache", jezik).range(0, 49999),
  ]);
  if (kf.error) throw new Error(kf.error.message);
  if (tx.error) throw new Error(tx.error.message);
  const mitText = new Set(((tx.data ?? []) as { code: string; frage: string | null }[]).filter((x) => (x.frage ?? "").trim()).map((x) => x.code));
  return ((kf.data ?? []) as { code: string }[]).filter((x) => mitText.has(x.code)).length;
}

export default function Pokretanje() {
  const { spiel } = useAdmin();
  const [igre, setIgre] = useState<Igra[] | null>(null);
  const [karten, setKarten] = useState<Record<string, Karta>>({});
  const [jezici, setJezici] = useState<Jezik[]>([]);
  const [igra, setIgra] = useState("");
  const [korak, setKorak] = useKorak(SCHRITTE.length);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [sp, setSp] = useState<Spremnost | null>(null);
  // 1 – nova igra
  const [neuKarta, setNeuKarta] = useState("");
  const [neuJezik, setNeuJezik] = useState("");
  const [neuNaziv, setNeuNaziv] = useState("");
  // 3 – izvori (izbor prije spremanja)
  const [izvoriWahl, setIzvoriWahl] = useState<string[] | null>(null);
  // 5 – osnova i raspon
  const [osnova, setOsnova] = useState<Osnova | null>(null);
  const [ab, setAb] = useState("");
  const [anzahl, setAnzahl] = useState(30);
  const [ersetzen, setErsetzen] = useState(false);
  // 6, 7 – null = prijedlog
  const [nRute, setNRute] = useState<number | null>(null);
  const [kKrug, setKKrug] = useState<number | null>(null);
  // 8 – postavke
  const [post, setPost] = useState<{ fuer: string; naziv: string; kurz: string; prvi: string; einstieg: string } | null>(null);
  const [aktivieren, setAktivieren] = useState(true);
  // 9, 10
  const [laeuft, setLaeuft] = useState(false);
  const [phasen, setPhasen] = useState<Record<Phase, PhaseStand> | null>(null);
  const [erg, setErg] = useState<Ergebnis | null>(null);
  const stopp = useRef(false);

  const igreLaden = useCallback(async () => {
    const [i, k, j] = await Promise.all([
      sb().from("igre").select("kod, naziv, kurz, karta, jezik, aktiv, quellen, domain, prvi_dan_nr, einstieg").order("reihenfolge").order("nr"),
      sb().from("karte").select("kod, naziv, zeitzone, aktiv").order("reihenfolge"),
      sb().from("jezici").select("kod, naziv").order("reihenfolge"),
    ]);
    for (const x of [i, k, j]) if (x.error) throw new Error(x.error.message);
    const l = (i.data ?? []) as Igra[];
    setIgre(l);
    setKarten(Object.fromEntries(((k.data ?? []) as Karta[]).map((x) => [x.kod, x])));
    setJezici((j.data ?? []) as Jezik[]);
    // 78-05: igra iz adrese (?igra=… – iz Igre › Pregled), inače igra iz zaglavlja, inače prva
    const izAdrese = new URLSearchParams(window.location.search).get("igra");
    // 16. 12. 2026 (Kresimir): iz čarobnjaka Nova karta (?karta=IE) – karta nove igre unaprijed izabrana
    const kartaIzAdrese = new URLSearchParams(window.location.search).get("karta")?.toUpperCase();
    if (kartaIzAdrese && (k.data ?? []).some((x) => (x as Karta).kod === kartaIzAdrese)) setNeuKarta((x) => x || kartaIzAdrese);
    setIgra((x) => x || (izAdrese && l.some((g) => g.kod === izAdrese) ? izAdrese : l.some((g) => g.kod === spiel) ? spiel : (l[0]?.kod ?? "")));
  }, [spiel]);
  useEffect(() => {
    igreLaden().catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [igreLaden]);

  const ig = igre?.find((g) => g.kod === igra) ?? null;
  const ka = ig ? karten[ig.karta] : undefined;

  // spremnost izabrane igre (stanje svih koraka) – iznova nakon svake radnje
  const spremnostLaden = useCallback(async (kod: string) => {
    setSp(await rpc<Spremnost>("admin_igra_spremnost", { p_igra: kod }));
  }, []);
  useEffect(() => {
    if (!igra) return;
    setSp(null);
    spremnostLaden(igra).catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [igra, spremnostLaden]);
  const s = sp?.igra === igra ? sp : null;

  // osnova za raspon, rute i pakete (jednom po igri; nakon pokretanja iznova)
  const osnovaLaden = useCallback(async (g: Igra, k: Karta | undefined, kljuc: string) => {
    const quellen = g.quellen ?? [];
    // 87-13: razine pitanja i broj pitanja dnevno igre
    const [razine, n] = await Promise.all([rpc<string[]>("igra_razine", { p_igra: g.kod }), rpc<number>("igra_fragen_n", { p_igra: g.kod })]);
    const [o, kn, rs, ts, ps, fr, ne] = await Promise.all([
      sb().from("netz_orte").select("id", { count: "exact", head: true }).eq("karta", g.karta).eq("aktiv", true),
      sb().from("netz_kanten").select("a", { count: "exact", head: true }).eq("karta", g.karta),
      rpc<{ kod: string }[]>("admin_rute", { p_karta: g.karta }),
      rpc<Tag[]>("admin_raspored", { p_igra: g.kod, p_ab: null, p_bis: null }),
      rpc<Paket[]>("admin_pakete", { p_jezik: g.jezik }),
      Promise.all(quellen.map((q) => fragenMitText(q, g.jezik, razine ?? []))),
      rpc<PaketNeisp[]>("admin_pakete_neispravni", { p_igra: g.kod }),
    ]);
    if (o.error) throw new Error(o.error.message);
    if (kn.error) throw new Error(kn.error.message);
    const pakete = (ps ?? []).filter((p) => imIzvoru(p, g.quellen) && p.runde > 0 && p.razine.every((r) => (razine ?? []).includes(r)));
    const qs: QuelleStand[] = quellen.map((q, i) => {
      const eigene = pakete.filter((p) => qKey(p) === qKey(q));
      const zadnji = eigene.reduce((m, p) => Math.max(m, p.runde), 0);
      const imZadnjem = eigene.filter((p) => p.runde === zadnji).length;
      return { ...q, fragen: fr[i], pakete: eigene.length, runden: new Set(eigene.map((p) => p.runde)).size, proKrug: imZadnjem || Math.floor(fr[i] / (n || 8)), geschaetzt: !imZadnjem };
    });
    const tage = [...(ts ?? [])].sort((a, b) => a.datum.localeCompare(b.datum));
    setOsnova({ fuer: kljuc, heute: heuteIn(k?.zeitzone ?? null), orte: o.count ?? 0, kanten: kn.count ?? 0, rute: (rs ?? []).map((r) => r.kod).sort(), tage, pakete, quellen: qs, neisp: ne ?? [], n: n || 8 });
  }, []);
  // ključ: igra + izvori (promjena izvora u koraku 3 mijenja pakete)
  const osnovaKljuc = ig ? `${ig.kod}|${(ig.quellen ?? []).map(qKey).join(",")}` : "";
  useEffect(() => {
    if (korak < 5 || !ig || osnova?.fuer === osnovaKljuc) return;
    setOsnova(null);
    osnovaLaden(ig, ka, osnovaKljuc).catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [korak, ig, ka, osnova?.fuer, osnovaKljuc, osnovaLaden]);

  // nova igra → sve iznova
  function igraWaehlen(kod: string) {
    setIgra(kod);
    setOsnova(null);
    setAb("");
    setNRute(null);
    setKKrug(null);
    setIzvoriWahl(null);
    setPost(null);
    setAktivieren(true);
    setMeldung(null);
  }

  const os = osnova && ig && osnova.fuer === osnovaKljuc ? osnova : null;
  const zadnjiDan = os?.tage.length ? os.tage[os.tage.length - 1].datum : null;
  // 5: zadano – dan nakon zadnjeg dana rasporeda (ako nije u prošlosti), inače danas u zoni karte
  useEffect(() => {
    if (!os || ab) return;
    setAb(zadnjiDan && zadnjiDan >= os.heute ? plus(zadnjiDan, 1) : os.heute);
  }, [os, ab, zadnjiDan]);
  // 8: postavke iz igre
  const po = post && ig && post.fuer === ig.kod ? post : ig ? { fuer: ig.kod, naziv: ig.naziv ?? "", kurz: ig.kurz ?? "", prvi: String(ig.prvi_dan_nr ?? ""), einstieg: ig.einstieg ?? "" } : null;

  // ---- izračuni
  const quellen = ig?.quellen ?? [];
  const neispFrei = os?.neisp.filter((p) => !p.tage) ?? [];
  const neispTage = os?.neisp.filter((p) => p.tage > 0) ?? [];
  const fehlt: { text: string; href?: string; link: string; korak?: number }[] = [];
  if (os && ig) {
    if (!os.orte || !os.kanten) fehlt.push({ text: t("admin.start_f_netz", { karta: ig.karta }), href: "/inhalte/netz/", link: t("admin.start_zu_netz") });
    if (!quellen.length) fehlt.push({ text: t("admin.start_f_quellen"), href: "/inhalte/igre/", link: t("admin.start_zu_igre") });
    else if (os.quellen.every((q) => q.fragen < os.n))
      fehlt.push({ text: t("admin.start_f_fragen", { jezik: ig.jezik }), href: "/inhalte/izdanja/", link: t("admin.start_zu_izdanja") });
    if (neispFrei.length)
      fehlt.push({ text: t("admin.start_f_pakete"), korak: 7, link: t("admin.start_s_pakete") });
  }
  const rasponOk = !!ab && anzahl >= 1 && anzahl <= MAX_TAGE;
  const bis = ab ? plus(ab, anzahl - 1) : "";
  const proDatum = new Map((os?.tage ?? []).map((d) => [d.datum, d]));
  let vorhanden = 0;
  let gesperrt = 0;
  let ersetzbar = 0; // postojeći dani bez vožnji koji se zamjenjuju (samo uz kvačicu)
  let frei = 0; // dani koji dobivaju novu rutu i paket
  if (rasponOk && os)
    for (let i = 0; i < anzahl; i++) {
      const d = proDatum.get(plus(ab, i));
      if (!d) frei++;
      else if (d.fahrten > 0) gesperrt++;
      else if (ersetzen) (frei++, ersetzbar++);
      else vorhanden++;
    }
  // zadnji dan prije raspona → odatle raspored nastavlja po šifri
  const vorTag = os && ab ? [...os.tage].reverse().find((d) => d.datum < ab) ?? null : null;
  const ruteFrei = os ? os.rute.filter((k) => k > (vorTag?.ruta ?? "")).length : 0;
  const paketeFrei = os ? os.pakete.filter((p) => p.kod > (vorTag?.paket ?? "")).length : 0;
  const proKrug = os ? os.quellen.reduce((a, q) => a + q.proKrug, 0) : 0;
  const rutenVorschlag = Math.min(MAX_RUTE, Math.max(0, frei - ruteFrei));
  const krugVorschlag = proKrug > 0 ? Math.min(MAX_KRUGOVA, Math.ceil(Math.max(0, frei - paketeFrei) / proKrug)) : 0;
  const rute = nRute ?? rutenVorschlag;
  const krugovi = kKrug ?? krugVorschlag;
  const paketeNeu = krugovi * proKrug;
  const ruteOk = !!os && os.rute.length + rute > 0;
  const paketeOk = !!os && os.pakete.length + krugovi > 0;
  const aktivJa = !!ig && !ig.aktiv && aktivieren;

  // ---- radnje koraka 1, 3, 4, 8 (svaka odmah u bazu, pa spremnost iznova)
  async function radnja(f: () => Promise<string>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const text = await f();
      await igreLaden();
      if (igra) await spremnostLaden(igra);
      setMeldung({ text });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const postojeca = igre?.find((g) => g.karta === neuKarta && g.jezik === neuJezik) ?? null;
  const igraNeu = () =>
    radnja(async () => {
      const kod = await rpc<string>("admin_igra_neu", { p_karta: neuKarta, p_jezik: neuJezik, p_naziv: neuNaziv.trim() || null });
      igraWaehlen(kod);
      setNeuNaziv("");
      return t("admin.start_neu_ok", { kod });
    });
  const izvoriAktuell = izvoriWahl ?? quellen.map(qKey);
  const izvoriSpremi = () =>
    radnja(async () => {
      const q = izvoriAktuell.map((k) => ({ quelle: k.split("|")[0], izdanje: k.split("|")[1] }));
      await rpc("admin_igra_speichern", { p_igra: igra, p: { quellen: q } });
      setIzvoriWahl(null);
      return t("admin.start_iz_gespeichert");
    });
  // 7: neispravni paketi bez dana i vožnji – brisanje, pa osnova iznova (prijedlog novih paketa)
  async function neispLoeschen() {
    if (!(await frage(t("admin.start_pk_frage", { n: fmtZahl(neispFrei.length), liste: neispFrei.map((p) => p.kod).join(", ") }), t("admin.start_pk_loeschen", { n: fmtZahl(neispFrei.length) })))) return;
    await radnja(async () => {
      const n = await rpc<number>("admin_pakete_neispravni_loeschen", { p_igra: igra });
      setOsnova(null);
      setKKrug(null);
      return t("admin.start_pk_geloescht", { n: fmtZahl(n ?? 0) });
    });
  }
  const postavkeSpremi = () =>
    radnja(async () => {
      if (!po) return "";
      await rpc("admin_igra_speichern", { p_igra: igra, p: { naziv: po.naziv, kurz: po.kurz, prvi_dan_nr: po.prvi ? Number(po.prvi) : null, einstieg: po.einstieg } });
      setPost(null);
      return t("admin.start_post_gespeichert");
    });

  // ---- 9: pokretanje
  async function pokreni() {
    if (!ig || !os || !rasponOk) return;
    setKorak(10);
    setLaeuft(true);
    stopp.current = false;
    const st: Record<Phase, PhaseStand> = {
      rute: { status: rute > 0 ? "offen" : "aus" },
      pakete: { status: krugovi > 0 ? "offen" : "aus" },
      raspored: { status: "offen" },
      aktiv: { status: aktivJa ? "offen" : "aus" },
    };
    const zeig = (p: Phase, x: PhaseStand) => {
      st[p] = x;
      setPhasen({ ...st });
    };
    setPhasen({ ...st });
    const e: Ergebnis = { rute: [], rutenWeniger: false, pakete: {}, tage: {}, aktiv: null, fehler: null, angehalten: false };
    let phase: Phase = "rute";
    try {
      // 1. rute (generator, iza postojećih šifri)
      if (rute > 0) {
        zeig("rute", { status: "laeuft", text: t("admin.start_p_rute", { n: 0, von: fmtZahl(rute) }) });
        while (e.rute.length < rute) {
          if (stopp.current) throw new Error("__stopp");
          const r = await fahrt<{ neu: number; kodovi: string[] }>({ aktion: "rute", karta: ig.karta, anzahl: Math.min(RUTE_DIO, rute - e.rute.length) });
          e.rute.push(...(r.kodovi ?? []));
          zeig("rute", { status: "laeuft", text: t("admin.start_p_rute", { n: fmtZahl(e.rute.length), von: fmtZahl(rute) }) });
          if (!r.neu) {
            e.rutenWeniger = true;
            break;
          }
        }
        zeig("rute", { status: "gotov", text: t("admin.start_p_rute", { n: fmtZahl(e.rute.length), von: fmtZahl(rute) }) });
      }
      // 2. paketi (jedan krug po izvoru igre po pozivu)
      phase = "pakete";
      if (krugovi > 0) {
        for (let i = 0; i < krugovi; i++) {
          if (stopp.current) throw new Error("__stopp");
          zeig("pakete", { status: "laeuft", text: t("admin.start_p_pakete", { n: fmtZahl(i), von: fmtZahl(krugovi) }) });
          const r = await rpc<{ krugovi: { quelle: string; izdanje: string; pakete: number }[] }>("admin_pakete_igra", { p_igra: ig.kod });
          for (const k of r?.krugovi ?? []) e.pakete[qText(k)] = (e.pakete[qText(k)] ?? 0) + (k.pakete ?? 0);
        }
        zeig("pakete", { status: "gotov", text: t("admin.start_p_pakete", { n: fmtZahl(krugovi), von: fmtZahl(krugovi) }) });
      }
      // 3. raspored po DIO dana (svaki poziv nastavlja iza zadnjeg dana prije svog početka)
      phase = "raspored";
      for (let n = 0; n < anzahl; n += DIO) {
        if (stopp.current) throw new Error("__stopp");
        zeig("raspored", { status: "laeuft", text: t("admin.pl_laeuft", { n: fmtZahl(n), von: fmtZahl(anzahl) }) });
        const r = await rpc<Record<string, number>>("admin_raspored_anwenden", {
          p_igra: ig.kod,
          p_ab: plus(ab, n),
          p_tage: Math.min(DIO, anzahl - n),
          p_rute: null,
          p_pakete: null,
          p_ersetzen: ersetzen,
        });
        for (const [k, v] of Object.entries(r ?? {})) if (typeof v === "number") e.tage[k] = (e.tage[k] ?? 0) + v;
      }
      zeig("raspored", { status: "gotov", text: t("admin.pl_laeuft", { n: fmtZahl(anzahl), von: fmtZahl(anzahl) }) });
      // 4. aktiviranje
      phase = "aktiv";
      if (aktivJa) {
        zeig("aktiv", { status: "laeuft" });
        await rpc("admin_igra_speichern", { p_igra: ig.kod, p: { aktiv: true } });
        e.aktiv = true;
        zeig("aktiv", { status: "gotov" });
      }
    } catch (x) {
      const halt = x instanceof Error && x.message === "__stopp";
      e.angehalten = halt;
      const text = halt ? t("admin.app_td_angehalten") : fehlerText(x);
      e.fehler = { phase, text };
      zeig(phase, { status: "fehler", text });
    } finally {
      setErg(e);
      setLaeuft(false);
      // stanje iznova (rute, paketi, raspored, aktivna)
      setOsnova(null);
      setAb("");
      setNRute(null);
      setKKrug(null);
      igreLaden().catch(() => {});
      spremnostLaden(ig.kod).catch(() => {});
    }
  }

  // ---- prikaz
  const zahl = (wert: number, setz: (n: number) => void, max: number, label: string) => (
    <input className="a-schmal" type="number" min={0} max={max} value={wert} aria-label={label} onChange={(e) => setz(Math.max(0, Math.min(max, Math.floor(Number(e.target.value) || 0))))} />
  );
  const laedt = <p className="a-leise">{t("allgemein.laedt")}</p>;
  const phaseText: Record<Phase, TextKey> = { rute: "admin.start_ph_rute", pakete: "admin.start_ph_pakete", raspored: "admin.start_ph_raspored", aktiv: "admin.start_ph_aktiv" };
  const statusZeichen = { offen: "○", laeuft: "◐", gotov: "✓", fehler: "✕", aus: "–" } as const;
  // redak popisa za provjeru
  const zeile = (stanje: string | undefined, text: string, link?: { href: string; text: string }) => (
    <li>
      {stanje ? `${ZNAK[stanje]} ` : ""}
      {text}
      {link && stanje !== "gotovo" && (
        <>
          {" "}
          <Link href={link.href}>{link.text}</Link>
        </>
      )}
    </li>
  );
  const stanja: KorakStanje[] = s
    ? [
        "gotovo",
        s.karta_stanje.stanje,
        schlechteste(s.izvori.stanje, s.duel.stanje),
        s.pravila.stanje,
        // raspored i aktiviranje radi tek „Starten“: kad je plan zadan, to je ⏳ (čeka pokretanje), ne ⚠️
        s.raspored.stanje === "nedostaje" && rasponOk ? "ceka" : s.raspored.stanje,
        s.rute.stanje,
        s.paketi.stanje,
        schlechteste(s.postavke.stanje, s.sucelje.stanje, s.aktivna.stanje === "nedostaje" && aktivJa ? "ceka" : s.aktivna.stanje),
        null,
        null,
      ]
    : [];
  const vorPokretanju = korak < 10;

  return (
    <Gruppe bereich="inhalte">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.start_titel")}</h2>
        <Tipp text={t("admin.start_tipp")} label={t("tipp.was_ist", { name: t("admin.start_titel") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <Carobnjak
        koraci={SCHRITTE.map((k, i) => ({ naslov: t(k), stanje: stanja[i] ?? null }))}
        korak={korak}
        setKorak={setKorak}
        slobodno={!!ig && vorPokretanju}
        laeuft={laeuft}
        izbor={
          korak > 1 && vorPokretanju && ig ? (
            // 79 (Kresimir 11. 12.): sve izabrano u prethodnim koracima – gdje sam i što radim
            <span>
              <b>{t("admin.td_izabrano")}:</b>{" "}
              {[
                `${ig.kod} · ${ig.naziv}`,
                `${t("admin.ig_f_karta")}: ${ka ? `${ka.naziv} (${ig.karta})` : ig.karta}`,
                `${t("admin.ig_f_jezik")}: ${ig.jezik}`,
                korak > 3 ? `${t("admin.start_s_quellen")}: ${quellen.map(qText).join(", ") || "–"}` : "",
                korak > 5 && rasponOk ? `${datum(ab)} – ${datum(bis)} (${t("admin.start_tage", { n: fmtZahl(anzahl) })})` : "",
                korak > 6 && os ? `${t("admin.start_s_rute")}: +${fmtZahl(rute)}` : "",
                korak > 7 && os ? `${t("admin.start_s_pakete")}: +${fmtZahl(paketeNeu)}` : "",
              ]
                .filter(Boolean)
                .join(" · ")}
            </span>
          ) : undefined
        }
        dalje={
          korak === 1 ? { ok: !!ig } : korak === 5 ? { ok: !!os && rasponOk } : korak === 6 ? { ok: ruteOk } : korak === 7 ? { ok: paketeOk } : korak >= 9 ? null : { ok: !!ig }
        }
      >
        {/* 1 – igra: postojeća ili nova (karta + jezik) */}
        {korak === 1 && (
          <>
            <p className="a-leise a-klein">{t("admin.start_igra_h")}</p>
            {!igre && !meldung && laedt}
            {/* 79 (Kresimir 11. 12.): padajući izbornik umjesto kartica; podaci izabrane igre ispod */}
            <div className="a-filter">
              <label>
                <span>{t("admin.start_s_igra")}</span>
                <select value={igra} onChange={(e) => igraWaehlen(e.target.value)}>
                  {abc(igre, (g) => g.kod).map((g) => (
                    <option key={g.kod} value={g.kod}>
                      {g.kod} · {g.naziv}
                      {g.aktiv ? "" : ` (${t("admin.start_inaktiv")})`}
                    </option>
                  ))}
                </select>
              </label>
            </div>
            {ig && (
              <p className="a-hinweisbox">
                {t("admin.start_igra_info", {
                  karta: ka ? `${ka.naziv} (${ig.karta})` : ig.karta,
                  jezik: ig.jezik,
                  aktiv: t(ig.aktiv ? "admin.start_aktiv" : "admin.start_inaktiv"),
                  quellen: (ig.quellen ?? []).map(qText).join(", ") || t("admin.ig_keine_quellen"),
                })}
              </p>
            )}
            <h4 className="a-zwischentitel">{t("admin.ig_neu_titel")}</h4>
            <p className="a-leise a-klein">{t("admin.ig_neu_hinweis")}</p>
            <div className="a-filter">
              <label>
                <span>{t("admin.ig_f_karta")}</span>
                <select value={neuKarta} onChange={(e) => setNeuKarta(e.target.value)}>
                  <option value="">–</option>
                  {abc(Object.values(karten), (k) => k.kod).map((k) => (
                    <option key={k.kod} value={k.kod}>
                      {k.kod} · {k.naziv}
                      {k.aktiv ? "" : ` (${t("admin.start_inaktiv")})`}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                <span>{t("admin.ig_f_jezik")}</span>
                <select value={neuJezik} onChange={(e) => setNeuJezik(e.target.value)}>
                  <option value="">–</option>
                  {abc(jezici, (j) => j.kod).map((j) => (
                    <option key={j.kod} value={j.kod}>
                      {j.kod} · {j.naziv}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                <span>{t("admin.ig_f_naziv")}</span>
                <input value={neuNaziv} onChange={(e) => setNeuNaziv(e.target.value)} maxLength={60} />
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft || !neuKarta || !neuJezik || !!postojeca} onClick={igraNeu}>
                  {t("admin.ig_neu_knopf")}
                </button>
              </div>
            </div>
            {postojeca && <p className="a-hinweisbox">{t("admin.start_neu_postoji", { kod: postojeca.kod })}</p>}
          </>
        )}

        {korak > 1 && korak < 10 && !s && !meldung && laedt}

        {/* 2 – karta */}
        {korak === 2 && s && ig && (
          <>
            <ul className="a-stapel a-klein">
              {zeile(s.karta_stanje.aktiv ? "gotovo" : "nedostaje", t("admin.start_k_aktiv", { karta: ka ? `${ka.naziv} (${ig.karta})` : ig.karta }), { href: "/inhalte/igre/", text: t("admin.start_zu_igre") })}
              {zeile(s.karta_stanje.objava, t("admin.start_k_objava", { n: fmtZahl(s.karta_stanje.kolodvori) }), { href: "/inhalte/netz/", text: t("admin.start_zu_netz") })}
              {zeile(s.karta_stanje.tekstovi >= s.karta_stanje.kolodvori ? "gotovo" : "nedostaje", t("admin.start_k_tekstovi", { jezik: ig.jezik, n: fmtZahl(s.karta_stanje.tekstovi), von: fmtZahl(s.karta_stanje.kolodvori) }), { href: "/inhalte/netz/", text: t("admin.start_zu_netz") })}
              {zeile(undefined, t("admin.start_k_nazivi", { jezik: ig.jezik, n: fmtZahl(s.karta_stanje.nazivi) }))}
              {zeile(s.karta_stanje.trasa, t("admin.start_k_trasa"), { href: "/inhalte/igre/", text: t("admin.start_zu_igre") })}
            </ul>
            {s.karta_stanje.objava === "ceka" && <p className="a-hinweisbox">{t("admin.start_k_ceka")}</p>}
          </>
        )}

        {/* 3 – izvori pitanja i duel */}
        {korak === 3 && s && ig && (
          <>
            <p className="a-leise a-klein">{t("admin.start_iz_h", { jezik: ig.jezik })}</p>
            {/* 87-13: igra prima samo pitanja svoje razine */}
            <p className="a-hinweisbox">{t("admin.start_iz_razine", { razine: s.razine.filter((r) => r !== "ko" || !s.prijelaz).map(ebeneText).join(", "), n: fmtZahl(s.n) })}</p>
            {s.prijelaz && <p className="a-hinweisbox">{t("admin.start_iz_prijelaz")}</p>}
            <div className="a-stapel">
              {[...new Map([...s.izvori.popis, ...s.izvori.moguci].map((q) => [qKey(q), q])).values()].map((q) => {
                const u = s.izvori.popis.find((x) => qKey(x) === qKey(q));
                const m = s.izvori.moguci.find((x) => qKey(x) === qKey(q));
                const an = izvoriAktuell.includes(qKey(q));
                return (
                  <label key={qKey(q)} className={an ? "a-pl-wahl an" : "a-pl-wahl"}>
                    <input
                      type="checkbox"
                      checked={an}
                      onChange={() => setIzvoriWahl(an ? izvoriAktuell.filter((k) => k !== qKey(q)) : [...izvoriAktuell, qKey(q)])}
                    />
                    <span className="a-pl-info">
                      <b>{qText(q)}</b>
                      <span className="a-leise a-klein">
                        {u
                          ? t("admin.start_iz_info", { status: u.status === "fertig" ? t("admin.start_iz_fertig") : t("admin.start_iz_offen"), n: fmtZahl(u.odobreno), von: fmtZahl(u.pitanja) })
                          : t("admin.start_iz_moguc", { n: fmtZahl(m?.pitanja ?? 0) })}
                        {m && <> · {t("admin.start_iz_dana", { n: fmtZahl(m.dana) })}</>}
                      </span>
                      {u && u.pitanja === 0 && <span className="a-warn a-klein">{t("admin.start_iz_krivo", { n: fmtZahl(u.ukupno) })}</span>}
                    </span>
                  </label>
                );
              })}
              {!s.izvori.popis.length && !s.izvori.moguci.length && <p className="a-meldung">{t("admin.start_iz_keine", { jezik: ig.jezik })}</p>}
            </div>
            <div className="a-zeile-rechts">
              <Link className="a-knopf klein" href="/inhalte/izdanja/">
                {t("admin.start_zu_izdanja")}
              </Link>
              <button type="button" className="a-knopf" disabled={laeuft || !izvoriWahl || !izvoriAktuell.length} onClick={izvoriSpremi}>
                {t("admin.start_iz_spremi")}
              </button>
            </div>
            <ul className="a-klein">{zeile(s.duel.stanje, t("admin.start_duel", { jezik: ig.jezik, n: fmtZahl(s.duel.pitanja) }))}</ul>
          </>
        )}

        {/* 4 – pravila */}
        {korak === 4 && s && (
          <>
            {/* 79 (Kresimir 11. 12.): jedan skup pravila za sve igre – nema kopiranja; po karti samo udaljenosti za generator ruta (korak 2) */}
            <p className="a-hinweisbox gruen">{t("admin.start_pr_zajednicka")}</p>
            <div className="a-zeile">
              <Link className="a-knopf klein" href="/betrieb/regeln/">
                {t("admin.start_zu_regeln")}
              </Link>
            </div>
          </>
        )}

        {korak >= 5 && korak <= 9 && !os && !meldung && laedt}

        {/* 5 – raspon */}
        {korak === 5 && os && (
          <>
            {fehlt.map((f) => (
              <p key={f.text} className="a-meldung">
                {f.text} {f.href ? <Link href={f.href}>{f.link}</Link> : <button type="button" className="a-knopf klein" onClick={() => setKorak(f.korak ?? 1)}>{f.link}</button>}
              </p>
            ))}
            <p className="a-leise a-klein">{t("admin.start_raspon_h")}</p>
            <div className="a-filter">
              <label>
                <span>{t("admin.pl_ab")}</span>
                <input type="date" value={ab} onChange={(e) => (setAb(e.target.value), setNRute(null), setKKrug(null))} />
                <span className="a-leise a-klein">{t("admin.pl_heute", { datum: datum(os.heute) })}</span>
              </label>
              <label>
                <span>{t("admin.pl_tage")}</span>
                <input
                  className="a-schmal"
                  type="number"
                  min={1}
                  max={MAX_TAGE}
                  value={anzahl}
                  onChange={(e) => (setAnzahl(Math.max(1, Math.min(MAX_TAGE, Number(e.target.value) || 1))), setNRute(null), setKKrug(null))}
                />
              </label>
              <label className="a-zeile">
                <input type="checkbox" checked={ersetzen} onChange={(e) => (setErsetzen(e.target.checked), setNRute(null), setKKrug(null))} /> {t("admin.rsp_ersetzen")}
              </label>
            </div>
            <p className="a-leise a-klein">
              {t("admin.start_tage_raspored", { n: fmtZahl(os.tage.length), heute: datum(os.heute) })} · {t("admin.rsp_bis")}: {datum(zadnjiDan)}
            </p>
            {rasponOk && (
              <p className="a-hinweisbox">
                {t("admin.start_raspon_stand", { von: datum(ab), bis: datum(bis), frei: fmtZahl(frei), vorhanden: fmtZahl(vorhanden), ersetzt: fmtZahl(ersetzbar), gesperrt: fmtZahl(gesperrt) })}
              </p>
            )}
            {ab && ab < os.heute && <p className="a-hinweisbox">{t("admin.start_raspon_vergangen")}</p>}
          </>
        )}

        {/* 6 – rute */}
        {korak === 6 && os && (
          <>
            <p className="a-leise a-klein">{t("admin.start_rute_h", { n: fmtZahl(os.rute.length), frei: fmtZahl(ruteFrei), tage: fmtZahl(frei), vorschlag: fmtZahl(rutenVorschlag) })}</p>
            <div className="a-filter">
              <label>
                <span>{t("admin.start_rute_label")}</span>
                {zahl(rute, setNRute, MAX_RUTE, t("admin.start_rute_label"))}
              </label>
              {nRute != null && nRute !== rutenVorschlag && (
                <button type="button" className="a-knopf klein" onClick={() => setNRute(null)}>
                  {t("admin.start_vorschlag", { n: fmtZahl(rutenVorschlag) })}
                </button>
              )}
            </div>
            <p className="a-leise a-klein">{t("admin.start_rute_info")}</p>
            {!ruteOk && <p className="a-meldung">{t("admin.rsp_keine_rute")}</p>}
          </>
        )}

        {/* 7 – paketi */}
        {korak === 7 && os && (
          <>
            <p className="a-leise a-klein">
              {t("admin.start_pakete_h", { n: fmtZahl(os.pakete.length), frei: fmtZahl(paketeFrei), krug: fmtZahl(proKrug), tage: fmtZahl(frei), vorschlag: fmtZahl(krugVorschlag) })}
            </p>
            {os.neisp.length > 0 && (
              <div className="a-hinweisbox">
                <p>{t("admin.start_pk_neisp", { n: fmtZahl(os.neisp.length), jezik: ig?.jezik ?? "" })}</p>
                {neispTage.length > 0 && <p className="a-klein">{t("admin.start_pk_neisp_tage", { n: fmtZahl(neispTage.length), liste: neispTage.map((p) => p.kod).join(", ") })}</p>}
                {neispFrei.length > 0 && (
                  <div className="a-zeile">
                    <span className="a-klein">{t("admin.start_pk_neisp_frei", { n: fmtZahl(neispFrei.length) })}</span>
                    <button type="button" className="a-knopf klein" disabled={laeuft} onClick={neispLoeschen}>
                      {t("admin.start_pk_loeschen", { n: fmtZahl(neispFrei.length) })}
                    </button>
                  </div>
                )}
              </div>
            )}
            <div className="a-tab-scroll">
              <table className="a-tab a-links">
                <thead>
                  <tr>
                    <th>{t("admin.pkt_quelle")}</th>
                    <th>{t("admin.start_fragen_jezik", { jezik: ig?.jezik ?? "" })}</th>
                    <th>{t("admin.pkt_tab")}</th>
                    <th>{t("admin.start_pro_krug")}</th>
                  </tr>
                </thead>
                <tbody>
                  {os.quellen.map((q) => (
                    <tr key={qKey(q)}>
                      <td className="a-nw">{qText(q)}</td>
                      <td className={q.fragen < os.n ? "a-warn" : undefined}>{fmtZahl(q.fragen)}</td>
                      <td>{t("admin.start_pakete_runden", { n: fmtZahl(q.pakete), runden: fmtZahl(q.runden) })}</td>
                      <td>
                        {fmtZahl(q.proKrug)}
                        {q.geschaetzt && <span className="a-leise a-klein"> ({t("admin.start_geschaetzt")})</span>}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <div className="a-filter">
              <label>
                <span>{t("admin.start_krugovi_label")}</span>
                {zahl(krugovi, setKKrug, MAX_KRUGOVA, t("admin.start_krugovi_label"))}
              </label>
              {kKrug != null && kKrug !== krugVorschlag && (
                <button type="button" className="a-knopf klein" onClick={() => setKKrug(null)}>
                  {t("admin.start_vorschlag", { n: fmtZahl(krugVorschlag) })}
                </button>
              )}
            </div>
            <p className="a-leise a-klein">{t("admin.start_pakete_info", { n: fmtZahl(paketeNeu) })}</p>
            {!paketeOk && <p className="a-meldung">{t("admin.rsp_keine_pakete")}</p>}
          </>
        )}

        {/* 8 – postavke, jezik sučelja, aktiviranje */}
        {korak === 8 && ig && po && s && (
          <>
            <div className="a-regeln">
              {(
                [
                  ["naziv", "admin.ig_f_naziv", 60],
                  ["kurz", "admin.start_post_kurz", 30],
                  ["prvi", "admin.ig_f_prvi_dan", 4],
                  ["einstieg", "admin.start_post_einstieg", 40],
                ] as const
              ).map(([k, label, max]) => (
                <div key={k} className="a-regel">
                  <label htmlFor={`a-start-${k}`}>
                    <span>{t(label)}</span>
                    {k === "prvi" && <span className="a-leise a-klein">{t("admin.start_post_prvi_h")}</span>}
                    {k === "einstieg" && <span className="a-leise a-klein">{t("admin.start_post_einstieg_h")}</span>}
                  </label>
                  <div className="a-regel-wert">
                    <input
                      id={`a-start-${k}`}
                      className={k === "prvi" ? "a-schmal" : undefined}
                      inputMode={k === "prvi" ? "numeric" : undefined}
                      maxLength={max}
                      value={po[k]}
                      onChange={(e) => setPost({ ...po, [k]: k === "prvi" ? e.target.value.replace(/\D/g, "") : e.target.value })}
                    />
                  </div>
                </div>
              ))}
            </div>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf" disabled={laeuft || !post || !po.naziv.trim() || (!!po.prvi && (Number(po.prvi) < 1000 || Number(po.prvi) > 9999))} onClick={postavkeSpremi}>
                {t("admin.start_post_spremi")}
              </button>
            </div>
            <ul className="a-klein">{zeile(s.sucelje.stanje, t("admin.start_ui", { ui: s.sucelje.ui ?? "–" }), { href: "/uebersetzung/sprachen/", text: t("admin.start_zu_sprachen") })}</ul>
            {ig.aktiv ? (
              <p className="a-hinweisbox gruen">{t("admin.start_schon_aktiv")}</p>
            ) : (
              <label className="a-zeile">
                <input type="checkbox" checked={aktivieren} onChange={(e) => setAktivieren(e.target.checked)} /> {t("admin.start_aktivieren")}
              </label>
            )}
            {ka && !ka.aktiv && (
              <p className="a-hinweisbox">
                <span>
                  {t("admin.start_w_karta", { karta: ka.naziv })} <Link href="/inhalte/igre/">{t("admin.start_zu_igre")}</Link>
                </span>
              </p>
            )}
          </>
        )}

        {/* 9 – pregled → pokretanje */}
        {korak === 9 && ig && os && s && (
          <>
            <ul className="a-klein">
              <li>{t("admin.td_p_igra", { igra: `${ig.kod} · ${ig.naziv}` })}</li>
              <li>
                {t("admin.start_p_raspon", { von: datum(ab), bis: datum(bis), n: fmtZahl(anzahl), frei: fmtZahl(frei), vorhanden: fmtZahl(vorhanden), gesperrt: fmtZahl(gesperrt) })}
                {ersetzen && ` ${t("admin.start_p_ersetzen", { n: fmtZahl(ersetzbar) })}`}
              </li>
              <li>{rute > 0 ? t("admin.start_p_rute_neu", { n: fmtZahl(rute), karta: ig.karta }) : t("admin.start_p_rute_keine", { n: fmtZahl(os.rute.length) })}</li>
              <li>
                {krugovi > 0
                  ? t("admin.start_p_pakete_neu", { k: fmtZahl(krugovi), n: fmtZahl(paketeNeu), quellen: quellen.map(qText).join(", ") })
                  : t("admin.start_p_pakete_keine", { n: fmtZahl(os.pakete.length) })}
              </li>
              <li>{t(ig.aktiv ? "admin.start_p_aktiv_schon" : aktivJa ? "admin.start_p_aktiv_ja" : "admin.start_p_aktiv_nein")}</li>
            </ul>
            {/* popis za provjeru: što još nedostaje (ne sprječava pokretanje, osim mreže i pitanja) */}
            {stanja.some((x) => x === "nedostaje") && (
              <p className="a-hinweisbox">
                {t("admin.start_p_offen", {
                  liste: SCHRITTE.map((k, i) => (stanja[i] === "nedostaje" ? `${ZNAK[stanja[i]!]} ${t(k)}` : null))
                    .filter(Boolean)
                    .join(" · "),
                })}
              </p>
            )}
            {frei > ruteFrei + rute && <p className="a-leise a-klein">{t("admin.start_p_wiederholung_rute")}</p>}
            {frei > paketeFrei + paketeNeu && <p className="a-leise a-klein">{t("admin.start_p_wiederholung_pakete")}</p>}
            {fehlt.map((f) => (
              <p key={f.text} className="a-meldung">
                {f.text} {f.href ? <Link href={f.href}>{f.link}</Link> : <button type="button" className="a-knopf klein" onClick={() => setKorak(f.korak ?? 1)}>{f.link}</button>}
              </p>
            ))}
            <p className="a-hinweisbox">{t("admin.start_p_warnung")}</p>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setKorak(8)}>
                {t("admin.td_zurueck")}
              </button>
              <button type="button" className="a-knopf haupt" disabled={laeuft || !rasponOk || !ruteOk || !paketeOk || fehlt.length > 0} onClick={pokreni}>
                {t("admin.start_knopf")}
              </button>
            </div>
          </>
        )}

        {/* 10 – napredak i rezultat */}
        {korak === 10 && (
          <>
            {phasen && (
              <ul className="a-stapel a-klein">
                {PHASEN.map((p) => (
                  <li key={p} className={phasen[p].status === "fehler" ? "a-warn" : phasen[p].status === "aus" ? "a-leise" : undefined}>
                    {statusZeichen[phasen[p].status]} <b>{t(phaseText[p])}</b>
                    {phasen[p].status === "aus" ? ` · ${t("admin.start_ph_aus")}` : phasen[p].text ? ` · ${phasen[p].text}` : ""}
                  </li>
                ))}
              </ul>
            )}
            {laeuft && (
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf klein" onClick={() => (stopp.current = true)}>
                  {t("admin.app_td_anhalten")}
                </button>
              </div>
            )}
            {erg && ig && (
              <>
                {erg.fehler && <p className="a-meldung">{t("admin.start_fehler_bei", { phase: t(phaseText[erg.fehler.phase]), text: erg.fehler.text })}</p>}
                <p className={erg.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{erg.fehler ? t("admin.start_erg_teilweise") : t("admin.start_erg_ok")}</p>
                <ul className="a-klein">
                  <li>
                    {erg.rute.length ? t("admin.rt_erzeugt", { n: fmtZahl(erg.rute.length), von: erg.rute[0], bis: erg.rute[erg.rute.length - 1] }) : t("admin.rt_erzeugt_nichts")}
                    {erg.rutenWeniger && ` ${t("admin.start_erg_rute_weniger")}`}
                  </li>
                  <li>
                    {Object.keys(erg.pakete).length
                      ? t("admin.start_erg_pakete", { liste: Object.entries(erg.pakete).map(([q, n]) => `${q}: ${fmtZahl(n)}`).join(" · ") })
                      : t("admin.start_erg_pakete_keine")}
                  </li>
                  <li>
                    {t("admin.rsp_erg", { neu: fmtZahl(erg.tage.neu ?? 0), vorhanden: fmtZahl(erg.tage.vorhanden ?? 0), ersetzt: fmtZahl(erg.tage.ersetzt ?? 0), gesperrt: fmtZahl(erg.tage.gesperrt ?? 0) })}
                    {(erg.tage.keine_ruta ?? 0) + (erg.tage.kein_paket ?? 0) > 0 &&
                      ` · ${t("admin.rsp_erg_fehlt", { ruta: fmtZahl(erg.tage.keine_ruta ?? 0), paket: fmtZahl(erg.tage.kein_paket ?? 0) })}`}
                  </li>
                  <li>{t(ig.aktiv ? "admin.start_erg_aktiv" : "admin.start_erg_inaktiv")}</li>
                </ul>
                <div className="a-zeile">
                  <Link className="a-knopf klein" href="/inhalte/spielplan/">
                    {t("admin.rsp_tab")}
                  </Link>
                  <Link className="a-knopf klein" href="/betrieb/testdaten/">
                    {t("admin.app_testdaten")}
                  </Link>
                  <a className="a-knopf klein" href={igraUrl(ig)} target="_blank" rel="noreferrer">
                    {t("admin.start_zur_igra", { url: igraUrl(ig).replace(/^https:\/\//, "") })}
                  </a>
                </div>
              </>
            )}
            {!laeuft && (
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf haupt" onClick={() => (setErg(null), setPhasen(null), setKorak(1))}>
                  {t("admin.td_neu_beginnen")}
                </button>
              </div>
            )}
          </>
        )}
      </Carobnjak>
    </Gruppe>
  );
}
