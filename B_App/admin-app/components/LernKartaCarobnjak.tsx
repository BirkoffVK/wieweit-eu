"use client";
// Sprint 94-03 (Kresimir 16. 12. 2026, A_Doku/AC_Sprint/Sprint-94/94_Sprint_Lernen_karta.md): Lernen › Karta jezika – čarobnjak.
// 1 Generiraj (seed → generator lib/lernKarta.ts u pregledniku, pregled, „Spremi kartu“) · 2 Imena stanica (riječ lekcije; ručno ostaje,
// ↺ vraća generatoru) · 3 Objava (igra vidi samo objavljenu kartu). Podaci: admin_lern_karta(_quelle / _speichern / _objavi), admin_lern_stanica_ime.
import { useCallback, useEffect, useMemo, useState } from "react";
import { rpc } from "@/lib/admin";
import { Carobnjak, useKorak, type KorakStanje } from "./Carobnjak";
import { Gruppe } from "./Gruppe";
import { LernenBrojke } from "./PitanjaBrojke";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { LernKartaSvg, type KartaStanica } from "@web/components/lernen/LernKartaSvg";
import { BROJEVI, ZONEN, linijaBoja, lernKartaGenerieren, type LernKartaDaten, type LernKartaRezultat, type LernKartaUlaz } from "@web/lib/lernKarta";
import { ZAHLEN_STATIONEN } from "@web/lib/zahlen";
import { fmtDatum, fmtZahl, t, type TextKey } from "@web/lib/texte";

type Jezik = { kod: string; naziv: string; karta: boolean; objavljeno: boolean };
type Spremljeno = {
  seed: number;
  daten: LernKartaDaten;
  objavljeno: boolean;
  geaendert: string;
  stanice: Record<string, { x: number; y: number; ime_kod: string | null; rucno: boolean }>;
};
type Ulaz = LernKartaUlaz;

const KORACI: TextKey[] = ["admin.lk_k_generiraj", "admin.lk_k_imena", "admin.lk_k_objava"];
const BROJEVI_IDS = ZAHLEN_STATIONEN.map((s) => s.id);
const linijaVon = (id: string) => (id.startsWith("Z-") ? BROJEVI : id.split("-")[0]);

