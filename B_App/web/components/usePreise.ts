"use client";
// Sprint 104-07: cijene Aboa za prikaz – iz Paddlea, za zemlju igrača (valuta i iznos kao u naplati). Paddle se učitava tek kad je
// ponuda otvorena (noetig). Bez rezervne cijene: dok nema odgovora „…“, a ako Paddle ne odgovori, poruka umjesto krive cijene.
import { useEffect, useState } from "react";
import { preisText, preiseLaden, type PreisArt, type PreisListe } from "@/lib/abo";

export function usePreise(noetig: boolean) {
  const [liste, setListe] = useState<PreisListe | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);
  useEffect(() => {
    if (!noetig || liste) return;
    let da = true;
    setFehler(null);
    preiseLaden()
      .then((l) => da && setListe(l))
      .catch((e) => da && setFehler(e instanceof Error ? e.message : String(e)));
    return () => {
      da = false;
    };
  }, [noetig, liste]);
  return {
    fehler,
    bereit: (art: PreisArt) => !!liste?.[art],
    preis: (art: PreisArt) => (liste?.[art] ? preisText(liste[art]) : "…"),
  };
}
