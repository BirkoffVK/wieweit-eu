"use client";
// Sprint 74-05 (Kresimir 9. 12. 2026: „ovaj dijalog i ostali trebaju biti naš dijalog“): vlastiti dijalog admina umjesto
// window.confirm / window.prompt. frage(tekst) → Promise<boolean>, eingabe(tekst, vrijednost) → Promise<string | null>.
// DialogWurzel je jednom u ljusci (Shell); izgled kao dijalog igre (<dialog>, pozadina zatamnjena).
import { useEffect, useRef, useState } from "react";
import { t } from "@web/lib/texte";

type Auftrag = { text: string; wert?: string; ja?: string; eingabe: boolean; fertig: (x: boolean | string | null) => void };
let oeffnen: ((a: Auftrag) => void) | null = null;

export function frage(text: string, ja?: string): Promise<boolean> {
  return new Promise((res) => {
    if (!oeffnen) return res(false);
    oeffnen({ text, ja, eingabe: false, fertig: (x) => res(x === true) });
  });
}

export function eingabe(text: string, wert = ""): Promise<string | null> {
  return new Promise((res) => {
    if (!oeffnen) return res(null);
    oeffnen({ text, wert, eingabe: true, fertig: (x) => res(typeof x === "string" ? x : null) });
  });
}

export function DialogWurzel() {
  const ref = useRef<HTMLDialogElement>(null);
  const [a, setA] = useState<Auftrag | null>(null);
  const [wert, setWert] = useState("");
  useEffect(() => {
    oeffnen = (x) => {
      setWert(x.wert ?? "");
      setA(x);
    };
    return () => {
      oeffnen = null;
    };
  }, []);
  useEffect(() => {
    if (a && ref.current && !ref.current.open) ref.current.showModal();
  }, [a]);
  const zu = (x: boolean | string | null) => {
    const f = a?.fertig;
    ref.current?.close();
    setA(null);
    f?.(x);
  };
  const nein = () => zu(a?.eingabe ? null : false);

  return (
    <dialog ref={ref} className="a-dialog" aria-modal="true" onCancel={(e) => (e.preventDefault(), nein())}>
      {a && (
        <form className="a-stapel" onSubmit={(e) => (e.preventDefault(), zu(a.eingabe ? wert : true))}>
          <p className="a-dialog-text">{a.text}</p>
          {a.eingabe && <input className="a-eingabe" autoFocus value={wert} onChange={(e) => setWert(e.target.value)} />}
          <div className="a-zeile a-dialog-knoepfe">
            <button type="button" className="a-knopf" onClick={nein}>
              {t("allgemein.abbrechen")}
            </button>
            <button type="submit" className="a-knopf haupt" autoFocus={!a.eingabe}>
              {a.ja ?? t("allgemein.ok")}
            </button>
          </div>
        </form>
      )}
    </dialog>
  );
}
