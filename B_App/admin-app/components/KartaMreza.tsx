"use client";
// Sprint 79-01 (Kresimir 10. 12. 2026: „ja radim sam“): Nova karta › korak 3 – prvo punjenje kolodvora i veza bez Claudea.
// Kandidati: Edge orte_kandidaten (GeoNames, ≥ 5.000 st.) → pokrajina iz obrisa → prijedlog (N, razmak) → karta i popis s kvačicama →
// veze (lib/mreza.ts) → Wikidata (Q, izvorni naziv, Wikipedija) → admin_netz_uvoz. Dalje pojedinačno u Mreži.
// 13. 12. (Kresimir: „reciklirati postojeće podatke“): IR karta – kolodvori s karata država regije (admin_netz_ir_kandidati) s Wikidatom, slikom,
// nazivima i tekstovima (admin_netz_ir_uvoz); veze iznova (i preko granica). GeoNames ostaje za države bez karte.
// 87-14b (15. 12. 2026): kontinent (KO-EU) – isto s karata zemalja, ali prijedlog ≈ 400 najvećih gradova s razmakom (predlozi); zemlje bez karte
// nisu na karti (bez GeoNamesa) – dodaju se kad dobiju kartu.
import { useEffect, useMemo, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { moreMjera, pokrajine, predlozi, sifraIz, sifre, typVon, veze, wikidata, zadano, type Dopuna, type Kandidat, type Mjesto } from "@/lib/mreza";
import { frage } from "./Dialog";
import { aktionFehler } from "./Protokoll";
import { projektor, type Obris } from "@web/lib/karta";
import { fmtZahl, t } from "@web/lib/texte";
import { viseZemalja } from "@/lib/orte";
import KartaDodajZemlju from "./KartaDodajZemlju";

// 87-14b: ciljna gustoća kontinentalne karte (plan 87-14: 300–500 kolodvora)
const KO_N = 400;

type Props = { karta: string; wikiJezik: string; postojeci: number; rute: number; gotovo: (text: string) => Promise<void> };

export default function KartaMreza({ karta, wikiJezik, postojeci, rute, gotovo }: Props) {
  const [obris, setObris] = useState<Obris | null>(null);
  const [mjesta, setMjesta] = useState<Mjesto[] | null>(null);
  const [izvan, setIzvan] = useState(0);
  const [n, setN] = useState(50);
  const [minKm, setMinKm] = useState(30);
  const [maxKm, setMaxKm] = useState(150);
  // Kresimir 15. 12. 2026: najmanji broj stanovnika za prijedlog (kontinent zadano 100.000, polje u koraku 3)
  const [minEin, setMinEin] = useState(karta.startsWith("KO-") ? 100000 : 0);
  const velicina = (ms: Mjesto[]) => ms.filter((m) => m.einwohner >= minEin);
  // Kresimir 15. 12. 2026: ništa se ne računa samo – veze se slažu na gumb (prijedlog, „Osvježi veze“) i pri spremanju (Europa je spora)
  const [kanten, setKanten] = useState<[string, string, number][]>([]);
  const sloziVeze = (ms: Mjesto[], iz: Set<string>, km: number) => {
    const l = ms.filter((m) => iz.has(m.gn));
    setKanten(veze(l, km, obris ? moreMjera(obris) : undefined).map(([a, b, d]) => [l[a].gn, l[b].gn, d] as [string, string, number]));
  };
  const [izbor, setIzbor] = useState<Set<string>>(new Set());
  const [dopuna, setDopuna] = useState<Map<string, Dopuna>>(new Map());
  const [svi, setSvi] = useState(false);
  const [izDrzava, setIzDrzava] = useState(false);
  const [bezKarte, setBezKarte] = useState<string[]>([]);
  const ir = viseZemalja(karta); // 87-14a: i kontinent
  const kontinent = karta.startsWith("KO-");
  const [wdFehler, setWdFehler] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  useEffect(() => {
    sb()
      .from("karte")
      .select("obris")
      .eq("kod", karta)
      .maybeSingle()
      .then(({ data, error }) => {
        if (error) setMeldung({ text: error.message, fehler: true });
        const o = (data?.obris ?? null) as Obris | null;
        setObris(o?.laender?.length ? o : null);
        if (o?.laender?.length) {
          const z = zadano(o, 50);
          setMinKm(z.min);
          setMaxKm(z.max);
        }
      });
  }, [karta]);

  async function posao(f: () => Promise<string | void>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const x = await f();
      if (x) setMeldung({ text: x });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  // Wikidata za izabrana mjesta koja je još nemaju
  async function dopuni(ms: Mjesto[], stara: Map<string, Dopuna>) {
    const fali = ms.filter((m) => !stara.has(m.gn));
    if (!fali.length) return stara;
    const nova = new Map(stara);
    let d: Awaited<ReturnType<typeof wikidata>>;
    try {
      // 87-05: IR karta – države iz obrisa (CH-GE → CH)
      d = await wikidata(fali, wikiJezik, viseZemalja(karta) && obris ? [...new Set(obris.laender.map((l) => (l.iso ?? "").split("-")[0]).filter(Boolean))] : karta);
    } catch (e) {
      // Wikidata nedostupna – mreža se smije spremiti i bez nje (Q i nazivi kasnije u Mreži)
      setWdFehler(e instanceof Error ? e.message : String(e));
      return stara;
    }
    setWdFehler(null);
    for (const m of fali) nova.set(m.gn, d.get(m.gn) ?? { q: "", name: null, wiki: null }); // bez stavke: ne pitaj ponovno
    setDopuna(nova);
    return nova;
  }

  const ucitaj = () =>
    posao(async () => {
      if (!obris) return;
      const { data, error } = await sb().functions.invoke("fahrt", { body: { aktion: "orte_kandidaten", land: karta } });
      if (error) {
        // 16. 12. 2026: pravi razlog iz odgovora Edgea (status + kod), ne samo „non-2xx“
        const ctx = (error as { context?: Response }).context;
        const kod = ctx ? await ctx.json().then((x: { fehler?: string; code?: string }) => x.fehler ?? x.code).catch(() => null) : null;
        throw new Error(ctx ? `${ctx.status}: ${kod ?? error.message}` : error.message);
      }
      const pk = pokrajine(obris, viseZemalja(karta)); // 87-05: IR karta – kandidati svih država regije, izvan obrisa otpadaju
      const sve: Mjesto[] = [];
      let van = 0;
      for (const k of (data?.orte ?? []) as Kandidat[]) {
        const land = pk(k.lon, k.lat);
        if (land === undefined) van++;
        else sve.push({ ...k, land });
      }
      setMjesta(sve);
      setIzvan(van);
      setIzDrzava(false);
      const iz = predlozi(velicina(sve), n, minKm);
      setIzbor(iz);
      sloziVeze(sve, iz, maxKm);
      await dopuni(sve.filter((m) => iz.has(m.gn)), dopuna);
      return t("admin.km_ucitano", { n: fmtZahl(sve.length) });
    });
  // IR karta: kolodvori s karata država (svi izabrani; dio izvan obrisa otpada – npr. ostatak Švicarske u IR-FR)
  const preuzmi = () =>
    posao(async () => {
      if (!obris) return;
      type IrOrt = { karta: string; id: string; name: string; lat: number; lon: number; einwohner: number; wikidata: string | null; wikipedia: string | null };
      const r = await rpc<{ orte: IrOrt[]; bez_karte: string[] }>("admin_netz_ir_kandidati", { p_karta: karta });
      const pk = pokrajine(obris, true);
      const sve: Mjesto[] = [];
      const d = new Map<string, Dopuna>();
      let van = 0;
      for (const o of r.orte ?? []) {
        const land = pk(o.lon, o.lat);
        if (land === undefined) {
          van++;
          continue;
        }
        const gn = `${o.karta}:${o.id}`;
        sve.push({ gn, name: o.name, lat: o.lat, lon: o.lon, einwohner: o.einwohner, fc: "", admin1: "", land, izvor: { karta: o.karta, ort: o.id } });
        d.set(gn, { q: o.wikidata ?? "", name: o.name, wiki: o.wikipedia });
      }
      setMjesta(sve);
      setIzvan(van);
      setDopuna(d);
      if (kontinent) {
        // 87-14b: gustoća kontinenta – najveći grad svake zemlje, zatim po stanovnicima uz razmak
        const z = zadano(obris, KO_N);
        setN(KO_N);
        setMinKm(z.min);
        setMaxKm(z.max);
        const iz = predlozi(velicina(sve), KO_N, z.min);
        setIzbor(iz);
        sloziVeze(sve, iz, z.max);
      } else {
        // IR: svi kolodvori karata država – uz polje „Najmanje stanovnika“ samo dovoljno veliki (Kresimir 15. 12. 2026)
        const iz = new Set(velicina(sve).map((m) => m.gn));
        setIzbor(iz);
        sloziVeze(sve, iz, maxKm);
      }
      setIzDrzava(true);
      setBezKarte(r.bez_karte ?? []);
      return t("admin.km_ir_ucitano", { n: fmtZahl(sve.length), karten: [...new Set(sve.map((m) => m.izvor!.karta))].join(", ") || "–" });
    });
  const predlog = () =>
    posao(async () => {
      if (!mjesta) return;
      // IR (kolodvori s karata država, ne kontinent): svi dovoljno veliki; inače prijedlog po broju i razmaku
      const iz = izDrzava && !kontinent ? new Set(velicina(mjesta).map((m) => m.gn)) : predlozi(velicina(mjesta), n, minKm);
      setIzbor(iz);
      sloziVeze(mjesta, iz, maxKm);
      await dopuni(mjesta.filter((m) => iz.has(m.gn)), dopuna);
    });
  const prebaci = (gn: string) => setIzbor((s) => (s.has(gn) ? new Set([...s].filter((x) => x !== gn)) : new Set([...s, gn])));

  const izabrani = useMemo(() => (mjesta ?? []).filter((m) => izbor.has(m.gn)), [mjesta, izbor]);
  // prikaz: složene veze čija su oba kraja još izabrana (klik ne slaže veze iznova)
  const vidljive = useMemo(() => {
    const idx = new Map(izabrani.map((m, i) => [m.gn, i]));
    return kanten.filter(([a, b]) => idx.has(a) && idx.has(b)).map(([a, b, km]) => [idx.get(a)!, idx.get(b)!, km] as [number, number, number]);
  }, [kanten, izabrani]);
  const naziv = (m: Mjesto) => dopuna.get(m.gn)?.name ?? m.name;

  const spremi = async () => {
    const kanten = veze(izabrani, maxKm, obris ? moreMjera(obris) : undefined); // veze za spremanje uvijek iznova iz izabranih kolodvora
    if (postojeci > 0 && !(await frage(t("admin.km_zamijeni_frage", { n: fmtZahl(postojeci) }), t("admin.km_spremi")))) return;
    await posao(async () => {
      if (izDrzava) {
        const ids = sifre(izabrani.map((m) => m.izvor!.ort));
        const orte = izabrani.map((m, i) => ({ karta: m.izvor!.karta, ort: m.izvor!.ort, id: ids[i], land: m.land }));
        const r = await rpc<{ orte: number; kanten: number; texte: number; slike: number }>("admin_netz_ir_uvoz", {
          p_karta: karta,
          p_orte: orte,
          p_kanten: kanten.map(([a, b, km]) => [ids[a], ids[b], km]),
        });
        await gotovo(t("admin.km_ir_spremljeno", { orte: fmtZahl(r.orte), kanten: fmtZahl(r.kanten), texte: fmtZahl(r.texte), slike: fmtZahl(r.slike) }));
        return;
      }
      const d = await dopuni(izabrani, dopuna);
      const ids = sifre(izabrani.map((m) => sifraIz(m.name, d.get(m.gn)?.name ?? null)));
      const orte = izabrani.map((m, i) => ({
        id: ids[i],
        name: (d.get(m.gn)?.name ?? m.name).slice(0, 80),
        typ: typVon(m.einwohner),
        lat: m.lat,
        lon: m.lon,
        land: m.land,
        einwohner: m.einwohner,
        wikidata: d.get(m.gn)?.q || null,
        wikipedia: d.get(m.gn)?.wiki ?? null,
      }));
      const r = await rpc<{ orte: number; kanten: number }>("admin_netz_uvoz", { p_karta: karta, p_orte: orte, p_kanten: kanten.map(([a, b, km]) => [ids[a], ids[b], km]) });
      await gotovo(t("admin.km_spremljeno", { orte: fmtZahl(r.orte), kanten: fmtZahl(r.kanten) }));
    });
  };

  if (!obris) return <p className="a-meldung">{t("admin.km_bez_obrisa")}</p>;
  // 16. 12. 2026 (Kresimir: „jednom zauvijek“): IR/KO karta se puni s karata država samo jednom – poslije samo „Dodaj zemlju“
  // (baza to isto provjerava: admin_netz_uvoz › netz_ir_ponovno, okidač netz_orte_ir_izvor)
  if (ir && postojeci > 0)
    return (
      <div className="a-stapel">
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
        <p className="a-hinweisbox">{t("admin.km_ir_zakljucano")}</p>
        <KartaDodajZemlju karta={karta} obris={obris} minEin={minEin} gotovo={gotovo} />
      </div>
    );
  const P = projektor(obris.proj);
  const popis = (mjesta ?? []).filter((m) => svi || izbor.has(m.gn));
  const bezQ = izabrani.filter((m) => !dopuna.get(m.gn)?.q).length;

  return (
    <div className="a-stapel">
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {wdFehler && <p className="a-hinweisbox">{t("admin.km_wd_fehler", { fehler: wdFehler })}</p>}
      {rute > 0 &&<p className="a-hinweisbox">{t("admin.km_ima_rute", { n: fmtZahl(rute) })}</p>}
      <p className="a-leise a-klein">{t(kontinent ? "admin.km_ko_h" : ir ? "admin.km_ir_h" : "admin.km_h")}</p>
      {ir && (
        <div className="a-zeile-rechts">
          <button type="button" className={izDrzava ? "a-knopf" : "a-knopf haupt"} disabled={laeuft} onClick={preuzmi}>
            {t("admin.km_ir_preuzmi")}
          </button>
        </div>
      )}
      {izDrzava && bezKarte.length > 0 && <p className="a-hinweisbox">{t(kontinent ? "admin.km_ko_bez_karte" : "admin.km_ir_bez_karte", { laender: bezKarte.join(", ") })}</p>}
      <div className="a-filter">
        <label>
          <span>{t("admin.km_n")}</span>
          <input className="a-schmal" inputMode="numeric" value={n} onChange={(e) => setN(Math.max(2, Math.min(kontinent ? 1000 : 300, Number(e.target.value.replace(/\D/g, "")) || 2)))} />
        </label>
        <label>
          <span>{t("admin.km_min")}</span>
          <input className="a-schmal" inputMode="numeric" value={minKm} onChange={(e) => setMinKm(Number(e.target.value.replace(/\D/g, "")) || 0)} />
        </label>
        <label>
          <span>{t("admin.km_max")}</span>
          <input className="a-schmal" inputMode="numeric" value={maxKm} onChange={(e) => setMaxKm(Number(e.target.value.replace(/\D/g, "")) || 0)} />
        </label>
        <label>
          <span>{t("admin.km_min_ein")}</span>
          <input className="a-schmal" inputMode="numeric" value={minEin} onChange={(e) => setMinEin(Number(e.target.value.replace(/\D/g, "")) || 0)} />
        </label>
        <div className="a-zeile-rechts">
          {/* 16. 12. 2026: IR/KO bez GeoNamesa – samo kolodvori karata država */}
          {!ir && (
            <button type="button" className={mjesta ? "a-knopf" : "a-knopf haupt"} disabled={laeuft} onClick={ucitaj}>
              {t(mjesta && !izDrzava ? "admin.km_ucitaj_opet" : "admin.km_ucitaj")}
            </button>
          )}
          {mjesta && (
            <button type="button" className="a-knopf" disabled={laeuft} onClick={predlog}>
              {t("admin.km_predlozi")}
            </button>
          )}
          {mjesta && (
            <button type="button" className="a-knopf" disabled={laeuft} onClick={() => sloziVeze(mjesta, izbor, maxKm)}>
              {t("admin.km_veze_osvjezi")}
            </button>
          )}
        </div>
      </div>

      {mjesta && (
        <>
          <p className="a-hinweisbox">
            {t("admin.km_stand", { n: fmtZahl(izabrani.length), von: fmtZahl(mjesta.length), kanten: fmtZahl(vidljive.length) })}
            {izvan > 0 && ` · ${t("admin.km_izvan", { n: fmtZahl(izvan) })}`}
            {bezQ > 0 && ` · ${t("admin.km_bez_q", { n: fmtZahl(bezQ) })}`}
          </p>
          {izabrani.length < n && <p className="a-leise a-klein">{t("admin.km_manje", { n: fmtZahl(n), km: fmtZahl(minKm) })}</p>}
          <svg className="a-rk" viewBox={`0 0 ${obris.w} ${obris.h}`} role="img" aria-label={t("admin.ka_s_mreza")}>
            {obris.laender.map((l, i) => (
              <path key={i} d={l.d} className="a-rk-land" />
            ))}
            {vidljive.map(([a, b]) => {
              const [x1, y1] = P(izabrani[a].lon, izabrani[a].lat), [x2, y2] = P(izabrani[b].lon, izabrani[b].lat);
              return <line key={`${a}|${b}`} x1={x1} y1={y1} x2={x2} y2={y2} className="a-rk-kante" />;
            })}
            {mjesta.map((m) => {
              const [x, y] = P(m.lon, m.lat);
              const da = izbor.has(m.gn);
              return (
                <g key={m.gn} className="a-rk-ort" onClick={() => prebaci(m.gn)}>
                  <title>
                    {naziv(m)} · {fmtZahl(m.einwohner)}
                  </title>
                  <circle cx={x} cy={y} r={10} fill="transparent" />
                  <circle cx={x} cy={y} r={da ? 5 : 2.5} fill={da ? "var(--tinte)" : "var(--leise)"} stroke={da ? "var(--flaeche)" : "none"} strokeWidth={1.5} />
                </g>
              );
            })}
          </svg>
          <p className="a-leise a-klein">{t("admin.km_karta_h")}</p>

          <label className="a-zeile a-klein">
            <input type="checkbox" checked={svi} onChange={(e) => setSvi(e.target.checked)} /> {t("admin.km_svi")}
          </label>
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <thead>
                <tr>
                  <th />
                  <th>{t("admin.km_t_mjesto")}</th>
                  {izDrzava && <th>{t("admin.km_t_izvor")}</th>}
                  <th>{t("admin.km_t_pokrajina")}</th>
                  <th>{t("admin.km_t_stanovnici")}</th>
                  <th>Wikidata</th>
                </tr>
              </thead>
              <tbody>
                {popis.map((m) => (
                  <tr key={m.gn}>
                    <td>
                      <input type="checkbox" checked={izbor.has(m.gn)} onChange={() => prebaci(m.gn)} aria-label={naziv(m)} />
                    </td>
                    <td>{naziv(m)}</td>
                    {izDrzava && <td>{m.izvor?.karta ?? "–"}</td>}
                    <td>{m.land ?? "–"}</td>
                    <td>{fmtZahl(m.einwohner)}</td>
                    <td className="a-leise">{dopuna.get(m.gn)?.q || "–"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="a-zeile-rechts">
            <button type="button" className="a-knopf haupt" disabled={laeuft || rute > 0 || izabrani.length < 2 || (ir && !izDrzava)} onClick={spremi}>
              {t("admin.km_spremi")}
            </button>
          </div>
          <p className="a-leise a-klein">{t("admin.km_spremi_h")}</p>
        </>
      )}
    </div>
  );
}
