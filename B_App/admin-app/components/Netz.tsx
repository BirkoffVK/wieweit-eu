"use client";
// Sprint 64-02c (Kresimir 5. 12. 2026: „sve što app koristi u adminu, bez SQL-a“): Inhalte › Netz – postavke igre, stanice i veze mreže iz baze
// (spiele, netz_orte, netz_kanten; prije content/spiele.yaml, routen/orte.yaml, netz_de.yaml). Svaku promjenu provjerava baza i upisuje u dnevnik.
// Generator trasa vidi promjenu odmah; karta, polja i stranice kolodvora nakon sljedećeg builda igre i deploya Workera.
// Dan 1 (start): bira admin (Kresimir 9. 12. 2026); baza prenumerira rute i dane, ne kad igra već ima vožnji.
import { useEffect, useMemo, useState } from "react";
import { rpc, sb, useAdmin } from "@/lib/admin";
import { zeit } from "@/lib/antworten";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { NetzNamen } from "./NetzNamen";
import SpielNeu from "./SpielNeu";
import { Tipp } from "./Tipp";
import { fmtZahl, t, type TextKey } from "@web/lib/texte";

type Ort = {
  id: string;
  name: string;
  typ: string;
  lat: number;
  lon: number;
  land: string | null;
  einwohner_tsd: number | null;
  wikipedia: string | null;
  wikidata?: string | null; // 64-03b: izvor naziva po jeziku
  // 64-04a: činjenice (brojevi) i slika (Storage, bucket 'bahnhof')
  einwohner?: number | null;
  einwohner_stand?: string | null;
  hoehe_m?: number | null;
  bild_datei?: string | null;
  bild_autor?: string | null;
  bild_lizenz?: string | null;
  bild_lizenz_url?: string | null;
  bild_seite?: string | null;
  bild_freigabe?: boolean;
  endpunkt: boolean;
  aktiv: boolean;
  reihenfolge?: number | null;
  geaendert?: string;
};
type SpielDaten = {
  id: string;
  name: string;
  kurz: string;
  pfad: string;
  einstieg: string | null;
  domain: string;
  start: string | null;
  sprache: string;
  zeitzone: string;
  trasse: { min_km: number; max_km: number; min_luft: number };
  // 57-03: zemlja karte, glavna ciljna skupina, aktivna, ostale skupine na ovoj karti
  land?: string | null;
  zielgruppe?: string | null;
  aktiv?: boolean;
  gruppen?: string[];
};
type Daten = {
  spiel: SpielDaten;
  orte: Ort[];
  kanten: [string, string, number][];
  texte?: Record<string, Record<string, OrtTextDaten>>; // 64-03a: kolodvor → jezik → tekst
  verlauf: { am: string; wer: string | null; aktion: string; ziel: string }[];
};

const TYPEN = ["metropole", "grossstadt", "stadt", "natur"];
const LEER: Ort = { id: "", name: "", typ: "stadt", lat: 0, lon: 0, land: null, einwohner_tsd: null, wikipedia: null, endpunkt: true, aktiv: true };

