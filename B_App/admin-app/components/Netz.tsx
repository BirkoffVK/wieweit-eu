"use client";
// Sprint 64-02c (Kresimir 5. 12. 2026: „sve što app koristi u adminu, bez SQL-a“): Inhalte › Netz – stanice i veze mreže iz baze
// (netz_orte, netz_kanten; prije routen/orte.yaml, netz_de.yaml). Svaku promjenu provjerava baza i upisuje u dnevnik.
// Generator trasa vidi promjenu odmah; karta, polja i stranice kolodvora nakon sljedećeg builda igre i deploya Workera.
// 77-09: mreža pripada KARTI (DE, HR, GB), ne igri – admin_netz i admin_netz_* primaju šifru karte (p_spiel). Postavke igre i karte
// (naziv, zona, pravila rute, aktivna, Dan 1, izvori pitanja) su u kartici Igre i karte; ovdje samo sažetak karte i poveznica.
import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { rpc, sb } from "@/lib/admin";
import { kartaNaziv, useKarta, type KartaOpcija } from "@/lib/igre";
import { zeit } from "@/lib/antworten";
import { Gruppe } from "./Gruppe";
import { KartaIzbor } from "./KartaIzbor";
import { aktionFehler } from "./Protokoll";
import { NetzNamen } from "./NetzNamen";
import { Tipp } from "./Tipp";
import { fmtZahl, t, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";
import { viseZemalja } from "@/lib/orte";
import { MORE_MAX_KM, moreMjera, popraviMore } from "@/lib/mreza";
import type { Obris } from "@web/lib/karta";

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
// 77-09: karta iz admin_netz (prije „spiel“ s postavkama igre)
type KartaDaten = {
  kod: string;
  naziv: string;
  pfad: string;
  zeitzone: string;
  trasse: { min_km: number; max_km: number; min_luft: number };
  jezik: string | null; // izvorni jezik karte (tekstovi kolodvora)
  aktiv: boolean;
  reihenfolge: number;
  igre: { kod: string; jezik: string; aktiv: boolean }[];
};
type Daten = {
  karta: KartaDaten;
  orte: Ort[];
  kanten: [string, string, number][];
  texte?: Record<string, Record<string, OrtTextDaten>>; // 64-03a: kolodvor → jezik → tekst
  verlauf: { am: string; wer: string | null; aktion: string; ziel: string }[];
};

const TYPEN = ["metropole", "grossstadt", "stadt", "natur"];
const LEER: Ort = { id: "", name: "", typ: "stadt", lat: 0, lon: 0, land: null, einwohner_tsd: null, wikipedia: null, endpunkt: true, aktiv: true };
const TRASSE = ["min_km", "max_km", "min_luft"] as const;

// 107-15 (Kresimir 27. 12. 2026, odluka P6): pravila rute (min/max km, najmanja zračna udaljenost) uređuju se samo ovdje – Igre i karte i Nova karta
// pokazuju vrijednosti i poveznicu. Vrijede za sljedeće složene rute.
function PravilaRute({ karta, trasse, gespeichert }: { karta: string; trasse: KartaDaten["trasse"] | null; gespeichert: (p: KartaDaten["trasse"]) => void }) {
  const alt = { min_km: String(trasse?.min_km ?? 100), max_km: String(trasse?.max_km ?? 1000), min_luft: String(trasse?.min_luft ?? 120) }; // zadano za novu kartu
  const [w, setW] = useState(alt);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const p = { min_km: Number(w.min_km), max_km: Number(w.max_km), min_luft: Number(w.min_luft) };
  const ok = p.min_km > 0 && p.max_km > p.min_km && p.min_luft > 0;
  const geaendert = !trasse || TRASSE.some((k) => w[k] !== alt[k]);
  async function speichern() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await rpc("admin_karta_speichern", { p_karta: karta, p: { trasse: p } });
      setMeldung({ text: t("admin.ka_trasa_ok") });
      gespeichert(p);
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  return (
    <div id="pravila-rute" className="a-stapel">
      <h4 className="a-zwischentitel">{t("admin.ka_s_pravila")}</h4>
      <div className="a-filter">
        {TRASSE.map((k) => (
          <label key={k}>
            <span>{t(`admin.ka_t_${k}`)}</span>
            <input className="a-schmal" inputMode="numeric" value={w[k]} onChange={(e) => setW({ ...w, [k]: e.target.value.replace(/\D/g, "") })} />
          </label>
        ))}
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf" disabled={laeuft || !geaendert || !ok} onClick={() => void speichern()}>
            {t("allgemein.speichern")}
          </button>
        </div>
      </div>
      <p className="a-leise a-klein">{t("admin.kt_trasse_h")}</p>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
    </div>
  );
}

// zračna udaljenost (km) – prijedlog za novu vezu
function luftKm(a: Ort, b: Ort) {
  const r = Math.PI / 180;
  const h = Math.sin(((b.lat - a.lat) * r) / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(((b.lon - a.lon) * r) / 2) ** 2;
  return Math.round(2 * 6371 * Math.asin(Math.sqrt(h)));
}

export default function Netz() {
  const [daten, setDaten] = useState<Daten | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [suche, setSuche] = useState("");
  const [ort, setOrt] = useState<(Ort & { neu?: boolean }) | null>(null);
  const [nachbar, setNachbar] = useState("");
  const [km, setKm] = useState("");
  // 107-09: adresa (?karta=AT) → zapamćena karta; igra u zaglavlju postavlja svoju kartu
  const [karten, setKarten] = useState<KartaOpcija[]>([]);
  const [kartaId, setKartaId] = useKarta(karten);
  useEffect(() => {
    sb()
      .from("karte")
      .select("kod, naziv, aktiv")
      .order("reihenfolge")
      .order("kod")
      .then(({ data, error }) => {
        if (error) setMeldung({ text: error.message, fehler: true });
        else setKarten((data ?? []) as KartaOpcija[]);
      });
  }, []);

  useEffect(() => {
    if (!kartaId) return;
    let weg = false; // zakašnjeli odgovor prethodne karte se odbaci
    setDaten(null);
    setOrt(null);
    setMeldung(null);
    rpc<Daten>("admin_netz", { p_spiel: kartaId })
      .then((d) => !weg && setDaten(d))
      .catch((e) => !weg && setMeldung({ text: aktionFehler(e), fehler: true }));
    return () => {
      weg = true;
    };
  }, [kartaId]);

  // 78-00f (O-2): stanje objave mreže – polja, kolodvori na karti i manja mjesta računa Edge na „Objavi mrežu“ (bez builda)
  const [stand, setStand] = useState<{ objavljeno: string | null; aktuell: boolean; obris: boolean; polja: number } | null>(null);
  const standLaden = () => {
    if (kartaId) rpc<typeof stand>("admin_karta_stand", { p_karta: kartaId }).then(setStand).catch(() => setStand(null));
  };
  useEffect(standLaden, [kartaId, daten]);
  async function objavi() {
    setLaeuft(true);
    try {
      const { data, error } = await sb().functions.invoke("fahrt", { body: { aktion: "karta_objavi", karta: kartaId } });
      if (error) {
        const ctx = (error as { context?: Response }).context;
        const kod = ctx ? await ctx.json().then((x: { code?: string; fehler?: string }) => x.code ?? x.fehler).catch(() => null) : null;
        throw new Error(kod === "obris_fehlt" ? t("admin.nz_objava_obris_fehlt") : (kod ?? error.message));
      }
      const r = data as { polja: number; flaeche_km2: number; klein: number };
      setMeldung({ text: t("admin.nz_objava_ok", { polja: fmtZahl(r.polja), km2: fmtZahl(r.flaeche_km2), klein: fmtZahl(r.klein) }) });
      standLaden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  async function ausfuehren(fn: string, args: Record<string, unknown>, ok: TextKey) {
    setLaeuft(true);
    try {
      const d = await rpc<Daten>(fn, args);
      setDaten(d);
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
    const d = await ausfuehren("admin_netz_ort_speichern", { p_spiel: kartaId, p_ort: p }, "admin.nz_ort_gespeichert");
    if (d) setOrt({ ...(d.orte.find((o) => o.id === ort.id.trim().toLowerCase()) ?? ort), neu: false });
  }
  // 22. 12. 2026 (Kresimir): veze s više od 30 km mora otpadaju, otoci dobivaju najkraći trajekt – prijedlog, pa „Primijeni“ (veza po veza, dnevnik)
  const [more, setMore] = useState<{ weg: [string, string, number][]; neu: [string, string, number][] } | null>(null);
  useEffect(() => setMore(null), [kartaId]);
  async function moreProvjeri() {
    if (!daten) return;
    setLaeuft(true);
    try {
      const { data, error } = await sb().from("karte").select("obris").eq("kod", kartaId).single();
      if (error) throw error;
      if (!data?.obris) throw new Error(t("admin.nz_objava_obris_fehlt"));
      setMore(popraviMore(daten.orte, daten.kanten, moreMjera(data.obris as Obris)));
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  async function morePrimijeni() {
    if (!more) return;
    setLaeuft(true);
    try {
      let d: Daten | null = null;
      for (const [a, b] of more.weg) d = await rpc<Daten>("admin_netz_kante_speichern", { p_spiel: kartaId, p_a: a, p_b: b, p_km: null });
      for (const [a, b, km] of more.neu) d = await rpc<Daten>("admin_netz_kante_speichern", { p_spiel: kartaId, p_a: a, p_b: b, p_km: km });
      if (d) setDaten(d);
      setMeldung({ text: t("admin.nz_more_ok", { weg: fmtZahl(more.weg.length), neu: fmtZahl(more.neu.length) }) });
      setMore(null);
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const kante = (a: string, b: string, k: number | null) =>
    ausfuehren("admin_netz_kante_speichern", { p_spiel: kartaId, p_a: a, p_b: b, p_km: k }, k == null ? "admin.nz_kante_geloescht" : "admin.nz_kante_gespeichert");

  const kartaWahl = karten.length > 1 && (
    <div className="a-filter">
      <KartaIzbor karten={karten} value={kartaId} onChange={setKartaId} disabled={laeuft} />
    </div>
  );

  if (!daten)
    return (
      <Gruppe bereich="inhalte">
        {kartaWahl}
        {meldung ? <div className="a-meldung">{meldung.text}</div> : <p className="a-leise">{t("allgemein.laedt")}</p>}
      </Gruppe>
    );

  const aktiv = daten.orte.filter((o) => o.aktiv).length;
  const zahl = (v: string) => (v.trim() === "" ? NaN : Number(v.replace(",", ".")));
  const k = daten.karta;

  return (
    <Gruppe bereich="inhalte">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.nz_titel_karta")}</h2>
        <Tipp text={t("admin.nz_tipp_karta")} label={t("tipp.was_ist", { name: t("admin.nz_titel_karta") })} />
      </div>
      <p className="a-leise a-klein">{t("admin.nz_hinweis")}</p>
      {kartaWahl}
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
        </div>
      )}

      {/* 77-09: sažetak karte – naziv, zona i aktivna uređuju se u Igre i karte; pravila rute ovdje (107-15) */}
      <section className="a-karte a-stapel" aria-labelledby="a-h-nz-karta">
        <div className="a-werkzeuge">
          <h3 id="a-h-nz-karta" className="a-zwischentitel">
            <b>{k.kod}</b> · {kartaNaziv(k.kod, k.naziv)}
          </h3>
          <Link href="/inhalte/igre/" className="a-knopf klein">
            {t("admin.nz_karta_bearbeiten")}
          </Link>
        </div>
        <p className="a-klein">
          {t("admin.nz_karta_info", {
            zone: k.zeitzone,
            min: fmtZahl(k.trasse?.min_km ?? 0),
            max: fmtZahl(k.trasse?.max_km ?? 0),
            luft: fmtZahl(k.trasse?.min_luft ?? 0),
            jezik: k.jezik ?? "–",
          })}{" "}
          · {t(k.aktiv ? "admin.sn_aktiv_an" : "admin.sn_aktiv_aus")}
        </p>
        <p className="a-leise a-klein">{t("admin.nz_karta_igre", { igre: k.igre.length ? k.igre.map((i) => (i.aktiv ? i.kod : `${i.kod} (–)`)).join(", ") : "–" })}</p>
        <PravilaRute key={k.kod} karta={k.kod} trasse={k.trasse ?? null} gespeichert={(p) => setDaten((d) => (d && d.karta.kod === k.kod ? { ...d, karta: { ...d.karta, trasse: p } } : d))} />
        {/* 78-00f: objava mreže (polja, kolodvori na karti, manja mjesta) – igra, bodovi i stranice kolodvora vide je bez builda */}
        <div className="a-werkzeuge">
          <p className={stand && (!stand.objavljeno || !stand.aktuell) ? "a-meldung" : "a-klein"}>
            {!stand
              ? t("allgemein.laedt")
              : !stand.obris
                ? t("admin.nz_objava_obris_fehlt")
                : !stand.objavljeno
                  ? t("admin.nz_objava_nie")
                  : stand.aktuell
                    ? t("admin.nz_objava_aktuell", { datum: zeit(stand.objavljeno), polja: fmtZahl(stand.polja) })
                    : t("admin.nz_objava_geaendert", { datum: zeit(stand.objavljeno) })}
          </p>
          <button type="button" className="a-knopf haupt klein" disabled={laeuft || !stand?.obris} onClick={objavi}>
            {t("admin.nz_objava_knopf")}
          </button>
        </div>
        <div className="a-werkzeuge">
          <p className="a-klein">{t("admin.nz_more_h", { km: MORE_MAX_KM })}</p>
          <button type="button" className="a-knopf klein" disabled={laeuft} onClick={moreProvjeri}>
            {t("admin.nz_more_knopf")}
          </button>
        </div>
        {more &&
          (more.weg.length + more.neu.length === 0 ? (
            <p className="a-klein">{t("admin.nz_more_nichts", { km: MORE_MAX_KM })}</p>
          ) : (
            <>
              <p className="a-klein">{t("admin.nz_more_stand", { weg: fmtZahl(more.weg.length), neu: fmtZahl(more.neu.length), km: MORE_MAX_KM })}</p>
              <ul className="a-klein">
                {more.weg.map(([a, b, km]) => (
                  <li key={`w${a}|${b}`} className="storniert">
                    − {name[a]?.name ?? a} – {name[b]?.name ?? b} ({fmtZahl(km)} km)
                  </li>
                ))}
                {more.neu.map(([a, b, km]) => (
                  <li key={`n${a}|${b}`}>
                    + {name[a]?.name ?? a} – {name[b]?.name ?? b} ({fmtZahl(km)} km)
                  </li>
                ))}
              </ul>
              <div className="a-werkzeuge">
                <button type="button" className="a-knopf haupt klein" disabled={laeuft} onClick={morePrimijeni}>
                  {t("admin.nz_more_primijeni")}
                </button>
              </div>
            </>
          ))}
      </section>

      {/* stanice */}
      <section className="a-karte a-stapel" aria-labelledby="a-h-nz-orte">
        <div className="a-werkzeuge">
          <h3 id="a-h-nz-orte" className="a-zwischentitel">
            {t("admin.nz_orte", { n: fmtZahl(daten.orte.length), aktiv: fmtZahl(aktiv), kanten: fmtZahl(daten.kanten.length) })}
          </h3>
          {/* 16. 12. 2026: IR/KO karta ima samo kolodvore karata država – novi kolodvor ide na kartu države */}
          {!viseZemalja(kartaId) && (
            <button type="button" className="a-knopf" onClick={() => setOrt({ ...LEER, neu: true })} disabled={laeuft}>
              {t("admin.nz_neu")}
            </button>
          )}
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
        speichern={(sprache, namen) => ausfuehren("admin_netz_namen_speichern", { p_spiel: kartaId, p_sprache: sprache, p_namen: namen }, "admin.nz_namen_gespeichert")}
      />

      {/* uređivanje jedne stanice */}
      {ort && (
        <section className="a-karte a-regeln" aria-labelledby="a-h-nz-ort">
          <h3 id="a-h-nz-ort">{ort.neu ? t("admin.nz_neu") : ort.name}</h3>
          {(
            [
              ["id", ort.id, "text", !ort.neu],
              ["name", ort.name, "text", false],
              ["lat", String(ort.lat), "number", viseZemalja(kartaId)], // IR/KO: položaj s karte države
              ["lon", String(ort.lon), "number", viseZemalja(kartaId)],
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
              basis={k.jezik ?? "de"} // 81-08: oznaka karte cijela (chd), ne prva dva slova
              ortName={ort.name}
              laeuft={laeuft}
              speichern={async (sprache, gruss, text, name) => {
                if (name !== undefined)
                  await ausfuehren("admin_netz_namen_speichern", { p_spiel: kartaId, p_sprache: sprache, p_namen: { [ort.id]: name } }, "admin.nz_text_gespeichert");
                if (gruss !== undefined)
                  await ausfuehren("admin_netz_text_speichern", { p_spiel: kartaId, p_ort: ort.id, p_sprache: sprache, p_gruss: gruss, p_text: text }, "admin.nz_text_gespeichert");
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
            {abc([...new Set([...sprachen, sprache])], (s) => s).map((s) => (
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
            maxLength={3}
            onChange={(e) => setNeu(e.target.value.toLowerCase())}
            onKeyDown={(e) => {
              if (e.key === "Enter" && /^[a-z]{2,3}$/.test(neu)) {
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
