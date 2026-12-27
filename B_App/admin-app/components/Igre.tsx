"use client";
// Sprint 77-09 (Kresimir 10. 12. 2026: „sve što igra koristi uređuje se u adminu“): Inhalte › Igre i karte.
// Igra = karta (VELIKA slova, npr. DE) + jezik pitanja (mala slova, npr. de); šifra IG001-K-DE-L-de slaže se sama (admin_igra_neu).
// Popis igara (i neaktivne), uređivanje (admin_igra_speichern: naziv, kratko ime, aktivna, broj prvog dana, izvori pitanja izvor + izdanje),
// karte (admin_karta_speichern: naziv, zona, pravila rute, aktivna) i jezici (admin_jezik_speichern). Tablice karte / jezici / igre čitaju se izravno.
// Zamjenjuje stari SpielNeu.tsx i postavke igre u Netz.tsx (77-09).
import { useCallback, useEffect, useState } from "react";
import { rpc, sb } from "@/lib/admin";
import { Gruppe } from "./Gruppe";
import { aktionFehler } from "./Protokoll";
import { eingabe } from "./Dialog";
import ZonaIzbor from "./ZonaIzbor";
import { Tipp } from "./Tipp";
import { BildHochladen } from "./BildHochladen";
import { fmtZahl, t } from "@web/lib/texte";
import { abc } from "@/lib/abc";
import { igraNaziv, igreRedom } from "@/lib/igre";
import { GlavnoMjesto } from "./GlavnoMjesto";
import { viseZemalja } from "@/lib/orte";

type Quelle = { quelle: string; izdanje: string };
type Igra = { kod: string; nr: number; karta: string; jezik: string; naziv: string; kurz: string; aktiv: boolean; prvi_dan_nr: number; quellen: Quelle[]; einstieg: string | null; domain: string; reihenfolge: number; razina: string; znak: string | null; pitanja_prijelaz: boolean }; // 87-08: razina; 90-10: znak; 87-13: prijelaz
type Trasse = { min_km: number; max_km: number; min_luft: number };
type Karta = { kod: string; naziv: string; zeitzone: string; trasse: Trasse; aktiv: boolean; reihenfolge: number; jezik: string | null; bahnhof_pfad: string | null; obris_w: number | null };
type Jezik = { kod: string; naziv: string; ui_sprache: string | null; geraet: string[]; reihenfolge: number; lernen: boolean }; // 79: lernen = jezik u Lernenu
type Daten = { igre: Igra[]; karte: Karta[]; jezici: Jezik[]; izvori: { id: string; name: string }[]; izdanja: string[] };
type Meldung = { text: string; fehler?: boolean };

const zahl = (v: string) => (v.trim() === "" ? NaN : Number(v.replace(",", ".")));
const razinaText = (r: string) => t(r === "ko" ? "admin.ed_ebene_zaj" : r === "ir" ? "admin.ed_ebene_ir" : "admin.ed_ebene_nac"); // 87-08
const quelleText = (q: Quelle) => `${q.quelle} · ed_${q.izdanje}`;

// 77-09: greške baze razumljivo (dvostruka igra, broj dana, karta bez jezika), ostalo kao i drugdje
function fehlerText(e: unknown): string {
  const m = e instanceof Error ? e.message : String(e);
  if (m.includes("igre_karta_jezik")) return t("admin.ig_fehler_doppelt");
  if (m.includes("igre_prvi_dan_nr_check")) return t("admin.ig_fehler_tag_nr");
  if (m.includes("karte_kod_check")) return t("admin.kt_fehler_kod");
  if (m.includes("jezici_kod_check")) return t("admin.jz_fehler_kod");
  if (m.includes("jezici_ui_sprache_fkey")) return t("admin.jz_fehler_ui");
  if (m.includes("igra:bestaetigung")) return t("admin.ig_lo_fehler_code");
  if (m.includes("igra:partner")) return t("admin.ig_lo_fehler_partner");
  if (m.includes("igra:liga_ziel")) return t("admin.ig_lo_fehler_ziel");
  if (/column "jezik"/.test(m)) return t("admin.kt_fehler_jezik");
  return aktionFehler(e);
}

async function tabelle<T>(name: string, spalten: string, sortierung: string[]): Promise<T[]> {
  let q = sb().from(name).select(spalten);
  for (const s of sortierung) q = q.order(s);
  const { data, error } = await q;
  if (error) throw new Error(error.message);
  return (data ?? []) as T[];
}

