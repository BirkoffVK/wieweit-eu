"use client";
// Sprint 78-10 (Č2 Nova karta, npr. AT, CH, RS, BA …): stanje iz baze (admin_karta_spremnost). 79-01: kolodvori i veze bez Claudea (KartaMreza);
// 79-02 … 04: nazivi (Wikidata), tekstovi (prompt), slike (Wikidata + Commons) – KartaSadrzaj.
// 1 osnovno (šifra, naziv, zona, jezik karte, adresa stranica kolodvora → admin_karta_speichern) · 2 obris (Natural Earth iz obrisi_zemalja →
// admin_karta_obris_iz_zemlje, ili učitavanje u Igre i karte) · 3 kolodvori i veze (povezanost) · 4 nazivi po jeziku · 5 tekstovi kolodvora ·
// 6 slike · 7 pravila rute i rute · 8 objava mreže (Edge karta_objavi – polja, bez builda) · 9 pregled i aktiviranje.
import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { Carobnjak, useKorak, type KorakStanje } from "./Carobnjak";
import { ligaUrl } from "./Liga";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import KartaMreza from "./KartaMreza";
import { KartaPozadina } from "./KartaPozadina";
import { KartaNazivi, KartaSlike, KartaTekstovi, KartaZavicaj, type JezikKarte } from "./KartaSadrzaj";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import ZonaIzbor from "./ZonaIzbor";
import { obrisSpoji, type IzvorObris } from "@/lib/obrisSpoji";
import { aktuelleSprache, fmtDatum, fmtZahl, t, textDa, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";
import { viseZemalja } from "@/lib/orte";
import { RuteSazetak } from "./Rute";
import { GlavnoMjesto } from "./GlavnoMjesto";
import { KartaIzbor } from "./KartaIzbor";
import { gemerkteKarta, karteRedom, useKarta } from "@/lib/igre";

type St = { stanje: "gotovo" | "nedostaje" | "ceka" };
type Sp = {
  karta: string;
  naziv: string;
  zona: string | null;
  jezik: string;
  aktiv: boolean;
  osnovno: St;
  mreza: St & { kolodvori: number; veze: number; nepovezani: number; izvan_mreze: number; bez_q: number };
  objava: St & { objavljeno: string | null; aktuell: boolean; polja: number };
  obris: St;
  jezici: Record<string, { nazivi: number; tekstovi: number }>;
  tekstovi: St;
  slike: St & { odobrene: number; kolodvori: number };
  trasa: St & { pravila: { min_km?: number; max_km?: number; min_luft?: number } | null };
  rute: St & { n: number };
};
type Obris = { land: string; iso3: string; naziv: string; regije: number; kb: number };
type IrRegija = { sifra: string; vrsta: "ir" | "kontinent"; naziv: Record<string, string>; jezici: string[]; dijelovi: string[] }; // 87-05; 87-14b: vrsta

const SCHRITTE: TextKey[] = ["admin.ka_s_osnovno", "admin.ka_s_obris", "admin.ka_s_mreza", "admin.js_s_nazivi", "admin.js_k_tekstovi", "admin.ka_s_slike", "admin.ka_s_pravila", "admin.app_gen_strecken_titel", "admin.ka_s_objava", "admin.ka_s_pozadina", "admin.ka_s_aktiv"]; // 86-02: + Pozadina
// 107-11: korak 1 pokazuje samo jedan obrazac
const NACINI = ["postojeca", "nova", "ir", "ko"] as const;
const TRASA_ZADANO = { min_km: 100, max_km: 1000, min_luft: 120 }; // 16. 12. 2026 (Kresimir)
const regijaNaziv = (r: IrRegija) => r.naziv[aktuelleSprache().slice(0, 2)] ?? r.naziv.en ?? r.naziv.de ?? "";
const znak = (x: KorakStanje) => (x === "gotovo" ? "✅" : x === "nedostaje" ? "⚠️" : x === "ceka" ? "⏳" : "");
const fehlerText = (e: unknown) => {
  const m = (e instanceof Error ? e.message : String(e)).replace(/^.*?karta:(\w+).*$/, "$1");
  const k: string = `admin.ka_fehler_${m}`;
  return textDa(k) ? t(k) : aktionFehler(e);
};

export default function Karta() {
  const [korak, setKorak] = useKorak(SCHRITTE.length);
  type KartaRed = { kod: string; naziv: string; aktiv: boolean; zeitzone: string | null; jezik: string; bahnhof_pfad: string | null };
  const [karten, setKarten] = useState<KartaRed[]>([]);
  const [jezici, setJezici] = useState<{ kod: string; naziv: string; ui_sprache: string | null }[]>([]);
  const [obrisi, setObrisi] = useState<Obris[]>([]);
  const [karta, setKarta] = useKarta(karten); // 107-09
  const [nacin, setNacin] = useState<(typeof NACINI)[number]>("postojeca");
  useEffect(() => {
    if (karta) setNacin("postojeca"); // izabrana ili upravo napravljena karta
  }, [karta]);
  // nova karta isprazni izbor postojeće – kvačice koraka ne smiju pokazivati drugu kartu
  const nacinSetzen = (n: typeof nacin) => {
    setNacin(n);
    const g = gemerkteKarta();
    setKarta(n !== "postojeca" ? "" : karten.some((k) => k.kod === g) ? g : (karteRedom(karten)[0]?.kod ?? ""));
  };
  const [sp, setSp] = useState<Sp | null>(null);
  const [neu, setNeu] = useState({ kod: "", naziv: "", zona: "", jezik: "", pfad: "" });
  // 16. 12. 2026 (Kresimir): podaci postojeće karte (naziv, zona, jezik, adresa) mogu se ispraviti; šifra ostaje
  const [ured, setUred] = useState<{ naziv: string; zona: string; jezik: string; pfad: string } | null>(null);
  const kr = karten.find((x) => x.kod === karta);
  const u = ured ?? { naziv: kr?.naziv ?? "", zona: kr?.zeitzone ?? "", jezik: kr?.jezik ?? "", pfad: kr?.bahnhof_pfad ?? "" };
  const uredPromijenjen = !!kr && (u.naziv.trim() !== kr.naziv || u.zona !== (kr.zeitzone ?? "") || u.jezik !== kr.jezik || u.pfad.trim() !== (kr.bahnhof_pfad ?? ""));
  const [regije, setRegije] = useState<IrRegija[]>([]);
  const [irNeu, setIrNeu] = useState({ sifra: "", zona: "", jezik: "" }); // 87-05: nova Interrail karta
  const [koNeu, setKoNeu] = useState({ sifra: "", zona: "Europe/Berlin", jezik: "en" }); // 87-14b: nova kontinentalna karta (zona sredine kontinenta)
  const [obrisLand, setObrisLand] = useState("");
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const grund = useCallback(async () => {
    const [k, j, o, r] = await Promise.all([
      sb().from("karte").select("kod, naziv, aktiv, zeitzone, jezik, bahnhof_pfad").order("reihenfolge").order("kod"),
      sb().from("jezici").select("kod, naziv, ui_sprache").order("kod"), // izbornik jezika karte po abecedi
      rpc<Obris[]>("admin_obrisi_zemalja"),
      sb().from("ir_regije").select("sifra, vrsta, naziv, jezici, dijelovi").order("reihenfolge"),
    ]);
    if (k.error) throw new Error(k.error.message);
    if (j.error) throw new Error(j.error.message);
    if (r.error) throw new Error(r.error.message);
    setRegije((r.data ?? []) as IrRegija[]);
    setKarten((k.data ?? []) as KartaRed[]);
    setJezici((j.data ?? []) as { kod: string; naziv: string; ui_sprache: string | null }[]);
    setObrisi(o ?? []);
  }, []);
  useEffect(() => {
    grund().catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [grund]);
  const spLaden = useCallback(async (k: string) => setSp(await rpc<Sp>("admin_karta_spremnost", { p_karta: k })), []);
  useEffect(() => {
    if (!karta) return;
    setSp(null);
    setObrisLand(karta);
    setUred(null);
    spLaden(karta).catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [karta, spLaden]);
  const s = sp?.karta === karta ? sp : null;

  async function radnja(f: () => Promise<string>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const text = await f();
      await grund();
      if (karta) await spLaden(karta);
      setMeldung({ text });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const kartaNeu = () =>
    radnja(async () => {
      const kod = neu.kod.trim().toUpperCase();
      await rpc("admin_karta_speichern", {
        p_karta: kod,
        p: { naziv: neu.naziv.trim(), zeitzone: neu.zona.trim() || null, jezik: neu.jezik, bahnhof_pfad: neu.pfad.trim() || null, aktiv: false },
      });
      setKarta(kod);
      setNeu({ kod: "", naziv: "", zona: "", jezik: "", pfad: "" });
      return t("admin.ka_neu_ok", { kod });
    });
  const uredSpremi = () =>
    radnja(async () => {
      await rpc("admin_karta_speichern", {
        p_karta: karta,
        p: { naziv: u.naziv.trim(), zeitzone: u.zona || null, jezik: u.jezik, bahnhof_pfad: u.pfad.trim() },
      });
      setUred(null);
      return t("admin.ka_uredi_ok", { kod: karta });
    });
  // 87-05: nova Interrail karta – šifra i naziv iz regije, jezik karte = jezik regije koji već ima oznaku
  const irKartaNeu = (x = irNeu, kontinent = false) =>
    radnja(async () => {
      const r = regije.find((y) => y.sifra === x.sifra);
      if (!r) return "";
      await rpc("admin_karta_speichern", {
        p_karta: r.sifra,
        p: { naziv: r.naziv[x.jezik] ?? r.naziv.en ?? r.naziv.de ?? r.sifra, zeitzone: x.zona, jezik: x.jezik, aktiv: false },
      });
      setKarta(r.sifra);
      if (kontinent) setKoNeu({ sifra: "", zona: "Europe/Berlin", jezik: "en" });
      else setIrNeu({ sifra: "", zona: "", jezik: "" });
      return t("admin.ka_neu_ok", { kod: r.sifra });
    });
  // 87-05: obris IR karte = spoj obrisa država i dijelova regije (lib/obrisSpoji.ts)
  const irObris = async () => {
    if (s?.obris.stanje === "gotovo" && !(await frage(t("admin.ka_obris_frage"), t("admin.ka_ir_obris_knopf")))) return;
    await radnja(async () => {
      const x = await rpc<{ dijelovi: string[]; izvori: IzvorObris[] }>("admin_karta_obris_izvori", { p_karta: karta });
      const { obris, fali } = obrisSpoji(x.dijelovi, x.izvori, karta.startsWith("KO-")); // 87-14b: kontinent – obris po državama
      await rpc("admin_karta_obris_setzen", { p_karta: karta, p_obris: obris });
      const ok = t("admin.ka_ir_obris_ok", { n: fmtZahl(obris.laender.length), w: fmtZahl(obris.w), h: fmtZahl(obris.h) });
      return fali.length ? `${ok} ${t("admin.ka_ir_obris_fali", { dijelovi: fali.join(", ") })}` : ok;
    });
  };
  const obrisPreuzmi = async () => {
    if (s?.obris.stanje === "gotovo" && !(await frage(t("admin.ka_obris_frage"), t("admin.ka_obris_knopf")))) return;
    await radnja(async () => {
      await rpc("admin_karta_obris_iz_zemlje", { p_karta: karta, p_land: obrisLand });
      return t("admin.ka_obris_ok", { land: obrisLand });
    });
  };
  const trasaSpremi = () =>
    radnja(async () => {
      await rpc("admin_karta_speichern", { p_karta: karta, p: { trasse: TRASA_ZADANO } });
      return t("admin.ka_trasa_ok");
    });
  const objavi = () =>
    radnja(async () => {
      const { error } = await sb().functions.invoke("fahrt", { body: { aktion: "karta_objavi", karta } });
      if (error) throw new Error(error.message);
      return t("admin.ka_objava_ok");
    });
  const aktiv = (an: boolean) =>
    radnja(async () => {
      await rpc("admin_karta_speichern", { p_karta: karta, p: { aktiv: an } });
      return t(an ? "admin.ka_aktiv_an" : "admin.ka_aktiv_aus");
    });

  const jezikList = s ? Object.entries(s.jezici) : [];
  const stanja: KorakStanje[] = s
    ? [s.osnovno.stanje, s.obris.stanje, s.mreza.stanje, null, s.tekstovi.stanje, s.slike.stanje, s.trasa.stanje, s.rute.stanje, s.objava.stanje, null, s.aktiv ? "gotovo" : "nedostaje"]
    : [];
  const netz = `/inhalte/netz/?karta=${encodeURIComponent(karta)}`;
  const jk = (kod: string): JezikKarte => ({ kod, ui: jezici.find((j) => j.kod === kod)?.ui_sprache ?? kod });
  const igreJezici = s ? jezikList.map(([j]) => j).filter((j) => j !== s.jezik).map(jk) : [];
  const osvjezi = async () => {
    await spLaden(karta);
  };

  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.ka_titel")}</h2>
        <Tipp text={t("admin.ka_tipp")} label={t("tipp.was_ist", { name: t("admin.ka_titel") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <Carobnjak
        koraci={SCHRITTE.map((k, i) => ({ naslov: t(k), stanje: stanja[i] ?? null }))}
        korak={korak}
        setKorak={setKorak}
        slobodno={!!s}
        laeuft={laeuft}
        izbor={korak > 1 && s ? <span><b>{t("admin.td_izabrano")}:</b> {s.karta} · {s.naziv} · {s.jezik} · {s.zona ?? "–"}</span> : undefined}
        dalje={{ ok: korak === 1 ? !!s : true }}
      >
        {/* 1 – osnovno */}
        {korak === 1 && (
          <>
            <div className="a-filter">
              <label>
                <span>{t("admin.ka_nacin")}</span>
                <select value={nacin} disabled={laeuft} onChange={(e) => nacinSetzen(e.target.value as typeof nacin)}>
                  {NACINI.map((n) => (
                    <option key={n} value={n}>
                      {t(`admin.ka_nacin_${n}`)}
                    </option>
                  ))}
                </select>
              </label>
              {nacin === "postojeca" && <KartaIzbor karten={karten} value={karta} onChange={setKarta} disabled={laeuft} />}
            </div>
            {nacin === "postojeca" && kr && (
              <>
                <h4 className="a-zwischentitel">{t("admin.ka_uredi_titel", { kod: kr.kod })}</h4>
                <div className="a-filter">
                  <label>
                    <span>{t("admin.ig_f_naziv")}</span>
                    <input value={u.naziv} onChange={(e) => setUred({ ...u, naziv: e.target.value })} />
                  </label>
                  <label>
                    <span>{t("admin.ka_f_zona")}</span>
                    <ZonaIzbor value={u.zona} onChange={(z) => setUred({ ...u, zona: z })} />
                  </label>
                  <label>
                    <span>{t("admin.ka_f_jezik")}</span>
                    <select value={u.jezik} onChange={(e) => setUred({ ...u, jezik: e.target.value })}>
                      {jezici.map((j) => (
                        <option key={j.kod} value={j.kod}>
                          {j.kod} · {j.naziv}
                        </option>
                      ))}
                    </select>
                  </label>
                  <label>
                    <span>{t("admin.ka_f_pfad")}</span>
                    <input value={u.pfad} onChange={(e) => setUred({ ...u, pfad: e.target.value })} />
                  </label>
                  <div className="a-zeile-rechts">
                    <button type="button" className="a-knopf" disabled={laeuft || !uredPromijenjen || !u.naziv.trim() || !u.jezik} onClick={uredSpremi}>
                      {t("allgemein.speichern")}
                    </button>
                  </div>
                </div>
              </>
            )}
            {nacin === "nova" && (
              <>
            <h4 className="a-zwischentitel">{t("admin.ka_neu_titel")}</h4>
            <div className="a-filter">
              <label>
                <span>{t("admin.ka_f_kod")}</span>
                <input className="a-schmal" maxLength={2} value={neu.kod} placeholder="AT" onChange={(e) => setNeu({ ...neu, kod: e.target.value.toUpperCase() })} />
              </label>
              <label>
                <span>{t("admin.ig_f_naziv")}</span>
                <input value={neu.naziv} placeholder="Österreich" onChange={(e) => setNeu({ ...neu, naziv: e.target.value })} />
              </label>
              <label>
                <span>{t("admin.ka_f_zona")}</span>
                <ZonaIzbor value={neu.zona} onChange={(z) => setNeu({ ...neu, zona: z })} />
              </label>
              <label>
                <span>{t("admin.ka_f_jezik")}</span>
                <select value={neu.jezik} onChange={(e) => setNeu({ ...neu, jezik: e.target.value })}>
                  <option value="">–</option>
                  {jezici.map((j) => (
                    <option key={j.kod} value={j.kod}>
                      {j.kod} · {j.naziv}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                <span>{t("admin.ka_f_pfad")}</span>
                <input value={neu.pfad} placeholder="/at/bahnhof/" onChange={(e) => setNeu({ ...neu, pfad: e.target.value })} />
              </label>
              <div className="a-zeile-rechts">
                <button
                  type="button"
                  className="a-knopf"
                  disabled={laeuft || !/^[A-Z]{2}$/.test(neu.kod) || !neu.jezik || !neu.zona || karten.some((k) => k.kod === neu.kod)}
                  onClick={kartaNeu}
                >
                  {t("admin.ka_neu_knopf")}
                </button>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.ka_neu_h")}</p>
              </>
            )}
            {/* 87-05: nova Interrail karta (šifra = regija) */}
            {nacin === "ir" && (
              <>
            <h4 className="a-zwischentitel">{t("admin.ka_ir_neu_titel")}</h4>
            <div className="a-filter">
              <label>
                <span>{t("admin.ka_ir_regija")}</span>
                <select
                  value={irNeu.sifra}
                  onChange={(e) => {
                    const r = regije.find((x) => x.sifra === e.target.value);
                    setIrNeu({ ...irNeu, sifra: e.target.value, jezik: r?.jezici.find((j) => jezici.some((z) => z.kod === j)) ?? "" });
                  }}
                >
                  <option value="">–</option>
                  {regije
                    .filter((r) => r.vrsta !== "kontinent" && !karten.some((k) => k.kod === r.sifra))
                    .map((r) => (
                      <option key={r.sifra} value={r.sifra}>
                        {r.sifra} · {regijaNaziv(r)}
                      </option>
                    ))}
                </select>
              </label>
              <label>
                <span>{t("admin.ka_f_zona")}</span>
                <ZonaIzbor value={irNeu.zona} onChange={(z) => setIrNeu({ ...irNeu, zona: z })} />
              </label>
              <label>
                <span>{t("admin.ka_f_jezik")}</span>
                <select value={irNeu.jezik} onChange={(e) => setIrNeu({ ...irNeu, jezik: e.target.value })}>
                  <option value="">–</option>
                  {abc(regije.find((r) => r.sifra === irNeu.sifra)?.jezici, (j) => j)
                    .filter((j) => jezici.some((z) => z.kod === j))
                    .map((j) => (
                      <option key={j} value={j}>
                        {j} · {jezici.find((z) => z.kod === j)?.naziv}
                      </option>
                    ))}
                </select>
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft || !irNeu.sifra || !irNeu.jezik || !irNeu.zona} onClick={() => irKartaNeu()}>
                  {t("admin.ka_neu_knopf")}
                </button>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.ka_ir_neu_h")}</p>
              </>
            )}
            {/* 87-14b: nova kontinentalna karta (šifra = kontinent, KO-EU) */}
            {nacin === "ko" && (
              <>
            <h4 className="a-zwischentitel">{t("admin.ka_ko_neu_titel")}</h4>
            <div className="a-filter">
              <label>
                <span>{t("admin.ka_ko_kontinent")}</span>
                <select value={koNeu.sifra} onChange={(e) => setKoNeu({ ...koNeu, sifra: e.target.value })}>
                  <option value="">–</option>
                  {regije
                    .filter((r) => r.vrsta === "kontinent" && !karten.some((k) => k.kod === r.sifra))
                    .map((r) => (
                      <option key={r.sifra} value={r.sifra}>
                        {r.sifra} · {regijaNaziv(r)}
                      </option>
                    ))}
                </select>
              </label>
              <label>
                <span>{t("admin.ka_f_zona")}</span>
                <ZonaIzbor value={koNeu.zona} onChange={(z) => setKoNeu({ ...koNeu, zona: z })} />
              </label>
              <label>
                <span>{t("admin.ka_f_jezik")}</span>
                <select value={koNeu.jezik} onChange={(e) => setKoNeu({ ...koNeu, jezik: e.target.value })}>
                  {abc(regije.find((r) => r.sifra === koNeu.sifra)?.jezici ?? ["en"], (j) => j)
                    .filter((j) => jezici.some((z) => z.kod === j))
                    .map((j) => (
                      <option key={j} value={j}>
                        {j} · {jezici.find((z) => z.kod === j)?.naziv}
                      </option>
                    ))}
                </select>
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft || !koNeu.sifra || !koNeu.jezik || !koNeu.zona} onClick={() => irKartaNeu(koNeu, true)}>
                  {t("admin.ka_neu_knopf")}
                </button>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.ka_ko_neu_h")}</p>
              </>
            )}
          </>
        )}

        {korak > 1 && !s && <p className="a-leise">{t("allgemein.laedt")}</p>}

        {/* 2 – obris */}
        {korak === 2 && s && viseZemalja(karta) && (
          <>
            {/* 87-05: IR karta – obris iz dijelova regije */}
            <ul className="a-klein">
              <li>{znak(s.obris.stanje)} {t(s.obris.stanje === "gotovo" ? "admin.ka_obris_ima" : "admin.ka_obris_nema")}</li>
            </ul>
            <div className="a-zeile">
              <button type="button" className="a-knopf" disabled={laeuft} onClick={irObris}>
                {t("admin.ka_ir_obris_knopf")}
              </button>
            </div>
            <p className="a-leise a-klein">
              {t("admin.ka_ir_obris_h", { dijelovi: regije.find((r) => r.sifra === karta)?.dijelovi.join(", ") || "–" })}
            </p>
          </>
        )}
        {korak === 2 && s && !viseZemalja(karta) && (
          <>
            <ul className="a-klein">
              <li>{znak(s.obris.stanje)} {t(s.obris.stanje === "gotovo" ? "admin.ka_obris_ima" : "admin.ka_obris_nema")}</li>
            </ul>
            <div className="a-filter">
              <label>
                <span>{t("admin.ka_obris_land")}</span>
                <select value={obrisLand} onChange={(e) => setObrisLand(e.target.value)}>
                  <option value="">–</option>
                  {abc(obrisi, (o) => o.land).map((o) => (
                    <option key={o.land} value={o.land}>
                      {o.land} · {o.naziv} · {t("admin.ka_obris_regije", { n: fmtZahl(o.regije) })}
                    </option>
                  ))}
                </select>
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft || !obrisi.some((o) => o.land === obrisLand)} onClick={obrisPreuzmi}>
                  {t("admin.ka_obris_knopf")}
                </button>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.ka_obris_h")}</p>
          </>
        )}

        {/* 3 – kolodvori i veze */}
        {korak === 3 && s && (
          <>
            <ul className="a-stapel a-klein">
              <li>{znak(s.mreza.stanje)} {t("admin.ka_mreza", { orte: fmtZahl(s.mreza.kolodvori), kanten: fmtZahl(s.mreza.veze) })}</li>
              {s.mreza.nepovezani > 0 && <li>⚠️ {t("admin.ka_nepovezani", { n: fmtZahl(s.mreza.nepovezani) })}</li>}
              {s.mreza.izvan_mreze > 0 && <li>⚠️ {t("admin.ka_izvan", { n: fmtZahl(s.mreza.izvan_mreze) })}</li>}
              {s.mreza.bez_q > 0 && <li>{t("admin.ka_bez_q", { n: fmtZahl(s.mreza.bez_q) })}</li>}
            </ul>
            <KartaMreza
              key={karta}
              karta={karta}
              wikiJezik={(jezici.find((j) => j.kod === s.jezik)?.ui_sprache ?? s.jezik).split("-")[0].toLowerCase()}
              postojeci={s.mreza.kolodvori}
              rute={s.rute.n}
              gotovo={async (text) => {
                await spLaden(karta);
                setMeldung({ text });
              }}
            />
            <p className="a-leise a-klein">{t("admin.ka_mreza_h", { karta })}</p>
            <Link className="a-knopf klein" href={netz}>
              {t("admin.app_netz")}
            </Link>
          </>
        )}

        {/* 4 – nazivi po jeziku */}
        {korak === 4 && s && (
          <>
            <p className="a-klein">
              <b>{s.jezik}</b>: {t("admin.js_k_izvorni")}
            </p>
            <p className="a-leise a-klein">{t("admin.js_k_info")}</p>
            <KartaNazivi
              key={karta}
              karta={karta}
              jezici={igreJezici}
              stand={(j) => t("admin.ka_nazivi", { n: fmtZahl(s.jezici[j]?.nazivi ?? 0), von: fmtZahl(s.mreza.kolodvori) })}
              gotovo={osvjezi}
            />
            <div className="a-zeile">
              <Link className="a-knopf klein" href={netz}>
                {t("admin.app_netz")}
              </Link>
            </div>
          </>
        )}

        {/* 5 – tekstovi kolodvora */}
        {korak === 5 && s && (
          <>
            <ul className="a-stapel a-klein">
              {jezikList.map(([j, x]) => (
                <li key={j}>
                  {znak(x.tekstovi >= s.mreza.kolodvori && s.mreza.kolodvori > 0 ? "gotovo" : "nedostaje")} <b>{j}</b>: {fmtZahl(x.tekstovi)} / {fmtZahl(s.mreza.kolodvori)}
                </li>
              ))}
            </ul>
            <p className="a-leise a-klein">{t("admin.ka_tekstovi_h", { jezik: s.jezik })}</p>
            <KartaTekstovi
              key={karta}
              karta={karta}
              izvorni={jk(s.jezik)}
              jezici={igreJezici}
              stand={(j) => {
                const n = s.jezici[j]?.tekstovi ?? 0;
                return `${znak(n >= s.mreza.kolodvori && s.mreza.kolodvori > 0 ? "gotovo" : "nedostaje")} ${j}: ${fmtZahl(n)} / ${fmtZahl(s.mreza.kolodvori)}`;
              }}
              gotovo={osvjezi}
            />
            <div className="a-zeile">
              <Link className="a-knopf klein" href={netz}>
                {t("admin.app_netz")}
              </Link>
            </div>
          </>
        )}

        {/* 6 – slike */}
        {korak === 6 && s && (
          <>
            <ul className="a-klein">
              <li>{znak(s.slike.stanje)} {t("admin.ka_slike", { n: fmtZahl(s.slike.odobrene), von: fmtZahl(s.slike.kolodvori) })}</li>
            </ul>
            <KartaSlike key={karta} karta={karta} gotovo={osvjezi} />
            <Link className="a-knopf klein" href={netz}>
              {t("admin.app_netz")}
            </Link>
          </>
        )}

        {/* 7 – pravila rute (16. 12. 2026: rute su korak 8) */}
        {korak === 7 && s && (
          <>
            {/* 107-15: pravila rute uređuju se u Karte › Mreža; ovdje stanje, a novoj karti jednim klikom zadane vrijednosti */}
            <ul className="a-klein">
              <li>{znak(s.trasa.stanje)} {t("admin.start_k_trasa")}</li>
              {s.trasa.pravila && (
                <li>
                  {t("admin.kt_trasse_wert", { min: fmtZahl(s.trasa.pravila.min_km ?? 0), max: fmtZahl(s.trasa.pravila.max_km ?? 0), luft: fmtZahl(s.trasa.pravila.min_luft ?? 0) })}
                </li>
              )}
            </ul>
            <div className="a-zeile">
              {s.trasa.stanje !== "gotovo" && (
                <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={trasaSpremi}>
                  {t("admin.ka_trasa_zadano", { min: fmtZahl(TRASA_ZADANO.min_km), max: fmtZahl(TRASA_ZADANO.max_km), luft: fmtZahl(TRASA_ZADANO.min_luft) })}
                </button>
              )}
              <GlavnoMjesto href={`${netz}#pravila-rute`} put={["admin.nv_karte", "admin.app_netz"]} />
            </div>
          </>
        )}

        {/* 8 – rute (107-10: sažetak, sve ostalo u Karte › Rute) */}
        {korak === 8 && s && (
          <>
            <ul className="a-klein">
              <li>{znak(s.rute.stanje)} {t("admin.ka_rute", { n: fmtZahl(s.rute.n) })}</li>
            </ul>
            <RuteSazetak key={karta} plan={karta} naziv={s.naziv} onChange={osvjezi} />
          </>
        )}

        {/* 9 – objava mreže */}
        {korak === 9 && s && (
          <>
            <ul className="a-klein">
              <li>
                {znak(s.objava.stanje)}{" "}
                {s.objava.objavljeno
                  ? t("admin.ka_objava_stand", { datum: fmtDatum(s.objava.objavljeno, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" }), polja: fmtZahl(s.objava.polja) })
                  : t("admin.ka_objava_nie")}
              </li>
            </ul>
            {s.objava.stanje === "ceka" && <p className="a-hinweisbox">{t("admin.start_k_ceka")}</p>}
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf" disabled={laeuft || s.obris.stanje !== "gotovo" || s.mreza.kolodvori < 2} onClick={objavi}>
                {t("admin.ka_objava_knopf")}
              </button>
            </div>
            <p className="a-leise a-klein">{t("admin.ka_objava_h")}</p>
          </>
        )}

        {/* 10 – pozadina (86-02): boje zemlje i krajolici */}
        {korak === 10 && s && <KartaPozadina key={karta} karta={karta} />}

        {/* 11 – pregled i aktiviranje */}
        {korak === 11 && s && (
          <>
            <ul className="a-stapel a-klein">
              {SCHRITTE.slice(0, 9).map((k, i) => (
                <li key={k}>
                  {znak(stanja[i]) || "–"} {t(k)}
                </li>
              ))}
            </ul>
            <div className="a-zeile">
              <button type="button" className={s.aktiv ? "a-knopf" : "a-knopf haupt"} disabled={laeuft} onClick={() => aktiv(!s.aktiv)}>
                {t(s.aktiv ? "admin.ka_aktiv_aus_knopf" : "admin.ka_aktiv_an_knopf")}
              </button>
              <Link className="a-knopf klein" href={ligaUrl(karta)}>
                {t("admin.iz_igra_nova")}
              </Link>
            </div>
            <p className="a-leise a-klein">{t("admin.ka_aktiv_h")}</p>
            <KartaZavicaj key={karta} karta={karta} />
          </>
        )}
      </Carobnjak>
    </Gruppe>
  );
}
