"use client";
// Sprint 79-05 (Kresimir 10. 12. 2026: „ja radim sam“; AI samo kao prompt): Novi izvor pitanja › korak 5 – prijevod / prilagodba bez Claudea.
// a) polazište: tekst polaznog jezika postaje tekst jezika izvora (admin_izvor_polaziste) · b) prompt po paketu (admin_izvor_paket, lib/izvor.ts)
// → zalijepi → provjera → admin_izvor_prilagodba_speichern (obrađeno = pregledano, qa 'ki'). Velike količine i dalje: Übersetzung › Batch.
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { izvorPrompt, izvorPruefen, zadaniNacin, type IzvorPaket, type Nacin, type Stavka } from "@/lib/izvor";
import { zielName } from "@/lib/uebersetzung";
import PromptKorak from "./PromptKorak";
import { aktionFehler } from "./Protokoll";
import { fmtZahl, t } from "@web/lib/texte";
import { abc } from "@/lib/abc";

type Props = { izvor: string; sprache: string; ed: string; von: string; gotovo: () => Promise<void> };
const opis = (id: string) => zielName(id) + (id.startsWith("sr") ? ", Latin script" : "");

export default function IzvorPrilagodba({ izvor, sprache, ed, von, gotovo }: Props) {
  const [jezici, setJezici] = useState<string[] | null>(null);
  const [polazni, setPolazni] = useState("");
  const [nacin, setNacin] = useState<Nacin | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [m, setM] = useState<{ text: string; fehler?: boolean } | null>(null);
  const paket = useRef<IzvorPaket | null>(null);

  const ladenJezici = useCallback(async () => {
    const { data, error } = await sb().from("katalog_fragen_text").select("sprache").eq("zielgruppe", izvor).eq("edition", ed).range(0, 9999);
    if (error) throw new Error(error.message);
    const l = [...new Set(((data ?? []) as { sprache: string }[]).map((x) => x.sprache))].sort();
    setJezici(l);
    // 81-08: jezik polaznog izvora iz šifre samo kad takvi tekstovi postoje (de-CH ima chd, de-AT at) – inače prvi drugi jezik izvora
    setPolazni((p) => p || (von && l.includes(von.slice(0, 2)) ? von.slice(0, 2) : "") || l.find((x) => x !== sprache) || "");
  }, [izvor, ed, sprache, von]);
  useEffect(() => void ladenJezici().catch((e) => setM({ text: aktionFehler(e), fehler: true })), [ladenJezici]);

  if (!jezici) return null;
  const imaTekst = jezici.includes(sprache);
  const vonId = von || polazni;
  const n = nacin ?? zadaniNacin(izvor, vonId || sprache);

  const polaziste = async () => {
    setLaeuft(true);
    setM(null);
    try {
      const r = await rpc<{ fragen: number; antworten: number }>("admin_izvor_polaziste", { p_izvor: izvor, p_ed: ed, p_von: polazni });
      setM({ text: t("admin.ip_polaziste_ok", { fragen: fmtZahl(r.fragen), antworten: fmtZahl(r.antworten), von: polazni, jezik: sprache }) });
      await ladenJezici();
      await gotovo();
    } catch (e) {
      setM({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  };

  return (
    <div className="a-stapel">
      {m && <p className={m.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{m.text}</p>}
      {!imaTekst ? (
        <section className="a-karte a-stapel">
          <h4 className="a-zwischentitel">{t("admin.ip_polaziste")}</h4>
          <p className="a-leise a-klein">{t("admin.ip_polaziste_h", { jezik: sprache })}</p>
          <div className="a-filter">
            <label>
              <span>{t("admin.ip_polazni")}</span>
              <select value={polazni} onChange={(e) => setPolazni(e.target.value)}>
                {abc(jezici, (j) => j).map((j) => (
                  <option key={j} value={j}>
                    {j}
                  </option>
                ))}
              </select>
            </label>
            <div className="a-zeile-rechts">
              <button type="button" className="a-knopf haupt" disabled={laeuft || !polazni} onClick={polaziste}>
                {t("admin.ip_polaziste_knopf", { von: polazni || "–", jezik: sprache })}
              </button>
            </div>
          </div>
        </section>
      ) : (
        <>
          <div className="a-filter">
            <label className="a-zeile">
              <input type="radio" checked={n === "razlike"} onChange={() => setNacin("razlike")} /> {t("admin.ip_razlike")}
            </label>
            <label className="a-zeile">
              <input type="radio" checked={n === "prijevod"} onChange={() => setNacin("prijevod")} /> {t("admin.ip_prijevod")}
            </label>
          </div>
          <PromptKorak
            key={n}
            naslov={t("admin.ip_naslov", { izvor, ed })}
            info={t(n === "razlike" ? "admin.ip_razlike_h" : "admin.ip_prijevod_h")}
            laden={async () => {
              const d = await rpc<IzvorPaket>("admin_izvor_paket", { p_izvor: izvor, p_ed: ed, p_odgovora: n === "razlike" ? 400 : 200 });
              paket.current = d;
              if (!d.fragen.length) return null;
              setM({ text: t("admin.ip_ostalo", { n: fmtZahl(d.ostalo) }) });
              return izvorPrompt(n, opis(izvor), vonId.length > 2 ? opis(vonId) : vonId || "–", d);
            }}
            pruefen={(antwort) => izvorPruefen(n, antwort, paket.current!)}
            spremi={async (zeilen) => (await rpc<{ fragen: number }>("admin_izvor_prilagodba_speichern", { p_izvor: izvor, p_ed: ed, p_stavke: zeilen.map((z) => z.daten as Stavka) })).fragen}
            gotovo={gotovo}
          />
        </>
      )}
    </div>
  );
}
