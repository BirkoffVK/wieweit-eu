"use client";
// Sprint 78-08 (Č5 Novo izdanje pitanja, npr. ed_03 za izvor): redoslijed koji se inače zaboravlja – pitanja, odgovori, nazivi grupa,
// varijante, odobrenje, izdanje gotovo, igre prebaciti na novo izdanje, novi krug paketa, raspored „zamijeni od datuma“.
// Stanje iz baze (admin_izvor_stand). Izdanja su zajednička svim izvorima (katalog_editionen); novo: admin_izdanje_neu.
// Pitanja u izdanje: Editor (premjesti iz drugog izdanja – admin_ed_umziehen) ili 79-06: nova pitanja promptom (IzdanjePitanja).
import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { Carobnjak, useKorak, type KorakStanje } from "./Carobnjak";
import { frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import RazlikovneRijeci from "./RazlikovneRijeci";
import IzdanjePitanja from "./IzdanjePitanja";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t, textDa, type TextKey } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Zg = { id: string; name: string; sprache: string; gebiet: string };
type Izd = { edition: string; fragen: number; mit_text: number; odobreno: number; ohne_antworten: number; neodobreno_po_grupi: Record<string, number>; status: string; duel: number; duel_status: string };
type Stand = { izvor: Zg; jezik: string; izdanja: Izd[]; gruppen_namen: number };
type Igra = { kod: string; naziv: string; aktiv: boolean; quellen: { quelle: string; izdanje: string }[] | null };

const SCHRITTE: TextKey[] = [
  "admin.izn_s_izdanje",
  "admin.izn_s_pitanja",
  "admin.izn_s_odgovori",
  "admin.iz_s_grupe",
  "admin.izn_s_varijante",
  "admin.iz_s_odobrenje",
  "admin.iz_s_gotovo",
  "admin.izn_s_igre",
  "admin.izn_s_paketi",
  "admin.izn_s_raspored",
];
const ZIEL = 168; // 24 grupe × 7 pitanja
const GRUPEN_NAMEN = 168;
const znak = (x: KorakStanje) => (x === "gotovo" ? "✅" : x === "nedostaje" ? "⚠️" : x === "ceka" ? "⏳" : "");
const fehlerText = (e: unknown) => {
  const m = (e instanceof Error ? e.message : String(e)).replace(/^.*?izdanje:(\w+).*$/, "$1");
  const k: string = `admin.izd_fehler_${m}`;
  return textDa(k) ? t(k) : aktionFehler(e);
};

