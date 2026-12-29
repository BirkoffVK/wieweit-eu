"use client";
// Sprint 37-12 (odluke Kresimira 27. 11. 2026, 11:57 i 12:03):
// - AboKarte: kartica Aboa u Fahrgastu – Abo / proba: što uključuje i „Verwalten“; Konto bez Aboa: mirna ponuda (bez skočnog prozora)
// - MeldungenKarte: „moje prijave odgovora“ – stanje kandidata u moderaciji (zadnjih 14 dana), samo kad postoji barem jedna
import { useCallback, useEffect, useState } from "react";
import { Tipp } from "./Tipp";
import { aboGeaendert } from "./Abo";
import { statistikOeffnen } from "./Statistik";
import { ABO_EVENT } from "@/lib/abo";
import { meinStatus, meineMeldungen, probeStarten, type AboStatus, type Meldung } from "@/lib/server";
import { t, tn, fmtDatum, tageBis, textDa } from "@/lib/texte";

const datum = (iso: string) => fmtDatum(iso, { day: "numeric", month: "numeric", year: "numeric" });
const datumKurz = (iso: string) => fmtDatum(iso, { day: "numeric", month: "numeric", timeZone: undefined });

// 90-05: putni dnevnik je kartica na stranici Statistika
const fahrtenbuchZeigen = () => statistikOeffnen("kalender");

// 90-01: u Putniku (blok „Konto & Abo“) bez poveznica na statistiku i putni dnevnik (`ohneLinks`)
export function AboKarte({ onAbo, ohneLinks = false }: { onAbo: () => void; ohneLinks?: boolean }) {
  const [st, setSt] = useState<AboStatus | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const laden = useCallback(() => meinStatus().then(setSt).catch(() => setSt(null)), []);
  useEffect(() => {
    laden();
    window.addEventListener(ABO_EVENT, laden);
    return () => window.removeEventListener(ABO_EVENT, laden);
  }, [laden]);

  if (!st || !st.angemeldet) return null;
  const abo = st.abo?.aktiv ? st.abo : null;
  const familie = !abo && st.familie?.aktiv ? st.familie : null; // član obitelji: st.abo je samo vlastita pretplata (Test 28. 12. 2026)
  const probe = !abo && !familie && st.probe?.aktiv ? st.probe : null;
  const aktiv = !!abo || !!familie || !!probe;

  async function testen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await probeStarten();
      aboGeaendert();
      laden();
    } catch (e) {
      setMeldung(e instanceof Error ? e.message : String(e));
    } finally {
      setLaeuft(false);
    }
  }

  let zustand: string | null = null;
  if (abo?.gekuendigt_zum) zustand = t("abokarte.endet", { d: datum(abo.gekuendigt_zum) });
  else if (abo?.bis) zustand = t("abokarte.bis", { d: datum(abo.bezahlt_bis ?? abo.bis) }); // plaćeno do; „bis“ ima 3 dana rezerve
  else if (familie?.gekuendigt_zum) zustand = t("abokarte.endet", { d: datum(familie.gekuendigt_zum) });
  else if (probe?.bis) zustand = tn("abokarte.probe", tageBis(probe.bis));

  return (
    <div className={aktiv ? "kasten abo-karte an" : "kasten abo-karte"}>
      <div className="ak-kopf">
        {/* 2. 12. 2026 (snimka mobitela): naslov i datum lijevo jedan ispod drugog, gumb desno u istom redu */}
        <span className="ak-titel">
          <b>{t(aktiv ? "abokarte.titel_abo" : "abokarte.titel_ohne")}</b>
          {zustand && <span className="leise klein">{zustand}</span>}
        </span>
        <span className="ak-knoepfe">
          {aktiv ? (
            <button className="knopf klein" onClick={onAbo}>
              {t("abokarte.verwalten")}
            </button>
          ) : (
            <>
              <button className="knopf haupt klein" onClick={onAbo}>
                {t("stat2.abo_frei")}
              </button>
              {st.probe_moeglich && (
                <button className="knopf klein" disabled={laeuft} onClick={testen}>
                  {t("stat2.probe")}
                </button>
              )}
            </>
          )}
        </span>
      </div>
      {!ohneLinks && (
        <div className="ak-liste">
          <button className="link-knopf klein" onClick={() => statistikOeffnen()}>
            {t("abokarte.statistik")} ›
          </button>
          <button className="link-knopf klein" onClick={fahrtenbuchZeigen}>
            {t("abokarte.fahrtenbuch")} ›
          </button>
        </div>
      )}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
  );
}

const STATUS: Record<Meldung["status"], { key: "meldung.pending" | "meldung.ok" | "meldung.nein"; cls: string }> = {
  pending: { key: "meldung.pending", cls: "offen" },
  heute: { key: "meldung.ok", cls: "ok" },
  dauerhaft: { key: "meldung.ok", cls: "ok" },
  alias: { key: "meldung.ok", cls: "ok" },
  falsch: { key: "meldung.nein", cls: "nein" },
};

export function MeldungenKarte() {
  const [liste, setListe] = useState<Meldung[]>([]);
  useEffect(() => {
    meineMeldungen()
      .then(setListe)
      .catch(() => setListe([]));
  }, []);
  if (!liste.length) return null;
  return (
    <div className="kasten meld-karte" id="fg-meldungen">
      <h3 className="meld-titel">
        {t("meldung.titel")} <Tipp text={t("tipp.meldungen")} label={t("tipp.was_ist", { name: t("meldung.titel") })} />
      </h3>
      <ul>
        {liste.map((m, i) => {
          const s = STATUS[m.status] ?? STATUS.pending;
          return (
            <li key={i}>
              <span className="meld-text">{t("meldung.zitat", { t: m.text })}</span>
              <span className={`meld-status ${s.cls}`}>{t(s.key)}</span>
              <span className="leise klein meld-info">
                {m.frage} · {datumKurz(m.d)}
                {s.cls === "ok" && m.antwort && m.antwort !== m.text ? ` · ${t("meldung.als", { a: m.antwort })}` : ""}
                {/* 65-04a: razlog je kod s popisa → tekst na jeziku igrača (slobodni tekst moderacije se nikad ne prikazuje) */}
                {s.cls === "nein" && m.grund && textDa(`moderation.grund_${m.grund}`) ? ` · ${t(`moderation.grund_${m.grund}` as Parameters<typeof t>[0])}` : ""}
              </span>
            </li>
          );
        })}
      </ul>
    </div>
  );
}
