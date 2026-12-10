"use client";
// Sprint 45-01c2: Betrieb › Regeln › Erfolge – obitelji Erfolga po skupinama (naziv, tekst, pragovi Holz → Diamant, Bahnpunkte po razini,
// geheim / aktiv). Uređuje se jedan po jedan („Bearbeiten“ → obrazac → „Speichern“), nakon spremanja „… · Rückgängig“.
// Baza: admin_erfolge / admin_erfolg_setzen (kao stari admin). Odluka Kresimira 29. 11. 2026: promjene vrijede za buduće događaje,
// osvojeno ostaje – nema preračuna cijele baze.
// Tekstovi Erfolga na drugim jezicima (erfolg_texte, 44-09) zasad samo u starom adminu – dolaze s prijevodom admina na kraju Sprinta 45.
import { useState } from "react";
import { rpc } from "@/lib/admin";
import { fmtZahl, t, textDa } from "@web/lib/texte";
import { BildHochladen } from "./BildHochladen";

export type Familie = {
  id: string;
  gruppe: string;
  name: string;
  text: string;
  text_eins: string | null;
  hinweis: string | null;
  sammlung: string | null;
  metrik: string;
  stufen: number[];
  punkte: number[];
  geheim: boolean;
  aktiv: boolean;
  ikona?: string | null; // 78-00j: slika u Storageu (bucket erfolge) – bez upisa = šifra obitelji
  erreicht: Record<string, number> | null;
};
export type ErfolgeDaten = {
  familien: Familie[];
  konfig: Record<string, number>;
  stufen_beispiel: { nr: number; ab: number }[] | null;
  spieler: number;
};
export type Melden = (m: { text: string; fehler?: boolean; zurueck?: () => void }) => void;

const GRUPPEN = ["fahren", "wissen", "karte", "duell", "gemeinsam", "zuege", "geheim"];
const liste = (s: string) => s.split(/[,;\s·]+/).filter(Boolean).map(Number);
// tekst iz datoteke jezika po ključu iz baze (naziv skupine, greška); bez teksta – zamjena
const tOder = (key: string, ersatz: string) => (textDa(key) ? t(key) : ersatz);
const fehlerText = (e: unknown) => {
  const m = e instanceof Error ? e.message : String(e);
  return tOder(`admin.ef_fehler_${m}`, m);
};

type Felder = { name: string; text: string; text_eins: string; hinweis: string; stufen: string; punkte: string; geheim: boolean; aktiv: boolean };
const felderVon = (f: Familie): Felder => ({
  name: f.name ?? "",
  text: f.text ?? "",
  text_eins: f.text_eins ?? "",
  hinweis: f.hinweis ?? "",
  stufen: (f.stufen ?? []).join(", "),
  punkte: (f.punkte ?? []).join(", "),
  geheim: !!f.geheim,
  aktiv: !!f.aktiv,
});
const paket = (id: string, x: Felder) => ({ id, name: x.name, text: x.text, text_eins: x.text_eins, hinweis: x.hinweis, stufen: liste(x.stufen), punkte: liste(x.punkte), geheim: x.geheim, aktiv: x.aktiv });

