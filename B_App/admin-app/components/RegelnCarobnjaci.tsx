"use client";
// Sprint 88-07 (Kresimir 14. 12. 2026): čarobnjaci u igri – admin samo uključuje / isključuje cijeli čarobnjak
// (koraci i tekstovi su u igri i u ui_texte). Uz svaki: koliko ga je prijavljenih igrača već vidjelo.
import { useEffect, useState } from "react";
import { rpc } from "@/lib/admin";
import { zeit } from "@/lib/antworten";
import { fmtZahl, t, textDa, type TextKey } from "@web/lib/texte";

type Car = { id: string; aktiv: boolean; geaendert: string | null; vidjelo: number };

export function RegelnCarobnjaci({ melden }: { melden: (m: { text: string; fehler?: boolean }) => void }) {
  const [liste, setListe] = useState<Car[] | null>(null);
  const [laeuft, setLaeuft] = useState<string | null>(null);
  useEffect(() => {
    rpc<Car[]>("admin_carobnjaci")
      .then(setListe)
      .catch((e) => melden({ text: e instanceof Error ? e.message : String(e), fehler: true }));
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  async function schalten(c: Car) {
    setLaeuft(c.id);
    try {
      setListe(await rpc<Car[]>("admin_carobnjak_aktiv", { p_id: c.id, p_aktiv: !c.aktiv }));
    } catch (e) {
      melden({ text: e instanceof Error ? e.message : String(e), fehler: true });
    } finally {
      setLaeuft(null);
    }
  }

  if (!liste) return null;
  return (
    <section className="a-karte a-regeln" aria-labelledby="a-h-carobnjaci">
      <h3 id="a-h-carobnjaci">{t("admin.car_titel")}</h3>
      <p className="a-leise a-klein">{t("admin.car_hinweis")}</p>
      {liste.map((c) => (
        <div key={c.id} className="a-regel">
          <label htmlFor={`a-car-${c.id}`}>
            <span>{textDa(`admin.car_${c.id}`) ? t(`admin.car_${c.id}` as TextKey) : c.id}</span>
            <span className="a-leise a-klein">
              {t("admin.car_vidjelo", { n: fmtZahl(c.vidjelo) })}
              {c.geaendert ? ` - ${t("admin.app_geaendert_am", { zeit: zeit(c.geaendert) })}` : null}
            </span>
          </label>
          <div className="a-regel-wert">
            <input id={`a-car-${c.id}`} type="checkbox" checked={c.aktiv} disabled={laeuft === c.id} onChange={() => schalten(c)} />
          </div>
        </div>
      ))}
    </section>
  );
}