export default function Izdanje() {
  const [korak, setKorak] = useKorak(SCHRITTE.length);
  const [zgs, setZgs] = useState<Zg[]>([]);
  const [izvor, setIzvor] = useState("");
  const [ed, setEd] = useState("");
  const [stand, setStand] = useState<Stand | null>(null);
  const [igre, setIgre] = useState<Igra[]>([]);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);

  const grund = useCallback(async () => {
    const [z, i] = await Promise.all([
      sb().from("zielgruppen").select("id, name, sprache, gebiet").order("sortierung"),
      sb().from("igre").select("kod, naziv, aktiv, quellen").order("reihenfolge").order("nr"),
    ]);
    for (const x of [z, i]) if (x.error) throw new Error(x.error.message);
    setZgs((z.data ?? []) as Zg[]);
    setIgre((i.data ?? []) as Igra[]);
  }, []);
  useEffect(() => {
    const u = new URLSearchParams(window.location.search);
    if (u.get("izvor")) setIzvor(u.get("izvor")!);
    if (u.get("izdanje")) setEd(u.get("izdanje")!);
    grund().catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [grund]);
  const standLaden = useCallback(async (id: string) => setStand(await rpc<Stand>("admin_izvor_stand", { p_id: id })), []);
  useEffect(() => {
    if (!izvor) return;
    setStand(null);
    standLaden(izvor).catch((e) => setMeldung({ text: aktionFehler(e), fehler: true }));
  }, [izvor, standLaden]);
  const s = stand?.izvor.id === izvor ? stand : null;
  const iz = s?.izdanja.find((x) => x.edition === ed) ?? null;

  async function radnja(f: () => Promise<string>) {
    setLaeuft(true);
    setMeldung(null);
    try {
      const text = await f();
      await grund();
      if (izvor) await standLaden(izvor);
      setMeldung({ text });
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  const neuesIzdanje = async () => {
    if (!(await frage(t("admin.izn_neu_frage"), t("admin.izn_neu_knopf")))) return;
    await radnja(async () => {
      const e = await rpc<{ edition: string; name: string }>("admin_izdanje_neu", { p_name: null });
      setEd(e.edition);
      return t("admin.izn_neu_ok", { ed: e.name });
    });
  };
  const freigabe = () =>
    radnja(async () => t("admin.iz_odobreno_ok", { n: fmtZahl((await rpc<{ n: number }>("admin_ed_freigabe_skupno", { p_zielgruppe: izvor, p_edition: ed, p_gruppe: null, p_freigabe: true })).n) }));
  const gotovo = (art: "fahren" | "duell") =>
    radnja(async () => {
      if (art === "fahren") await rpc("admin_izdanje_status_setzen", { p_zielgruppe: izvor, p_edition: ed, p_status: "fertig" });
      else await rpc("admin_duell_izdanje_status_setzen", { p_zielgruppe: izvor, p_edition: `ed_${ed}`, p_status: "fertig" });
      return t("admin.iz_gotovo_ok");
    });
  // igra: izdanje ovog izvora u quellen zamijeni novim
  const prebaci = (g: Igra) =>
    radnja(async () => {
      const q = (g.quellen ?? []).map((x) => (x.quelle === izvor ? { quelle: izvor, izdanje: ed } : x));
      await rpc("admin_igra_speichern", { p_igra: g.kod, p: { quellen: q } });
      return t("admin.izn_igra_ok", { igra: g.kod, ed });
    });
  const paketi = (g: Igra) =>
    radnja(async () => {
      const r = await rpc<{ krugovi: { pakete: number }[] }>("admin_pakete_igra", { p_igra: g.kod });
      return t("admin.rsp_pakete_neu_ok", { n: fmtZahl((r?.krugovi ?? []).reduce((a, k) => a + (k.pakete ?? 0), 0)) });
    });

  const koriste = igre.filter((g) => (g.quellen ?? []).some((q) => q.quelle === izvor));
  const naNovom = koriste.filter((g) => (g.quellen ?? []).some((q) => q.quelle === izvor && q.izdanje === ed));
  const stanja: KorakStanje[] =
    s && iz
      ? [
          "gotovo",
          iz.fragen >= ZIEL ? "gotovo" : "nedostaje",
          iz.fragen > 0 && !iz.ohne_antworten ? "gotovo" : "nedostaje",
          s.gruppen_namen >= GRUPEN_NAMEN ? "gotovo" : "nedostaje",
          null,
          iz.fragen > 0 && iz.odobreno >= iz.fragen ? "gotovo" : "nedostaje",
          iz.status === "fertig" ? "gotovo" : "nedostaje",
          koriste.length && naNovom.length === koriste.length ? "gotovo" : "nedostaje",
          null,
          null,
        ]
      : [];

  return (
    <Gruppe>
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.izn_titel")}</h2>
        <Tipp text={t("admin.izn_tipp")} label={t("tipp.was_ist", { name: t("admin.izn_titel") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <Carobnjak
        koraci={SCHRITTE.map((k, i) => ({ naslov: t(k), stanje: stanja[i] ?? null }))}
        korak={korak}
        setKorak={setKorak}
        slobodno={!!iz}
        laeuft={laeuft}
        izbor={korak > 1 && s ? <span><b>{t("admin.td_izabrano")}:</b> {s.izvor.id} · ed_{ed}</span> : undefined}
        dalje={{ ok: korak === 1 ? !!iz : true }}
      >
        {/* 1 – izvor i izdanje */}
        {korak === 1 && (
          <>
            <div className="a-filter">
              <label>
                <span>{t("admin.iz_s_izvor")}</span>
                <select value={izvor} onChange={(e) => setIzvor(e.target.value)}>
                  <option value="">–</option>
                  {abc(zgs, (z) => z.id).map((z) => (
                    <option key={z.id} value={z.id}>
                      {z.id} · {z.name}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                <span>{t("admin.iz_f_izdanje")}</span>
                <select value={ed} onChange={(e) => setEd(e.target.value)} disabled={!s}>
                  <option value="">–</option>
                  {(s?.izdanja ?? []).map((x) => (
                    <option key={x.edition} value={x.edition}>
                      ed_{x.edition} · {t("admin.iz_fragen_n", { n: fmtZahl(x.fragen) })}
                    </option>
                  ))}
                </select>
              </label>
              <div className="a-zeile-rechts">
                <button type="button" className="a-knopf" disabled={laeuft} onClick={neuesIzdanje}>
                  {t("admin.izn_neu_knopf")}
                </button>
              </div>
            </div>
            <p className="a-leise a-klein">{t("admin.izn_izdanje_h")}</p>
          </>
        )}

        {korak > 1 && !iz && <p className="a-leise">{t("allgemein.laedt")}</p>}

        {/* 2 – pitanja */}
        {korak === 2 && iz && (
          <>
            <ul className="a-klein">
              <li>
                {znak(stanja[1])} {t("admin.izn_pitanja", { n: fmtZahl(iz.fragen), ziel: fmtZahl(ZIEL) })}
              </li>
            </ul>
            <p className="a-leise a-klein">{t("admin.izn_pitanja_h", { izvor, ed })}</p>
            {s && <IzdanjePitanja key={izvor + ed} izvor={izvor} sprache={s.izvor.sprache} ed={ed} gotovo={() => standLaden(izvor)} />}
            <Link className="a-knopf klein" href={`/editor/katalog/?zg=${encodeURIComponent(izvor)}`}>
              {t("admin.ed_katalog")}
            </Link>
          </>
        )}

        {/* 3 – odgovori */}
        {korak === 3 && iz && (
          <>
            <ul className="a-klein">
              <li>
                {znak(stanja[2])} {t("admin.izn_odgovori", { n: fmtZahl(iz.ohne_antworten) })}
              </li>
            </ul>
            <Link className="a-knopf klein" href={`/editor/katalog/?zg=${encodeURIComponent(izvor)}&ed=${ed}`}>
              {t("admin.ed_katalog")}
            </Link>
          </>
        )}

        {/* 4 – nazivi grupa */}
        {korak === 4 && s && (
          <>
            <ul className="a-klein">
              <li>
                {znak(stanja[3])} {t("admin.iz_grupe", { n: fmtZahl(s.gruppen_namen), von: fmtZahl(GRUPEN_NAMEN) })}
              </li>
            </ul>
            <Link className="a-knopf klein" href="/editor/gruppen/">
              {t("admin.gr_titel")}
            </Link>
          </>
        )}

        {/* 5 – varijante (ostali izvori: kopija izdanja kroz Č3) */}
        {korak === 5 && s && (
          <>
            <p className="a-leise a-klein">{t("admin.izn_varijante_h", { izvor, ed })}</p>
            <ul className="a-stapel a-klein">
              {zgs
                .filter((z) => z.id !== izvor)
                .map((z) => (
                  <li key={z.id}>
                    <b>{z.id}</b> · {z.name} · <Link href={`/carobnjaci/izvor/?izvor=${encodeURIComponent(z.id)}&korak=2`}>{t("admin.izn_varijante_link")}</Link>
                  </li>
                ))}
            </ul>
          </>
        )}

        {/* 6 – odobrenje */}
        {korak === 6 && iz && (
          <>
            <p className="a-leise a-klein">{t("admin.iz_odobrenje_h", { n: fmtZahl(iz.odobreno), von: fmtZahl(iz.fragen) })}</p>
            <div className="a-zeile-rechts">
              <Link className="a-knopf klein" href={`/editor/katalog/?zg=${encodeURIComponent(izvor)}&ed=${ed}`}>
                {t("admin.ed_katalog")}
              </Link>
              <button type="button" className="a-knopf" disabled={laeuft || iz.odobreno >= iz.fragen} onClick={freigabe}>
                {t("admin.iz_odobri_sve")}
              </button>
            </div>
          </>
        )}

        {/* 7 – izdanje gotovo */}
        {korak === 7 && iz && (
          <div className="a-stapel">
            {/* 92-07: razlikovne riječi nakon dopune odgovora – prije „Izdanje gotovo“ */}
            {s && <RazlikovneRijeci zielgruppe={s.izvor.id} />}
            <ul className="a-stapel a-klein">
              <li>
                {znak(iz.status === "fertig" ? "gotovo" : "nedostaje")} {t("admin.iz_gotovo_fahren", { ed })}{" "}
                {iz.status !== "fertig" && (
                  <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => gotovo("fahren")}>
                    {t("admin.iz_gotovo_knopf")}
                  </button>
                )}
              </li>
              {iz.duel > 0 && (
                <li>
                  {znak(iz.duel_status === "fertig" ? "gotovo" : "nedostaje")} {t("admin.izn_duel", { n: fmtZahl(iz.duel) })}{" "}
                  {iz.duel_status !== "fertig" && (
                    <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => gotovo("duell")}>
                      {t("admin.iz_gotovo_knopf")}
                    </button>
                  )}
                </li>
              )}
            </ul>
          </div>
        )}

        {/* 8 – igre: prebaci na novo izdanje */}
        {korak === 8 && iz && (
          <>
            {!koriste.length && <p className="a-hinweisbox">{t("admin.izn_igre_keine", { izvor })}</p>}
            <ul className="a-stapel a-klein">
              {koriste.map((g) => {
                const sad = (g.quellen ?? []).find((q) => q.quelle === izvor)?.izdanje;
                return (
                  <li key={g.kod}>
                    {znak(sad === ed ? "gotovo" : "nedostaje")} <b>{g.kod}</b> · {g.naziv} · ed_{sad}{" "}
                    {sad !== ed && (
                      <button type="button" className="a-knopf klein" disabled={laeuft || iz.status !== "fertig"} onClick={() => prebaci(g)}>
                        {t("admin.izn_igra_knopf", { ed })}
                      </button>
                    )}
                  </li>
                );
              })}
            </ul>
            {iz.status !== "fertig" && <p className="a-leise a-klein">{t("admin.iz_igra_tek_gotovo")}</p>}
          </>
        )}

        {/* 9 – paketi (novi krug iz novog izdanja) */}
        {korak === 9 && iz && (
          <>
            <p className="a-leise a-klein">{t("admin.izn_paketi_h")}</p>
            <ul className="a-stapel a-klein">
              {naNovom.map((g) => (
                <li key={g.kod}>
                  <b>{g.kod}</b> · {g.naziv}{" "}
                  <button type="button" className="a-knopf klein" disabled={laeuft} onClick={() => paketi(g)}>
                    {t("admin.rsp_pakete_slozi")}
                  </button>
                </li>
              ))}
            </ul>
            {!naNovom.length && <p className="a-hinweisbox">{t("admin.izn_paketi_keine")}</p>}
          </>
        )}

        {/* 10 – raspored */}
        {korak === 10 && (
          <>
            <p className="a-hinweisbox">{t("admin.izn_raspored_h")}</p>
            <Link className="a-knopf klein" href="/inhalte/spielplan/">
              {t("admin.rsp_tab")}
            </Link>
          </>
        )}
      </Carobnjak>
    </Gruppe>
  );
}
