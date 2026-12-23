"use client";
// Sprint 87-14c (Kresimir 15. 12. 2026: „zemlje se dodaju kasnije“): Nova karta › korak 3 – „Dodaj zemlju“ na kartu od više zemalja (IR ili
// kontinent) koja već ima kolodvore, i kad već ima rute. Kandidati s karata zemalja koji još nisu na karti (admin_netz_ir_kandidati, na_karti);
// kontinent: prijedlog po stanovnicima uz razmak od postojećih kolodvora, IR: svi kolodvori zemlje. Veze iznova (lib/mreza.ts veze) –
// sprema se samo veza s barem jednim novim kolodvorom (admin_netz_dodaj; ništa se ne briše).
// 16. 12. 2026 (Kresimir: „za KO-EU dodati gradove veće od 100.000 za sve zemlje“): kontinent bez razmaka – svi gradovi s barem minEin
// stanovnika koji još nisu na karti, i u zemljama koje su već na karti; izbor „Sve zemlje“ (*) za sve odjednom.
import { useEffect, useMemo, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { moreMjera, pokrajine, sifre, veze, zadano, type Mjesto } from "@/lib/mreza";
import { abc } from "@/lib/abc";
import { aktionFehler } from "./Protokoll";
import { projektor, type Obris } from "@web/lib/karta";
import { fmtZahl, t } from "@web/lib/texte";

type Props = { karta: string; obris: Obris; minEin: number; gotovo: (text: string) => Promise<void> }; // minEin: najmanje stanovnika (polje u koraku 3)
type Kand = { karta: string; id: string; name: string; lat: number; lon: number; einwohner: number; na_karti: boolean };
type Stari = { id: string; lat: number; lon: number; einwohner: number | null };

const KO_N = 400; // kao KartaMreza – gustoća kontinentalne karte

export default function KartaDodajZemlju({ karta, obris, minEin, gotovo }: Props) {
  const kontinent = karta.startsWith("KO-");
  const [novi, setNovi] = useState<Mjesto[] | null>(null); // kandidati koji nisu na karti (unutar obrisa)
  const [stari, setStari] = useState<Stari[]>([]);
  const [zemlja, setZemlja] = useState("");
  const [izbor, setIzbor] = useState<Set<string>>(new Set());
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const z = useMemo(() => zadano(obris, kontinent ? KO_N : Math.max(50, stari.length)), [obris, kontinent, stari.length]);

  useEffect(() => {
    Promise.all([
      rpc<{ orte: Kand[] }>("admin_netz_ir_kandidati", { p_karta: karta }),
      sb().from("netz_orte").select("id, lat, lon, einwohner").eq("karta", karta).eq("aktiv", true).range(0, 9999),
    ])
      .then(([k, s]) => {
        if (s.error) throw new Error(s.error.message);
        const pk = pokrajine(obris, true);
        const n: Mjesto[] = [];
        for (const o of k.orte ?? []) {
          if (o.na_karti) continue;
          const land = pk(o.lon, o.lat);
          if (land === undefined) continue; // izvan obrisa (dio države izvan regije)
          n.push({ gn: `${o.karta}:${o.id}`, name: o.name, lat: o.lat, lon: o.lon, einwohner: o.einwohner, fc: "", admin1: "", land, izvor: { karta: o.karta, ort: o.id } });
        }
        setNovi(n);
        setStari((s.data ?? []) as Stari[]);
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [karta, obris]);

  const zemlje = useMemo(
    () => abc([...new Set((novi ?? []).filter((m) => !kontinent || m.einwohner >= minEin).map((m) => m.izvor!.karta))], (x) => x),
    [novi, kontinent, minEin],
  );
  const SVE = "*";
  const kandidati = useMemo(
    () => (novi ?? []).filter((m) => (zemlja === SVE || m.izvor!.karta === zemlja) && (!kontinent || m.einwohner >= minEin)),
    [novi, zemlja, kontinent, minEin],
  );

  const izIzbora = (iz: Set<string>) => {
    const novi = kandidati.filter((m) => iz.has(m.gn));
    setKanten(sloziVeze(novi, sifre([...stari.map((s) => s.id), ...novi.map((m) => m.izvor!.ort)]).slice(stari.length)));
  };
  // IR: svi kolodvori zemlje; kontinent (16. 12.): svi gradovi s barem minEin stanovnika, bez razmaka
  const pripremi = () => {
    const iz = new Set(kandidati.map((m) => m.gn));
    setIzbor(iz);
    izIzbora(iz);
  };
  const prebaci = (gn: string) => setIzbor((s) => (s.has(gn) ? new Set([...s].filter((x) => x !== gn)) : new Set([...s, gn])));

  const izabrani = useMemo(() => kandidati.filter((m) => izbor.has(m.gn)), [kandidati, izbor]);
  const ids = useMemo(() => sifre([...stari.map((s) => s.id), ...izabrani.map((m) => m.izvor!.ort)]).slice(stari.length), [stari, izabrani]);
  // nove veze: graf preko starih i novih kolodvora, samo veze s barem jednim novim – slaže se na „Pripremi“ i pri spremanju, ne na klik
  const sloziVeze = (novi: Mjesto[], nIds: string[]) => {
    if (!novi.length) return [];
    const sve = [...stari, ...novi];
    const id = (i: number) => (i < stari.length ? stari[i].id : nIds[i - stari.length]);
    return veze(sve, z.max, moreMjera(obris))
      .filter(([a, b]) => a >= stari.length || b >= stari.length)
      .map(([a, b, km]) => [id(a), id(b), km] as [string, string, number]);
  };
  const [kanten, setKanten] = useState<[string, string, number][]>([]);

  const spremi = async () => {
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await rpc<{ orte: number; kanten: number; texte: number; slike: number }>("admin_netz_dodaj", {
        p_karta: karta,
        p_orte: izabrani.map((m, i) => ({ karta: m.izvor!.karta, ort: m.izvor!.ort, id: ids[i], land: m.land })),
        p_kanten: sloziVeze(izabrani, ids),
      });
      await gotovo(t("admin.km_dz_ok", { orte: fmtZahl(r.orte), kanten: fmtZahl(r.kanten), texte: fmtZahl(r.texte), slike: fmtZahl(r.slike) }));
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  };

  const P = projektor(obris.proj);
  return (
    <div className="a-stapel">
      <h4 className="a-zwischentitel">{t("admin.km_dz_titel")}</h4>
      <p className="a-leise a-klein">{t("admin.km_dz_h")}</p>
      {kontinent && <p className="a-leise a-klein">{t("admin.km_dz_ko_h", { n: fmtZahl(minEin) })}</p>}
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      {!novi ? (
        !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : !zemlje.length ? (
        <p className="a-leise a-klein">{t("admin.km_dz_nema")}</p>
      ) : (
        <>
          <div className="a-filter">
            <label>
              <span>{t("admin.km_dz_zemlja")}</span>
              <select
                value={zemlja}
                onChange={(e) => {
                  setZemlja(e.target.value);
                  setIzbor(new Set());
                }}
              >
                <option value="">–</option>
                {zemlje.length > 1 && (
                  <option value={SVE}>
                    {t("admin.km_dz_sve")} · {fmtZahl((novi ?? []).filter((m) => !kontinent || m.einwohner >= minEin).length)}
                  </option>
                )}
                {zemlje.map((x) => (
                  <option key={x} value={x}>
                    {x} · {fmtZahl((novi ?? []).filter((m) => m.izvor!.karta === x && (!kontinent || m.einwohner >= minEin)).length)}
                  </option>
                ))}
              </select>
            </label>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf" disabled={laeuft || !zemlja} onClick={pripremi}>
                {t("admin.km_dz_pripremi")}
              </button>
            </div>
          </div>
          {zemlja && kandidati.length > 0 && (
            <>
              <p className="a-hinweisbox">
                {t("admin.km_dz_stand", { n: fmtZahl(izabrani.length), von: fmtZahl(kandidati.length), kanten: fmtZahl(kanten.length), postojeci: fmtZahl(stari.length) })}
              </p>
              <svg className="a-rk" viewBox={`0 0 ${obris.w} ${obris.h}`} role="img" aria-label={t("admin.ka_s_mreza")}>
                {obris.laender.map((l, i) => (
                  <path key={i} d={l.d} className="a-rk-land" />
                ))}
                {stari.map((s) => {
                  const [x, y] = P(s.lon, s.lat);
                  return <circle key={s.id} cx={x} cy={y} r={2} fill="var(--leise)" />;
                })}
                {kandidati.map((m) => {
                  const [x, y] = P(m.lon, m.lat);
                  const da = izbor.has(m.gn);
                  return (
                    <g key={m.gn} className="a-rk-ort" onClick={() => prebaci(m.gn)}>
                      <title>
                        {m.name} · {fmtZahl(m.einwohner)}
                      </title>
                      <circle cx={x} cy={y} r={10} fill="transparent" />
                      <circle cx={x} cy={y} r={da ? 5 : 2.5} fill={da ? "var(--tinte)" : "var(--leise)"} stroke={da ? "var(--flaeche)" : "none"} strokeWidth={1.5} />
                    </g>
                  );
                })}
              </svg>
              <div className="a-tab-scroll">
                <table className="a-tab a-links">
                  <thead>
                    <tr>
                      <th />
                      <th>{t("admin.km_t_mjesto")}</th>
                      <th>{t("admin.km_t_pokrajina")}</th>
                      <th>{t("admin.km_t_stanovnici")}</th>
                    </tr>
                  </thead>
                  <tbody>
                    {kandidati.map((m) => (
                      <tr key={m.gn}>
                        <td>
                          <input type="checkbox" checked={izbor.has(m.gn)} onChange={() => prebaci(m.gn)} aria-label={m.name} />
                        </td>
                        <td>{m.name}</td>
                        <td>{m.land ?? "–"}</td>
                        <td>{fmtZahl(m.einwohner)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf haupt" disabled={laeuft || !izabrani.length} onClick={spremi}>
                  {t("admin.km_dz_spremi")}
                </button>
              </div>
            </>
          )}
        </>
      )}
    </div>
  );
}