export default function LernKartaCarobnjak() {
  const [jezici, setJezici] = useState<Jezik[]>([]);
  const [jezik, setJezik] = useState("");
  const [spremljeno, setSpremljeno] = useState<Spremljeno | null | undefined>(undefined);
  const [ulaz, setUlaz] = useState<Ulaz | null>(null);
  const [seed, setSeed] = useState(1);
  const [prijedlog, setPrijedlog] = useState<LernKartaRezultat | null>(null);
  const [korak, setKorak] = useKorak(KORACI.length);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [linijaFilter, setLinijaFilter] = useState("01");
  const [brojevi, setBrojevi] = useState<Record<string, string>>({}); // 94-04: nazivi stanica Brojeva na jeziku karte

  const laden = useCallback(async (j: string) => {
    const r = await rpc<{ jezici: Jezik[]; karta: Spremljeno | null; brojevi: Record<string, string> }>("admin_lern_karta", { p_jezik: j || null });
    setJezici(r.jezici);
    if (j) setBrojevi(r.brojevi ?? {});
    if (!j) return r.jezici;
    setSpremljeno(r.karta);
    if (r.karta) setSeed(r.karta.seed);
    return r.jezici;
  }, []);
  useEffect(() => {
    laden("")
      .then((js) => {
        const q = new URLSearchParams(window.location.search).get("jezik");
        setJezik(js.find((x) => x.kod === q)?.kod ?? js.find((x) => x.kod === "hr")?.kod ?? js[0]?.kod ?? "");
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [laden]);
  useEffect(() => {
    if (!jezik) return;
    setSpremljeno(undefined);
    setPrijedlog(null);
    setUlaz(null);
    const u = new URL(window.location.href);
    u.searchParams.set("jezik", jezik);
    window.history.replaceState(window.history.state, "", u.toString());
    Promise.all([laden(jezik), rpc<Ulaz>("admin_lern_karta_quelle", { p_jezik: jezik }).then(setUlaz)]).catch((e) =>
      setMeldung({ text: aktionFehler(e), fehler: true })
    );
  }, [jezik, laden]);

  async function radnja(f: () => Promise<string | null>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const ok = await f();
      if (ok) setMeldung({ text: ok });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  const generiraj = (s: number) => {
    if (!ulaz) return;
    setSeed(s);
    setPrijedlog(lernKartaGenerieren(ulaz, jezik, s, BROJEVI_IDS));
  };
  const spremi = () =>
    radnja(async () => {
      if (!prijedlog) return null;
      const r = await rpc<{ stanice: number }>("admin_lern_karta_speichern", { p_jezik: jezik, p_seed: seed, p_daten: prijedlog.daten, p_stanice: prijedlog.stanice });
      setPrijedlog(null);
      await laden(jezik);
      return t("admin.lk_spremljeno", { jezik, n: fmtZahl(r.stanice) });
    });
  const brojIme = (stanica: string, ime: string) =>
    radnja(async () => {
      if (!ime.trim() || ime.trim() === brojevi[stanica]) return null;
      await rpc("admin_lern_broj_ime", { p_jezik: jezik, p_stanica: stanica, p_ime: ime.trim() });
      await laden(jezik);
      return null;
    });
  const imeSetzen = (stanica: string, kod: string | null) =>
    radnja(async () => {
      await rpc("admin_lern_stanica_ime", { p_jezik: jezik, p_stanica: stanica, p_kod: kod });
      await laden(jezik);
      return null;
    });
  const objavi = (da: boolean) =>
    radnja(async () => {
      await rpc("admin_lern_karta_objavi", { p_jezik: jezik, p_objavljeno: da });
      await laden(jezik);
      return t(da ? "admin.lk_objavljeno" : "admin.lk_povuceno", { jezik });
    });

  const lema = (kod: string | null | undefined) => (kod ? (ulaz?.rijeci[kod]?.[1] ?? kod) : null);
  // prikaz: neprihvaćeni prijedlog ili spremljena karta
  const prikaz = useMemo(() => {
    const d = prijedlog?.daten ?? spremljeno?.daten;
    const st = prijedlog?.stanice ?? spremljeno?.stanice;
    if (!d || !st) return null;
    const stanice: Record<string, KartaStanica> = Object.fromEntries(
      Object.entries(st).map(([id, s]) => [id, { x: Number(s.x), y: Number(s.y), linie: linijaVon(id), ime: id.startsWith("Z-") ? (brojevi[id] ?? null) : lema(s.ime_kod) }])
    );
    return { daten: d, stanice };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [prijedlog, spremljeno, ulaz, brojevi]);

  const stanja: KorakStanje[] =
    spremljeno === undefined ? [null, null, null] : [spremljeno ? "gotovo" : "nedostaje", spremljeno ? "gotovo" : "nedostaje", spremljeno?.objavljeno ? "gotovo" : "nedostaje"];

  function sadrzaj() {
    if (spremljeno === undefined || !ulaz) return <p className="a-leise">{t("allgemein.laedt")}</p>;
    switch (korak) {
      case 1:
        return (
          <div className="a-stapel">
            <p className="a-leise a-klein">{t("admin.lk_gen_h")}</p>
            <div className="a-werkzeuge">
              <label className="a-filter">
                <span>{t("admin.lk_seed")}</span>
                <input className="a-schmal" type="number" min={1} value={seed} disabled={laeuft} onChange={(e) => setSeed(Math.max(1, Math.floor(Number(e.target.value) || 1)))} />
              </label>
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => generiraj(seed)}>
                {t("admin.lk_generiraj")}
              </button>
              <button type="button" className="a-knopf" disabled={laeuft} onClick={() => generiraj(1 + Math.floor(Math.random() * 99999))}>
                {t("admin.lk_novi_raspored")}
              </button>
              {prijedlog && (
                <button type="button" className="a-knopf haupt" disabled={laeuft} onClick={() => void spremi()}>
                  {t("admin.lk_spremi")}
                </button>
              )}
            </div>
            {prijedlog ? (
              <p className="a-hinweisbox">{t("admin.lk_prijedlog", { seed: fmtZahl(seed) })}</p>
            ) : spremljeno ? (
              <p className="a-leise a-klein">{t("admin.lk_stanje", { seed: fmtZahl(spremljeno.seed), datum: fmtDatum(spremljeno.geaendert, { dateStyle: "short", timeStyle: "short" }) })}</p>
            ) : (
              <p className="a-meldung a-klein">{t("admin.lk_nema")}</p>
            )}
            {prikaz && (
              <div className="a-tab-scroll" style={{ maxHeight: "75vh", overflow: "auto", border: "1px solid var(--linie)", borderRadius: 8 }}>
                <div style={{ width: Math.round(prikaz.daten.w * 0.6) }}>
                  <LernKartaSvg daten={prikaz.daten} stanice={prikaz.stanice} oznaka={t("admin.lk_titel", { jezik })} />
                </div>
              </div>
            )}
          </div>
        );
      case 2: {
        if (!spremljeno) return <p className="a-meldung a-klein">{t("admin.lk_nema")}</p>;
        const linije = [...new Set(ulaz.stanice.map((s) => s.linie))].sort();
        const st = ulaz.stanice.filter((s) => s.linie === linijaFilter);
        return (
          <div className="a-stapel">
            <p className="a-leise a-klein">{t("admin.lk_imena_h")}</p>
            <label className="a-filter">
              <span>{t("admin.lk_linija")}</span>
              <select value={linijaFilter} onChange={(e) => setLinijaFilter(e.target.value)}>
                {linije.map((l) => (
                  <option key={l} value={l}>
                    {l} · {t(`lernen.linie_${l}` as TextKey)}
                  </option>
                ))}
                <option value={BROJEVI}>
                  {BROJEVI} · {t("lernen.linie_zahlen")}
                </option>
              </select>
            </label>
            {/* 94-04: Brojevi – naziv stanice na jeziku karte (tekst; ručno) */}
            {linijaFilter === BROJEVI && (
              <table className="a-tab">
                <tbody>
                  {BROJEVI_IDS.map((id) => (
                    <tr key={id}>
                      <td style={{ textAlign: "left" }}>{id}</td>
                      <td style={{ textAlign: "left" }}>
                        <input
                          key={`${jezik}-${id}-${brojevi[id] ?? ""}`}
                          defaultValue={brojevi[id] ?? ""}
                          disabled={laeuft}
                          onBlur={(e) => void brojIme(id, e.target.value)}
                        />
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
            {ZONEN.map((zona) => {
              const sz = st.filter((s) => s.zone === zona);
              if (!sz.length) return null;
              return (
                <div key={zona}>
                  <p className="a-klein">
                    <b style={{ color: linijaBoja(linijaFilter) }}>●</b> <b>{zona}</b>
                  </p>
                  <table className="a-tab">
                    <tbody>
                      {sz.map((s) => {
                        const sp = spremljeno.stanice[s.id];
                        return (
                          <tr key={s.id}>
                            <td style={{ textAlign: "left" }}>{s.id}</td>
                            <td style={{ textAlign: "left" }}>
                              <select value={sp?.ime_kod ?? ""} disabled={laeuft} onChange={(e) => void imeSetzen(s.id, e.target.value || null)}>
                                {!sp?.ime_kod && <option value="">–</option>}
                                {s.kods.map((k) => (
                                  <option key={k} value={k}>
                                    {lema(k)}
                                    {ulaz.rijeci[k]?.[0] === "imenica" ? "" : ` (${ulaz.rijeci[k]?.[0] ?? "?"})`}
                                  </option>
                                ))}
                              </select>
                            </td>
                            <td>
                              {sp?.rucno && (
                                <button type="button" className="a-link-knopf" title={t("admin.lk_vrati")} disabled={laeuft} onClick={() => void imeSetzen(s.id, null)}>
                                  ✋ ↺
                                </button>
                              )}
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              );
            })}
          </div>
        );
      }
      default:
        return (
          <div className="a-stapel">
            <p className="a-leise a-klein">{t("admin.lk_objava_h")}</p>
            {!spremljeno ? (
              <p className="a-meldung a-klein">{t("admin.lk_nema")}</p>
            ) : (
              <div className="a-zeile-rechts">
                <span className="a-klein">{t(spremljeno.objavljeno ? "admin.lk_je_objavljena" : "admin.lk_nije_objavljena")}</span>
                <button type="button" className={spremljeno.objavljeno ? "a-knopf" : "a-knopf haupt"} disabled={laeuft} onClick={() => void objavi(!spremljeno.objavljeno)}>
                  {t(spremljeno.objavljeno ? "admin.lk_povuci" : "admin.lk_objavi")}
                </button>
              </div>
            )}
          </div>
        );
    }
  }

  return (
    <Gruppe>
      <div className="a-stapel">
        <div className="a-filter">
          <label>
            <span>{t("admin.lk_jezik")}</span>
            <select value={jezik} disabled={laeuft} onChange={(e) => setJezik(e.target.value)}>
              {jezici.map((j) => (
                <option key={j.kod} value={j.kod}>
                  {j.kod} · {j.naziv} {j.objavljeno ? "✅" : j.karta ? "⏳" : ""}
                </option>
              ))}
            </select>
          </label>
          <Tipp text={t("admin.lk_tipp")} label={t("tipp.was_ist", { name: t("admin.lk_tab") })} />
        </div>
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
        {jezik && (
          <Carobnjak titel={t("admin.lk_titel", { jezik })} koraci={KORACI.map((k, i) => ({ naslov: t(k), stanje: stanja[i] }))} korak={korak} setKorak={setKorak} slobodno laeuft={laeuft}>
            {sadrzaj()}
          </Carobnjak>
        )}
      </div>
      {/* 108-04: brojke Učenja po liniji (prije na kartici „Pitanja“) */}
      <LernenBrojke />
    </Gruppe>
  );
}
