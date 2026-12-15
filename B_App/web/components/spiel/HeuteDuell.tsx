"use client";
// Početna stranica, varijanta C (odluka Kresimira 25. 11. 2026, A_Doku/AC_Sprint/IDEJA_Duell_drugi_kviz.md 7.3):
//   C1 prije vožnje – vožnja dominira, ispod traka Duell (DuellLeiste)
//   C2 poslije vožnje – Duell gore kao glavna kartica (DuellKarte), vožnja sažeta u jedan redak (Partie)
// Sprint 37-04: redak „Fahrscheine“ (C1 broj u traci, C2 i Tagesbilanz redak ispod gumba; bez Fahrscheina gumb isključen).
import { SERVER_AKTIV, type FahrscheineStand } from "@/lib/server";
import { duellOeffnen, useMeineDuelle, zeileStatus } from "../Duell";
import { FahrscheinHinweis, FahrscheinKurz, FensterZeile, fsGesperrt, useFahrscheine } from "../Fahrscheine";
import { fahrgastOeffnen } from "../Konto";

import { t, tn } from "@/lib/texte";
const MAX = 3; // na početnoj najviše 3 duela „du bist dran“, ostalo u prikazu Duell

// baza bez Sprinta 19b → bez dijela Duell
const ohneDuell = (fehler: string | null) => !!fehler && /meine_duelle|duell_/.test(fehler);

export function DuellLeiste({ aktiv }: { aktiv: boolean }) {
  const { d, fehler } = useMeineDuelle(SERVER_AKTIV && aktiv);
  const { st } = useFahrscheine(SERVER_AKTIV && aktiv);
  if (!SERVER_AKTIV || ohneDuell(fehler)) return null;
  const dran = d?.duelle.filter((x) => x.dran) ?? [];
  const erste = dran[0];
  return (
    <>
    <button
      type="button"
      className={dran.length ? "heute-duell-leiste dran" : "heute-duell-leiste"}
      onClick={() => duellOeffnen(dran.length === 1 ? { id: erste.id } : {})}
    >
      <span aria-hidden>⚔️</span>
      <span className="hdl-text">
        <b>{t("navi.duell")}</b> ·{" "}
        {dran.length === 1 && erste.gegner
          ? t("heute.duell_dran_gegen", { name: erste.gegner.name })
          : dran.length
            ? tn("heute.duell_dran_n", dran.length)
            : t("heute.duell_los")}
      </span>
      <FahrscheinKurz st={st} />
      {dran.length > 0 && (
        <span className="hdl-zahl" aria-hidden>
          {dran.length > 9 ? "9+" : dran.length}
        </span>
      )}
      <span className="hdl-pfeil" aria-hidden>
        ›
      </span>
    </button>
    {/* Sprint 37-05: sljedeći prozor (Frühzug, Pendlerzug …) – jedan redak ispod trake */}
    <FensterZeile st={st} />
    </>
  );
}

// gumb „Duell starten“ (isti na C2 i u Tagesbilanzu, odluka Kresimira 25. 11. 2026): odmah traženje protivnika;
// kad je dosegnut najveći broj istodobnih duela, otvara popis (tamo stoji granica)
function startenKlick(voll: boolean) {
  duellOeffnen(SERVER_AKTIV && !voll ? { suchen: true } : {});
}

// 72-03: gost ne vidi onemogućen glavni gumb – gumb vodi na prijavu i to kaže na sebi (bez napomene iznad/ispod)
const istGast = (st: FahrscheineStand | null) => !!st && !st.angemeldet;
// 90-08: haupt = false → sporedni gumb (glavni je „Sljedeća vožnja“ dok ima neodvoženih mojih igara)
function StartenKnopf({ st, voll, haupt = true }: { st: FahrscheineStand | null; voll: boolean; haupt?: boolean }) {
  const klasse = haupt ? "knopf haupt gross" : "knopf gross";
  if (istGast(st))
    return (
      <button className={klasse} onClick={() => fahrgastOeffnen("konto")}>
        {t("duell.starten_mit_konto")}
      </button>
    );
  return (
    <button className={klasse} onClick={() => startenKlick(voll)} disabled={fsGesperrt(st)}>
      {t("duell.starten")}
    </button>
  );
}

export function DuellStartenKnopf({ aktiv, haupt = true }: { aktiv: boolean; haupt?: boolean }) {
  const { d } = useMeineDuelle(SERVER_AKTIV && aktiv);
  const { st } = useFahrscheine(SERVER_AKTIV && aktiv);
  const voll = !!d && d.grenzen.aktiv >= d.grenzen.gleichzeitig;
  return (
    <>
      <StartenKnopf st={st} voll={voll} haupt={haupt} />
      {fsGesperrt(st) && !istGast(st) && <FahrscheinHinweis st={st} />}
      {/* Sprint 37-05: sljedeći prozor i u Tagesbilanzu (C2 je uklonjen 26. 11. 2026) */}
      <FensterZeile st={st} />
    </>
  );
}

export function DuellKarte({ aktiv }: { aktiv: boolean }) {
  const { d, fehler } = useMeineDuelle(SERVER_AKTIV && aktiv);
  const { st } = useFahrscheine(SERVER_AKTIV && aktiv);
  if (!SERVER_AKTIV || ohneDuell(fehler)) return null;
  const dran = d?.duelle.filter((x) => x.dran) ?? [];
  const voll = !!d && d.grenzen.aktiv >= d.grenzen.gleichzeitig;
  return (
    <section className="kasten betont heute-duell-karte" aria-labelledby="hdk-titel">
      <h2 id="hdk-titel">
        <span aria-hidden>⚔️</span> {t("heute.jetzt_duell")}
      </h2>
      {dran.length > 0 && (
        <ul className="duell-liste">
          {dran.slice(0, MAX).map((x) => (
            <li key={x.id}>
              <button onClick={() => duellOeffnen({ id: x.id })}>
                <span className="duell-liste-name">
                  <b>{x.gegner?.name ?? t("duell.offenes_duell")}</b>
                  <span className="leise klein">{zeileStatus(x)}</span>
                </span>
                <span aria-hidden>›</span>
              </button>
            </li>
          ))}
        </ul>
      )}
      {dran.length > MAX && (
        <button className="link-knopf" onClick={() => duellOeffnen({})}>
          {tn("heute.mehr_duelle", dran.length - MAX)}
        </button>
      )}
      {/* puno istodobnih duela: gumb otvara popis (tamo stoji granica), inače odmah traženje protivnika */}
      <StartenKnopf st={st} voll={voll} />
      {!istGast(st) && <FahrscheinHinweis st={st} />}
      <FensterZeile st={st} />
    </section>
  );
}
