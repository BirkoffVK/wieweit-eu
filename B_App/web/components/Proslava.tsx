"use client";
// Sprint 37-08 (odluke Kresimira 26. 11. 2026): proslava novog Erfolga – „1 ili nijedna proslava po danu, ne pretjerivati“.
// Najviša nova razina velika (značka, razina, tekst), ostale kao „+N weitere“; malo konfeta i fanfara; Teilen šalje tekst i poveznicu na
// početnu (23. 12. 2026; prije javna stranica Erfolga), Weiter zatvara. Razine iz duela, grupnog izazova i noćnog
// preračuna slave se pri sljedećoj provjeri (otvaranje igre, promjena prikaza, povratak u karticu, ERFOLGE_PRUEFEN).
// Baza pamti dan proslave (profiles.proslava_tag) i do kada su nove razine viđene (erfolge_gesehen) – erfolge_neu / erfolge_gefeiert.
import { useCallback, useEffect, useRef, useState } from "react";
import { Abzeichen, fuell, stufeName } from "./Erfolge";
import { ANSICHT_EVENT } from "./Konto";
import { klang } from "@/lib/klang";
import { startLink, teilenMeldung, teilenOderKopieren } from "@/lib/teilen";
import { DUELL_EVENT, ERFOLGE_PRUEFEN, SERVER_AKTIV, erfolgeGefeiert, erfolgeNeu, meinFortschritt, type ErfolgNeuZeile, type ErfolgeNeu } from "@/lib/server";
import { heuteDatum } from "@/lib/speicher";
import { t, tn } from "@/lib/texte";

const FERTIG = "wieweit:proslava:tag"; // danas već slavljeno (ovaj preglednik) – bez daljnjih upita do sutra
// 27. 11. 2026 (zahtjev Kresimira): testni gumb u Fahrgastu (samo TESTMODUS) prisilno pokreće proslavu –
// najviša dosegnuta razina igrača iz mein_fortschritt; ne dira bazu (bez erfolge_gefeiert) ni oznaku „danas slavljeno“
// naslov retka: Erfolg „Name · Razina“, stavka zbirke samo ime
const zeilenTitel = (z: ErfolgNeuZeile) => (z.teil ? z.name : [z.name, stufeName(z.stufe)].join(" · "));
export const PROSLAVA_TEST = "wieweit:proslava-test";
async function testDaten(): Promise<ErfolgeNeu | null> {
  const m = await meinFortschritt();
  const fam = (m?.familien ?? []).filter((f) => !f.verdeckt && f.name && f.stufen?.length);
  if (!fam.length) return null;
  const dosegnute = fam.filter((f) => f.stufe > 0);
  const liste: ErfolgNeuZeile[] = [...(dosegnute.length ? dosegnute : fam.slice(0, 1))]
    .sort((a, b) => b.stufe - a.stufe)
    .slice(0, 40)
    .map((f) => {
      const stufe = Math.max(1, f.stufe);
      const prag = f.stufen?.[stufe - 1] ?? null;
      const text = (prag === 1 && f.text_eins ? f.text_eins : f.text) ?? "";
      return { id: f.id, name: f.name ?? "", gruppe: f.gruppe, ikona: f.ikona, teil: false, seite: f.id, stufe, prag, text };
    });
  return { feiern: true, anzahl: liste.length, haupt: liste[0], liste };
}
const KONFETTI = ["#F2B705", "#1C6E8C", "#E8743B", "#3FAD6A", "#B0386E", "#5B3F8C"];

// usred vožnje (pitanja) ne prekidati – zaglavlje vožnje je vidljivo
const imFahrt = () => Array.from(document.querySelectorAll<HTMLElement>(".kopf.fahrt")).some((e) => e.offsetParent !== null);
const heuteFertig = () => {
  try {
    return localStorage.getItem(FERTIG) === heuteDatum();
  } catch {
    return false;
  }
};

