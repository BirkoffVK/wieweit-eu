"use client";
// 78-00j (Kresimir 10. 12. 2026: sadržaj bez builda): ikona Erfolga / slika vozila u Storageu (bucket „erfolge“ / „fahrzeuge“, <ime>.webp).
// Zamjena pod istim imenom (upsert) – igra i stranice je čitaju preko Workera (/erfolge/<ime>.webp, /fahrzeuge/<id>.webp), vidljivo najkasnije za sat.
// Samo WebP do 512 KB (kao dosadašnje datoteke iz Blendera); bez slike igra pokazuje emoji (82-04: ikone kategorija – bez slike ništa).
import { useState } from "react";
import { sb } from "@/lib/admin";
import { t } from "@web/lib/texte";

export function BildHochladen({
  bucket,
  ime,
  groesse = 40,
  nachher,
}: {
  bucket: "erfolge" | "fahrzeuge" | "kategorien" | "znakovi"; // 90-10: znakovi igara
  ime: string;
  groesse?: number;
  nachher?: () => void; // 82-04: nakon upisa (kategorije: ikona u bazi)
}) {
  const [stand, setStand] = useState(0); // nakon učitavanja: nova adresa pregleda (bez starog cachea preglednika)
  const [fehlt, setFehlt] = useState(false);
  const [laedt, setLaedt] = useState(false);
  const [fehler, setFehler] = useState("");
  const url = `${sb().storage.from(bucket).getPublicUrl(`${ime}.webp`).data.publicUrl}${stand ? `?s=${stand}` : ""}`;
  async function hochladen(datei: File) {
    setFehler("");
    if (datei.type !== "image/webp") return setFehler(t("admin.bild_nur_webp"));
    if (datei.size > 512 * 1024) return setFehler(t("admin.bild_gross"));
    setLaedt(true);
    try {
      const { error } = await sb().storage.from(bucket).upload(`${ime}.webp`, datei, { upsert: true, contentType: "image/webp", cacheControl: "3600" });
      if (error) throw new Error(error.message);
      setFehlt(false);
      setStand(Date.now());
      nachher?.();
    } catch (e) {
      setFehler(e instanceof Error ? e.message : String(e));
    } finally {
      setLaedt(false);
    }
  }
  return (
    <span className="a-bild-hoch">
      {fehlt ? (
        <span className="a-leise a-klein">{t("admin.bild_keins")}</span>
      ) : (
        // eslint-disable-next-line @next/next/no-img-element
        <img src={url} alt="" width={groesse} height={groesse} onError={() => setFehlt(true)} />
      )}
      <label className="a-knopf klein">
        {laedt ? t("allgemein.laedt") : t("admin.bild_hochladen")}
        <input type="file" accept="image/webp" hidden disabled={laedt} onChange={(e) => e.target.files?.[0] && hochladen(e.target.files[0])} />
      </label>
      {fehler && <span className="a-klein a-bild-fehler">{fehler}</span>}
    </span>
  );
}
