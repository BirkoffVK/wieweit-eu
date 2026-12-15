"use client";
// 45-03 (odluka Kresimira 1. 12. 2026): jezik sučelja u zaglavlju umjesto gumba teme – jezik se mijenja češće od teme.
// Standardni pokazatelj: zastava + kratica jezika („🇭🇷 HR ▾“); kratica ga razlikuje od zastavica IGARA (SpielFlaggen).
// Ispod je pravi <select> (nevidljiv) – izbornik i pristupačnost daje preglednik. Tema je u Fahrgastu (red ispod naslova).
import { useEffect, useState } from "react";
import { flagge } from "@/lib/liga";
import { SERVER_AKTIV, profilLaden, sprachenEinstellen } from "@/lib/server";
import { PSEUDO, aktuelleSprache, sprachGruppen, sprachKurz, sprachKurzName, sprachName, spielSprachen, t, uiNeuMerken, uiSprache, uiSpracheSetzen } from "@/lib/texte";

const BASISPFAD = process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? "";

/** Jezici sučelja (78-00c: popis iz baze – Worker /daten/texte/index.json).
 *  66-01: index.json = jezici s kvačicom (Übersetzung › Jezici u igri).
 *  68-06 (Kresimir 6. 12. 2026): i testeri vide samo jezike s kvačicom – izbornici reagiraju na izbor u adminu (alle.json se više ne koristi). */
export function useSprachListe(): string[] {
  const [liste, setListe] = useState<string[]>(["de-DE"]);
  useEffect(() => {
    fetch(`${BASISPFAD}/daten/texte/index.json`)
      .then((r) => (r.ok ? r.json() : null))
      .then((j) => Array.isArray(j) && j.length && setListe(j))
      .catch(() => {});
  }, []);
  return liste;
}

/** Novi jezik sučelja ("" = jezik igre): prvo u profil (inače bi ga useProfilSprachen pri učitavanju vratio), zatim ponovno učitavanje.
 *  Ako spremanje ne uspije: oznaka uiNeu – igra ga upiše u profil pri sljedećem učitavanju (45-03c). */
export async function spracheWaehlen(ui: string) {
  if (SERVER_AKTIV) {
    let gespeichert = false;
    try {
      const p = await profilLaden();
      if (p) {
        await sprachenEinstellen(ui || null, p.spiele ?? []);
        gespeichert = true;
      }
    } catch {}
    uiNeuMerken(!gespeichert);
  }
  uiSpracheSetzen(ui);
}

// 81-07 (Kresimir 11. 12. 2026): stavke izbornika jezika po zemlji – zemlja s jednim jezikom = stavka, zemlja s više jezika (Švicarska) = skupina
// s nazivima jezika bez zemlje (Deutsch · Français · Italiano). Isto u Workeru (seiten.ts sprachKnopf).
export function SprachOptionen({ liste }: { liste: string[] }) {
  return (
    <>
      {sprachGruppen(liste).map((g) =>
        g.sprachen.length === 1 ? (
          <option key={g.sprachen[0]} value={g.sprachen[0]}>
            {flagge(g.sprachen[0])} {sprachName(g.sprachen[0])}
          </option>
        ) : (
          <optgroup key={g.titel} label={`${flagge(g.sprachen[0])} ${g.titel}`}>
            {g.sprachen.map((s) => (
              <option key={s} value={s}>
                {flagge(s)} {sprachKurzName(s)}
              </option>
            ))}
          </optgroup>
        )
      )}
    </>
  );
}

// 84-02 (Kresimir 12. 12. 2026): jezik sučelja slijedi zemlju (igru) – izbor jezika samo u zemlji s više jezika (Švicarska: Deutsch ·
// Français · Italiano), stavke = jezici sučelja igre (igre.json „sprachen“). Zemlja s jednim jezikom: nema gumba (zemlja = zastavice igara).
// Testeri (Testmodus) i dalje mogu pseudo-jezik xx – samo dok je već izabran (vraća se na jezik igre).
export default function SprachKnopf({ feld }: { feld?: boolean }) {
  const [laeuft, setLaeuft] = useState(false);
  const liste = spielSprachen();
  const pseudo = uiSprache() === PSEUDO;
  if (liste.length < 2 && !pseudo) return null;
  const jetzt = pseudo ? PSEUDO : aktuelleSprache();
  const auswahl = (
    <select
      value={liste.includes(jetzt) ? jetzt : ""}
      disabled={laeuft}
      aria-label={t("fahrgast.ui_sprache")}
      onChange={(e) => {
        setLaeuft(true);
        spracheWaehlen(e.target.value);
      }}
    >
      {!liste.includes(jetzt) && <option value="">{pseudo ? "[xx]" : jetzt}</option>}
      {liste.map((s) => (
        <option key={s} value={s}>
          {sprachKurzName(s)}
        </option>
      ))}
    </select>
  );
  if (feld)
    return (
      <label className="fg-feld">
        <span>{t("fahrgast.ui_sprache")}</span>
        {auswahl}
      </label>
    );
  return (
    <label className="sprach-knopf" title={t("fahrgast.ui_sprache")}>
      <span aria-hidden="true">
        {pseudo ? "[xx]" : `${flagge(jetzt)} ${sprachKurz(jetzt)}`} <span className="sprach-pfeil">▾</span>
      </span>
      {auswahl}
    </label>
  );
}
