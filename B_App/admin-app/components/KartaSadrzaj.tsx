"use client";
// Sprint 79-02 … 04 (Kresimir 10. 12. 2026: „ja radim sam“; AI samo kao prompt za kopiranje): koraci čarobnjaka Nova karta bez Claudea.
// 4 nazivi po jeziku – Wikidata (labels) jednim klikom; upisuje se samo naziv koji se razlikuje od izvornog (Wien → Beč).
// 5 tekstovi kolodvora – prompt: izvorni tekstovi na jeziku karte (KI piše uz članak Wikipedije), zatim prijevod na jezike igara karte.
// 6 slike – Wikidata P18 + Commons (autor, licenca) → Storage „bahnhof“, čeka odobrenje; činjenice (stanovnici, visina) usput.
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { commonsBilder, wikidataFakten, wikidataNazivi, wikidataNaziviSvi } from "@/lib/medien";
import { netzNeuPromptBauen, netzPromptBauen, zielName, type NetzNeuPaket, type NetzPaket, type Zeile } from "@/lib/uebersetzung";
import PromptKorak from "./PromptKorak";
import { aktionFehler } from "./Protokoll";
import { fmtZahl, t, textDa } from "@web/lib/texte";

export type JezikKarte = { kod: string; ui: string }; // kod u bazi (at, hr …) + jezik sučelja (de-AT, hr-HR …)
const wikiJezik = (j: JezikKarte) => j.ui.split("-")[0].toLowerCase();
const isti = (a: string, b: string) => a.normalize("NFC").toLowerCase().trim() === b.normalize("NFC").toLowerCase().trim();

type Ort = { id: string; name: string; wikidata: string | null; bild_datei: string | null; bild_autor: string | null; bild_lizenz: string | null; bild_freigabe: boolean; einwohner: number | null };
function useOrte(karta: string) {
  const [orte, setOrte] = useState<Ort[] | null>(null);
  const laden = useCallback(async () => {
    const { data, error } = await sb()
      .from("netz_orte")
      .select("id, name, wikidata, bild_datei, bild_autor, bild_lizenz, bild_freigabe, einwohner")
      .eq("karta", karta)
      .eq("aktiv", true)
      .order("reihenfolge")
      .range(0, 4999);
    if (error) throw new Error(error.message);
    setOrte((data ?? []) as Ort[]);
  }, [karta]);
  useEffect(() => void laden().catch(() => setOrte([])), [laden]);
  return { orte, laden };
}

