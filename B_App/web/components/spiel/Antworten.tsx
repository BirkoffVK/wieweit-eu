"use client";
// Sprint 12 – popis svih valjanih odgovora pitanja i kandidatura nepriznatog upisa (iz starog Spiel.tsx; 04a).
import { useState } from "react";
import { FahrzeugBild } from "../FahrzeugBild";
import type { Ergebnis, Frage } from "@/lib/typen";
import { normalisieren } from "@/lib/erkennen";
import { fahrzeugFuer } from "@/lib/netz";
import { kmFuer } from "@/lib/fahrt";
import { D } from "@/lib/spieldaten";
import { Tipp } from "../Tipp";

import { t, fmtZahl, tId } from "@/lib/texte";
// svi valjani odgovori jednog pitanja (vozilo, km na ovoj trasi), igračev označen; pretraga
export function AntwortListe({
  f,
  e,
  faktor,
  einreichen,
}: {
  f: Frage;
  e: Ergebnis | undefined;
  faktor: number;
  einreichen?: (nr: number) => Promise<void>;
}) {
  const R = D.regeln;
  const [suche, setSuche] = useState("");
  const [fzWahl, setFzWahl] = useState<string | null>(null); // Test 24. 11. 2026: filter po vozilu (kao dokle.eu)
  // redoslijed po km (Sprint 09e: kontinuirano iz rijetkosti; Raketa na kraju)
  const zeilen = f.antworten
    .flatMap((a, idx) => (a ? [{ a, idx, f: fahrzeugFuer(a, R), km: kmFuer(a, R, faktor).km }] : []))
    .sort((x, y) => x.km - y.km || x.a.s - y.a.s);
  const q = normalisieren(suche);
  const sichtbar = (q ? zeilen.filter((z) => [z.a.n, ...z.a.a].some((t) => normalisieren(t).includes(q))) : zeilen).filter(
    (z) => !fzWahl || z.f.id === fzWahl
  );
  // vozila u popisu (redom kao u pravilima) s brojem odgovora
  const fahrzeuge = [...R.fahrzeuge, R.jackpot]
    .map((fz) => ({ fz, n: zeilen.filter((z) => z.f.id === fz.id).length }))
    .filter((x) => x.n > 0);
  // udio igrača po odgovoru (67-03: odmah nakon vožnje, od 20 vožnji pitanja); bez njega vlastiti udio iz vožnje
  const anteil = (z: (typeof zeilen)[number]) => (z.a.p != null ? z.a.p : z.idx === e?.antwort ? e?.anteil : undefined);
  const mitAnteil = zeilen.some((z) => z.a.p != null);
  // 67-02 (Kresimir 6. 12. 2026): 3 najčešća odgovora – iz odgovora igrača kad ih ima, inače naša procjena (najmanja rijetkost, bez Rakete)
  const top3 = (
    mitAnteil
      ? zeilen.filter((z) => (z.a.p ?? 0) > 0).sort((x, y) => (y.a.p ?? 0) - (x.a.p ?? 0))
      : zeilen.filter((z) => !z.a.j).sort((x, y) => x.a.s - y.a.s)
  ).slice(0, 3);
  return (
        <div className="details">
          {e?.kandidatur ? (
            <Kandidatur e={e} einreichen={einreichen} />
          ) : e?.pruefung?.length ? (
            <ul className="pruefung">
              {e.pruefung.map((p, k) => (
                <li key={k} className={p.status}>
                  {t("antwort.zitat", { text: p.text })} –{" "}
                  {pruefText(p.status, p.als && p.als !== p.text ? p.als : null)}
                </li>
              ))}
            </ul>
          ) : e?.versuche?.length ? (
            <p className="leise">{t("antwort.abgelehnt", { liste: e.versuche.map((v) => v.text).join(", ") })}</p>
          ) : null}
          {/* Sprint 25 (tekst): „ab Mitternacht“ stoji jednom iznad popisa, ne uz svaki redak */}
          {f.nur_eigene ? null : (
            <>
              {top3.length > 0 && (
                <p className="klein aa-top3">
                  {t(mitAnteil ? "antwort.top3_spieler" : "antwort.top3_schaetzung", { liste: top3.map((z) => z.a.n).join(" · ") })}
                  <Tipp text={t("tipp.top3")} label={t("tipp.top3_label")} />
                </p>
              )}
              {/* Test 24. 11. 2026 (odluka Kresimira, kao dokle.eu): filter po vozilu s brojem odgovora */}
              {fahrzeuge.length > 1 && (
                <div className="chips aa-filter" role="group" aria-label={t("antwort.filter_aria")}>
                  <button type="button" className={fzWahl == null ? "an" : ""} aria-pressed={fzWahl == null} onClick={() => setFzWahl(null)}>
                    {t("antwort.alle", { n: zeilen.length })}
                  </button>
                  {fahrzeuge.map(({ fz, n }) => (
                    <button
                      key={fz.id}
                      type="button"
                      className={fzWahl === fz.id ? "an" : ""}
                      aria-pressed={fzWahl === fz.id}
                      title={tId("fahrzeug.", fz.id, fz.name)}
                      onClick={() => setFzWahl(fzWahl === fz.id ? null : fz.id)}
                    >
                      <FahrzeugBild f={fz} groesse={26} titel={false} /> {n}
                    </button>
                  ))}
                </div>
              )}
              <input className="suche" placeholder={t("antwort.suche", { n: zeilen.length })} value={suche} onChange={(ev) => setSuche(ev.target.value)} />
              {mitAnteil && <p className="leise klein aa-legende">{t("antwort.legende_stand")}</p>}
            </>
          )}
          <ul className="alle-antworten">
            {sichtbar.map((z) => {
              const p = anteil(z);
              return (
                <li key={z.idx} className={z.idx === e?.antwort ? "deine" : ""}>
                  <span className="aa-emoji"><FahrzeugBild f={z.f} groesse={30} /></span>
                  <span className="aa-name">{z.a.n}</span>
                  <span className="aa-p" title={z.a.p != null ? t("antwort.anteil") : t("antwort.anteil_jetzt")}>
                    {p != null ? prozKurz(p) : ""}
                  </span>
                  <span className="aa-km">+{Math.round(z.km)}</span>
                </li>
              );
            })}
          </ul>
        </div>
  );
}

