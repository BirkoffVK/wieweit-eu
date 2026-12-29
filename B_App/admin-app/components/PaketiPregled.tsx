"use client";
// Sprint 108-03 (Kresimir 27. 12. 2026): Sadržaj › Paketi – zbirni pregled umjesto popisa paketa. Pojedini paket i njegova pitanja nisu bitni;
// bitno je koliko dana svaka igra može složiti bez ponavljanja i koliko dana zato sigurno mogu izaći SVE igre (= najslabija igra).
// Red = karta (KO, IR regija, zemlja), ne igra po jeziku: šifre pitanja su iste na svim jezicima. Gore kvačice za izdanja, u retku za kartu.
// Podaci: admin_paketi_pregled (jedan upit). „Složi“: admin_plan_slozi kartu po kartu (točno `cilj` dana po izdanju, bez datuma, bez ponavljanja);
// izdanje koje u nekoj karti nema `cilj` dana se preskače. Datum paket dobiva tek u rasporedu.
// 108-05 (Kresimir 27. 12. 2026): stupac Rute u istoj tablici. Dan igre treba paket i rutu, pa je „sigurno dana“ manji od ta dva broja.
// Rute su numerirane po planu (karta, ili zemlja na karti IR lige), bez datuma: admin_rute_pregled. „Složi rute“ dopunjava svaki plan do
// 28. 12. 2026 (Krešimir): KO ima četiri karte (Europa, S. i J. Amerika, Oceanija) – red po karti; pitanja su im ista, rute svaka svoje.
// cilj × broj označenih izdanja (Edge fahrt „rute_niz“); postojeće rute ostaju. Karta bez mreže kolodvora ne može dobiti rute.
import { useCallback, useEffect, useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { igraNaziv, kartaIgre, kartaNaziv } from "@/lib/igre";
import { frage } from "./Dialog";
import { aktionFehler } from "./Protokoll";
import { rtFehler, rutenNizSlozen } from "./Rute";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa, tn } from "@web/lib/texte";

type Izdanje = { izdanje: string; naziv: string | null; status: string };
type Stanje = { pitanja: number; dana: number; slabo: string | null; fali: number; podrucja: Record<string, number>; izvora: number; nepotpuno: number; slozeno: number; iskoristeno: number };
type Red = { razina: string; naziv: string | null; igre: { kod: string; naziv: string; aktiv: boolean }[]; izdanja: Record<string, Stanje> };
type Pregled = { cilj: number; izdanja: Izdanje[]; redovi: Red[] };
type RutePlan = { plan: string; mapa: string; rute: number; slobodno: number; mreza: boolean; igra: boolean };
type Ishod = { stanje: "slozeno" | "postoji" | "premalo"; slozeno: number };
type Meldung = { text: string; fehler?: boolean };

const SPEICHER = "wieweit-admin:paketi-izbor"; // pamti se što je ISKLJUČENO – novo izdanje ili nova karta su odmah uključeni
type Izbor = { izd: string[]; red: string[] };
function izborLaden(): Izbor {
  try {
    const x = JSON.parse(localStorage.getItem(SPEICHER) ?? "{}") as Partial<Izbor>;
    return { izd: Array.isArray(x.izd) ? x.izd : [], red: Array.isArray(x.red) ? x.red : [] };
  } catch {
    return { izd: [], red: [] };
  }
}

const vrsta = (razina: string) => (razina === "ko" ? 0 : razina.startsWith("ir:") ? 1 : 2);
const kartaKod = (razina: string) => razina.split(":")[1] ?? "KO";
// pojedinačno po razini: KO redovi dijele isti plan pakete, pa se broji i slaže jednom
const poRazini = <T extends { r: Red }>(liste: T[]): T[] => [...new Map(liste.map((x) => [x.r.razina, x])).values()];
const izdanjeName = (e: Izdanje) => e.naziv || `ed_${e.izdanje}`;
const bereichName = (b: string) => (textDa(`duell.bereich_${b}`) ? t(`duell.bereich_${b}` as Parameters<typeof t>[0]) : b);
function redName(r: Red): string {
  if (r.igre.length) return igraNaziv(r.igre[0].kod, r.igre[0].naziv);
  if (r.razina === "ko") return t("admin.pp_ko");
  return kartaNaziv(kartaKod(r.razina), r.naziv);
}

