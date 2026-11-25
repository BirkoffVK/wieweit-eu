"use client";
import { t } from "@/lib/texte";

// Sprint 25 (O1): zaštita od pada – umjesto prazne stranice „This page couldn't load“ kratka poruka i ponovno učitavanje
export default function Fehler({ error }: { error: Error & { digest?: string }; reset: () => void }) {
  if (typeof console !== "undefined") console.error(error);
  return (
    <main style={{ padding: "2rem 1rem", textAlign: "center" }}>
      <p>{t("fehler.etwas_schiefgelaufen")}</p>
      <button className="knopf haupt" onClick={() => window.location.reload()}>
        {t("fehler.neu_laden")}
      </button>
    </main>
  );
}