function Meldung({ m }: { m: { text: string; fehler?: boolean } | null }) {
  return m ? <p className={m.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{m.text}</p> : null;
}

// ---------- 4 nazivi ----------
// Kresimir 15. 12. 2026: jezici u tablici po 4 – u ćeliji stanje jezika (stand), ispod gumb za dopunu
export function KartaNazivi({ karta, jezici, stand, gotovo }: { karta: string; jezici: JezikKarte[]; stand?: (kod: string) => string; gotovo: () => Promise<void> }) {
  const { orte } = useOrte(karta);
  const [laeuft, setLaeuft] = useState("");
  const [m, setM] = useState<{ text: string; fehler?: boolean } | null>(null);
  const preuzmi = async (j: JezikKarte) => {
    if (!orte) return;
    setLaeuft(j.kod);
    setM(null);
    try {
      const l = await wikidataNazivi(orte.filter((o) => o.wikidata).map((o) => o.wikidata!), wikiJezik(j));
      const namen: Record<string, string> = {};
      for (const o of orte) {
        const n = o.wikidata ? l.get(o.wikidata) : undefined;
        if (n && !isti(n, o.name) && n.length <= 80) namen[o.id] = n;
      }
      if (Object.keys(namen).length) await rpc("admin_netz_namen_speichern", { p_spiel: karta, p_sprache: j.kod, p_namen: namen });
      setM({ text: t("admin.kn_ok", { n: fmtZahl(Object.keys(namen).length), jezik: j.kod }) });
      await gotovo();
    } catch (e) {
      setM({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft("");
    }
  };
  // 16. 12. 2026 (Kresimir): svi jezici jednim klikom – Wikidata jednim upitom po 50 kolodvora; upisuje se samo naziv koji NEDOSTAJE
  // (postojeći, i ručno ispravljen, ostaje), i samo ako se razlikuje od izvornog
  const sviJezici = async () => {
    if (!orte) return;
    setLaeuft("*");
    setM(null);
    try {
      const { data, error } = await sb().from("netz_texte").select("ort, sprache").eq("karta", karta).not("name", "is", null).neq("name", "").range(0, 49999);
      if (error) throw new Error(error.message);
      const ima = new Set((data ?? []).map((r) => `${r.ort}|${r.sprache}`));
      const l = await wikidataNaziviSvi(orte.filter((o) => o.wikidata).map((o) => o.wikidata!), [...new Set(jezici.map(wikiJezik))]);
      let ukupno = 0, jez = 0;
      for (const j of jezici) {
        const namen: Record<string, string> = {};
        for (const o of orte) {
          const n = o.wikidata ? l.get(o.wikidata)?.get(wikiJezik(j)) : undefined;
          if (n && !ima.has(`${o.id}|${j.kod}`) && !isti(n, o.name) && n.length <= 80) namen[o.id] = n;
        }
        const k = Object.keys(namen).length;
        if (!k) continue;
        await rpc("admin_netz_namen_speichern", { p_spiel: karta, p_sprache: j.kod, p_namen: namen });
        ukupno += k;
        jez++;
      }
      setM({ text: t("admin.kn_svi_ok", { n: fmtZahl(ukupno), j: fmtZahl(jez) }) });
      await gotovo();
    } catch (e) {
      setM({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft("");
    }
  };
  if (!jezici.length) return <p className="a-leise a-klein">{t("admin.kn_nema")}</p>;
  return (
    <div className="a-stapel">
      <Meldung m={m} />
      <div className="a-zeile-rechts">
        <button type="button" className="a-knopf haupt" disabled={!!laeuft || !orte} onClick={sviJezici}>
          {t("admin.kn_svi")}
        </button>
      </div>
      <div className="a-pakete">
        {jezici.map((j) => (
          <div key={j.kod} className="a-stapel a-klein">
            {stand && (
              <span>
                <b>{j.kod}</b>: {stand(j.kod)}
              </span>
            )}
            <button type="button" className="a-knopf klein" disabled={!!laeuft || !orte} onClick={() => preuzmi(j)}>
              {t("admin.kn_knopf", { jezik: j.kod })}
            </button>
          </div>
        ))}
      </div>
      <p className="a-leise a-klein">{t("admin.kn_h")}</p>
    </div>
  );
}

// ---------- 5 tekstovi ----------
export function KartaTekstovi({ karta, izvorni, jezici, stand, gotovo }: { karta: string; izvorni: JezikKarte; jezici: JezikKarte[]; stand?: (kod: string) => string; gotovo: () => Promise<void> }) {
  const spremi = (kod: string) => async (zeilen: Zeile[]) =>
    (await rpc<{ gespeichert: number }>("admin_netz_uebersetzung_speichern", { p_sprache: kod, p_zeilen: zeilen.map((z) => ({ code: z.code, text: z.text })) })).gespeichert;
  return (
    <div className="a-stapel">
      <PromptKorak
        naslov={t("admin.kt_izvorni", { jezik: izvorni.kod })}
        info={t("admin.kt_izvorni_h")}
        stand={stand?.(izvorni.kod)}
        laden={async () => {
          const d = await rpc<NetzNeuPaket>("admin_netz_offen_karta", { p_karta: karta, p_sprache: izvorni.kod, p_limit: 40 });
          return d.zeilen.length ? netzNeuPromptBauen(zielName(izvorni.ui), wikiJezik(izvorni), d) : null;
        }}
        spremi={spremi(izvorni.kod)}
        gotovo={gotovo}
      />
      {jezici.map((j) => (
        <PromptKorak
          key={j.kod}
          naslov={t("admin.kt_prijevod", { jezik: j.kod })}
          stand={stand?.(j.kod)}
          laden={async () => {
            const d = await rpc<NetzPaket>("admin_netz_offen_karta", { p_karta: karta, p_sprache: j.kod, p_limit: 40 });
            return d.zeilen.length ? netzPromptBauen(j.ui, d, j.kod) : null;
          }}
          spremi={spremi(j.kod)}
          gotovo={gotovo}
        />
      ))}
    </div>
  );
}

// ---------- 6 slike ----------
// 81-13 (Kresimir 11. 12. 2026, SAD: „The object exceeded the maximum allowed size“): spremnik „bahnhof“ prima do 2 MB – umanjena slika
// Commonsa (960 px) zna biti veća (PNG, panorama, visoka slika). Takvu sliku preglednik smanji na najviše 960 × 1280 px i spremi kao JPEG
// (85 %, prozirno na bijelom).
const BILD_MAX = 1_500_000;
async function bildFuerSpeicher(blob: Blob): Promise<Blob> {
  if (blob.size <= BILD_MAX) return blob;
  const bmp = await createImageBitmap(blob);
  const s = Math.min(1, 960 / bmp.width, 1280 / bmp.height);
  const c = document.createElement("canvas");
  c.width = Math.max(1, Math.round(bmp.width * s));
  c.height = Math.max(1, Math.round(bmp.height * s));
  const g = c.getContext("2d");
  if (!g) throw new Error("bild_canvas");
  g.fillStyle = "#fff";
  g.fillRect(0, 0, c.width, c.height);
  g.drawImage(bmp, 0, 0, c.width, c.height);
  bmp.close();
  return await new Promise<Blob>((res, rej) => c.toBlob((b) => (b ? res(b) : rej(new Error("bild_jpeg"))), "image/jpeg", 0.85));
}

export function KartaSlike({ karta, gotovo }: { karta: string; gotovo: () => Promise<void> }) {
  const { orte, laden } = useOrte(karta);
  const [laeuft, setLaeuft] = useState(false);
  const [napredak, setNapredak] = useState("");
  const [m, setM] = useState<{ text: string; fehler?: boolean } | null>(null);
  const url = (d: string) => sb().storage.from("bahnhof").getPublicUrl(d).data.publicUrl;

  async function preuzmi() {
    if (!orte) return;
    setLaeuft(true);
    setM(null);
    let nove = 0, bez = 0;
    const preskoceno: string[] = []; // 81-13: greška kod jednog kolodvora ne prekida ostale
    try {
      const mitQ = orte.filter((o) => o.wikidata);
      const fakten = await wikidataFakten(mitQ.map((o) => o.wikidata!));
      const fali = mitQ.filter((o) => !o.bild_datei && fakten.get(o.wikidata!)?.datei);
      const commons = await commonsBilder(fali.map((o) => fakten.get(o.wikidata!)!.datei!));
      for (const [i, o] of mitQ.entries()) {
        setNapredak(t("admin.ks_laeuft", { n: fmtZahl(i + 1), von: fmtZahl(mitQ.length) }));
        const f = fakten.get(o.wikidata!) ?? {};
        const p: Record<string, unknown> = {};
        if (f.einwohner) (p.einwohner = f.einwohner), (p.einwohner_stand = f.einwohner_stand ?? null);
        if (f.hoehe_m != null) p.hoehe_m = f.hoehe_m;
        const c = !o.bild_datei && f.datei ? commons.get(f.datei) : undefined;
        if (c && c.thumb && c.autor && c.lizenz && /jpeg|png|webp/.test(c.mime)) {
          try {
            const r = await fetch(c.thumb);
            if (!r.ok) throw new Error(`HTTP ${r.status}`);
            const blob = await bildFuerSpeicher(await r.blob());
            const ext = blob.type === "image/png" ? "png" : blob.type === "image/webp" ? "webp" : "jpg";
            const pfad = `${o.id}-${Date.now()}.${ext}`;
            const { error } = await sb().storage.from("bahnhof").upload(pfad, blob, { upsert: false, contentType: blob.type || "image/jpeg", cacheControl: "31536000" });
            if (error) throw new Error(error.message);
            Object.assign(p, { bild_datei: pfad, bild_autor: c.autor, bild_lizenz: c.lizenz, bild_lizenz_url: c.lizenz_url || null, bild_seite: c.seite || null });
            nove++;
          } catch (e) {
            preskoceno.push(`${o.name ?? o.id} (${e instanceof Error ? e.message : String(e)})`);
          }
        } else if (!o.bild_datei) bez++;
        if (Object.keys(p).length) await rpc("admin_netz_bild_setzen", { p_karta: karta, p_ort: o.id, p });
      }
      setM({
        text: t("admin.ks_ok", { n: fmtZahl(nove), bez: fmtZahl(bez) }) + (preskoceno.length ? ` ${t("admin.ks_preskoceno", { n: fmtZahl(preskoceno.length), liste: preskoceno.join(", ") })}` : ""),
        fehler: preskoceno.length > 0,
      });
      await laden();
      await gotovo();
    } catch (e) {
      setM({ text: aktionFehler(e), fehler: true });
    } finally {
      setNapredak("");
      setLaeuft(false);
    }
  }
  const odobri = async (o: Ort, da: boolean) => {
    try {
      await rpc("admin_netz_bild_setzen", { p_karta: karta, p_ort: o.id, p: { bild_freigabe: da } });
      await laden();
      await gotovo();
    } catch (e) {
      setM({ text: aktionFehler(e), fehler: true });
    }
  };
  const sSlikom = (orte ?? []).filter((o) => o.bild_datei);
  const cekaju = sSlikom.filter((o) => !o.bild_freigabe);
  const sveOdobri = async () => {
    setLaeuft(true);
    try {
      for (const o of cekaju) await rpc("admin_netz_bild_setzen", { p_karta: karta, p_ort: o.id, p: { bild_freigabe: true } });
      await laden();
      await gotovo();
    } catch (e) {
      setM({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  };

  return (
    <div className="a-stapel">
      <Meldung m={m} />
      <div className="a-zeile-rechts">
        {napredak && <span className="a-leise a-klein">{napredak}</span>}
        <button type="button" className="a-knopf haupt" disabled={laeuft || !orte} onClick={preuzmi}>
          {t("admin.ks_knopf")}
        </button>
      </div>
      <p className="a-leise a-klein">{t("admin.ks_h")}</p>
      {sSlikom.length > 0 && (
        <>
          <div className="a-zeile">
            <b>{t("admin.ks_pregled", { n: fmtZahl(cekaju.length), von: fmtZahl(sSlikom.length) })}</b>
            {cekaju.length > 0 && (
              <button type="button" className="a-knopf klein" disabled={laeuft} onClick={sveOdobri}>
                {t("admin.ks_sve")}
              </button>
            )}
          </div>
          <div className="a-ks-raster">
            {sSlikom.map((o) => (
              <figure key={o.id} className={o.bild_freigabe ? "a-ks-bild an" : "a-ks-bild"}>
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={url(o.bild_datei!)} alt={o.name} loading="lazy" />
                <figcaption className="a-klein">
                  <b>{o.name}</b>
                  <span className="a-leise">
                    {o.bild_autor} · {o.bild_lizenz}
                  </span>
                  <label className="a-zeile">
                    <input type="checkbox" checked={o.bild_freigabe} onChange={(e) => odobri(o, e.target.checked)} /> {t("admin.ks_odobreno")}
                  </label>
                </figcaption>
              </figure>
            ))}
          </div>
        </>
      )}
    </div>
  );
}

// ---------- 79-07 zavičaj igrača (Fahrgast › Heimat) ----------
export function KartaZavicaj({ karta }: { karta: string }) {
  const [n, setN] = useState<number | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [m, setM] = useState<{ text: string; fehler?: boolean } | null>(null);
  const zaehlen = useCallback(async () => {
    const { count, error } = await sb().from("heimat_orte").select("name", { count: "exact", head: true }).eq("land", karta);
    if (error) throw new Error(error.message || "heimat_orte");
    setN(count ?? 0);
  }, [karta]);
  useEffect(() => void zaehlen().catch((e) => setM({ text: aktionFehler(e), fehler: true })), [zaehlen]);
  // 81-10: quelle „plz“ (poštanski brojevi) ili „orte“ (opći popis naselja, bez PLZ – npr. BiH); greška Edgea kao razumljiv tekst (heimat_*)
  const laden = async (quelle: "plz" | "orte") => {
    setLaeuft(true);
    setM(null);
    try {
      const { data, error } = await sb().functions.invoke("fahrt", { body: { aktion: "heimat_laden", land: karta, quelle } });
      if (error) {
        let j: { code?: string; werte?: Record<string, string> } | null = null;
        try {
          j = await (error as { context?: Response }).context?.json();
        } catch {}
        const k = j?.code ? `admin.kz_fehler_${j.code}` : "";
        setM({ text: k && textDa(k) ? t(k, { land: karta, ...(j?.werte ?? {}) }) : aktionFehler(error), fehler: true });
        return;
      }
      setM({ text: t("admin.kz_ok", { orte: fmtZahl(data?.orte ?? 0), regionen: fmtZahl(data?.regionen ?? 0) }) });
      await zaehlen();
    } catch (e) {
      setM({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  };
  return (
    <section className="a-karte a-stapel">
      <h4 className="a-zwischentitel">{t("admin.kz_titel")}</h4>
      <Meldung m={m} />
      <p className="a-klein">
        {n === null ? "…" : n > 0 ? `✅ ${t("admin.kz_stand", { n: fmtZahl(n), land: karta })}` : `⚠️ ${t("admin.kz_nema", { land: karta })}`}
      </p>
      <div className="a-zeile-rechts">
        <button type="button" className="a-knopf" disabled={laeuft} onClick={() => void laden("orte")}>
          {t("admin.kz_knopf_orte")}
        </button>
        <button type="button" className={n ? "a-knopf" : "a-knopf haupt"} disabled={laeuft} onClick={() => void laden("plz")}>
          {t("admin.kz_knopf")}
        </button>
      </div>
      <p className="a-leise a-klein">{t("admin.kz_h")}</p>
      <p className="a-leise a-klein">{t("admin.kz_h_orte")}</p>
    </section>
  );
}