/** samo = razina izabrane igre (ko | ir:<KARTA> | nac:<KARTA>): pregled samo te karte */
export default function PaketiPregled({ samo }: { samo?: string }) {
  const [p, setP] = useState<Pregled | null>(null);
  const [rp, setRp] = useState<RutePlan[]>([]);
  const [bez, setBez] = useState<Izbor>({ izd: [], red: [] });
  const [laeuft, setLaeuft] = useState<string | null>(null);
  const [meldung, setMeldung] = useState<Meldung | null>(null);

  const laden = useCallback(
    () =>
      Promise.all([rpc<Pregled>("admin_paketi_pregled"), rpc<RutePlan[]>("admin_rute_pregled")])
        .then(([a, b]) => (setP(a), setRp(b ?? [])))
        .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true })),
    [],
  );
  useEffect(() => {
    setBez(izborLaden());
    void laden();
  }, [laden]);
  function bezSetzen(neu: Izbor) {
    setBez(neu);
    try {
      localStorage.setItem(SPEICHER, JSON.stringify(neu));
    } catch {}
  }
  const umschalten = (liste: string[], x: string) => (liste.includes(x) ? liste.filter((y) => y !== x) : [...liste, x]);

  const izd = useMemo(() => (p?.izdanja ?? []).filter((e) => !bez.izd.includes(e.izdanje)), [p, bez.izd]);
  const redovi = useMemo(() => {
    const alle = (p?.redovi ?? []).filter((r) => !samo || r.razina === samo);
    return alle
      .flatMap((r): { r: Red; karta: string }[] => {
        // KO: red po karti KO igre, ostalo jedan red po karti (zemlji) razine
        const ko = r.razina === "ko" ? rp.filter((x) => x.plan.startsWith("KO-") && x.igra) : [];
        return ko.length ? ko.map((x) => ({ r: { ...r, igre: r.igre.filter((i) => kartaIgre(i.kod) === x.plan) }, karta: x.plan })) : [{ r, karta: kartaKod(r.razina) }];
      })
      .map(({ r, karta }) => {
        const planovi = rp.filter((x) => x.plan === karta); // bez karte nema ni ruta
        const kljuc = r.razina === "ko" ? karta : r.razina;
        const pitanja = izd.reduce((s, e) => s + (r.izdanja[e.izdanje]?.dana ?? 0), 0);
        const rute = planovi.length ? Math.min(...planovi.map((x) => x.rute)) : null;
        return {
          r,
          karta,
          kljuc,
          name: redName(r),
          an: !bez.red.includes(kljuc),
          planovi,
          rute,
          dana: Math.min(pitanja, rute ?? 0), // dan igre treba paket i rutu
          slozeno: izd.reduce((s, e) => s + (r.izdanja[e.izdanje]?.slozeno ?? 0), 0),
        };
      })
      .sort((a, b) => a.dana - b.dana || vrsta(a.r.razina) - vrsta(b.r.razina) || a.name.localeCompare(b.name));
  }, [p, rp, samo, bez.red, izd]);

  if (!p) return meldung ? <p className="a-meldung">{meldung.text}</p> : <section className="a-karte"><p className="a-leise">{t("allgemein.laedt")}</p></section>;

  const cilj = p.cilj;
  const ciljRuta = cilj * izd.length; // ruta po planu koliko označena izdanja daju dana
  const ukljuceni = redovi.filter((x) => x.an);
  const sigurno = ukljuceni.length && izd.length ? Math.min(...ukljuceni.map((x) => x.dana)) : 0;
  const slozenoSvi = ukljuceni.length && izd.length ? Math.min(...ukljuceni.map((x) => x.slozeno)) : 0;
  const koci = ukljuceni.filter((x) => x.dana === sigurno);
  const sveAn = redovi.length > 0 && redovi.every((x) => x.an);

  // što gumb može složiti: uključena karta × uključeno izdanje s barem `cilj` dana
  const posao = (iznova: boolean) =>
    poRazini(ukljuceni).flatMap((x) =>
      izd
        .filter((e) => {
          const s = x.r.izdanja[e.izdanje];
          return !!s && s.dana >= cilj && (iznova ? s.slozeno > 0 && !s.iskoristeno : s.slozeno === 0);
        })
        .map((e) => ({ razina: x.r.razina, name: x.name, izdanje: e.izdanje })),
    );
  const premalo = poRazini(ukljuceni).reduce((n, x) => n + izd.filter((e) => (x.r.izdanja[e.izdanje]?.dana ?? 0) < cilj).length, 0);
  const novi = posao(false);
  const stari = posao(true);

  async function slozi(iznova: boolean) {
    const liste = posao(iznova);
    if (!liste.length) return;
    if (iznova && !(await frage(t("admin.pp_iznova_frage", { n: fmtZahl(liste.length) }), t("admin.pp_iznova")))) return;
    setMeldung(null);
    let ok = 0;
    let postoji = 0;
    let malo = 0;
    try {
      for (const [i, x] of liste.entries()) {
        setLaeuft(t("admin.pp_laeuft", { i: fmtZahl(i + 1), n: fmtZahl(liste.length), was: `${x.name}, ed_${x.izdanje}` }));
        const r = await rpc<Ishod>("admin_plan_slozi", { p_razina: x.razina, p_izdanje: x.izdanje, p_dana: cilj, p_iznova: iznova });
        if (r?.stanje === "slozeno") ok++;
        else if (r?.stanje === "postoji") postoji++;
        else malo++;
      }
      setMeldung({ text: t("admin.pp_erg", { ok: fmtZahl(ok), postoji: fmtZahl(postoji), premalo: fmtZahl(malo + premalo), n: fmtZahl(cilj) }) });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(null);
      await laden();
    }
  }

  // rute koje gumb može složiti: plan uključene karte s mrežom, a s manje ruta od cilja
  const ruteZaSloziti = [
    ...new Map(
      ukljuceni.flatMap((x) => x.planovi.filter((pl) => pl.mreza && pl.rute < ciljRuta).map((pl) => [pl.plan, { plan: pl.plan, name: x.name, ima: pl.rute, fali: ciljRuta - pl.rute }] as const)),
    ).values(),
  ];
  const ruteFali = ruteZaSloziti.reduce((n, x) => n + x.fali, 0);
  const bezMreze = ukljuceni.filter((x) => !x.planovi.length || x.planovi.some((pl) => !pl.mreza)).length;

  async function sloziRute() {
    if (!ruteZaSloziti.length) return;
    setMeldung(null);
    let neu = 0;
    let karata = 0;
    const greske: string[] = [];
    try {
      for (const [i, x] of ruteZaSloziti.entries()) {
        const stand = (a: number) =>
          setLaeuft(t("admin.pp_rute_laeuft", { i: fmtZahl(i + 1), n: fmtZahl(ruteZaSloziti.length), was: x.name, a: fmtZahl(x.ima + a), b: fmtZahl(ciljRuta) }));
        stand(0);
        try {
          const n = await rutenNizSlozen(x.plan, x.fali, stand);
          neu += n;
          if (n) karata++;
          if (n < x.fali) greske.push(x.name);
        } catch (e) {
          greske.push(`${x.name} (${rtFehler(e)})`); // jedna karta ne zaustavlja ostale
        }
      }
      const text = t("admin.pp_rute_erg", { n: fmtZahl(neu), karata: fmtZahl(karata) }) + (greske.length ? t("admin.pp_rute_erg_fehler", { liste: greske.join("; ") }) : "");
      setMeldung({ text, fehler: greske.length > 0 });
    } finally {
      setLaeuft(null);
      await laden();
    }
  }

  // rute retka: nema karte, karta nema mrežu ili fali do cilja
  function ruteText(x: (typeof redovi)[number]): string {
    if (!x.planovi.length) return t("admin.pp_rute_nema_karte");
    if (x.planovi.some((pl) => !pl.mreza)) return t("admin.pp_rute_nema_mreze");
    return (x.rute ?? 0) < ciljRuta ? t("admin.pp_rute_fali", { n: fmtZahl(ciljRuta - (x.rute ?? 0)) }) : "";
  }

  // što koči kartu u izdanjima ispod cilja: najslabija područja i koliko pitanja fali
  function kociText(r: Red): string {
    return izd
      .map((e) => {
        const s = r.izdanja[e.izdanje];
        if (!s) return `${izdanjeName(e)}: ${t("admin.pp_nema")}`;
        const teile: string[] = [];
        if (s.dana < cilj) {
          const slabo = Object.entries(s.podrucja)
            .filter(([, n]) => n < cilj)
            .sort((a, b) => a[1] - b[1]);
          teile.push(
            `${slabo
              .slice(0, 3)
              .map(([b, n]) => `${bereichName(b)} ${fmtZahl(n)}`)
              .join(", ")}${slabo.length > 3 ? " …" : ""} (${t("admin.pp_fali", { n: fmtZahl(s.fali) })})`,
          );
        }
        if (s.nepotpuno > 0) teile.push(t("admin.pp_nepotpuno", { n: fmtZahl(s.nepotpuno), alle: fmtZahl(s.izvora) }));
        return teile.length ? `${izdanjeName(e)}: ${teile.join("; ")}` : "";
      })
      .filter(Boolean)
      .join(" | ");
  }

  return (
    <section className="a-karte a-stapel">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.pp_titel")}</h2>
        <Tipp text={t("admin.pp_tipp", { n: fmtZahl(cilj) })} label={t("tipp.was_ist", { name: t("admin.pp_titel") })} />
      </div>

      {/* izdanja koja ulaze u račun i u slaganje */}
      <div className="a-zeile" style={{ flexWrap: "wrap", gap: "6px 18px" }}>
        <span className="a-leise">{t("admin.pp_izdanja")}</span>
        {p.izdanja.map((e) => (
          <label key={e.izdanje} className="a-zeile">
            <input type="checkbox" checked={!bez.izd.includes(e.izdanje)} disabled={!!laeuft} onChange={() => bezSetzen({ ...bez, izd: umschalten(bez.izd, e.izdanje) })} />
            <span>
              {izdanjeName(e)}
              {e.status !== "aktiv" && <span className="a-leise a-klein"> ({t("admin.pp_u_pripremi")})</span>}
            </span>
          </label>
        ))}
      </div>

      <div className="a-kacheln a-kacheln-2">
        <div className="a-kachel">
          <span className="a-leise">{t(samo ? "admin.pp_sigurno_igra" : "admin.pp_sigurno")}</span>
          <b className={sigurno < ciljRuta ? "a-warn" : undefined}>{tn("admin.app_bs_tage", sigurno)}</b>
          <span className="a-leise">
            {!samo && koci.length > 0 &&
              t("admin.pp_koci_wer", {
                liste: koci
                  .slice(0, 3)
                  .map((x) => x.name)
                  .join(", "),
                mehr: koci.length > 3 ? t("admin.pp_i_jos", { n: fmtZahl(koci.length - 3) }) : "",
              })}
          </span>
        </div>
        <div className="a-kachel">
          <span className="a-leise">{t("admin.pp_slozeno")}</span>
          <b>{tn("admin.app_bs_tage", slozenoSvi)}</b>
          <span className="a-leise">{t("admin.pp_slozeno_u")}</span>
        </div>
      </div>

      <div className="a-zeile" style={{ flexWrap: "wrap" }}>
        <button type="button" className="a-knopf haupt" disabled={!!laeuft || !novi.length} onClick={() => void slozi(false)}>
          {t("admin.pp_knopf", { n: fmtZahl(cilj) })}
        </button>
        <button type="button" className="a-knopf" disabled={!!laeuft || !stari.length} onClick={() => void slozi(true)}>
          {t("admin.pp_iznova")}
        </button>
        <span className="a-leise a-klein">{t("admin.pp_knopf_u", { neu: fmtZahl(novi.length), premalo: fmtZahl(premalo) })}</span>
      </div>
      <p className="a-leise a-klein">{t("admin.pp_info", { n: fmtZahl(cilj) })}</p>
      <div className="a-zeile" style={{ flexWrap: "wrap" }}>
        <button type="button" className="a-knopf haupt" disabled={!!laeuft || !ruteZaSloziti.length} onClick={() => void sloziRute()}>
          {t("admin.pp_rute_knopf", { n: fmtZahl(ciljRuta) })}
        </button>
        <span className="a-leise a-klein">{t("admin.pp_rute_knopf_u", { ruta: fmtZahl(ruteFali), karata: fmtZahl(ruteZaSloziti.length), bez: fmtZahl(bezMreze) })}</span>
      </div>
      <p className="a-leise a-klein">{t("admin.pp_rute_info", { n: fmtZahl(ciljRuta) })}</p>
      {laeuft && <p className="a-hinweisbox">{laeuft}</p>}
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}

      <div className="a-tab-scroll">
        <table className="a-tab">
          <thead>
            <tr>
              <th>
                <input
                  type="checkbox"
                  checked={sveAn}
                  disabled={!!laeuft}
                  aria-label={t("admin.pp_sve")}
                  onChange={() => bezSetzen({ ...bez, red: sveAn ? [...new Set([...bez.red, ...redovi.map((x) => x.kljuc)])] : bez.red.filter((x) => !redovi.some((y) => y.kljuc === x)) })}
                />
              </th>
              <th style={{ textAlign: "left" }}>{t("admin.pp_karta")}</th>
              {izd.map((e) => (
                <th key={e.izdanje}>{izdanjeName(e)}</th>
              ))}
              <th>{t("admin.pp_rute")}</th>
              <th>{t("admin.pp_sigurno_kurz")}</th>
              <th style={{ textAlign: "left" }}>{t("admin.pp_koci")}</th>
            </tr>
          </thead>
          <tbody>
            {redovi.map((x) => {
              const { r, name, an, dana, rute, karta, kljuc } = x;
              const rt = ruteText(x);
              const kt = kociText(r);
              return (
              <tr key={kljuc} className={an ? undefined : "a-leise"}>
                <td>
                  <input type="checkbox" checked={an} disabled={!!laeuft} aria-label={t("admin.pp_ukljuceno", { name })} onChange={() => bezSetzen({ ...bez, red: umschalten(bez.red, kljuc) })} />
                </td>
                <td style={{ textAlign: "left" }}>
                  {name}{" "}
                  <span className="a-leise a-klein a-nw">
                    {karta}
                    {r.igre.length ? "" : `, ${t("admin.pp_bez_igre")}`}
                  </span>
                </td>
                {izd.map((e) => {
                  const s = r.izdanja[e.izdanje];
                  return (
                    <td key={e.izdanje} className={an && (!s || s.dana < cilj) ? "a-warn a-nw" : "a-nw"}>
                      {s ? fmtZahl(s.dana) : "–"}
                      {!!s?.slozeno && <span className="a-leise a-klein"> ({t("admin.pp_slozeno_kurz", { n: fmtZahl(s.slozeno) })})</span>}
                    </td>
                  );
                })}
                <td className={an && (rute ?? 0) < ciljRuta ? "a-warn a-nw" : "a-nw"}>{rute === null ? "–" : fmtZahl(rute)}</td>
                <td className={an && dana < ciljRuta ? "a-warn" : undefined}>
                  <b>{fmtZahl(dana)}</b>
                </td>
                <td className="a-klein" style={{ textAlign: "left" }}>
                  {[kt, rt].filter(Boolean).join(" | ")}
                </td>
              </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </section>
  );
}
