"use client";
// Sprint 107-13 (Kresimir 27. 12. 2026): Rad › Pravila – kazalo sa strane. Stranica ostaje jedna; popis odjeljaka ostaje vidljiv pri listanju,
// klik skače na odjeljak, a odjeljak koji je na zaslonu je označen. Pokazuju se samo odjeljci koji na stranici postoje (podaci stižu redom).
import { useEffect, useState } from "react";
import { springeZu } from "@/lib/sprung";
import { t, type TextKey } from "@web/lib/texte";

const ES = (b: string) => `a-h-regeln-${b}`;
const SKUPINE: { text: TextKey; odjeljci: { id: string; text: TextKey }[] }[] = [
  {
    text: "admin.rk_igra",
    odjeljci: [
      { id: "a-h-rg-", text: "admin.rg_titel" },
      { id: ES("gruppe"), text: "admin.es_bereich_gruppe" },
    ],
  },
  {
    text: "admin.rk_vozila",
    odjeljci: [
      { id: "a-h-rg-fahrzeuge", text: "admin.rg_fahrzeuge" },
      { id: ES("frei"), text: "admin.es_bereich_frei" },
      { id: ES("fenster"), text: "admin.es_bereich_fenster" },
    ],
  },
  {
    text: "admin.rk_abo",
    odjeljci: [
      { id: ES("abo"), text: "admin.es_bereich_abo" },
      { id: ES("paket"), text: "admin.es_bereich_paket" },
      { id: ES("probe"), text: "admin.es_bereich_probe" },
    ],
  },
  { text: "admin.rk_duel", odjeljci: [{ id: ES("duell"), text: "admin.es_bereich_duell" }] },
  {
    text: "admin.rk_postignuca",
    odjeljci: [
      { id: ES("bp"), text: "admin.ef_quellen" },
      { id: "regeln-erfolge", text: "admin.app_regeln_erfolge" },
    ],
  },
  {
    text: "admin.rk_ostalo",
    odjeljci: [
      { id: ES("laender"), text: "admin.es_bereich_laender" },
      { id: ES("betrieb"), text: "admin.es_bereich_betrieb" },
      { id: "a-h-sperre", text: "admin.nk_titel" },
      { id: "a-h-carobnjaci", text: "admin.car_titel" },
      { id: ES("test"), text: "admin.es_bereich_test" },
    ],
  },
];
const IDS = SKUPINE.flatMap((s) => s.odjeljci.map((o) => o.id));

export function RegelnKazalo() {
  const [ima, setIma] = useState<string[]>([]);
  const [an, setAn] = useState("");
  useEffect(() => {
    let slika = 0;
    // označen je zadnji odjeljak čiji je naslov prošao vrh zaslona (na dnu stranice: zadnji vidljivi)
    const mjeri = () => {
      slika = 0;
      const mj = IDS.flatMap((id) => {
        const el = document.getElementById(id);
        return el ? [{ id, y: el.getBoundingClientRect().top }] : [];
      }).sort((a, b) => a.y - b.y);
      const novi = mj.map((x) => x.id);
      setIma((alt) => (alt.join() === novi.join() ? alt : novi));
      const dno = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4;
      const prosli = mj.filter((x) => x.y < (dno ? window.innerHeight * 0.6 : 140));
      setAn(prosli[prosli.length - 1]?.id ?? mj[0]?.id ?? "");
    };
    const zakazi = () => {
      slika ||= window.requestAnimationFrame(mjeri);
    };
    const ro = new ResizeObserver(zakazi); // podaci stižu → stranica raste
    ro.observe(document.body);
    window.addEventListener("scroll", zakazi, { passive: true });
    zakazi();
    return () => {
      ro.disconnect();
      window.removeEventListener("scroll", zakazi);
      window.cancelAnimationFrame(slika);
    };
  }, []);

  return (
    <nav className="a-kazalo a-karte" aria-label={t("admin.rk_label")}>
      {SKUPINE.map((s) => {
        const l = s.odjeljci.filter((o) => ima.includes(o.id));
        if (!l.length) return null;
        return (
          <div key={s.text}>
            <b className="a-klein">{t(s.text)}</b>
            <ul>
              {l.map((o) => (
                <li key={o.id}>
                  <a
                    href={`#${o.id}`}
                    className={o.id === an ? "an" : undefined}
                    aria-current={o.id === an ? "location" : undefined}
                    onClick={(e) => {
                      e.preventDefault();
                      springeZu(o.id, true);
                    }}
                  >
                    {t(o.text)}
                  </a>
                </li>
              ))}
            </ul>
          </div>
        );
      })}
    </nav>
  );
}
