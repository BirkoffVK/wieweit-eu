"use client";
// Sprint 57-03 (Kresimir 9. 12. 2026: „sve se mora moći raditi kroz admin“): nova glavna igra (karta) – Sadržaj › Mreža, sklopljeno.
// admin_spiel_neu: oznaka (2 slova), naziv, kratko ime, zemlja karte, jezik, zona, Dan 1, raspon rute, glavna ciljna skupina; igra nastaje
// NEAKTIVNA (aktivira se u postavkama igre kad ima mrežu). Mrežu (kolodvori, veze) prvi put puni Claude iz popisa kolodvora, dalje ovdje.
import { useEffect, useState } from "react";
import { rpc, spielMerken } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { fmtZahl, t, type TextKey } from "@web/lib/texte";

const heute = () => new Date().toISOString().slice(0, 10);

export default function SpielNeu() {
  const [offen, setOffen] = useState(false);
  const [zgs, setZgs] = useState<{ id: string; name: string }[]>([]);
  const [f, setF] = useState({ id: "", name: "", kurz: "", land: "", sprache: "", zeitzone: "", start: heute(), zielgruppe: "", min_km: "", max_km: "", min_luft: "" });
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  useEffect(() => {
    if (offen && !zgs.length) rpc<{ zielgruppen: { id: string; name: string }[] }>("admin_ed_optionen").then((o) => setZgs(o.zielgruppen)).catch(() => {});
  }, [offen, zgs.length]);

  const feld = (k: keyof typeof f, typ = "text") => (
    <label key={k}>
      <span>{t(`admin.sn_${k}` as TextKey)}</span>
      <input type={typ} value={f[k]} onChange={(e) => setF({ ...f, [k]: e.target.value })} />
    </label>
  );

  async function anlegen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      const zahl = (v: string) => Number(v.replace(",", "."));
      const id = await rpc<string>("admin_spiel_neu", {
        p: { id: f.id, name: f.name, kurz: f.kurz, land: f.land.toUpperCase(), sprache: f.sprache, zeitzone: f.zeitzone, start: f.start, zielgruppe: f.zielgruppe,
             trasse: { min_km: zahl(f.min_km), max_km: zahl(f.max_km), min_luft: zahl(f.min_luft) } },
      });
      spielMerken(id); // izbornik igre u zaglavlju pokaže novu igru nakon ponovnog učitavanja
      setMeldung({ text: t("admin.sn_ok", { id }) });
      window.setTimeout(() => window.location.reload(), 1200);
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }

  return (
    <details className="a-karte a-test" open={offen} onToggle={(e) => setOffen((e.target as HTMLDetailsElement).open)}>
      <summary className="a-zwischentitel">{t("admin.sn_titel")}</summary>
      <div className="a-stapel">
        <p className="a-leise a-klein">{t("admin.sn_hinweis")}</p>
        <div className="a-filter">
          {feld("id")}
          {feld("name")}
          {feld("kurz")}
          {feld("land")}
          {feld("sprache")}
          {feld("zeitzone")}
          {feld("start", "date")}
          <label>
            <span>{t("admin.sn_zielgruppe")}</span>
            <select value={f.zielgruppe} onChange={(e) => setF({ ...f, zielgruppe: e.target.value })}>
              <option value="">–</option>
              {zgs.map((z) => (
                <option key={z.id} value={z.id}>
                  {z.id} · {z.name}
                </option>
              ))}
            </select>
          </label>
          {feld("min_km", "number")}
          {feld("max_km", "number")}
          {feld("min_luft", "number")}
        </div>
        <p className="a-leise a-klein">{t("admin.sn_beispiel", { km: fmtZahl(8) })}</p>
        {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
        <div className="a-zeile">
          <button type="button" className="a-knopf haupt" disabled={laeuft || !f.id || !f.name || !f.zielgruppe} onClick={anlegen}>
            {t("admin.sn_anlegen")}
          </button>
        </div>
      </div>
    </details>
  );
}