export function ErfolgeKarten({ daten, setDaten, melden }: { daten: ErfolgeDaten; setDaten: (d: ErfolgeDaten) => void; melden: Melden }) {
  const [offen, setOffen] = useState<string | null>(null); // id Erfolga koji se uređuje
  const [x, setX] = useState<Felder | null>(null);
  const [laeuft, setLaeuft] = useState(false);

  const schreiben = async (p: ReturnType<typeof paket>, name: string, vorher?: ReturnType<typeof paket>) => {
    setLaeuft(true);
    try {
      setDaten(await rpc<ErfolgeDaten>("admin_erfolg_setzen", { p }));
      setOffen(null);
      melden({ text: t("admin.ef_gespeichert", { name }), zurueck: vorher ? () => schreiben(vorher, name) : undefined });
    } catch (e) {
      melden({ text: fehlerText(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  };

  return (
    <>
      {GRUPPEN.map((g) => {
        const zeilen = daten.familien.filter((f) => f.gruppe === g);
        if (!zeilen.length) return null;
        return (
          <section key={g} className="a-karte a-regeln" aria-labelledby={`a-h-erfolge-${g}`}>
            <h3 id={`a-h-erfolge-${g}`}>
              {t("admin.app_erfolge_gruppe", { name: tOder(`admin.ef_g_${g}`, g) })}
            </h3>
            {zeilen.map((f) => {
              const erreicht = Object.entries(f.erreicht ?? {}).map(([s, n]) => `${s}: ${fmtZahl(n)}`).join(" · ");
              return (
                <div key={f.id} className={`a-erfolg${f.aktiv ? "" : " aus"}`}>
                  <div className="a-erfolg-kopf">
                    <div>
                      <b>{f.name}</b>{" "}
                      <span className="a-leise a-klein">
                        {f.metrik}
                        {f.sammlung ? ` · ${t("admin.ef_teil")}` : ""}
                        {f.geheim ? ` · ${t("admin.ef_col_geheim")}` : ""}
                        {f.aktiv ? "" : ` · ${t("admin.app_inaktiv")}`}
                      </span>
                      <div className="a-klein">{f.text}</div>
                      <BildHochladen bucket="erfolge" ime={f.ikona || f.id} />
                      <div className="a-leise a-klein">
                        {t("admin.ef_col_stufen")}: {(f.stufen ?? []).join(" · ")} — {t("admin.ef_col_punkte")}: {(f.punkte ?? []).join(" · ")}
                      </div>
                      {erreicht && (
                        <div className="a-leise a-klein">
                          {t("admin.ef_col_erreicht")}: {erreicht}
                        </div>
                      )}
                    </div>
                    {offen !== f.id && (
                      <button
                        type="button"
                        className="a-knopf klein"
                        onClick={() => {
                          setOffen(f.id);
                          setX(felderVon(f));
                        }}
                      >
                        {t("admin.app_bearbeiten")}
                      </button>
                    )}
                  </div>
                  {offen === f.id && x && (
                    <form
                      className="a-erfolg-form"
                      onSubmit={(e) => {
                        e.preventDefault();
                        schreiben(paket(f.id, x), x.name || f.name, paket(f.id, felderVon(f)));
                      }}
                    >
                      <label>
                        <span>{t("admin.ef_col_name")}</span>
                        <input value={x.name} maxLength={60} onChange={(e) => setX({ ...x, name: e.target.value })} />
                      </label>
                      <label>
                        <span>{t("admin.ef_col_text")}</span>
                        <input value={x.text} maxLength={200} onChange={(e) => setX({ ...x, text: e.target.value })} />
                      </label>
                      {!f.sammlung && (
                        <label>
                          <span>{t("admin.ef_col_text_eins")}</span>
                          <input value={x.text_eins} maxLength={200} onChange={(e) => setX({ ...x, text_eins: e.target.value })} />
                        </label>
                      )}
                      {x.geheim && (
                        <label>
                          <span>{t("admin.ef_col_hinweis")}</span>
                          <input value={x.hinweis} maxLength={120} onChange={(e) => setX({ ...x, hinweis: e.target.value })} />
                        </label>
                      )}
                      <label>
                        <span>{t("admin.ef_col_stufen")}</span>
                        <input value={x.stufen} inputMode="numeric" onChange={(e) => setX({ ...x, stufen: e.target.value })} />
                      </label>
                      <label>
                        <span>{t("admin.ef_col_punkte")}</span>
                        <input value={x.punkte} inputMode="numeric" onChange={(e) => setX({ ...x, punkte: e.target.value })} />
                      </label>
                      <div className="a-erfolg-haken">
                        <label>
                          <input type="checkbox" checked={x.geheim} onChange={(e) => setX({ ...x, geheim: e.target.checked })} /> {t("admin.ef_col_geheim")}
                        </label>
                        <label>
                          <input type="checkbox" checked={x.aktiv} onChange={(e) => setX({ ...x, aktiv: e.target.checked })} /> {t("admin.ef_col_aktiv")}
                        </label>
                        <span className="a-luecke" />
                        <button type="button" className="a-knopf klein" onClick={() => setOffen(null)} disabled={laeuft}>
                          {t("allgemein.abbrechen")}
                        </button>
                        <button type="submit" className="a-knopf klein haupt" disabled={laeuft}>
                          {t("admin.es_speichern")}
                        </button>
                      </div>
                    </form>
                  )}
                </div>
              );
            })}
          </section>
        );
      })}
    </>
  );
}