// zračna udaljenost (km) – prijedlog za novu vezu
function luftKm(a: Ort, b: Ort) {
  const r = Math.PI / 180;
  const h = Math.sin(((b.lat - a.lat) * r) / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(((b.lon - a.lon) * r) / 2) ** 2;
  return Math.round(2 * 6371 * Math.asin(Math.sqrt(h)));
}

export default function Netz() {
  const { ich, spiel } = useAdmin();
  const spielId = spiel || ich.spiele[0]?.id || "de";
  const [daten, setDaten] = useState<Daten | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [suche, setSuche] = useState("");
  const [ort, setOrt] = useState<(Ort & { neu?: boolean }) | null>(null);
  const [sp, setSp] = useState<SpielDaten | null>(null);
  const [nachbar, setNachbar] = useState("");
  const [km, setKm] = useState("");
  const [zgs, setZgs] = useState<{ id: string; name: string }[]>([]); // 57-03
  useEffect(() => {
    rpc<{ zielgruppen: { id: string; name: string }[] }>("admin_ed_optionen").then((o) => setZgs(o.zielgruppen)).catch(() => {});
  }, []);

  useEffect(() => {
    setDaten(null);
    setOrt(null);
    rpc<Daten>("admin_netz", { p_spiel: spielId })
      .then((d) => {
        setDaten(d);
        setSp(d.spiel);
      })
      .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [spielId]);

  async function ausfuehren(fn: string, args: Record<string, unknown>, ok: TextKey) {
    setLaeuft(true);
    try {
      const d = await rpc<Daten>(fn, args);
      setDaten(d);
      setSp(d.spiel);
      setMeldung({ text: t(ok) });
      return d;
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
      return null;
    } finally {
      setLaeuft(false);
    }
  }

  const name = useMemo(() => Object.fromEntries((daten?.orte ?? []).map((o) => [o.id, o])), [daten]);
  const verbindungen = useMemo(() => {
    const m: Record<string, { mit: string; km: number }[]> = {};
    for (const [a, b, k] of daten?.kanten ?? []) {
      (m[a] ??= []).push({ mit: b, km: Number(k) });
      (m[b] ??= []).push({ mit: a, km: Number(k) });
    }
    return m;
  }, [daten]);
  const liste = useMemo(() => {
    const q = suche.trim().toLowerCase();
    return (daten?.orte ?? []).filter((o) => !q || o.name.toLowerCase().includes(q) || o.id.includes(q) || (o.land ?? "").toLowerCase() === q);
  }, [daten, suche]);

  async function ortSpeichern() {
    if (!ort) return;
    const { neu: _, reihenfolge: __, geaendert: ___, ...p } = ort;
    const d = await ausfuehren("admin_netz_ort_speichern", { p_spiel: spielId, p_ort: p }, "admin.nz_ort_gespeichert");
    if (d) setOrt({ ...(d.orte.find((o) => o.id === ort.id.trim().toLowerCase()) ?? ort), neu: false });
  }
  const kante = (a: string, b: string, k: number | null) =>
    ausfuehren("admin_netz_kante_speichern", { p_spiel: spielId, p_a: a, p_b: b, p_km: k }, k == null ? "admin.nz_kante_geloescht" : "admin.nz_kante_gespeichert");

  if (!daten || !sp) return <Gruppe bereich="inhalte">{meldung ? <div className="a-meldung">{meldung.text}</div> : <p className="a-leise">{t("allgemein.laedt")}</p>}</Gruppe>;

  const aktiv = daten.orte.filter((o) => o.aktiv).length;
  const zahl = (v: string) => (v.trim() === "" ? NaN : Number(v.replace(",", ".")));
  const spGeaendert = JSON.stringify(sp) !== JSON.stringify(daten.spiel);

  return (
    <Gruppe bereich="inhalte">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.nz_titel")}</h2>
        <Tipp text={t("admin.nz_tipp")} label={t("tipp.was_ist", { name: t("admin.nz_titel") })} />
      </div>
      <p className="a-leise a-klein">{t("admin.nz_hinweis")}</p>
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
        </div>
      )}

      {/* 57-03: nova glavna igra (karta) */}
      <SpielNeu />

      {/* postavke igre */}
      <section className="a-karte a-regeln" aria-labelledby="a-h-nz-spiel">
        <h3 id="a-h-nz-spiel">{t("admin.nz_spiel", { name: daten.spiel.name })}</h3>
        {(
          [
            ["name", sp.name, (v: string) => setSp({ ...sp, name: v })],
            ["kurz", sp.kurz, (v: string) => setSp({ ...sp, kurz: v })],
            ["sprache", sp.sprache, (v: string) => setSp({ ...sp, sprache: v })],
            ["zeitzone", sp.zeitzone, (v: string) => setSp({ ...sp, zeitzone: v })],
            ["einstieg", sp.einstieg ?? "", (v: string) => setSp({ ...sp, einstieg: v || null })],
          ] as [string, string, (v: string) => void][]
        ).map(([k, w, setz]) => (
          <div key={k} className="a-regel">
            <label htmlFor={`a-nz-${k}`}>
              <span>{t(`admin.nz_sp_${k}` as TextKey)}</span>
            </label>
            <div className="a-regel-wert">
              <input id={`a-nz-${k}`} value={w} onChange={(e) => setz(e.target.value)} className="a-nz-text" />
            </div>
          </div>
        ))}
        {/* 57-03: zemlja karte, glavna skupina, aktivna, skupine na karti */}
        <div className="a-regel">
          <label htmlFor="a-nz-land">
            <span>{t("admin.sn_land")}</span>
          </label>
          <div className="a-regel-wert">
            <input id="a-nz-land" value={sp.land ?? ""} onChange={(e) => setSp({ ...sp, land: e.target.value.toUpperCase() || null })} className="a-nz-text" />
          </div>
        </div>
        <div className="a-regel">
          <label htmlFor="a-nz-zg">
            <span>{t("admin.sn_zielgruppe")}</span>
          </label>
          <div className="a-regel-wert">
            <select id="a-nz-zg" value={sp.zielgruppe ?? ""} onChange={(e) => setSp({ ...sp, zielgruppe: e.target.value || null })}>
              <option value="">–</option>
              {zgs.map((z) => (
                <option key={z.id} value={z.id}>
                  {z.id} · {z.name}
                </option>
              ))}
            </select>
          </div>
        </div>
        <div className="a-regel">
          <label>
            <span>{t("admin.sn_gruppen")}</span>
            <span className="a-leise a-klein">{t("admin.sn_gruppen_hinweis")}</span>
          </label>
          <div className="a-regel-wert a-stapel">
            {zgs.filter((z) => z.id !== sp.zielgruppe).map((z) => (
              <label key={z.id} className="a-zeile">
                <input type="checkbox" checked={(sp.gruppen ?? []).includes(z.id)} onChange={(e) => setSp({ ...sp, gruppen: e.target.checked ? [...(sp.gruppen ?? []), z.id].sort() : (sp.gruppen ?? []).filter((x) => x !== z.id) })} /> {z.id}
              </label>
            ))}
          </div>
        </div>
        <div className="a-regel">
          <label htmlFor="a-nz-aktiv">
            <span>{t("admin.sn_aktiv")}</span>
            <span className="a-leise a-klein">{t("admin.sn_aktiv_hinweis")}</span>
          </label>
          <div className="a-regel-wert">
            {/* 57-10 (Kresimir 9. 12. 2026: „kako je malo ovo da je aktivna u igri“): veliki prekidač s tekstom umjesto kvadratića */}
            <button id="a-nz-aktiv" type="button" role="switch" aria-checked={!!sp.aktiv} className={`a-aktiv-schalter${sp.aktiv ? " an" : ""}`} onClick={() => setSp({ ...sp, aktiv: !sp.aktiv })}>
              <span className="a-aktiv-knopf" aria-hidden="true" />
              {t(sp.aktiv ? "admin.sn_aktiv_an" : "admin.sn_aktiv_aus")}
            </button>
          </div>
        </div>
        {(["min_km", "max_km", "min_luft"] as const).map((k) => (
          <div key={k} className="a-regel">
            <label htmlFor={`a-nz-${k}`}>
              <span>{t(`admin.nz_sp_${k}`)}</span>
            </label>
            <div className="a-regel-wert">
              <input id={`a-nz-${k}`} type="number" step={10} value={String(sp.trasse[k] ?? "")} onChange={(e) => setSp({ ...sp, trasse: { ...sp.trasse, [k]: zahl(e.target.value) } })} />
            </div>
          </div>
        ))}
        <div className="a-regel">
          <label htmlFor="a-nz-start">
            <span>{t("admin.nz_sp_start")}</span>
            <span className="a-leise a-klein">{t("admin.nz_sp_start_fest")}</span>
          </label>
          <div className="a-regel-wert">
            <input id="a-nz-start" type="date" value={sp.start ?? ""} onChange={(e) => setSp({ ...sp, start: e.target.value || null })} />
          </div>
        </div>
        <p className="a-leise a-klein">{t("admin.nz_sp_adresse", { pfad: sp.pfad, domain: sp.domain })}</p>
        {spGeaendert && (
          <div className="a-regeln-knoepfe">
            <button type="button" className="a-knopf" onClick={() => setSp(daten.spiel)} disabled={laeuft}>
              {t("admin.app_verwerfen")}
            </button>
            <button
              type="button"
              className="a-knopf haupt"
              disabled={laeuft}
              onClick={() =>
                ausfuehren("admin_spiel_speichern", { p_spiel: spielId, p: { name: sp.name, kurz: sp.kurz, sprache: sp.sprache, zeitzone: sp.zeitzone, einstieg: sp.einstieg, trasse: sp.trasse, land: sp.land, zielgruppe: sp.zielgruppe, aktiv: sp.aktiv, gruppen: sp.gruppen ?? [], start: sp.start } }, "admin.nz_spiel_gespeichert")
              }
            >
              {t("admin.es_speichern")}
            </button>
          </div>
        )}
      </section>

      {/* stanice */}
      <section className="a-karte a-stapel" aria-labelledby="a-h-nz-orte">
        <div className="a-werkzeuge">
          <h3 id="a-h-nz-orte" className="a-zwischentitel">
            {t("admin.nz_orte", { n: fmtZahl(daten.orte.length), aktiv: fmtZahl(aktiv), kanten: fmtZahl(daten.kanten.length) })}
          </h3>
          <button type="button" className="a-knopf" onClick={() => setOrt({ ...LEER, neu: true })} disabled={laeuft}>
            {t("admin.nz_neu")}
          </button>
        </div>
        <div className="a-filter">
          <label>
            {t("admin.nz_suche")}
            <input value={suche} onChange={(e) => setSuche(e.target.value)} />
          </label>
        </div>
        <div className="a-tab-scroll">
          <table className="a-tab a-links">
            <thead>
              <tr>
                <th>{t("admin.nz_f_name")}</th>
                <th>{t("admin.nz_f_typ")}</th>
                <th>{t("admin.nz_f_land")}</th>
                <th>{t("admin.nz_f_endpunkt")}</th>
                <th>{t("admin.nz_f_aktiv")}</th>
                <th>{t("admin.nz_f_kanten")}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {liste.map((o) => (
                <tr key={o.id} className={o.aktiv ? undefined : "storniert"}>
                  <td>
                    {o.name} <span className="a-leise a-klein">{o.id}</span>
                  </td>
                  <td>{t(`admin.nz_typ_${o.typ}` as TextKey)}</td>
                  <td>{o.land ?? "–"}</td>
                  <td>{o.endpunkt ? "✓" : ""}</td>
                  <td>{o.aktiv ? "✓" : ""}</td>
                  <td>{verbindungen[o.id]?.length ?? 0}</td>
                  <td>
                    <button type="button" className="a-link-knopf" onClick={() => setOrt(o)}>
                      {t("admin.nz_bearbeiten")}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      {/* 64-03b: nazivi kolodvora po jeziku (Wikidata) */}
      <NetzNamen
        orte={daten.orte}
        texte={daten.texte ?? {}}
        laeuft={laeuft}
        speichern={(sprache, namen) => ausfuehren("admin_netz_namen_speichern", { p_spiel: spielId, p_sprache: sprache, p_namen: namen }, "admin.nz_namen_gespeichert")}
      />

      {/* uređivanje jedne stanice */}
      {ort && (
        <section className="a-karte a-regeln" aria-labelledby="a-h-nz-ort">
          <h3 id="a-h-nz-ort">{ort.neu ? t("admin.nz_neu") : ort.name}</h3>
          {(
            [
              ["id", ort.id, "text", !ort.neu],
              ["name", ort.name, "text", false],
              ["lat", String(ort.lat), "number", false],
              ["lon", String(ort.lon), "number", false],
              ["land", ort.land ?? "", "text", false],
              ["einwohner_tsd", ort.einwohner_tsd == null ? "" : String(ort.einwohner_tsd), "number", false],
              ["wikipedia", ort.wikipedia ?? "", "text", false],
              ["wikidata", ort.wikidata ?? "", "text", false],
              ["einwohner", ort.einwohner == null ? "" : String(ort.einwohner), "number", false],
              ["einwohner_stand", ort.einwohner_stand ?? "", "date", false],
              ["hoehe_m", ort.hoehe_m == null ? "" : String(ort.hoehe_m), "number", false],
            ] as [keyof Ort, string, string, boolean][]
          ).map(([k, w, typ, gesperrt]) => (
            <div key={k} className="a-regel">
              <label htmlFor={`a-nz-o-${k}`}>
                <span>{t(`admin.nz_f_${k}` as TextKey)}</span>
              </label>
              <div className="a-regel-wert">
                <input
                  id={`a-nz-o-${k}`}
                  type={typ}
                  step={typ === "number" ? "any" : undefined}
                  value={w}
                  disabled={gesperrt}
                  className={typ === "text" ? "a-nz-text" : undefined}
                  onChange={(e) => {
                    const v = e.target.value;
                    const wert =
                      k === "lat" || k === "lon"
                        ? zahl(v)
                        : k === "einwohner_tsd" || k === "einwohner" || k === "hoehe_m"
                          ? v === "" ? null : zahl(v)
                          : k === "land" || k === "wikipedia" || k === "wikidata" || k === "einwohner_stand"
                            ? v.trim() || null
                            : v;
                    setOrt({ ...ort, [k]: wert });
                  }}
                />
              </div>
            </div>
          ))}
          <div className="a-regel">
            <label htmlFor="a-nz-o-typ">
              <span>{t("admin.nz_f_typ")}</span>
            </label>
            <div className="a-regel-wert">
              <select id="a-nz-o-typ" value={ort.typ} onChange={(e) => setOrt({ ...ort, typ: e.target.value })}>
                {TYPEN.map((x) => (
                  <option key={x} value={x}>
                    {t(`admin.nz_typ_${x}` as TextKey)}
                  </option>
                ))}
              </select>
            </div>
          </div>
          {/* 64-04a: slika kolodvora (stranica kolodvora na Workeru) */}
          <OrtBild ort={ort} setOrt={setOrt} laeuft={laeuft} />
          {(["endpunkt", "aktiv"] as const).map((k) => (
            <div key={k} className="a-regel">
              <label htmlFor={`a-nz-o-${k}`}>
                <span>{t(`admin.nz_f_${k}`)}</span>
                <span className="a-leise a-klein">{t(`admin.nz_f_${k}_h`)}</span>
              </label>
              <div className="a-regel-wert">
                <input id={`a-nz-o-${k}`} type="checkbox" checked={ort[k]} onChange={(e) => setOrt({ ...ort, [k]: e.target.checked })} />
              </div>
            </div>
          ))}
          <div className="a-regeln-knoepfe">
            <button type="button" className="a-knopf" onClick={() => setOrt(null)} disabled={laeuft}>
              {t("admin.app_verwerfen")}
            </button>
            <button type="button" className="a-knopf haupt" onClick={ortSpeichern} disabled={laeuft}>
              {t("admin.es_speichern")}
            </button>
          </div>

          {/* 64-03a: pozdrav i tekst u oblačiću, po jeziku */}
          {!ort.neu && (
            <OrtText
              key={ort.id}
              texte={daten.texte?.[ort.id] ?? {}}
              basis={daten.spiel.sprache.slice(0, 2)}
              ortName={ort.name}
              laeuft={laeuft}
              speichern={async (sprache, gruss, text, name) => {
                if (name !== undefined)
                  await ausfuehren("admin_netz_namen_speichern", { p_spiel: spielId, p_sprache: sprache, p_namen: { [ort.id]: name } }, "admin.nz_text_gespeichert");
                if (gruss !== undefined)
                  await ausfuehren("admin_netz_text_speichern", { p_spiel: spielId, p_ort: ort.id, p_sprache: sprache, p_gruss: gruss, p_text: text }, "admin.nz_text_gespeichert");
              }}
            />
          )}

          {/* veze stanice */}
          {!ort.neu && (
            <>
              <h3>{t("admin.nz_kanten_von", { name: ort.name })}</h3>
              <div className="a-tab-scroll">
                <table className="a-tab a-links a-rg-tab">
                  <tbody>
                    {[...(verbindungen[ort.id] ?? [])]
                      .sort((x, y) => x.km - y.km)
                      .map((v) => (
                        <KanteZeile key={v.mit} name={name[v.mit]?.name ?? v.mit} km={v.km} laeuft={laeuft} speichern={(k) => kante(ort.id, v.mit, k)} />
                      ))}
                  </tbody>
                </table>
              </div>
              <div className="a-filter">
                <label>
                  {t("admin.nz_kante_neu")}
                  <select
                    value={nachbar}
                    onChange={(e) => {
                      setNachbar(e.target.value);
                      const b = name[e.target.value];
                      setKm(b ? String(luftKm(ort, b)) : "");
                    }}
                  >
                    <option value="">–</option>
                    {daten.orte
                      .filter((o) => o.id !== ort.id && !(verbindungen[ort.id] ?? []).some((v) => v.mit === o.id))
                      .sort((x, y) => x.name.localeCompare(y.name))
                      .map((o) => (
                        <option key={o.id} value={o.id}>
                          {o.name}
                        </option>
                      ))}
                  </select>
                </label>
                <label>
                  {t("admin.nz_km")}
                  <input className="a-schmal" type="number" value={km} onChange={(e) => setKm(e.target.value)} />
                </label>
                <button
                  type="button"
                  className="a-knopf"
                  disabled={laeuft || !nachbar}
                  onClick={async () => {
                    if (await kante(ort.id, nachbar, zahl(km))) setNachbar("");
                  }}
                >
                  {t("admin.nz_kante_hinzu")}
                </button>
              </div>
              <p className="a-leise a-klein">{t("admin.nz_km_hinweis")}</p>
            </>
          )}
        </section>
      )}

      {daten.verlauf.length > 0 && (
        <details className="a-karte">
          <summary>{t("admin.rg_verlauf", { n: daten.verlauf.length })}</summary>
          <ul className="a-klein">
            {daten.verlauf.map((v, i) => (
              <li key={i}>
                {zeit(v.am)} · {v.wer ?? "–"} · {v.ziel}
              </li>
            ))}
          </ul>
        </details>
      )}
    </Gruppe>
  );
}

type OrtTextDaten = { name?: string | null; gruss: string; text: string; qa: string };

// 64-03a/b: tekst kolodvora na izabranom jeziku. Jezik igre = izvor (pozdrav + rečenica); ostali jezici: naziv (egzonim) i rečenica –
// pozdrav ostaje izvoran (odluka Kresimira 5. 12. 2026). speichern: name / gruss = undefined → to se ne mijenja.
function OrtText(p: {
  texte: Record<string, OrtTextDaten>;
  basis: string;
  ortName: string;
  laeuft: boolean;
  speichern: (sprache: string, gruss: string | undefined, text: string, name: string | null | undefined) => Promise<unknown>;
}) {
  const sprachen = [...new Set([p.basis, ...Object.keys(p.texte).sort()])];
  const [sprache, setSprache] = useState(p.basis);
  const [neu, setNeu] = useState("");
  const vorhanden = p.texte[sprache] ?? { name: null, gruss: "", text: "", qa: "" };
  const istBasis = sprache === p.basis;
  const [name, setName] = useState(vorhanden.name ?? "");
  const [gruss, setGruss] = useState(vorhanden.gruss);
  const [text, setText] = useState(vorhanden.text);
  useEffect(() => {
    setName(vorhanden.name ?? "");
    setGruss(vorhanden.gruss);
    setText(vorhanden.text);
  }, [sprache, vorhanden.name, vorhanden.gruss, vorhanden.text]);
  const nameGeaendert = !istBasis && name.trim() !== (vorhanden.name ?? "");
  const textGeaendert = text !== vorhanden.text || (istBasis && gruss !== vorhanden.gruss);
  const zuruecksetzen = () => {
    setName(vorhanden.name ?? "");
    setGruss(vorhanden.gruss);
    setText(vorhanden.text);
  };
  return (
    <>
      <h3>
        {t("admin.nz_text_titel")} {vorhanden.qa === "ki" && <span className="a-ki-marke">KI</span>}
      </h3>
      <div className="a-filter">
        <label>
          {t("admin.nz_text_sprache")}
          <select value={sprache} onChange={(e) => setSprache(e.target.value)}>
            {[...new Set([...sprachen, sprache])].map((s) => (
              <option key={s} value={s}>
                {s}
                {s === p.basis ? ` · ${t("admin.nz_text_basis")}` : ""}
              </option>
            ))}
          </select>
        </label>
        <label>
          {t("admin.nz_text_neu")}
          <input
            className="a-schmal"
            value={neu}
            maxLength={2}
            onChange={(e) => setNeu(e.target.value.toLowerCase())}
            onKeyDown={(e) => {
              if (e.key === "Enter" && /^[a-z]{2}$/.test(neu)) {
                setSprache(neu);
                setNeu("");
              }
            }}
          />
        </label>
      </div>
      {istBasis ? (
        <div className="a-regel breit">
          <label htmlFor="a-nz-gruss">
            <span>{t("admin.nz_text_gruss")}</span>
          </label>
          <div className="a-regel-wert">
            <input id="a-nz-gruss" value={gruss} maxLength={60} onChange={(e) => setGruss(e.target.value)} />
          </div>
        </div>
      ) : (
        <>
          <div className="a-regel breit">
            <label htmlFor="a-nz-name">
              <span>{t("admin.nz_namen_name", { sprache })}</span>
              <span className="a-leise a-klein">{t("admin.nz_text_name_h")}</span>
            </label>
            <div className="a-regel-wert">
              <input id="a-nz-name" value={name} maxLength={80} placeholder={p.ortName} onChange={(e) => setName(e.target.value)} />
            </div>
          </div>
          <p className="a-leise a-klein">{t("admin.nz_text_gruss_bleibt", { gruss: p.texte[p.basis]?.gruss || "–" })}</p>
        </>
      )}
      <div className="a-regel breit">
        <label htmlFor="a-nz-text">
          <span>{t("admin.nz_text_text")}</span>
          <span className="a-leise a-klein">{t("admin.nz_text_hinweis")}</span>
        </label>
        <div className="a-regel-wert">
          <textarea id="a-nz-text" className="a-nz-textfeld" value={text} maxLength={400} rows={3} onChange={(e) => setText(e.target.value)} />
        </div>
      </div>
      {(nameGeaendert || textGeaendert) && (
        <div className="a-regeln-knoepfe">
          <button type="button" className="a-knopf" disabled={p.laeuft} onClick={zuruecksetzen}>
            {t("admin.app_verwerfen")}
          </button>
          <button
            type="button"
            className="a-knopf haupt"
            disabled={p.laeuft}
            onClick={() =>
              p.speichern(sprache, textGeaendert ? (istBasis ? gruss : "") : undefined, text, nameGeaendert ? name.trim() || null : undefined)
            }
          >
            {t("admin.es_speichern")}
          </button>
        </div>
      )}
    </>
  );
}

// 64-04a: slika kolodvora – pregled, nova slika u Storage (bucket 'bahnhof', novo ime datoteke = bez starog cachea), autor, licenca,
// stranica slike, odobrenje. Sprema se zajedno s kolodvorom („Spremi“); objavljuje se samo odobrena slika s autorom i licencom.
function OrtBild(p: { ort: Ort; setOrt: (o: Ort & { neu?: boolean }) => void; laeuft: boolean }) {
  const { ort } = p;
  const [laedt, setLaedt] = useState(false);
  const [fehler, setFehler] = useState("");
  const url = ort.bild_datei ? sb().storage.from("bahnhof").getPublicUrl(ort.bild_datei).data.publicUrl : null;
  async function hochladen(datei: File) {
    setFehler("");
    if (!ort.id) return setFehler(t("admin.nz_bild_erst_id"));
    if (datei.size > 2 * 1024 * 1024) return setFehler(t("admin.nz_bild_gross"));
    setLaedt(true);
    try {
      const ext = datei.type === "image/png" ? "png" : datei.type === "image/webp" ? "webp" : "jpg";
      const pfad = `${ort.id}-${Date.now()}.${ext}`;
      const { error } = await sb().storage.from("bahnhof").upload(pfad, datei, { upsert: false, contentType: datei.type, cacheControl: "31536000" });
      if (error) throw new Error(error.message);
      p.setOrt({ ...ort, bild_datei: pfad, bild_freigabe: false });
    } catch (e) {
      setFehler(e instanceof Error ? e.message : String(e));
    } finally {
      setLaedt(false);
    }
  }
  const feld = (k: "bild_autor" | "bild_lizenz" | "bild_lizenz_url" | "bild_seite") => (
    <div key={k} className="a-regel">
      <label htmlFor={`a-nz-${k}`}>
        <span>{t(`admin.nz_f_${k}`)}</span>
      </label>
      <div className="a-regel-wert">
        <input id={`a-nz-${k}`} className="a-nz-text" value={ort[k] ?? ""} onChange={(e) => p.setOrt({ ...ort, [k]: e.target.value.trim() ? e.target.value : null })} />
      </div>
    </div>
  );
  return (
    <>
      <h3>{t("admin.nz_bild_titel")}</h3>
      {url ? <img className="a-nz-bild" src={url} alt={ort.name} /> : <p className="a-leise a-klein">{t("admin.nz_bild_keins")}</p>}
      <div className="a-filter">
        <label>
          {t("admin.nz_bild_neu")}
          <input type="file" accept="image/jpeg,image/webp,image/png" disabled={laedt || p.laeuft} onChange={(e) => e.target.files?.[0] && hochladen(e.target.files[0])} />
        </label>
        {laedt && <span className="a-leise a-klein">{t("allgemein.laedt")}</span>}
      </div>
      {fehler && <div className="a-meldung">{fehler}</div>}
      {(["bild_autor", "bild_lizenz", "bild_lizenz_url", "bild_seite"] as const).map(feld)}
      <div className="a-regel">
        <label htmlFor="a-nz-bild_freigabe">
          <span>{t("admin.nz_f_bild_freigabe")}</span>
          <span className="a-leise a-klein">{t("admin.nz_f_bild_freigabe_h")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-nz-bild_freigabe" type="checkbox" checked={!!ort.bild_freigabe} onChange={(e) => p.setOrt({ ...ort, bild_freigabe: e.target.checked })} />
        </div>
      </div>
    </>
  );
}

function KanteZeile(p: { name: string; km: number; laeuft: boolean; speichern: (km: number | null) => void }) {
  const [km, setKm] = useState(String(p.km));
  useEffect(() => setKm(String(p.km)), [p.km]);
  return (
    <tr>
      <td>{p.name}</td>
      <td>
        <input type="number" value={km} onChange={(e) => setKm(e.target.value)} aria-label={t("admin.nz_km")} />
      </td>
      <td>
        {Number(km) !== p.km && (
          <button type="button" className="a-link-knopf" disabled={p.laeuft} onClick={() => p.speichern(Number(km))}>
            {t("admin.es_speichern")}
          </button>
        )}{" "}
        <button type="button" className="a-link-knopf" disabled={p.laeuft} onClick={() => p.speichern(null)}>
          {t("admin.nz_kante_weg")}
        </button>
      </td>
    </tr>
  );
}