export function ProslavaHost() {
  const [neu, setNeu] = useState<ErfolgeNeu | null>(null);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [liste, setListe] = useState(false); // 37-08b: drugi dijalog s popisom svih novih Erfolga
  const zuletzt = useRef(0);
  const weiterRef = useRef<HTMLButtonElement>(null);

  const pruefen = useCallback(async (sofort = false) => {
    if (!SERVER_AKTIV || heuteFertig() || document.hidden) return;
    const jetzt = Date.now();
    if (!sofort && jetzt - zuletzt.current < 20000) return; // najviše jedan upit u 20 s
    zuletzt.current = jetzt;
    try {
      const n = await erfolgeNeu();
      if (!n) return;
      if (!n.feiern) {
        // danas je već bilo proslave (možda na drugom uređaju) – nove razine čekaju sutra
        try {
          localStorage.setItem(FERTIG, heuteDatum());
        } catch {}
        return;
      }
      if (!n.anzahl || !n.haupt) return;
      if (imFahrt()) {
        zuletzt.current = 0; // nakon vožnje opet
        return;
      }
      setNeu(n);
      try {
        localStorage.setItem(FERTIG, heuteDatum());
      } catch {}
      klang("erfolg");
      erfolgeGefeiert(n.bis).catch(() => {});
    } catch {
      /* bez veze – sljedeći put */
    }
  }, []);

  useEffect(() => {
    const prvi = window.setTimeout(() => void pruefen(true), 2500);
    const sofort = () => void pruefen(true);
    const spaeter = () => void pruefen();
    const sichtbar = () => !document.hidden && void pruefen();
    const test = () => {
      testDaten()
        .then((n) => {
          if (n) {
            setNeu(n);
            klang("erfolg");
          }
        })
        .catch(() => {});
    };
    window.addEventListener(PROSLAVA_TEST, test);
    window.addEventListener(ERFOLGE_PRUEFEN, sofort);
    window.addEventListener(ANSICHT_EVENT, spaeter);
    window.addEventListener(DUELL_EVENT, spaeter);
    document.addEventListener("visibilitychange", sichtbar);
    return () => {
      window.clearTimeout(prvi);
      window.removeEventListener(PROSLAVA_TEST, test);
      window.removeEventListener(ERFOLGE_PRUEFEN, sofort);
      window.removeEventListener(ANSICHT_EVENT, spaeter);
      window.removeEventListener(DUELL_EVENT, spaeter);
      document.removeEventListener("visibilitychange", sichtbar);
    };
  }, [pruefen]);

  useEffect(() => {
    if (!neu) setListe(false);
  }, [neu]);

  useEffect(() => {
    if (!neu) return;
    weiterRef.current?.focus();
    const zu = (e: KeyboardEvent) => e.key === "Escape" && setNeu(null);
    document.addEventListener("keydown", zu);
    return () => document.removeEventListener("keydown", zu);
  }, [neu, liste]);

  if (!neu?.haupt) return null;
  const h = neu.haupt;
  const titel = h.teil ? `${h.name}` : `${h.name} · ${stufeName(h.stufe)}`;
  const weitere = neu.anzahl - 1;
  async function teilen() {
    setMeldung(null);
    // 23. 12. 2026 (Kresimir): postignuće je samo povod – poveznica vodi na početnu (wieweit.com, pregled og.png), tekst na jeziku pošiljatelja
    const url = startLink();
    const r = await teilenOderKopieren({ title: t("proslava.teilen_titel"), text: t("proslava.teilen_text", { erfolg: titel }), url });
    setMeldung(teilenMeldung(r));
  }
  if (liste) {
    const zeilen = neu.liste?.length ? neu.liste : [h];
    return (
      <div className="proslava-grund" onClick={(e) => e.target === e.currentTarget && setNeu(null)}>
        <div className="proslava proslava-liste" role="dialog" aria-modal="true" aria-labelledby="proslava-liste-titel">
          <p className="proslava-kopf" id="proslava-liste-titel">
            {tn("proslava.liste_titel", zeilen.length)}
          </p>
          <ul className="pl-zeilen">
            {zeilen.map((z) => (
              <li key={z.id}>
                <Abzeichen ikona={z.ikona} stufe={z.stufe ?? 6} groesse={48} />
                <span>
                  <b>{zeilenTitel(z)}</b>
                  <small className="leise">{z.teil ? t("proslava.neues_andenken") : fuell(z.text, z.prag)}</small>
                </span>
              </li>
            ))}
          </ul>
          <div className="proslava-knoepfe">
            <button className="knopf" onClick={() => setListe(false)}>
              {t("allgemein.zurueck")}
            </button>
            <button className="knopf haupt" ref={weiterRef} onClick={() => setNeu(null)}>
              {t("proslava.weiter")}
            </button>
          </div>
        </div>
      </div>
    );
  }
  return (
    <div className="proslava-grund" onClick={(e) => e.target === e.currentTarget && setNeu(null)}>
      <div className="proslava" role="dialog" aria-modal="true" aria-labelledby="proslava-titel">
        <div className="proslava-konfetti" aria-hidden>
          {Array.from({ length: 18 }, (_, i) => (
            <i key={i} style={{ left: `${(i * 53) % 100}%`, background: KONFETTI[i % KONFETTI.length], animationDelay: `${(i % 6) * 0.12}s` }} />
          ))}
        </div>
        <p className="proslava-kopf">{t(h.teil ? "proslava.neues_andenken" : "proslava.neuer_erfolg")}</p>
        <Abzeichen ikona={h.ikona} stufe={h.stufe ?? 6} groesse={128} />
        <h2 id="proslava-titel">{titel}</h2>
        <p className="leise">{fuell(h.text, h.prag)}</p>
        {weitere > 0 && (
          // 37-08b (odluka Kresimira 27. 11. 2026): proslava je nešto posebno – „+N weitere“ otvara drugi dijalog s popisom svih novih,
          // ne običnu stranicu Erfolge
          <button className="link-knopf" onClick={() => setListe(true)}>
            {tn("proslava.weitere", weitere)}
          </button>
        )}
        <div className="proslava-knoepfe">
          <button className="knopf" onClick={teilen}>
            {t("proslava.teilen")}
          </button>
          <button className="knopf haupt" ref={weiterRef} onClick={() => setNeu(null)}>
            {t("proslava.weiter")}
          </button>
        </div>
        {meldung && <p className="klein leise">{meldung}</p>}
      </div>
    </div>
  );
}
