"use client";
// Sprint 86-02 (Kresimir 12. 12. 2026): korak „Pozadina“ u čarobnjaku Nova karta – boje zemlje (A, B, C; prijedlog iz kataloga paleta)
// i krajolici (osnovni za cijelu zemlju + po području; Storage bucket „krajolici“, <KARTA>.svg / <KARTA>-<područje>.svg).
// Krajolik je SVG samo sa slojevima <path class="k1…ks"> – boje daje igra (svijetlo i tamno). Bez krajolika igra donji rub ostavlja praznim.
// 13. 12.: IR karta – boje „kao“ karta države (admin_karta_ir_farben), krajolici s karata država (karta_pozadina: ime datoteke) – samo pregled.
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtZahl, t } from "@web/lib/texte";
import { viseZemalja } from "@/lib/orte";

type Pozadina = {
  farben: { a: string; b: string; c: string } | null;
  krajolik: boolean;
  podrucja: { kod: string; regije: string[]; krajolik: boolean; ime?: string }[];
};
const KLASE = new Set(["k1", "k2", "k3", "k4", "kv", "ks"]);
const PUT_D = /^[MmLlHhVvCcSsQqTtAaZz0-9.,\s+-eE]+$/;

// samo <svg viewBox="0 0 1080 200"> s <path class="k…" d="…"> – inače null
function provjeri(txt: string): string | null {
  const doc = new DOMParser().parseFromString(txt, "image/svg+xml");
  const svg = doc.documentElement;
  if (svg.nodeName !== "svg" || svg.getAttribute("viewBox") !== "0 0 1080 200") return null;
  const djeca = [...svg.children];
  if (!djeca.length || djeca.some((el) => el.nodeName !== "path" || !KLASE.has(el.getAttribute("class") ?? "") || !PUT_D.test(el.getAttribute("d") ?? ""))) return null;
  return djeca.map((el) => `<path class="${el.getAttribute("class")}" d="${el.getAttribute("d")}"/>`).join("");
}

function Krajolik({ karta, ime, ima, gotovo, samoPregled }: { karta: string; ime: string; ima: boolean; gotovo: () => void; samoPregled?: boolean }) {
  const [svg, setSvg] = useState("");
  const [stand, setStand] = useState(0);
  const [fehler, setFehler] = useState("");
  const [laedt, setLaedt] = useState(false);
  useEffect(() => {
    if (!ima) return setSvg("");
    const url = sb().storage.from("krajolici").getPublicUrl(`${ime}.svg`).data.publicUrl;
    fetch(`${url}?s=${stand}`)
      .then((r) => (r.ok ? r.text() : ""))
      .then((x) => setSvg((x && provjeri(x)) || ""))
      .catch(() => setSvg(""));
  }, [ime, ima, stand]);
  async function hochladen(datei: File) {
    setFehler("");
    if (datei.size > 50 * 1024) return setFehler(t("admin.pz_nur_svg"));
    const txt = await datei.text();
    if (!provjeri(txt)) return setFehler(t("admin.pz_nur_svg"));
    setLaedt(true);
    try {
      const { error } = await sb().storage.from("krajolici").upload(`${ime}.svg`, datei, { upsert: true, contentType: "image/svg+xml", cacheControl: "3600" });
      if (error) throw new Error(error.message);
      await rpc("admin_krajolik_gespeichert", { p_karta: karta });
      setStand(Date.now());
      gotovo();
    } catch (e) {
      setFehler(aktionFehler(e));
    } finally {
      setLaedt(false);
    }
  }
  return (
    <span className="a-bild-hoch a-pz-krajolik">
      {svg ? (
        <svg className="pz-krajolik a-pz-vorschau" viewBox="0 0 1080 200" preserveAspectRatio="xMidYMax slice" dangerouslySetInnerHTML={{ __html: svg }} />
      ) : (
        <span className="a-leise a-klein">⚠️ {t("admin.pz_fehlt")}</span>
      )}
      {!samoPregled && (
      <label className="a-knopf klein">
        {laedt ? t("allgemein.laedt") : t("admin.bild_hochladen")}
        <input type="file" accept="image/svg+xml,.svg" hidden disabled={laedt} onChange={(e) => e.target.files?.[0] && hochladen(e.target.files[0])} />
      </label>
      )}
      {fehler && <span className="a-klein a-bild-fehler">{fehler}</span>}
    </span>
  );
}

