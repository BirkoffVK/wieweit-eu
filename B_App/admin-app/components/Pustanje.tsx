"use client";
// Sprint 108-08 (Krešimir 28. 12. 2026): čarobnjak puštanja – izdanje + datum početka → točno N dana (zadano 20) za SVE igre odjednom.
// Sljedeće izdanje nastavlja se iza zadnjeg dana (ili od izabranog datuma); dva izdanja zajedno daju dvostruko više dana, redom ili naizmjence.
// Jedan kalendar (kalendar_izdanja: datum → izdanje i dan plana) vrijedi za sve igre, pa svaka igra isti dan ima isto izdanje i isti dan plana.
// 1 izdanja i početak · 2 provjera po ligi (odobrenje, dopuna IR, rute, dani s vožnjama) · 3 slaganje (igra koje nema se stvori) · 4 uključivanje igara.
// 108-13: „nema pitanja“ i „paketi nisu složeni“ su dvije stvari – pakete koji fale slaže gumb u koraku 2 (admin_plan_slozi).
// Podaci: admin_kalendar_stanje (jedan upit); radnje: admin_plan_slozi, admin_kalendar_zadaj, admin_kalendar_igra, admin_kalendar_dani, admin_liga_odobri,
// admin_ir_dopuna_setzen, admin_igra_speichern. Ponovno pokretanje s istim izborom nastavlja gdje je stalo (isti dani, ništa se ne udvostručuje).
import Link from "next/link";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { igraNaziv, kartaNaziv } from "@/lib/igre";
import { Carobnjak, useKorak, type Napredak } from "./Carobnjak";
import { frage } from "./Dialog";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, fmtZahl, t, tn } from "@web/lib/texte";

type Dan = { datum: string; izdanje: string; nr: number };
type Izdanje = { izdanje: string; naziv: string | null; dana: number; liga: number };
type LigaIzd = { dana: number; ceka: number; izvori: { quelle: string; ceka: number }[] };
type Red = {
  razina: string; karta: string; naziv: string | null; igra: string | null; igra_naziv: string | null; aktiv: boolean; karta_ok: boolean;
  rute: number; dopuna: boolean; izdanja: Record<string, LigaIzd>; pitanja: Record<string, number>; do: string | null; slozeno: number; zakljucani: string[];
};
type Stanje = { heute: string; kalendar: Dan[]; izdanja: Izdanje[]; redovi: Red[] };
type Nacin = "redom" | "izmjenicno";
type Ishod = { karta: string; name: string; text: string; fehler: boolean };

