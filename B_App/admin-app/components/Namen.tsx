"use client";
// Sprint 45-02c1: Spieler › Namen & Ligen – najnoviji Spitzname i najnovije Freundeslige za pregled (admin_namen); neprimjeren Spitzname se
// uklanja (igrač opet nosi „Gast-…“), liga dobiva novi naziv. Svaka radnja traži potvrdu i ulazi u dnevnik (admin_protokoll).
import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { rpc } from "@/lib/admin";
import { eingabe, frage } from "./Dialog";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { Tipp } from "./Tipp";
import { fmtDatum, t, tn } from "@web/lib/texte";

type NamenDaten = {
  spitznamen: { id: string; name: string; seit: string }[];
  ligen: { id: string; name: string; spiel: string; seit: string; besitzer: string | null; besitzer_name: string | null; mitglieder: number }[];
};
const tag = (iso: string) => fmtDatum(iso, { day: "2-digit", month: "2-digit", year: "numeric" });

export default function Namen() {
  const [d, setD] = useState<NamenDaten | null>(null);
  const [meldung, setMeldung] = useState<{ text: string; fehler?: boolean } | null>(null);
  const laeuft = useRef(false);

  const laden = useCallback(async () => {
    if (laeuft.current) return;
    laeuft.current = true;
    try {
      setD(await rpc<NamenDaten>("admin_namen", { p_limit: 100 }));
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    } finally {
      laeuft.current = false;
    }
  }, []);
  useEffect(() => {
    laden();
  }, [laden]);

  async function tun(f: () => Promise<unknown>, ok: string) {
    try {
      await f();
      setMeldung({ text: ok });
      await laden();
    } catch (e) {
      setMeldung({ text: aktionFehler(e), fehler: true });
    }
  }
  async function nameEntfernen(id: string, name: string) {
    if (!(await frage(t("admin.app_ak_name_frage", { name })))) return;
    tun(() => rpc("admin_spitzname_entfernen", { p_user: id, p_notiz: null }), t("admin.app_ak_name_ok", { name }));
  }
  async function ligaUmbenennen(id: string, name: string) {
    const neu = (await eingabe(t("admin.app_ak_liga_frage", { name }), name))?.trim();
    if (!neu || neu === name) return;
    tun(() => rpc("admin_liga_umbenennen", { p_liga: id, p_name: neu, p_notiz: null }), t("admin.app_ak_liga_ok", { alt: name, neu }));
  }

  return (
    <Gruppe bereich="spieler">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.app_namen")}</h2>
        <Tipp text={t("admin.app_tipp_namen")} label={t("tipp.was_ist", { name: t("admin.app_namen") })} />
      </div>
      {meldung && <p className={meldung.fehler ? "a-meldung" : "a-leise"}>{meldung.text}</p>}
      {!d ? (
        !meldung && <p className="a-leise">{t("allgemein.laedt")}</p>
      ) : (
        <>
          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_nm_ligen")}</h3>
            {d.ligen.length === 0 ? (
              <p className="a-leise">{t("admin.app_nm_keine")}</p>
            ) : (
              <div className="a-tab-scroll">
                <table className="a-tab a-links">
                  <thead>
                    <tr>
                      <th>{t("admin.app_sp_name")}</th>
                      <th>{t("admin.app_sp_besitzer")}</th>
                      <th>{t("admin.app_nm_groesse")}</th>
                      <th>{t("admin.app_nm_seit")}</th>
                      <th />
                    </tr>
                  </thead>
                  <tbody>
                    {d.ligen.map((l) => (
                      <tr key={l.id}>
                        <td>{l.name}</td>
                        <td>{l.besitzer ? <Link href={`/spieler/?id=${l.besitzer}`}>{l.besitzer_name ?? "–"}</Link> : "–"}</td>
                        <td>{tn("admin.app_sp_mitglieder", Number(l.mitglieder))}</td>
                        <td>{tag(l.seit)}</td>
                        <td>
                          <button type="button" className="a-knopf klein" onClick={() => ligaUmbenennen(l.id, l.name)}>
                            {t("admin.app_nm_umbenennen")}
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>

          <section className="a-karte">
            <h3 className="a-zwischentitel">{t("admin.app_nm_namen")}</h3>
            <p className="a-leise a-klein">{t("admin.app_nm_hinweis")}</p>
            {d.spitznamen.length === 0 ? (
              <p className="a-leise">{t("admin.app_nm_keine")}</p>
            ) : (
              <div className="a-tab-scroll">
                <table className="a-tab a-links">
                  <thead>
                    <tr>
                      <th>{t("admin.app_sp_spitzname")}</th>
                      <th>{t("admin.app_sp_seit")}</th>
                      <th />
                    </tr>
                  </thead>
                  <tbody>
                    {d.spitznamen.map((x) => (
                      <tr key={x.id}>
                        <td>
                          <Link href={`/spieler/?id=${x.id}`}>{x.name}</Link>
                        </td>
                        <td>{tag(x.seit)}</td>
                        <td>
                          <button type="button" className="a-knopf klein" onClick={() => nameEntfernen(x.id, x.name)}>
                            {t("admin.app_ak_name_knopf")}
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>
        </>
      )}
    </Gruppe>
  );
}