export function KartaPozadina({ karta }: { karta: string }) {
  const [p, setP] = useState<Pozadina | null>(null);
  const [boje, setBoje] = useState({ a: "#888888", b: "#888888", c: "#888888" });
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const ir = viseZemalja(karta); // 87-14a: i kontinent
  const [irBoje, setIrBoje] = useState<{ karta: string; farben: { a: string; b: string; c: string } }[]>([]);
  useEffect(() => {
    if (ir) rpc<typeof irBoje>("admin_karta_ir_farben", { p_karta: karta }).then((x) => setIrBoje(x ?? [])).catch(() => setIrBoje([]));
  }, [ir, karta]);
  const laden = useCallback(
    () =>
      rpc<Pozadina>("karta_pozadina", { p_karta: karta })
        .then((x) => {
          setP(x);
          if (x?.farben) setBoje(x.farben);
        })
        .catch((e) => setMeldung({ text: aktionFehler(e), fehler: true })),
    [karta]
  );
  useEffect(() => {
    laden();
  }, [laden]);
  async function spremi() {
    setLaeuft(true);
    setMeldung(null);
    try {
      setP(await rpc<Pozadina>("admin_karta_farben_setzen", { p_karta: karta, p_a: boje.a, p_b: boje.b, p_c: boje.c }));
      setMeldung({ text: t("admin.pz_gespeichert") });
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      setLaeuft(false);
    }
  }
  if (!p) return <p className="a-leise">{t("allgemein.laedt")}</p>;
  const sve = [
    ...(ir ? [] : [{ ime: karta, naziv: t("admin.pz_osnovni"), ima: p.krajolik }]),
    ...p.podrucja.map((x) => ({ ime: x.ime ?? `${karta}-${x.kod}`, naziv: `${x.kod} · ${x.regije.join(", ")}`, ima: x.krajolik })),
  ];
  const ima = sve.filter((x) => x.ima).length;
  return (
    <div className="a-stapel" style={{ "--pz-a": boje.a, "--pz-b": boje.b, "--pz-b4": boje.b, "--pz-bg": "var(--bg)" } as React.CSSProperties}>
      <div className="a-werkzeuge">
        <h3 className="a-zwischentitel">{t("admin.pz_farben")}</h3>
        <Tipp text={t("admin.pz_h")} label={t("tipp.was_ist", { name: t("admin.ka_s_pozadina") })} />
      </div>
      {ir && <p className="a-leise a-klein">{t("admin.pz_ir_h")}</p>}
      {ir && irBoje.length > 0 && (
        <div className="a-zeile">
          {irBoje.map((x) => (
            <button key={x.karta} type="button" className="a-knopf klein" disabled={laeuft} onClick={() => setBoje(x.farben)}>
              {t("admin.pz_ir_boje", { karta: x.karta })}
            </button>
          ))}
        </div>
      )}
      <div className="a-filter">
        {(["a", "b", "c"] as const).map((k) => (
          <label key={k}>
            <span>{k.toUpperCase()}</span>
            <input type="color" value={boje[k]} onChange={(e) => setBoje({ ...boje, [k]: e.target.value.toUpperCase() })} />
          </label>
        ))}
        <div className="a-zeile-rechts">
          <button type="button" className="a-knopf" disabled={laeuft} onClick={spremi}>
            {t("allgemein.speichern")}
          </button>
        </div>
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-hinweisbox gruen"}>{meldung.text}</p>}
      <h3 className="a-zwischentitel">{t("admin.pz_krajolici", { n: fmtZahl(ima), m: fmtZahl(sve.length) })}</h3>
      <p className="a-leise a-klein">{t("admin.pz_nur_svg")}</p>
      <table className="a-tab a-links a-izd-tab">
        <tbody>
          {sve.map((x) => (
            <tr key={x.ime}>
              <td>{x.naziv}</td>
              <td>
                <Krajolik karta={karta} ime={x.ime} ima={x.ima} gotovo={laden} samoPregled={ir} />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