// 04a: nepriznati upisi pitanja – igrač kandidira jedan za popis (odluka Kresimira 19. 11. 2026);
// jedini upis je automatski kandidat; nakon odabira ostali su zaključani; rok do kraja dana igre
function Kandidatur({ e, einreichen }: { e: Ergebnis; einreichen?: (nr: number) => Promise<void> }) {
  const [laeuft, setLaeuft] = useState<number | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  const [frage, setFrage] = useState<number | null>(null); // Test 24. 11. 2026: odabrani upis čeka potvrdu „Senden“
  const k = e.kandidatur;
  if (!k || !k.upisi.length) return null;
  const gewaehlt = k.nr != null ? k.upisi.find((u) => u.nr === k.nr) : undefined;
  if (gewaehlt) {
    const rest = k.upisi.filter((u) => u.nr !== k.nr);
    const p = e.pruefung?.find((x) => normalisieren(x.text) === normalisieren(gewaehlt.text)) ?? e.pruefung?.[0];
    const st = p?.status ?? "offen";
    return (
      <div className="kandidatur">
        <ul className="pruefung">
          <li className={st}>
            {k.auto ? t("antwort.eingereicht_auto", { text: gewaehlt.text }) : t("antwort.eingereicht", { text: gewaehlt.text })} –{" "}
            {pruefText(st, p?.als && p.als !== gewaehlt.text ? p.als : null)}
          </li>
        </ul>
        {rest.length ? <p className="leise klein">{t("antwort.nicht_eingereicht", { liste: rest.map((u) => u.text).join(", ") })}</p> : null}
      </div>
    );
  }
  if (k.offen && einreichen) {
    const klick = async (nr: number) => {
      setLaeuft(nr);
      setFehler(null);
      try {
        await einreichen(nr);
      } catch (err) {
        setFehler(err instanceof Error ? err.message : String(err));
      } finally {
        setLaeuft(null);
      }
    };
    return (
      <div className="kandidatur">
        <p className="klein">
          {t("antwort.nicht_auf_liste")}
        </p>
        {/* Test 24. 11. 2026 (Kresimir): kratko „Prüfen“, zatim još jednom potvrda „Senden“ / „Abbrechen“ */}
        <ul className="kandidat-wahl">
          {k.upisi.map((u) =>
            frage === u.nr ? (
              <li key={u.nr} className="kandidat-frage">
                <span>
                  {t("antwort.senden_frage", { text: u.text })}
                </span>
                <span className="kandidat-knoepfe">
                  <button className="knopf haupt klein" disabled={laeuft != null} onClick={() => void klick(u.nr)}>
                    {laeuft === u.nr ? "…" : t("antwort.senden")}
                  </button>
                  <button className="knopf klein" disabled={laeuft != null} onClick={() => setFrage(null)}>
                    {t("allgemein.abbrechen")}
                  </button>
                </span>
              </li>
            ) : (
              <li key={u.nr}>
                <span>{t("antwort.zitat", { text: u.text })}</span>
                <button className="knopf klein" disabled={laeuft != null || frage != null} onClick={() => setFrage(u.nr)}>
                  {t("antwort.pruefen")}
                </button>
              </li>
            )
          )}
        </ul>
        {fehler ? <p className="meldung klein">{fehler}</p> : null}
      </div>
    );
  }
  return <p className="leise">{t("antwort.nicht_eingereicht", { liste: k.upisi.map((u) => u.text).join(", ") })}</p>;
}

// Test 24. 11. 2026: udio kratko („3 %“, „0,4 %“, „<0,1 %“)
// status prijavljenog odgovora (Sprint 37: tekst iz texte/)
function pruefText(status: string, als: string | null | undefined): string {
  if (status === "offen") return t("antwort.wird_geprueft");
  if (status === "anerkannt") return als ? t("antwort.anerkannt_als", { als }) : t("antwort.anerkannt");
  return t("antwort.nicht_anerkannt");
}

function prozKurz(x: number): string {
  const p = x * 100;
  if (p > 0 && p < 0.1) return t("antwort.unter_0_1");
  return t("allgemein.prozent", { n: fmtZahl(p, { maximumFractionDigits: p < 10 ? 1 : 0 }) });
}
