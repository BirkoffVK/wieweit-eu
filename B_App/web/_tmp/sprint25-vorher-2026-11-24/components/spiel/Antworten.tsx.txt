"use client";
// Sprint 12 – popis svih valjanih odgovora pitanja i kandidatura nepriznatog upisa (iz starog Spiel.tsx; 04a).
import { useState } from "react";
import type { Ergebnis, Frage } from "@/lib/typen";
import { normalisieren } from "@/lib/erkennen";
import { fahrzeugFuer } from "@/lib/netz";
import { kmFuer } from "@/lib/fahrt";
import { D } from "@/lib/spieldaten";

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
  // redoslijed po km (Sprint 09e: kontinuirano iz rijetkosti; Raketa na kraju)
  const zeilen = f.antworten
    .flatMap((a, idx) => (a ? [{ a, idx, f: fahrzeugFuer(a, R), km: kmFuer(a, R, faktor).km }] : []))
    .sort((x, y) => x.km - y.km || x.a.s - y.a.s);
  const q = normalisieren(suche);
  const sichtbar = q ? zeilen.filter((z) => [z.a.n, ...z.a.a].some((t) => normalisieren(t).includes(q))) : zeilen;
  return (
        <div className="details">
          {e?.kandidatur ? (
            <Kandidatur e={e} einreichen={einreichen} />
          ) : e?.pruefung?.length ? (
            <ul className="pruefung">
              {e.pruefung.map((p, k) => (
                <li key={k} className={p.status}>
                  „{p.text}“ –{" "}
                  {p.status === "offen" ? "⏳ wird geprüft" : p.status === "anerkannt" ? `✓ anerkannt${p.als && p.als !== p.text ? ` als ${p.als}` : ""}` : "✗ nicht anerkannt"}
                </li>
              ))}
            </ul>
          ) : e?.versuche?.length ? (
            <p className="leise">Abgelehnt: {e.versuche.map((v) => v.text).join(", ")}</p>
          ) : null}
          {f.nur_eigene ? (
            <p className="leise klein">
              Alle {f.anzahl_antworten ? `${f.anzahl_antworten} ` : ""}gültigen Antworten siehst du nach Mitternacht.
            </p>
          ) : (
            <input className="suche" placeholder={`Suche in ${zeilen.length} Antworten`} value={suche} onChange={(ev) => setSuche(ev.target.value)} />
          )}
          <ul className="alle-antworten">
            {sichtbar.map((z) => (
              <li key={z.idx} className={z.idx === e?.antwort ? "deine" : ""}>
                <span className="aa-emoji">{z.f.emoji}</span>
                <span className="aa-name">{z.a.n}</span>
                <span className="aa-km">+{Math.round(z.km)}</span>
              </li>
            ))}
          </ul>
        </div>
  );
}

// 04a: nepriznati upisi pitanja – igrač kandidira jedan za popis (odluka Kresimira 19. 11. 2026);
// jedini upis je automatski kandidat; nakon odabira ostali su zaključani; rok do kraja dana igre
function Kandidatur({ e, einreichen }: { e: Ergebnis; einreichen?: (nr: number) => Promise<void> }) {
  const [laeuft, setLaeuft] = useState<number | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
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
            Eingereicht{k.auto ? " (deine einzige Antwort)" : ""}: „{gewaehlt.text}“ –{" "}
            {st === "offen" ? "⏳ wird geprüft" : st === "anerkannt" ? `✓ anerkannt${p?.als && p.als !== gewaehlt.text ? ` als ${p.als}` : ""}` : "✗ nicht anerkannt"}
          </li>
        </ul>
        {rest.length ? <p className="leise klein">Nicht eingereicht: {rest.map((u) => u.text).join(", ")}</p> : null}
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
          Nicht auf der Liste. Reiche <b>eine</b> Antwort zur Prüfung ein – danach sind die anderen gesperrt. Möglich bis Mitternacht.
        </p>
        <ul className="kandidat-wahl">
          {k.upisi.map((u) => (
            <li key={u.nr}>
              <span>„{u.text}“</span>
              <button className="knopf klein" disabled={laeuft != null} onClick={() => void klick(u.nr)}>
                {laeuft === u.nr ? "…" : "Zur Prüfung einreichen"}
              </button>
            </li>
          ))}
        </ul>
        {fehler ? <p className="meldung klein">{fehler}</p> : null}
      </div>
    );
  }
  return <p className="leise">Nicht eingereicht: {k.upisi.map((u) => u.text).join(", ")}</p>;
}