const TAG_MS = 86_400_000;
const PAKETA = 20; // paketa po ligi i izdanju (kao Sadržaj › Paketi)
const DIO = 5; // dana po pozivu (ograničenje vremena upita)
const plus = (iso: string, n: number) => new Date(Date.parse(`${iso}T12:00:00Z`) + n * TAG_MS).toISOString().slice(0, 10);
const datum = (iso: string) => fmtDatum(`${iso}T12:00:00Z`, { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" });
const vrstaOd = (r: Red) => r.razina.split(":")[0];
const redName = (r: Red) => (r.igra ? igraNaziv(r.igra, r.igra_naziv) : kartaNaziv(r.karta, r.naziv));

/** kalendar u rečenice: uzastopni dani istog izdanja jedan odsječak; naizmjenični dani dvaju izdanja također jedan */
function odsjecci(dani: Dan[]): { od: string; do: string; izd: string[]; n: number }[] {
  const out: { od: string; do: string; izd: string[]; n: number }[] = [];
  const naizmjence = (i: number) => dani.length > i + 2 && dani[i].izdanje !== dani[i + 1].izdanje && dani[i].izdanje === dani[i + 2].izdanje;
  let mix = false;
  dani.forEach((d, i) => {
    const z = out.at(-1);
    const slijedi = !!z && plus(z.do, 1) === d.datum;
    if (z && slijedi && (mix ? z.izd.includes(d.izdanje) && dani[i - 1].izdanje !== d.izdanje : z.izd[0] === d.izdanje && !naizmjence(i))) {
      z.do = d.datum;
      z.n++;
      return;
    }
    mix = naizmjence(i);
    out.push({ od: d.datum, do: d.datum, izd: mix ? [d.izdanje, dani[i + 1].izdanje] : [d.izdanje], n: 1 });
  });
  return out;
}

export default function Pustanje() {
  const [s, setS] = useState<Stanje | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [korak, setKorak] = useKorak(4);
  const [izd, setIzd] = useState<string[]>([]); // redoslijed izbora = redoslijed puštanja
  const [dana, setDana] = useState(20);
  const [nacin, setNacin] = useState<Nacin>("redom");
  const [odRucno, setOdRucno] = useState("");
  const [ispocetka, setIspocetka] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [napredak, setNapredak] = useState<Napredak | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [erg, setErg] = useState<Ishod[] | null>(null);
  const stopp = useRef(false);

  const laden = useCallback(
    () =>
      rpc<Stanje>("admin_kalendar_stanje")
        .then((x) => (setS(x), setFehler(null)))
        .catch((e) => setFehler(aktionFehler(e))),
    [],
  );
  useEffect(() => void laden(), [laden]);
  // izbor se ne pamti: korak 2 i 3 bez njega nemaju što pokazati
  useEffect(() => {
    if ((korak === 2 || korak === 3) && !izd.length) setKorak(1);
  }, [korak, izd.length, setKorak]);

  const kraj = s?.kalendar.at(-1)?.datum ?? null;
  const od = odRucno || (s ? (kraj && kraj >= s.heute ? plus(kraj, 1) : s.heute) : "");
  const ukupno = dana * izd.length;
  const doDana = od && ukupno ? plus(od, ukupno - 1) : od;
  const name = (e: string) => s?.izdanja.find((x) => x.izdanje === e)?.naziv || `ed_${e}`;

  // dani izdanja koji još nisu u kalendaru prije početka (uz „ispočetka“ svi)
  const slobodno = useMemo(() => {
    const m: Record<string, number> = {};
    for (const e of s?.izdanja ?? []) m[e.izdanje] = e.dana - (ispocetka ? 0 : (s?.kalendar ?? []).filter((d) => d.izdanje === e.izdanje && d.datum < od).length);
    return m;
  }, [s, ispocetka, od]);

  if (!s) return fehler ? <p className="a-meldung">{fehler}</p> : <section className="a-karte"><p className="a-leise">{t("allgemein.laedt")}</p></section>;

  const premalo = izd.filter((e) => slobodno[e] < dana);
  const pocetakOk = !!od && od >= s.heute && dana >= 1 && dana <= 60;
  const izborOk = izd.length > 0 && !premalo.length && pocetakOk;
  const danaPrije = ispocetka ? 0 : s.kalendar.filter((d) => d.datum < od).length; // rute: n-ti dan kalendara = n-ta ruta plana
  const rupa = !ispocetka && kraj && kraj >= s.heute && od > plus(kraj, 1) ? { od: plus(kraj, 1), do: plus(od, -1) } : null;
  const zamjena = kraj && kraj >= od ? kraj : null;

  const paketa = Math.max(PAKETA, dana);
  // izdanje s dovoljno pitanja, a bez složenih paketa (pitanja = dana po najslabijem području, samo dok paketa nema)
  const bezPaketa = (r: Red, e: string) => !r.izdanja[e] && (r.pitanja[e] ?? 0) >= paketa;
  const redovi = s.redovi.map((r) => ({
    r,
    name: redName(r),
    nema: izd.filter((e) => !r.izdanja[e]),
    paketi: izd.filter((e) => bezPaketa(r, e)),
    ceka: izd.reduce((n, e) => n + (r.izdanja[e]?.ceka ?? 0), 0),
    rutaFali: Math.max(0, danaPrije + ukupno - r.rute),
    zaklj: r.zakljucani.filter((d) => d >= od && d <= doDana),
  }));
  const rang = (x: (typeof redovi)[number]) => (!x.r.dopuna ? 8 : 0) + (x.ceka ? 4 : 0) + (x.nema.length || x.rutaFali ? 2 : 0) + (x.zaklj.length ? 1 : 0);
  const poredani = [...redovi].sort((a, b) => rang(b) - rang(a) || a.name.localeCompare(b.name));
  const bezDopune = redovi.filter((x) => !x.r.dopuna && izd.some((e) => x.r.izdanja[e]));
  // KO: ista pitanja za sve KO igre – razina samo jednom
  const zaOdobriti = [...new Map(redovi.map((x) => [x.r.razina, x])).values()].flatMap((x) =>
    izd.flatMap((e) => (x.r.izdanja[e]?.izvori ?? []).filter((q) => q.ceka > 0).map((q) => ({ x, e, q: q.quelle, n: q.ceka }))),
  );
  const cekaN = zaOdobriti.reduce((n, z) => n + z.n, 0);
  const zaPakete = [...new Map(redovi.map((x) => [x.r.razina, x])).values()].flatMap((x) => x.paketi.map((e) => ({ x, e }))); // KO jednom
  const nemaN = redovi.filter((x) => x.nema.length > x.paketi.length).length;
  const ruteN = redovi.filter((x) => x.rutaFali > 0).length;
  const zakljN = redovi.filter((x) => x.zaklj.length).length;
  // korak 4: neuključena igra s barem jednim danom kalendara
  const iskljucene = s.redovi.filter((r) => r.igra && !r.aktiv && r.karta_ok && r.slozeno > 0);

  const halt = () => {
    if (stopp.current) throw new Error("__stopp");
  };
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
      await laden();
    }
  }

  async function paketiSlozi() {
    if (!(await frage(t("admin.kal_paketi_frage", { n: fmtZahl(zaPakete.length), dana: fmtZahl(paketa) }), t("admin.kal_paketi_knopf", { n: fmtZahl(zaPakete.length) })))) return;
    await radnja(async () => {
      const greske: string[] = [];
      for (const [i, z] of zaPakete.entries()) {
        halt();
        const tko = `${z.x.name}, ${name(z.e)}`;
        setNapredak({ text: tko, anteil: i / zaPakete.length });
        try {
          const r = await rpc<{ stanje: string }>("admin_plan_slozi", { p_razina: z.x.r.razina, p_izdanje: z.e, p_dana: paketa, p_iznova: false });
          if (r.stanje === "premalo") greske.push(`${tko}: ${t("admin.pp_nema")}`);
        } catch (e) {
          greske.push(`${tko}: ${aktionFehler(e)}`); // jedna liga ne zaustavlja ostale
        }
      }
      if (greske.length) throw new Error(greske.join(" | "));
      return t("admin.kal_paketi_ok", { n: fmtZahl(zaPakete.length) });
    });
  }

  async function dopunaPotvrdi() {
    if (!(await frage(t("admin.kal_dopuna_frage", { liste: bezDopune.map((x) => x.name).join(", ") }), t("admin.kal_dopuna_knopf", { n: fmtZahl(bezDopune.length) })))) return;
    await radnja(async () => {
      for (const [i, x] of bezDopune.entries()) {
        halt();
        setNapredak({ text: x.name, anteil: i / bezDopune.length });
        await rpc("admin_ir_dopuna_setzen", { p_sifra: x.r.karta, p_gotovo: true });
      }
      return t("admin.kal_dopuna_ok", { n: fmtZahl(bezDopune.length) });
    });
  }

  async function odobri() {
    if (!(await frage(t("admin.kal_odobri_frage", { n: fmtZahl(cekaN), izd: izd.map(name).join(", ") }), t("admin.kal_odobri_knopf", { n: fmtZahl(cekaN) })))) return;
    await radnja(async () => {
      // IR liga bez potvrđene dopune se preskače (baza je ne odobrava)
      const lista = zaOdobriti.filter((z) => z.x.r.dopuna);
      let n = 0;
      for (const [i, z] of lista.entries()) {
        halt();
        setNapredak({ text: `${z.x.name}: ${z.q}, ${name(z.e)}`, anteil: i / lista.length });
        n += await rpc<number>("admin_liga_odobri", { p_vrsta: vrstaOd(z.x.r), p_liga: z.x.r.karta, p_quelle: z.q, p_izdanje: z.e, p_freigabe: true });
      }
      return t("admin.kal_odobri_ok", { n: fmtZahl(n) });
    });
  }

  function ishodText(e: Record<string, number>): { text: string; fehler: boolean } {
    const ok = (e.neu ?? 0) + (e.ersetzt ?? 0) + (e.vorhanden ?? 0);
    const teile = [t("admin.kal_erg_ok", { n: fmtZahl(ok) })];
    if (e.gesperrt) teile.push(t("admin.kal_erg_zaklj", { n: fmtZahl(e.gesperrt) }));
    if (e.kein_paket) teile.push(t("admin.kal_erg_paket", { n: fmtZahl(e.kein_paket) }));
    if (e.keine_ruta) teile.push(t("admin.kal_erg_ruta", { n: fmtZahl(e.keine_ruta) }));
    return { text: teile.join(", "), fehler: !!(e.gesperrt || e.kein_paket || e.keine_ruta) };
  }

  async function slozi() {
    if (!(await frage(t(ispocetka ? "admin.kal_frage_ispocetka" : "admin.kal_frage", { od: datum(od), do: datum(doDana) }), t("admin.kal_knopf", { n: fmtZahl(ukupno) })))) return;
    setErg(null);
    setOdRucno(od); // novi kalendar bi inače pomaknuo početak – ponovno pokretanje mora ići na iste dane
    const out: Ishod[] = [];
    await radnja(async () => {
      await rpc("admin_kalendar_zadaj", { p_od: od, p_izdanja: izd, p_dana: dana, p_nacin: nacin, p_ispocetka: ispocetka });
      const lista = [...redovi].sort((a, b) => a.r.razina.localeCompare(b.r.razina));
      try {
        for (const [i, x] of lista.entries()) {
          halt();
          if (x.nema.length === izd.length) {
            out.push({ karta: x.r.karta, name: x.name, text: t("admin.kal_nema_izd", { liste: x.nema.map(name).join(", ") }), fehler: true });
            continue;
          }
          const summe: Record<string, number> = {};
          try {
            const igra = await rpc<string>("admin_kalendar_igra", { p_razina: x.r.razina, p_karta: x.r.karta, p_izdanja: izd });
            for (let n = 0; n < ukupno; n += DIO) {
              halt();
              setNapredak({ text: t("admin.kal_laeuft", { name: x.name, i: fmtZahl(i + 1), n: fmtZahl(lista.length) }), anteil: (i + n / ukupno) / lista.length });
              const r = await rpc<Record<string, number>>("admin_kalendar_dani", { p_igra: igra, p_ab: plus(od, n), p_tage: Math.min(DIO, ukupno - n), p_ocisti: n === 0 });
              for (const [k, v] of Object.entries(r ?? {})) summe[k] = (summe[k] ?? 0) + v;
            }
            out.push({ karta: x.r.karta, name: x.name, ...ishodText(summe) });
          } catch (e) {
            if (stopp.current) throw e;
            out.push({ karta: x.r.karta, name: x.name, text: aktionFehler(e), fehler: true }); // jedna liga ne zaustavlja ostale
          }
        }
      } finally {
        setErg(out);
      }
      return null;
    });
  }

  async function ukljuci() {
    if (!(await frage(t("admin.kal_ukljuci_frage", { n: fmtZahl(iskljucene.length) }), t("admin.kal_ukljuci_knopf", { n: fmtZahl(iskljucene.length) })))) return;
    await radnja(async () => {
      for (const [i, r] of iskljucene.entries()) {
        halt();
        setNapredak({ text: redName(r), anteil: i / iskljucene.length });
        await rpc("admin_igra_speichern", { p_igra: r.igra, p: { aktiv: true } });
      }
      return t("admin.kal_ukljuci_ok", { n: fmtZahl(iskljucene.length) });
    });
  }

  const buduci = s.kalendar.filter((d) => d.datum >= s.heute);
  const greske = (erg ?? []).filter((x) => x.fehler);

  return (
    <Carobnjak
      titel={t("admin.kal_titel")}
      koraci={[{ naslov: t("admin.kal_s_izbor") }, { naslov: t("admin.kal_s_provjera") }, { naslov: t("admin.kal_s_slozi") }, { naslov: t("admin.kal_s_ukljuci") }]}
      korak={korak}
      setKorak={(k) => (setMeldung(null), setKorak(k))}
      slobodno
      laeuft={laeuft}
      napredak={napredak}
      onStopp={() => (stopp.current = true)}
      izbor={korak > 1 && korak < 4 && izd.length ? t("admin.kal_izbor", { izd: izd.map(name).join(izd.length > 1 && nacin === "izmjenicno" ? " / " : ", "), od: datum(od), do: datum(doDana), n: fmtZahl(ukupno) }) : undefined}
      dalje={korak === 1 ? { ok: izborOk } : { ok: true }}
    >
      {korak === 1 && (
        <>
          <div className="a-hinweisbox">
            <b>{t("admin.kal_sada")}</b>
            {buduci.length ? (
              odsjecci(buduci).map((o) => (
                <span key={o.od}>
                  {datum(o.od)} – {datum(o.do)}: {o.izd.map(name).join(" / ")} ({tn("admin.app_bs_tage", o.n)})
                </span>
              ))
            ) : (
              <span>{t("admin.kal_prazan")}</span>
            )}
          </div>

          <div className="a-stapel">
            <div className="a-werkzeuge">
              <b>{t("admin.kal_izdanja")}</b>
              <Tipp text={t("admin.kal_izdanja_tipp")} label={t("tipp.was_ist", { name: t("admin.kal_izdanja") })} />
            </div>
            {s.izdanja.map((e) => {
              const n = izd.indexOf(e.izdanje);
              return (
                <label key={e.izdanje} className="a-zeile">
                  <input type="checkbox" checked={n >= 0} onChange={() => setIzd(n >= 0 ? izd.filter((x) => x !== e.izdanje) : [...izd, e.izdanje])} />
                  <span>
                    {izd.length > 1 && n >= 0 ? `${n + 1}. ` : ""}
                    <b>{name(e.izdanje)}</b>{" "}
                    <span className={e.liga < s.redovi.length ? "a-klein a-warn" : "a-klein a-leise"}>{t("admin.kal_izd_liga", { n: fmtZahl(e.liga), von: fmtZahl(s.redovi.length) })}</span>{" "}
                    <span className="a-klein a-leise">{t("admin.kal_izd_slobodno", { n: fmtZahl(slobodno[e.izdanje]) })}</span>
                  </span>
                </label>
              );
            })}
          </div>

          {izd.length > 1 && (
            <div className="a-zeile" style={{ flexWrap: "wrap" }}>
              {(["redom", "izmjenicno"] as const).map((x) => (
                <label key={x} className="a-zeile">
                  <input type="radio" name="kal-nacin" checked={nacin === x} onChange={() => setNacin(x)} />
                  <span>{t(x === "redom" ? "admin.kal_redom" : "admin.kal_izmjenicno", { a: name(izd[0]), b: name(izd[1]) })}</span>
                </label>
              ))}
            </div>
          )}

          <div className="a-filter">
            <label>
              <span>{t("admin.kal_od")}</span>
              <input type="date" value={od} min={s.heute} onChange={(e) => setOdRucno(e.target.value)} />
            </label>
            <label>
              <span>{t("admin.kal_dana")}</span>
              <input type="number" min={1} max={60} value={dana} onChange={(e) => setDana(Math.max(1, Math.min(60, Number(e.target.value) || 1)))} />
            </label>
          </div>
          {s.kalendar.length > 0 && (
            <div className="a-zeile">
              <label className="a-zeile">
                <input type="checkbox" checked={ispocetka} onChange={(e) => setIspocetka(e.target.checked)} />
                <span>{t("admin.kal_ispocetka")}</span>
              </label>
              <Tipp text={t("admin.kal_ispocetka_tipp")} label={t("tipp.was_ist", { name: t("admin.kal_ispocetka") })} />
            </div>
          )}

          {izd.length > 0 && pocetakOk && !premalo.length && <p className="a-hinweisbox gruen">{t("admin.kal_pregled", { od: datum(od), do: datum(doDana), n: fmtZahl(ukupno) })}</p>}
          {premalo.map((e) => (
            <p key={e} className="a-meldung">{t("admin.kal_premalo", { izd: name(e), n: fmtZahl(Math.max(0, slobodno[e])), treba: fmtZahl(dana) })}</p>
          ))}
          {zamjena && <p className="a-hinweisbox">{t("admin.kal_zamjena", { od: datum(od), do: datum(zamjena) })}</p>}
          {rupa && <p className="a-meldung">{t("admin.kal_rupa", { od: datum(rupa.od), do: datum(rupa.do) })}</p>}
        </>
      )}

      {korak === 2 && (
        <>
          {!nemaN && !zaPakete.length && !cekaN && !bezDopune.length && !ruteN && !zakljN && <p className="a-hinweisbox gruen">{t("admin.kal_sve_spremno")}</p>}
          {zaPakete.length > 0 && (
            <div className="a-zeile" style={{ flexWrap: "wrap" }}>
              <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => void paketiSlozi()}>
                {t("admin.kal_paketi_knopf", { n: fmtZahl(zaPakete.length) })}
              </button>
              <span className="a-leise a-klein">{t("admin.kal_paketi_h")}</span>
            </div>
          )}
          {bezDopune.length > 0 && (
            <div className="a-zeile" style={{ flexWrap: "wrap" }}>
              <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => void dopunaPotvrdi()}>
                {t("admin.kal_dopuna_knopf", { n: fmtZahl(bezDopune.length) })}
              </button>
              <span className="a-leise a-klein">{t("admin.kal_dopuna_h")}</span>
            </div>
          )}
          {cekaN > 0 && (
            <div className="a-zeile" style={{ flexWrap: "wrap" }}>
              <button type="button" className="a-knopf haupt" disabled={laeuft || !zaOdobriti.some((z) => z.x.r.dopuna)} onClick={() => void odobri()}>
                {t("admin.kal_odobri_knopf", { n: fmtZahl(cekaN) })}
              </button>
              <span className="a-leise a-klein">{t("admin.kal_odobri_h")}</span>
            </div>
          )}
          {nemaN > 0 && <p className="a-meldung">{t("admin.kal_nema_h", { n: fmtZahl(nemaN) })}</p>}
          {ruteN > 0 && (
            <p className="a-meldung">
              {t("admin.kal_rute_h", { n: fmtZahl(ruteN) })} <Link href="/inhalte/pakete/">{t("admin.pkt_tab")}</Link>
            </p>
          )}
          {zakljN > 0 && (
            <p className="a-meldung">
              {t("admin.kal_zaklj_h", { n: fmtZahl(zakljN) })} <Link href="/betrieb/testdaten/">{t("admin.app_testdaten")}</Link>
            </p>
          )}
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <thead>
                <tr>
                  <th>{t("admin.kal_t_liga")}</th>
                  {izd.map((e) => (
                    <th key={e}>{name(e)}</th>
                  ))}
                  <th>{t("admin.kal_t_ceka")}</th>
                  <th>{t("admin.pp_rute")}</th>
                  <th>{t("admin.kal_t_zaklj")}</th>
                </tr>
              </thead>
              <tbody>
                {poredani.map((x) => (
                  <tr key={`${x.r.razina}|${x.r.karta}`}>
                    <td>
                      {x.name} <span className="a-leise a-klein a-nw">{x.r.karta}{x.r.igra ? "" : `, ${t("admin.pp_bez_igre")}`}</span>
                    </td>
                    {izd.map((e) => (
                      <td key={e} className={x.r.izdanja[e] ? undefined : "a-warn"}>{x.r.izdanja[e] ? tn("admin.app_bs_tage", Math.min(dana, x.r.izdanja[e].dana)) : bezPaketa(x.r, e) ? t("admin.kal_bez_paketa") : x.r.pitanja[e] ? t("admin.kal_pitanja_za", { n: fmtZahl(x.r.pitanja[e]) }) : t("admin.pp_nema")}</td>
                    ))}
                    <td className={x.ceka || !x.r.dopuna ? "a-warn" : undefined}>
                      {[x.ceka ? t("admin.kal_ceka", { n: fmtZahl(x.ceka) }) : "", x.r.dopuna ? "" : t("admin.kal_ceka_dopuna")].filter(Boolean).join(", ") || "✅"}
                    </td>
                    <td className={x.rutaFali ? "a-warn" : undefined}>{x.rutaFali ? t("admin.pp_fali", { n: fmtZahl(x.rutaFali) }) : "✅"}</td>
                    <td className={x.zaklj.length ? "a-warn" : undefined}>{x.zaklj.length ? `${fmtZahl(x.zaklj.length)} (${datum(x.zaklj[0])} – ${datum(x.zaklj[x.zaklj.length - 1])})` : "–"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      )}

      {korak === 3 && (
        <>
          <p>{t("admin.kal_slozi_h")}</p>
          {zaPakete.length > 0 && <p className="a-meldung">{t("admin.kal_paketi_fali", { n: fmtZahl(zaPakete.length) })}</p>}
          <div className="a-zeile">
            <button type="button" className="a-knopf haupt" disabled={laeuft || !izborOk} onClick={() => void slozi()}>
              {t("admin.kal_knopf", { n: fmtZahl(ukupno) })}
            </button>
          </div>
          {erg && <p className={greske.length ? "a-meldung" : "a-hinweisbox gruen"}>{t("admin.kal_erg", { ok: fmtZahl(erg.length - greske.length), von: fmtZahl(redovi.length), n: fmtZahl(greske.length) })}</p>}
          {greske.map((x) => (
            <p key={`${x.karta}|${x.name}`} className="a-hinweisbox">
              <span>
                <b>{x.name}</b> <span className="a-leise a-klein">{x.karta}</span>: {x.text}
              </span>
            </p>
          ))}
        </>
      )}

      {korak === 4 && (
        <>
          <p>{t("admin.kal_ukljuci_h")}</p>
          {iskljucene.length ? (
            <>
              <p className="a-hinweisbox">{iskljucene.map((r) => `${redName(r)} (${tn("admin.app_bs_tage", r.slozeno)})`).join(", ")}</p>
              <div className="a-zeile">
                <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => void ukljuci()}>
                  {t("admin.kal_ukljuci_knopf", { n: fmtZahl(iskljucene.length) })}
                </button>
              </div>
            </>
          ) : (
            <p className="a-hinweisbox gruen">{t("admin.kal_ukljuci_nema")}</p>
          )}
        </>
      )}

      {(meldung ?? (fehler && { text: fehler, fehler: true })) && <p className={(meldung?.fehler ?? true) ? "a-meldung" : "a-hinweisbox gruen"}>{meldung?.text ?? fehler}</p>}
    </Carobnjak>
  );
}