export default function Igre() {
  const [d, setD] = useState<Daten | null>(null);
  const [meldung, setMeldung] = useState<Meldung | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [igra, setIgra] = useState<string | null>(null); // šifra igre u uređivanju
  const [karta, setKarta] = useState<string | null>(null); // šifra karte u uređivanju ("" = nova)
  const [jezik, setJezik] = useState<string | null>(null); // šifra jezika u uređivanju ("" = novi)

  const laden = useCallback(() => {
    Promise.all([
      tabelle<Igra>("igre", "kod, nr, karta, jezik, naziv, kurz, aktiv, prvi_dan_nr, quellen, einstieg, domain, reihenfolge, razina, znak, pitanja_prijelaz", ["reihenfolge", "nr"]),
      tabelle<Karta>("karte", "kod, naziv, zeitzone, trasse, aktiv, reihenfolge, jezik, bahnhof_pfad, obris_w:obris->w", ["reihenfolge", "kod"]), // 78-00e: obris samo kao oznaka
      tabelle<Jezik>("jezici", "kod, naziv, ui_sprache, geraet, reihenfolge, lernen", ["reihenfolge", "kod"]),
      tabelle<{ id: string; name: string }>("zielgruppen", "id, name", ["id"]),
      tabelle<{ edition: string }>("katalog_editionen", "edition", ["edition"]),
    ])
      .then(([igre, karte, jezici, izvori, izdanja]) => setD({ igre, karte, jezici, izvori, izdanja: izdanja.map((x) => x.edition) }))
      .catch((e) => setMeldung({ text: fehlerText(e), fehler: true }));
  }, []);
  useEffect(() => laden(), [laden]);

  // radnja u bazi → poruka, zatim ponovno učitavanje; vraća true kad je uspjelo
  async function ausfuehren(f: () => Promise<unknown>, ok: string): Promise<boolean> {
    setLaeuft(true);
    setMeldung(null);
    try {
      await f();
      setMeldung({ text: ok });
      laden();
      return true;
    } catch (e) {
      setMeldung({ text: fehlerText(e), fehler: true });
      return false;
    } finally {
      setLaeuft(false);
    }
  }

  if (!d) return <Gruppe bereich="inhalte">{meldung ? <div className="a-meldung">{meldung.text}</div> : <p className="a-leise">{t("allgemein.laedt")}</p>}</Gruppe>;

  const kartaName = (kod: string) => d.karte.find((k) => k.kod === kod)?.naziv ?? "";
  const jezikName = (kod: string) => d.jezici.find((j) => j.kod === kod)?.naziv ?? "";
  const bearbeitet = d.igre.find((x) => x.kod === igra) ?? null;
  const karteBearbeitet = karta === "" ? null : (d.karte.find((x) => x.kod === karta) ?? null);
  const jezikBearbeitet = jezik === "" ? null : (d.jezici.find((x) => x.kod === jezik) ?? null);

  return (
    <Gruppe bereich="inhalte">
      <div className="a-werkzeuge">
        <h2 className="a-zwischentitel">{t("admin.ig_titel")}</h2>
        <Tipp text={t("admin.ig_tipp")} label={t("tipp.was_ist", { name: t("admin.ig_titel") })} />
      </div>
      <p className="a-leise a-klein">{t("admin.ig_hinweis")}</p>
      {meldung && (
        <div className={meldung.fehler ? "a-meldung" : "a-toast"} role="status">
          <span>{meldung.text}</span>
        </div>
      )}

      {/* igre */}
      <section className="a-karte a-stapel" aria-labelledby="a-h-ig-igre">
        <h3 id="a-h-ig-igre" className="a-zwischentitel">
          {t("admin.ig_igre", { n: fmtZahl(d.igre.length), aktiv: fmtZahl(d.igre.filter((x) => x.aktiv).length) })}
        </h3>
        <div className="a-tab-scroll">
          <table className="a-tab a-links">
            <thead>
              <tr>
                <th>{t("admin.ig_f_kod")}</th>
                <th>{t("admin.ig_f_naziv")}</th>
                <th>{t("admin.ig_f_karta")}</th>
                <th>{t("admin.ig_f_jezik")}</th>
                <th>{t("admin.ig_f_aktiv")}</th>
                <th>{t("admin.ig_f_prvi_dan")}</th>
                <th>{t("admin.ig_f_quellen")}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {igreRedom(d.igre, (x) => x.kod, (x) => x.naziv).map((x) => (
                <tr key={x.kod}>
                  <td>
                    <code>{x.kod}</code>
                  </td>
                  <td>
                    {/* 107-08: naziv kao svugdje u adminu; naziv i kratko ime iz baze samo ako kažu nešto drugo */}
                    {igraNaziv(x.kod, x.naziv)}{" "}
                    <span className="a-leise a-klein">{[...new Set([x.naziv, x.kurz])].filter((v) => v && v !== x.kod && v !== igraNaziv(x.kod, x.naziv)).join(" · ")}</span>
                    {x.razina !== "nac" && <span className="a-leise a-klein"> ({razinaText(x.razina)})</span>}
                    {x.pitanja_prijelaz && <span className="a-warn a-klein"> ({t("admin.ig_prijelaz_kurz")})</span>}
                  </td>
                  <td title={kartaName(x.karta)}>
                    <b>{x.karta}</b>
                  </td>
                  <td title={jezikName(x.jezik)}>{x.jezik}</td>
                  <td>{x.aktiv ? "✓" : "–"}</td>
                  <td>{x.prvi_dan_nr}</td>
                  <td>{x.quellen.length ? x.quellen.map(quelleText).join(", ") : <span className="a-warn">{t("admin.ig_keine_quellen")}</span>}</td>
                  <td>
                    <button type="button" className="a-link-knopf" onClick={() => setIgra(x.kod)}>
                      {t("admin.nz_bearbeiten")}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <IgraNeu d={d} laeuft={laeuft} anlegen={(k, j, naziv, razina) => ausfuehren(async () => {
          const kod = await rpc<string>("admin_igra_neu", { p_karta: k, p_jezik: j, p_naziv: naziv || null, p_razina: razina });
          setIgra(kod);
        }, t("admin.ig_neu_ok", { karta: k, jezik: j }))} />
      </section>

      {bearbeitet && (
        <IgraBearbeiten
          key={bearbeitet.kod}
          igra={bearbeitet}
          d={d}
          laeuft={laeuft}
          schliessen={() => setIgra(null)}
          speichern={(p) => ausfuehren(() => rpc("admin_igra_speichern", { p_igra: bearbeitet.kod, p }), t("admin.ig_gespeichert", { kod: bearbeitet.kod }))}
        />
      )}
      {bearbeitet && (
        <IgraLoeschen
          key={`lo-${bearbeitet.kod}`}
          igra={bearbeitet}
          laeuft={laeuft}
          loeschen={async (ziel, fortschritt) => {
            const kod = bearbeitet.kod;
            const potvrda = await eingabe(t("admin.ig_lo_frage", { kod, fahrten: fmtZahl(ziel.fahrten) }));
            if (potvrda === null) return;
            if (
              await ausfuehren(async () => {
                // 81-00: brisanje u obrocima (admin poziv ima 8 s) – dok baza ne javi fertig
                let n = 0;
                for (;;) {
                  const r = await rpc<{ fertig: boolean; n?: number }>("admin_igra_loeschen", { p_igra: kod, p_bestaetigung: potvrda.trim(), p_liga_ziel: ziel.liga || null });
                  if (r.fertig) break;
                  n += r.n ?? 0;
                  fortschritt(n);
                }
              }, t("admin.ig_lo_ok", { kod }))
            )
              setIgra(null);
          }}
        />
      )}

      {/* karte */}
      <section className="a-karte a-stapel" aria-labelledby="a-h-ig-karte">
        <div className="a-werkzeuge">
          <h3 id="a-h-ig-karte" className="a-zwischentitel">
            {t("admin.kt_titel", { n: fmtZahl(d.karte.length) })}
          </h3>
          <Tipp text={t("admin.kt_tipp")} label={t("tipp.was_ist", { name: t("admin.kt_titel", { n: fmtZahl(d.karte.length) }) })} />
          <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setKarta("")}>
            {t("admin.kt_neu")}
          </button>
        </div>
        <div className="a-tab-scroll">
          <table className="a-tab a-links">
            <thead>
              <tr>
                <th>{t("admin.kt_f_kod")}</th>
                <th>{t("admin.nz_sp_name")}</th>
                <th>{t("admin.kt_f_zeitzone")}</th>
                <th>{t("admin.kt_f_trasse")}</th>
                <th>{t("admin.kt_f_jezik")}</th>
                <th>{t("admin.ig_f_aktiv")}</th>
                <th>{t("admin.kt_f_igre")}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {d.karte.map((k) => (
                <tr key={k.kod}>
                  <td>
                    <b>{k.kod}</b>
                  </td>
                  <td>{k.naziv}</td>
                  <td>{k.zeitzone}</td>
                  <td>{t("admin.kt_trasse_wert", { min: fmtZahl(k.trasse?.min_km ?? 0), max: fmtZahl(k.trasse?.max_km ?? 0), luft: fmtZahl(k.trasse?.min_luft ?? 0) })}</td>
                  <td>{k.jezik ?? "–"}</td>
                  <td>{k.aktiv ? "✓" : "–"}</td>
                  <td>{d.igre.filter((x) => x.karta === k.kod).map((x) => x.jezik).join(", ") || "–"}</td>
                  <td>
                    <button type="button" className="a-link-knopf" onClick={() => setKarta(k.kod)}>
                      {t("admin.nz_bearbeiten")}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        {karta != null && (
          <KartaBearbeiten
            key={karta || "neu"}
            karta={karteBearbeitet}
            d={d}
            laeuft={laeuft}
            schliessen={() => setKarta(null)}
            speichern={async (kod, p) => {
              if (await ausfuehren(() => rpc("admin_karta_speichern", { p_karta: kod, p }), t("admin.kt_gespeichert", { kod }))) setKarta(null);
            }}
          />
        )}
      </section>

      {/* jezici – sklopljeno */}
      <details className="a-karte" open={jezik != null}>
        <summary className="a-zwischentitel">{t("admin.jz_titel", { n: fmtZahl(d.jezici.length) })}</summary>
        <div className="a-stapel">
          <p className="a-leise a-klein">{t("admin.jz_hinweis")}</p>
          <div className="a-tab-scroll">
            <table className="a-tab a-links">
              <thead>
                <tr>
                  <th>{t("admin.jz_f_kod")}</th>
                  <th>{t("admin.nz_sp_name")}</th>
                  <th>{t("admin.jz_f_ui")}</th>
                  <th>{t("admin.jz_f_geraet")}</th>
                  <th>{t("admin.jz_f_lernen")}</th>
                  <th />
                </tr>
              </thead>
              <tbody>
                {d.jezici.map((j) => (
                  <tr key={j.kod}>
                    <td>{j.kod}</td>
                    <td>{j.naziv}</td>
                    <td>{j.ui_sprache ?? "–"}</td>
                    <td>{j.geraet.join(", ") || "–"}</td>
                    <td>
                      {/* 79 (Kresimir 11. 12.): jezik u Lernenu – igra čita lern_sprachen(), bez builda */}
                      <input
                        type="checkbox"
                        checked={j.lernen}
                        disabled={laeuft}
                        aria-label={`${t("admin.jz_f_lernen")} ${j.kod}`}
                        onChange={(e) => void ausfuehren(() => rpc("admin_jezik_speichern", { p_jezik: j.kod, p: { lernen: e.target.checked } }), t("admin.jz_gespeichert", { kod: j.kod }))}
                      />
                    </td>
                    <td>
                      <button type="button" className="a-link-knopf" onClick={() => setJezik(j.kod)}>
                        {t("admin.nz_bearbeiten")}
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="a-zeile">
            <button type="button" className="a-knopf" disabled={laeuft} onClick={() => setJezik("")}>
              {t("admin.jz_neu")}
            </button>
          </div>
          {jezik != null && (
            <JezikBearbeiten
              key={jezik || "neu"}
              jezik={jezikBearbeitet}
              laeuft={laeuft}
              schliessen={() => setJezik(null)}
              speichern={async (kod, p) => {
                if (await ausfuehren(() => rpc("admin_jezik_speichern", { p_jezik: kod, p }), t("admin.jz_gespeichert", { kod }))) setJezik(null);
              }}
            />
          )}
        </div>
      </details>
    </Gruppe>
  );
}

// nova igra: karta + jezik (+ naziv); ista karta i jezik samo jednom – provjera ovdje, a baza odbija dvostruko (igre_karta_jezik)
function IgraNeu(p: { d: Daten; laeuft: boolean; anlegen: (karta: string, jezik: string, naziv: string, razina: string) => Promise<boolean> }) {
  const [karta, setKarta] = useState("");
  const [jezik, setJezik] = useState("");
  const [naziv, setNaziv] = useState("");
  // 87-08: razina – zajednička igra smije imati istu kartu i jezik kao nacionalna; IR karta je uvijek „ir“
  const [razinaIzbor, setRazina] = useState("nac");
  const razina = karta.startsWith("IR-") ? "ir" : karta.startsWith("KO-") ? "ko" : razinaIzbor; // 87-14a: kontinent = zajednička
  const doppelt = !!karta && !!jezik && p.d.igre.some((x) => x.karta === karta && x.jezik === jezik && x.razina === razina);
  return (
    <details className="a-karte a-test">
      <summary className="a-zwischentitel">{t("admin.ig_neu_titel")}</summary>
      <div className="a-stapel">
        <p className="a-leise a-klein">{t("admin.ig_neu_hinweis")}</p>
        <div className="a-filter">
          <label>
            <span>{t("admin.ig_f_karta")}</span>
            <select value={karta} onChange={(e) => setKarta(e.target.value)}>
              <option value="">–</option>
              {abc(p.d.karte, (k) => k.kod).map((k) => (
                <option key={k.kod} value={k.kod}>
                  {k.kod} · {k.naziv}
                </option>
              ))}
            </select>
          </label>
          <label>
            <span>{t("admin.ig_f_jezik")}</span>
            <select value={jezik} onChange={(e) => setJezik(e.target.value)}>
              <option value="">–</option>
              {abc(p.d.jezici, (j) => j.kod).map((j) => (
                <option key={j.kod} value={j.kod}>
                  {j.kod} · {j.naziv}
                </option>
              ))}
            </select>
          </label>
          <label>
            <span>{t("admin.ig_f_naziv")}</span>
            <input className="a-nz-text" value={naziv} onChange={(e) => setNaziv(e.target.value)} />
          </label>
          {!viseZemalja(karta) && (
            <label>
              <span>{t("admin.ed_ebene")}</span>
              <select value={razinaIzbor} onChange={(e) => setRazina(e.target.value)}>
                <option value="nac">{t("admin.ed_ebene_nac")}</option>
                <option value="ko">{t("admin.ed_ebene_zaj")}</option>
              </select>
            </label>
          )}
        </div>
        {karta && jezik && (
          <p className="a-leise a-klein">
            {doppelt ? <span className="a-warn">{t("admin.ig_fehler_doppelt")}</span> : t("admin.ig_neu_kod", { kod: `IG${String(Math.max(0, ...p.d.igre.map((x) => x.nr)) + 1).padStart(3, "0")}-K-${karta}-L-${jezik}` })}
          </p>
        )}
        <div className="a-zeile">
          <button
            type="button"
            className="a-knopf haupt"
            disabled={p.laeuft || !karta || !jezik || doppelt}
            onClick={async () => {
              if (await p.anlegen(karta, jezik, naziv.trim(), razina)) {
                setKarta("");
                setJezik("");
                setNaziv("");
              }
            }}
          >
            {t("admin.ig_neu_knopf")}
          </button>
        </div>
      </div>
    </details>
  );
}

// uređivanje igre: naziv, kratko ime, ulaz (poddomena), aktivna, broj prvog dana (1000–9999), izvori pitanja (redoslijed = redoslijed krugova paketa)
function IgraBearbeiten(p: { igra: Igra; d: Daten; laeuft: boolean; schliessen: () => void; speichern: (p: Record<string, unknown>) => Promise<boolean> }) {
  const { igra } = p;
  const [naziv, setNaziv] = useState(igra.naziv);
  const [kurz, setKurz] = useState(igra.kurz);
  const [einstieg, setEinstieg] = useState(igra.einstieg ?? "");
  const [znak, setZnak] = useState(igra.znak ?? ""); // 90-10
  const [aktiv, setAktiv] = useState(igra.aktiv);
  const [prijelaz, setPrijelaz] = useState(igra.pitanja_prijelaz); // 87-13
  const [tagNr, setTagNr] = useState(String(igra.prvi_dan_nr));
  const [quellen, setQuellen] = useState<Quelle[]>(igra.quellen);
  const [neuQ, setNeuQ] = useState("");
  const [neuEd, setNeuEd] = useState(p.d.izdanja[p.d.izdanja.length - 1] ?? "");
  const [koPoruka, setKoPoruka] = useState<{ text: string; fehler?: boolean } | null>(null); // 87-14d
  // 87-14d: igra kontinenta – po jedan izvor za svaki jezik kontinenta (admin_kontinent_izvori; zatim Spremi)
  const koIzvori = async () => {
    try {
      const r = await rpc<{ quellen: Quelle[]; fali: string[]; jezika: number }>("admin_kontinent_izvori", { p_karta: igra.karta, p_jezik: igra.jezik });
      setQuellen(r.quellen);
      const ok = t("admin.ig_ko_izvori_ok", { n: fmtZahl(r.quellen.length), jezika: fmtZahl(r.jezika) });
      setKoPoruka({ text: r.fali.length ? `${ok} ${t("admin.ig_ko_izvori_fali", { jezici: r.fali.join(", ") })}` : ok });
    } catch (e) {
      setKoPoruka({ text: aktionFehler(e), fehler: true });
    }
  };

  const nr = zahl(tagNr);
  const nrOk = Number.isInteger(nr) && nr >= 1000 && nr <= 9999;
  const geaendert =
    naziv !== igra.naziv || kurz !== igra.kurz || einstieg !== (igra.einstieg ?? "") || znak !== (igra.znak ?? "") || aktiv !== igra.aktiv || prijelaz !== igra.pitanja_prijelaz || tagNr !== String(igra.prvi_dan_nr) || JSON.stringify(quellen) !== JSON.stringify(igra.quellen);
  const vorhanden = (q: string, ed: string) => quellen.some((x) => x.quelle === q && x.izdanje === ed);
  const schieben = (i: number, um: number) => {
    const l = [...quellen];
    [l[i], l[i + um]] = [l[i + um], l[i]];
    setQuellen(l);
  };
  const verwerfen = () => {
    setNaziv(igra.naziv);
    setKurz(igra.kurz);
    setEinstieg(igra.einstieg ?? "");
    setZnak(igra.znak ?? "");
    setAktiv(igra.aktiv);
    setPrijelaz(igra.pitanja_prijelaz);
    setTagNr(String(igra.prvi_dan_nr));
    setQuellen(igra.quellen);
  };

  return (
    <section className="a-karte a-regeln" aria-labelledby="a-h-ig-bearbeiten">
      <h3 id="a-h-ig-bearbeiten">
        <code>{igra.kod}</code> · <b>{igra.karta}</b> · {igra.jezik}
      </h3>
      {(
        [
          ["naziv", naziv, setNaziv, "admin.ig_f_naziv"],
          ["kurz", kurz, setKurz, "admin.nz_sp_kurz"],
          ["einstieg", einstieg, setEinstieg, "admin.nz_sp_einstieg"],
        ] as const
      ).map(([k, w, setz, text]) => (
        <div key={k} className="a-regel">
          <label htmlFor={`a-ig-${k}`}>
            <span>{t(text)}</span>
          </label>
          <div className="a-regel-wert">
            <input id={`a-ig-${k}`} className="a-nz-text" value={w} onChange={(e) => setz(e.target.value)} />
          </div>
        </div>
      ))}
      {/* 90-10: znak igre (prazno = zastava jezika); slika WebP u spremniku znakovi pod istim imenom */}
      <div className="a-regel">
        <label htmlFor="a-ig-znak">
          <span>{t("admin.ig_f_znak")}</span>
          <span className="a-leise a-klein">{t("admin.ig_znak_h")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-ig-znak" className="a-nz-text" value={znak} onChange={(e) => setZnak(e.target.value.toLowerCase().replace(/[^a-z0-9_-]/g, ""))} maxLength={60} />
          {znak && znak === (igra.znak ?? "") && <BildHochladen bucket="znakovi" ime={znak} groesse={32} />}
        </div>
      </div>
      <div className="a-regel">
        <label htmlFor="a-ig-tagnr">
          <span>{t("admin.ig_f_prvi_dan")}</span>
          <span className="a-leise a-klein">{t("admin.ig_prvi_dan_h")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-ig-tagnr" type="number" min={1000} max={9999} step={1} value={tagNr} onChange={(e) => setTagNr(e.target.value)} aria-invalid={!nrOk} />
          {!nrOk && <span className="a-warn a-klein"> {t("admin.ig_fehler_tag_nr")}</span>}
        </div>
      </div>
      <div className="a-regel">
        <label htmlFor="a-ig-aktiv">
          <span>{t("admin.ig_f_aktiv")}</span>
          <span className="a-leise a-klein">{t("admin.ig_aktiv_h")}</span>
        </label>
        <div className="a-regel-wert">
          <button id="a-ig-aktiv" type="button" role="switch" aria-checked={aktiv} className={`a-aktiv-schalter${aktiv ? " an" : ""}`} onClick={() => setAktiv(!aktiv)}>
            <span className="a-aktiv-knopf" aria-hidden="true" />
            {t(aktiv ? "admin.sn_aktiv_an" : "admin.sn_aktiv_aus")}
          </button>
        </div>
      </div>

      {/* 87-13: nacionalna igra – privremeno i zajednička pitanja, dok nema nacionalnog seta */}
      {igra.razina === "nac" && (
        <div className="a-regel">
          <label htmlFor="a-ig-prijelaz">
            <span>{t("admin.ig_f_prijelaz")}</span>
            <span className="a-leise a-klein">{t("admin.ig_prijelaz_h", { karta: igra.karta })}</span>
          </label>
          <div className="a-regel-wert">
            <button id="a-ig-prijelaz" type="button" role="switch" aria-checked={prijelaz} className={`a-aktiv-schalter${prijelaz ? " an" : ""}`} onClick={() => setPrijelaz(!prijelaz)}>
              <span className="a-aktiv-knopf" aria-hidden="true" />
              {t(prijelaz ? "admin.sn_aktiv_an" : "admin.sn_aktiv_aus")}
            </button>
          </div>
        </div>
      )}

      {/* izvori pitanja: par izvor (ciljna skupina) + izdanje kataloga */}
      <div className="a-regel breit">
        <label>
          <span>{t("admin.ig_f_quellen")}</span>
          <span className="a-leise a-klein">{t("admin.ig_quellen_h")}</span>
        </label>
        <div className="a-regel-wert a-stapel">
          {quellen.length === 0 && <span className="a-warn a-klein">{t("admin.ig_keine_quellen")}</span>}
          {igra.karta.startsWith("KO-") && (
            <div className="a-stapel">
              <span className="a-leise a-klein">{t("admin.ig_ko_izvori_h")}</span>
              <div className="a-zeile">
                <button type="button" className="a-knopf" disabled={p.laeuft} onClick={koIzvori}>
                  {t("admin.ig_ko_izvori")}
                </button>
              </div>
              {koPoruka && <span className={koPoruka.fehler ? "a-warn a-klein" : "a-klein"}>{koPoruka.text}</span>}
            </div>
          )}
          {quellen.map((q, i) => (
            <div key={`${q.quelle}-${q.izdanje}`} className="a-zeile">
              <span>
                {i + 1}. {quelleText(q)} <span className="a-leise a-klein">{p.d.izvori.find((z) => z.id === q.quelle)?.name ?? ""}</span>
              </span>
              <button type="button" className="a-link-knopf" disabled={i === 0} onClick={() => schieben(i, -1)} aria-label={t("admin.ig_hoch")}>
                ↑
              </button>
              <button type="button" className="a-link-knopf" disabled={i === quellen.length - 1} onClick={() => schieben(i, 1)} aria-label={t("admin.ig_runter")}>
                ↓
              </button>
              <button type="button" className="a-link-knopf" onClick={() => setQuellen(quellen.filter((_, j) => j !== i))}>
                {t("admin.ig_entfernen")}
              </button>
            </div>
          ))}
          <div className="a-filter">
            <label>
              <span>{t("admin.ig_quelle")}</span>
              <select value={neuQ} onChange={(e) => setNeuQ(e.target.value)}>
                <option value="">–</option>
                {abc(p.d.izvori, (z) => z.id).map((z) => (
                  <option key={z.id} value={z.id}>
                    {z.id} · {z.name}
                  </option>
                ))}
              </select>
            </label>
            <label>
              <span>{t("admin.ig_izdanje")}</span>
              <select value={neuEd} onChange={(e) => setNeuEd(e.target.value)}>
                {p.d.izdanja.map((ed) => (
                  <option key={ed} value={ed}>
                    ed_{ed}
                  </option>
                ))}
              </select>
            </label>
            <button
              type="button"
              className="a-knopf"
              disabled={!neuQ || !neuEd || vorhanden(neuQ, neuEd)}
              onClick={() => {
                setQuellen([...quellen, { quelle: neuQ, izdanje: neuEd }]);
                setNeuQ("");
              }}
            >
              {t("admin.ig_hinzu")}
            </button>
          </div>
        </div>
      </div>

      <div className="a-regeln-knoepfe">
        <button type="button" className="a-knopf" disabled={p.laeuft} onClick={geaendert ? verwerfen : p.schliessen}>
          {t(geaendert ? "admin.app_verwerfen" : "admin.ig_schliessen")}
        </button>
        {geaendert && (
          <button
            type="button"
            className="a-knopf haupt"
            disabled={p.laeuft || !nrOk || !naziv.trim() || !kurz.trim()}
            onClick={() => p.speichern({ naziv: naziv.trim(), kurz: kurz.trim(), einstieg: einstieg.trim(), znak: znak.trim(), aktiv, pitanja_prijelaz: prijelaz, prvi_dan_nr: nr, quellen })}
          >
            {t("admin.es_speichern")}
          </button>
        )}
      </div>
    </section>
  );
}

// 81-00 (Kresimir 11. 12. 2026): brisanje cijele igre – stanje (dani, vožnje, dueli, lige, igrači), igra za Freundesligen, potvrda šifrom igre
type LoeschenInfo = { tage: number; fahrten: number; duelle: number; ligen: number; spieler: number; partner: number; ziele: { kod: string; naziv: string }[] };

function IgraLoeschen(p: { igra: Igra; laeuft: boolean; loeschen: (z: { fahrten: number; liga: string }, fortschritt: (n: number) => void) => Promise<void> }) {
  const [info, setInfo] = useState<LoeschenInfo | null>(null);
  const [liga, setLiga] = useState("");
  const [n, setN] = useState<number | null>(null);
  const [fehler, setFehler] = useState<string | null>(null);

  useEffect(() => {
    rpc<LoeschenInfo>("admin_igra_loeschen_info", { p_igra: p.igra.kod })
      .then((x) => {
        setInfo(x);
        setLiga(x.ziele[0]?.kod ?? "");
      })
      .catch((e) => setFehler(fehlerText(e)));
  }, [p.igra.kod]);

  return (
    <section className="a-karte a-stapel" aria-labelledby="a-h-ig-loeschen">
      <h3 id="a-h-ig-loeschen" className="a-zwischentitel">
        {t("admin.ig_lo_titel")} · <code>{p.igra.kod}</code>
      </h3>
      <p className="a-leise a-klein">{t("admin.ig_lo_h")}</p>
      {fehler && <div className="a-meldung">{fehler}</div>}
      {info && (
        <>
          <p>
            {t("admin.ig_lo_stand", {
              tage: fmtZahl(info.tage),
              fahrten: fmtZahl(info.fahrten),
              duelle: fmtZahl(info.duelle),
              ligen: fmtZahl(info.ligen),
              spieler: fmtZahl(info.spieler),
            })}
          </p>
          {info.partner > 0 && <div className="a-meldung">{t("admin.ig_lo_fehler_partner")}</div>}
          {info.ligen > 0 && (
            <div className="a-filter">
              <label>
                <span>{t("admin.ig_lo_ligen_ziel")}</span>
                <select value={liga} onChange={(e) => setLiga(e.target.value)}>
                  <option value="">–</option>
                  {abc(info.ziele, (z) => z.kod).map((z) => (
                    <option key={z.kod} value={z.kod}>
                      {z.kod} · {z.naziv}
                    </option>
                  ))}
                </select>
              </label>
            </div>
          )}
          {n !== null && p.laeuft && <p className="a-leise a-klein">{t("admin.ig_lo_laeuft", { n: fmtZahl(n) })}</p>}
          <div className="a-regeln-knoepfe">
            <button
              type="button"
              className="a-knopf"
              disabled={p.laeuft || info.partner > 0 || (info.ligen > 0 && !liga)}
              onClick={() => {
                setN(0);
                void p.loeschen({ fahrten: info.fahrten, liga }, setN);
              }}
            >
              {t("admin.ig_lo_titel")}
            </button>
          </div>
        </>
      )}
    </section>
  );
}

// karta: naziv, vremenska zona, aktivna; nova karta = kod od 2 velika slova i zadana pravila rute. 107-15: pravila rute uređuju se u Karte › Mreža
const TRASSE_ZADANO: Trasse = { min_km: 100, max_km: 1000, min_luft: 120 };
function KartaBearbeiten(p: { karta: Karta | null; d: Daten; laeuft: boolean; schliessen: () => void; speichern: (kod: string, p: Record<string, unknown>) => Promise<void> }) {
  const k = p.karta;
  const [kod, setKod] = useState(k?.kod ?? "");
  const [naziv, setNaziv] = useState(k?.naziv ?? "");
  const [zeitzone, setZeitzone] = useState(k?.zeitzone ?? "");
  const [jezik, setJezik] = useState(k?.jezik ?? "");
  const [aktiv, setAktiv] = useState(k?.aktiv ?? false);
  // 78-00e: adresa stranica kolodvora i obris karte (JSON: w, h, proj, laender[], nachbarn[], seen[]) – bez builda
  const [pfad, setPfad] = useState(k?.bahnhof_pfad ?? "");
  const [obris, setObris] = useState<Record<string, unknown> | null>(null);
  const [obrisFehler, setObrisFehler] = useState(false);
  const kodOk = /^[A-Z]{2}$/.test(kod);
  const geaendert =
    !k || naziv !== k.naziv || zeitzone !== k.zeitzone || aktiv !== k.aktiv || pfad !== (k.bahnhof_pfad ?? "") || obris !== null;
  const pfadOk = !pfad || /^\/[a-z]{2}\/[a-z0-9-]+\/$/.test(pfad);
  const obrisLesen = async (f: File | undefined) => {
    setObrisFehler(false);
    if (!f) return setObris(null);
    try {
      const o = JSON.parse(await f.text()) as Record<string, unknown>;
      const ok = typeof o.w === "number" && typeof o.h === "number" && typeof o.proj === "object" && Array.isArray(o.laender) && o.laender.length > 0;
      if (ok) setObris(o);
      else setObrisFehler(true);
    } catch {
      setObrisFehler(true);
    }
  };
  return (
    <div className="a-regeln a-stapel">
      <h3>{k ? <b>{k.kod}</b> : t("admin.kt_neu")}</h3>
      {!k && (
        <div className="a-regel">
          <label htmlFor="a-kt-kod">
            <span>{t("admin.kt_f_kod")}</span>
            <span className="a-leise a-klein">{t("admin.kt_kod_h")}</span>
          </label>
          <div className="a-regel-wert">
            <input id="a-kt-kod" className="a-schmal" maxLength={2} value={kod} onChange={(e) => setKod(e.target.value.toUpperCase().replace(/[^A-Z]/g, ""))} />
          </div>
        </div>
      )}
      <div className="a-regel">
        <label htmlFor="a-kt-naziv">
          <span>{t("admin.nz_sp_name")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-kt-naziv" className="a-nz-text" value={naziv} onChange={(e) => setNaziv(e.target.value)} />
        </div>
      </div>
      <div className="a-regel">
        <label htmlFor="a-kt-zone">
          <span>{t("admin.nz_sp_zeitzone")}</span>
        </label>
        <div className="a-regel-wert">
          <ZonaIzbor id="a-kt-zone" value={zeitzone} onChange={setZeitzone} />
        </div>
      </div>
      {/* izvorni jezik karte (tekstovi kolodvora): kod nove karte biramo; postojeću baza zasad ne mijenja (admin_karta_speichern) */}
      <div className="a-regel">
        <label htmlFor="a-kt-jezik">
          <span>{t("admin.kt_f_jezik")}</span>
          <span className="a-leise a-klein">{t("admin.kt_jezik_h")}</span>
        </label>
        <div className="a-regel-wert">
          {k ? (
            <span>{k.jezik ?? "–"}</span>
          ) : (
            <select id="a-kt-jezik" value={jezik} onChange={(e) => setJezik(e.target.value)}>
              <option value="">–</option>
              {abc(p.d.jezici, (j) => j.kod).map((j) => (
                <option key={j.kod} value={j.kod}>
                  {j.kod} · {j.naziv}
                </option>
              ))}
            </select>
          )}
        </div>
      </div>
      <div className="a-regel">
        <label>
          <span>{t("admin.kt_f_trasse")}</span>
        </label>
        <div className="a-regel-wert a-zeile">
          <span>
            {(({ min_km, max_km, min_luft }) => t("admin.kt_trasse_wert", { min: fmtZahl(min_km), max: fmtZahl(max_km), luft: fmtZahl(min_luft) }))(k?.trasse ?? TRASSE_ZADANO)}
          </span>
          {k && <GlavnoMjesto href={`/inhalte/netz/?karta=${encodeURIComponent(k.kod)}#pravila-rute`} put={["admin.nv_karte", "admin.app_netz"]} />}
        </div>
      </div>
      <div className="a-regel">
        <label htmlFor="a-kt-pfad">
          <span>{t("admin.kt_f_bahnhof_pfad")}</span>
          <span className="a-leise a-klein">{t("admin.kt_bahnhof_pfad_h")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-kt-pfad" className="a-nz-text" value={pfad} placeholder="/hr/kolodvor/" onChange={(e) => setPfad(e.target.value.trim().toLowerCase())} />
        </div>
      </div>
      <div className="a-regel">
        <label htmlFor="a-kt-obris">
          <span>{t("admin.kt_f_obris")}</span>
          <span className="a-leise a-klein">{t(k?.obris_w ? "admin.kt_obris_da" : "admin.kt_obris_nema")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-kt-obris" type="file" accept="application/json,.json" onChange={(e) => void obrisLesen(e.target.files?.[0])} />
          {obrisFehler && <span className="a-meldung">{t("admin.kt_obris_ungueltig")}</span>}
        </div>
      </div>
      <p className="a-leise a-klein">{t("admin.kt_obris_h")}</p>
      <div className="a-regel">
        <label htmlFor="a-kt-aktiv">
          <span>{t("admin.ig_f_aktiv")}</span>
          <span className="a-leise a-klein">{t("admin.kt_aktiv_h")}</span>
        </label>
        <div className="a-regel-wert">
          <button id="a-kt-aktiv" type="button" role="switch" aria-checked={aktiv} className={`a-aktiv-schalter${aktiv ? " an" : ""}`} onClick={() => setAktiv(!aktiv)}>
            <span className="a-aktiv-knopf" aria-hidden="true" />
            {t(aktiv ? "admin.sn_aktiv_an" : "admin.sn_aktiv_aus")}
          </button>
        </div>
      </div>
      <div className="a-regeln-knoepfe">
        <button type="button" className="a-knopf" disabled={p.laeuft} onClick={p.schliessen}>
          {t(k && geaendert ? "admin.app_verwerfen" : "admin.ig_schliessen")}
        </button>
        {geaendert && (
          <button
            type="button"
            className="a-knopf haupt"
            disabled={p.laeuft || !kodOk || !naziv.trim() || !zeitzone.trim() || (!k && !jezik) || !pfadOk || obrisFehler}
            onClick={() =>
              p.speichern(kod, { naziv: naziv.trim(), zeitzone: zeitzone.trim(), aktiv, bahnhof_pfad: pfad, ...(obris ? { obris } : {}), ...(k ? {} : { jezik, trasse: TRASSE_ZADANO }) })
            }
          >
            {t("admin.es_speichern")}
          </button>
        )}
      </div>
    </div>
  );
}

// jezik: naziv, jezik sučelja (ui_sprache, npr. de-AT), oznake uređaja (navigator.language → jezik); novi jezik = kod od 2 mala slova
function JezikBearbeiten(p: { jezik: Jezik | null; laeuft: boolean; schliessen: () => void; speichern: (kod: string, p: Record<string, unknown>) => Promise<void> }) {
  const j = p.jezik;
  const [kod, setKod] = useState(j?.kod ?? "");
  const [naziv, setNaziv] = useState(j?.naziv ?? "");
  const [ui, setUi] = useState(j?.ui_sprache ?? "");
  const [geraet, setGeraet] = useState((j?.geraet ?? []).join(", "));
  const liste = geraet.split(/[,\s]+/).map((x) => x.trim()).filter(Boolean);
  const kodOk = /^[a-z]{2,3}$/.test(kod); // 80-02: naše oznake 2–3 slova (chd)
  const geaendert = !j || naziv !== j.naziv || ui !== (j.ui_sprache ?? "") || liste.join(",") !== j.geraet.join(",");
  return (
    <div className="a-regeln a-stapel">
      <h3>{j ? j.kod : t("admin.jz_neu")}</h3>
      {!j && (
        <div className="a-regel">
          <label htmlFor="a-jz-kod">
            <span>{t("admin.jz_f_kod")}</span>
            <span className="a-leise a-klein">{t("admin.jz_kod_h")}</span>
          </label>
          <div className="a-regel-wert">
            <input id="a-jz-kod" className="a-schmal" maxLength={3} value={kod} onChange={(e) => setKod(e.target.value.toLowerCase().replace(/[^a-z]/g, ""))} />
          </div>
        </div>
      )}
      <div className="a-regel">
        <label htmlFor="a-jz-naziv">
          <span>{t("admin.nz_sp_name")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-jz-naziv" className="a-nz-text" value={naziv} onChange={(e) => setNaziv(e.target.value)} />
        </div>
      </div>
      <div className="a-regel">
        <label htmlFor="a-jz-ui">
          <span>{t("admin.jz_f_ui")}</span>
          <span className="a-leise a-klein">{t("admin.jz_ui_h")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-jz-ui" className="a-schmal" value={ui} placeholder="de-AT" onChange={(e) => setUi(e.target.value.trim())} />
        </div>
      </div>
      <div className="a-regel">
        <label htmlFor="a-jz-geraet">
          <span>{t("admin.jz_f_geraet")}</span>
          <span className="a-leise a-klein">{t("admin.jz_geraet_h")}</span>
        </label>
        <div className="a-regel-wert">
          <input id="a-jz-geraet" className="a-nz-text" value={geraet} placeholder="de-AT, de" onChange={(e) => setGeraet(e.target.value)} />
        </div>
      </div>
      <div className="a-regeln-knoepfe">
        <button type="button" className="a-knopf" disabled={p.laeuft} onClick={p.schliessen}>
          {t(j && geaendert ? "admin.app_verwerfen" : "admin.ig_schliessen")}
        </button>
        {geaendert && (
          <button
            type="button"
            className="a-knopf haupt"
            disabled={p.laeuft || !kodOk || !naziv.trim()}
            onClick={() => p.speichern(kod, { naziv: naziv.trim(), ui_sprache: ui, ...(liste.length ? { geraet: liste } : {}) })}
          >
            {t("admin.es_speichern")}
          </button>
        )}
      </div>
    </div>
  );
}
