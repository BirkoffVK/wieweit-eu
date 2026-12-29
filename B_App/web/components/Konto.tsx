"use client";
// Račun igrača (Sprint 02, odluka 17. 11. 2026): prijava e-poštom, 6-znamenkastim kodom (bez lozinke).
// Sprint 25-0 (odluka Kresimira 23. 11. 2026): uz to prijava Googleom – isti tok, bez koda (lib/server.ts, oauth*).
// Bez prijave igra se anonimno na ovom uređaju; s računom su službene vožnje na svim uređajima.
import { IconKonto } from "./Icons";
import { useEffect, useState } from "react";
import { KONTO_EVENT, SERVER_AKTIV, ab16Merken, abmelden, anmeldewegeLaden, codeBestaetigen, codeSenden, emailZusatzBestaetigen, emailZusatzSenden, kontenCodeBestaetigen, kontenCodeSenden, kontenStarten, kontoLaden, oauthAnbieter, oauthRueckkehr, oauthStarten, oauthZusatz, type Anmeldeweg, type CodeArt, type Konto, type OAuthAnbieter } from "@/lib/server";

import { t, tn, tx, type TextKey } from "@/lib/texte";
import { useVersionSperre } from "@/lib/version";
import { Ab16 } from "./Bedingungen";
import { carobnjakStarten, carobnjaciPopis } from "./Vodic";
import type { CarobnjakId } from "@/lib/carobnjaci";
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

// Sprint 25-0: Google odbija prijavu u preglednicima unutar aplikacija (Instagram, TikTok, Facebook …) – ondje se gumb
// ne prikazuje i ostaje e-pošta s kodom (pravilo iz B_App/CLAUDE.md: prijava mora raditi i u tim preglednicima).
const IN_APP = /FBAN|FBAV|FB_IAB|Instagram|TikTok|musical_ly|Bytedance|Snapchat|Line\/|; wv\)/i;
const googleMoeglich = () => typeof navigator !== "undefined" && !IN_APP.test(navigator.userAgent);
// službeni Googleov znak (preuzeo Kresimir s developers.google.com/identity/branding-guidelines), datoteka se ne mijenja
const GOOGLE_ZEICHEN = `${process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? ""}/anmelden/google-g.png`;
// Prijava s Appleom (24. 12. 2026): Appleov znak je, kao Googleov, iznimka od pravila „bez tuđih marki“ – samo službene, nepromijenjene
// datoteke iz Appleova paketa „Logo-Sign-in-with-Apple“ (preuzeo Kresimir 24. 12. 2026): znak za gumbe s tekstom
// „Left White Logo Medium“ za crni gumb i „Left Black Logo Medium“ za bijeli gumb u tamnoj temi (31 × 44, razmak je u datoteci).
// Ne crtati i ne mijenjati. Appleova pravila: visina gumba = 233 % veličine slova, sistemski font, znak visok kao gumb.
const APPLE_ZEICHEN = (boja: "white" | "black") => `${process.env.NEXT_PUBLIC_WIEWEIT_BASEPATH ?? ""}/anmelden/apple-logo-${boja}.svg`;

// Obavijest nakon prijave na postojeći račun (18. 11. 2026, odluka Kresimira): stranica se osvježi odmah,
// a poruka ostaje u prozoru dok je igrač ne zatvori (OK) – ne nestaje sama. Sprema se u sessionStorage prije
// osvježavanja; isto i kad spajanje dovrši Spiel.tsx pri otvaranju igre.
const HINWEIS_KEY = "wieweit-konto-hinweis";

// 72-06: poruka se sprema kao KLJUČEVI (ne gotov tekst) – nakon osvježavanja jezik sučelja može biti drugi (gost na de-DE se prijavi
// na račun s hr-HR), pa se tekst slaže tek pri prikazu, na jeziku koji tada vrijedi
export type HinweisTeil = { k: TextKey; n?: number };
export function anmeldeHinweisTeile(r: { verschoben: number; nicht_offiziell: number } | null): HinweisTeil[] {
  const teile: HinweisTeil[] = [{ k: r && r.verschoben > 0 ? "konto.angemeldet_uebernommen" : "konto.angemeldet_gespeichert" }];
  const n = r?.nicht_offiziell ?? 0;
  if (n) teile.push({ k: "konto.nicht_offiziell", n });
  return teile;
}
const hinweisText = (teile: HinweisTeil[]) => teile.map((x) => (x.n != null ? tn(x.k, x.n) : t(x.k))).join(" ");
export const anmeldeHinweis = (r: { verschoben: number; nicht_offiziell: number } | null) => hinweisText(anmeldeHinweisTeile(r));

export function hinweisMerken(teile: HinweisTeil[]) {
  try {
    sessionStorage.setItem(HINWEIS_KEY, JSON.stringify(teile));
  } catch {}
}
function hinweisLesen(): HinweisTeil[] | null {
  try {
    const roh = sessionStorage.getItem(HINWEIS_KEY);
    if (!roh) return null;
    const x = JSON.parse(roh);
    return Array.isArray(x) ? (x as HinweisTeil[]) : null;
  } catch {
    return null; // stari zapis (gotov tekst) – ne prikazuje se
  }
}

// Ikona računa u zaglavlju (18. 11. 2026, odluka Kresimira): siva = anonimno, zelena kvačica = prijavljen.
// Dodir otvara „Fahrgast“ (02e: ime, Heimat, bilanca, prijava/odjava, podaci) – preko događaja, jer zaglavlje
// ne zna za navigaciju (Spiel.tsx sluša).
export const ANSICHT_EVENT = "wieweit:ansicht";

// Sprint 15 (A2, 20. 11. 2026): odjeljci Fahrgasta imaju id „fg-<bereich>“; tekstovi i poveznice skaču ravno na njih.
// Odjeljci se iscrtavaju tek nakon učitavanja (profilLaden, kontoLaden …), pa se čeka da element postoji i da se
// raspored smiri; tek onda pomak (bez glatkog pomicanja uz prefers-reduced-motion). Igrač koji sam pomiče stranicu
// prekida skok. Isto radi adresa ?ansicht=fahrgast&bereich=abo (Spiel.tsx).
export type FahrgastBereich = "konto" | "abo" | "fahrtenbuch" | "erfolge" | "bilanz" | "name" | "heimat" | "daten" | "sprache";
export const FAHRGAST_BEREICHE: FahrgastBereich[] = ["konto", "abo", "fahrtenbuch", "erfolge", "bilanz", "name", "heimat", "daten", "sprache"]; // 89: + sprache (Meine Spiele)
let bereichLauf = 0;

// Test 24. 11. 2026 (odluka Kresimira): Konto, Abo i podaci su u dijalogu „Konto“ na Fahrgastu – skok na njih otvara dijalog
export const KONTO_DIALOG_EVENT = "wieweit:konto-dialog";
let kontoWunsch = false;
export function kontoDialogWunschHolen(): boolean {
  const w = kontoWunsch;
  kontoWunsch = false;
  return w;
}

export function bereichZeigen(bereich: string) {
  if (!FAHRGAST_BEREICHE.includes(bereich as FahrgastBereich)) return;
  if (bereich === "konto" || bereich === "abo" || bereich === "daten") {
    kontoWunsch = true; // Fahrgast ga pročita pri otvaranju, ako još nije na zaslonu
    window.dispatchEvent(new Event(KONTO_DIALOG_EVENT));
    return;
  }
  const lauf = ++bereichLauf;
  const start = Date.now();
  let abbruch = false;
  const stopp = () => (abbruch = true);
  const ereignisse = ["wheel", "touchstart", "keydown"];
  ereignisse.forEach((e) => window.addEventListener(e, stopp, { passive: true }));
  const ende = () => ereignisse.forEach((e) => window.removeEventListener(e, stopp));
  const ruhig = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let letzte: number | null = null;
  let gleich = 0;
  const lage = (el: HTMLElement) => Math.round(el.getBoundingClientRect().top + window.scrollY);
  const schritt = () => {
    if (abbruch || lauf !== bereichLauf) return ende();
    const el = document.getElementById(`fg-${bereich}`);
    if (el) {
      const y = lage(el);
      gleich = y === letzte ? gleich + 1 : 0;
      letzte = y;
      // raspored miran (3 × 60 ms ista pozicija) ili najviše 4 s čekanja
      if (gleich >= 3 || Date.now() - start > 4000) {
        el.scrollIntoView({ behavior: ruhig ? "auto" : "smooth", block: "start" });
        // ispravak ako se sadržaj iznad još pomaknuo (npr. kasno učitan Abo)
        window.setTimeout(() => {
          if (!abbruch && lauf === bereichLauf && Math.abs(lage(el) - y) > 8) el.scrollIntoView({ behavior: "auto", block: "start" });
          ende();
        }, 900);
        return;
      }
    } else if (Date.now() - start > 6000) return ende();
    window.setTimeout(schritt, 60);
  };
  window.setTimeout(schritt, 60);
}

// otvori Fahrgast (i kad je već otvoren) i po želji skoči na odjeljak
export function fahrgastOeffnen(bereich?: FahrgastBereich) {
  window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: "fahrgast" }));
  if (bereich) bereichZeigen(bereich);
}

// Sprint 15 (A4, odluka Kresimira 20. 11. 2026): pri odjavi se brišu spremljeni dani računa u pregledniku (sve lige),
// inače gost vidi današnju vožnju računa kao „offiziell“ (Partie čita wieweit:<liga>:v3:tag:N). Tema ostaje.
const KONTO_SPEICHER = /^wieweit:[^:]+:(v3:tag:|ergebnisse$|nachberechnet:)/;
export function kontoSpeicherLeeren() {
  try {
    for (const k of Object.keys(localStorage)) if (KONTO_SPEICHER.test(k)) localStorage.removeItem(k);
  } catch {}
}

// A4: odjava s porukom i čistim stanjem; adresa bez ?ansicht=… → nakon osvježavanja Heute s porukom (KontoHinweis). Dijalog računa i Putnik › Profil.
export async function kontoAbmelden(): Promise<void> {
  await abmelden();
  kontoSpeicherLeeren();
  hinweisMerken([{ k: "konto.abgemeldet" }]);
  window.location.href = window.location.pathname;
}

// 04e: upute („So funktioniert's“) – odluka Kresimira 19. 11. 2026: tekst s uputama makne se s Heute, ostaje samo „?“
// Kresimir 15. 12. 2026: ❓ je izbornik (pravi <select> preko gumba, kao jezik) – „So funktioniert's“ i svi uključeni čarobnjaci; nema posebne stranice s popisom
export function HilfeKnopf() {
  const ansicht = (a: string) => window.dispatchEvent(new CustomEvent(ANSICHT_EVENT, { detail: a }));
  return (
    <label data-vodic="hilfe" className="thema hilfe-knopf" title={t("hilfe.so_funktionierts")}>
      <span aria-hidden="true">?</span>
      <select
        value=""
        aria-label={t("vodic.popis")}
        onChange={(e) => {
          const v = e.target.value;
          if (v === "regeln") ansicht("regeln");
          else if (v) carobnjakStarten(v as CarobnjakId, ansicht);
        }}
      >
        <option value="" disabled hidden>
          ?
        </option>
        <option value="regeln">{t("hilfe.so_funktionierts")}</option>
        <optgroup label={t("vodic.popis")}>
          {carobnjaciPopis().map((c) => (
            <option key={c.id} value={c.id}>
              {t(`vodic.n_${c.id}` as TextKey)}
            </option>
          ))}
        </optgroup>
      </select>
    </label>
  );
}

// Sprint 15 (A3): gost – na širem zaslonu pilula s natpisom „Anmelden“ (na uskom samo ikona, CSS), skok na prijavu;
// prijavljen – ikona s kvačicom, otvara Fahrgast na vrhu
export function KontoKnopf() {
  const [konto, setKonto] = useState<Konto | null>(null);
  useEffect(() => {
    if (!SERVER_AKTIV) return;
    const laden = () =>
      void kontoLaden()
        .then(setKonto)
        .catch(() => setKonto(null));
    laden();
    window.addEventListener(KONTO_EVENT, laden); // 106-08
    return () => window.removeEventListener(KONTO_EVENT, laden);
  }, []);
  if (!SERVER_AKTIV || !konto) return null;
  const an = !konto.anonym;
  const verborgen = an && !!konto.verborgen; // skrivena Appleova adresa se ne prikazuje
  const titel = verborgen ? t("konto.apple_verborgen") : an ? t("konto.konto_email", { email: konto.email }) : t("konto.anmelden");
  return (
    <button
      className={`thema konto-knopf${an ? " an" : " gast"}`}
      data-vodic="putnik"
      title={verborgen ? t("konto.apple_verborgen") : an ? t("konto.angemeldet_als_titel", { email: konto.email }) : t("konto.anmelden_titel")}
      aria-label={titel}
      onClick={() => (an ? fahrgastOeffnen() : fahrgastOeffnen("konto"))}
    >
      <span className="konto-figur" aria-hidden>
        <IconKonto />
      </span>
      {an ? (
        <span className="konto-haken" aria-hidden>
          ✓
        </span>
      ) : (
        <span className="konto-text" aria-hidden>
          {t("konto.anmelden")}
        </span>
      )}
    </button>
  );
}

export function KontoHinweis() {
  const [teile, setTeile] = useState<HinweisTeil[] | null>(null);
  // 26. 12. 2026 (C5b): Google / Apple koji je igrač htio dodati već ima svoj račun – pitanje „spojiti oba računa?“
  const [frage, setFrage] = useState(false);
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  useEffect(() => {
    setTeile(hinweisLesen());
    // Sprint 25-0: povratak s Googlea – poruka u istom prozoru (ostaje do OK)
    if (SERVER_AKTIV)
      oauthRueckkehr()
        .then((stand) => {
          if (stand === "vorhanden") return setFrage(true);
          const neu: HinweisTeil[] | null =
            stand === "verbunden"
              ? [{ k: oauthAnbieter() === "apple" ? "konto.apple_verbunden" : "konto.google_verbunden" }]
              : stand === "angemeldet"
                ? anmeldeHinweisTeile(null)
                : stand === "fehler"
                  ? [{ k: oauthAnbieter() === "apple" ? "konto.apple_fehler" : "konto.google_fehler" }]
                  : stand === "zusammengelegt"
                    ? [{ k: "konto.zusammengelegt" }]
                    : stand === "zwei_abos"
                      ? [{ k: "server.zwei_abos" }]
                      : stand === "konten_fehler"
                        ? [{ k: "fehler.etwas_schiefgelaufen" }]
                        : null;
          if (!neu) return;
          hinweisMerken(neu);
          // nakon spajanja (i neuspjelog) prijava je opet na polaznom računu – igra se učitava iznova, poruka ostaje do OK
          if (stand === "zusammengelegt" || stand === "zwei_abos" || stand === "konten_fehler") return window.location.reload();
          setTeile(neu);
        })
        .catch(() => {});
  }, []);
  // potvrda spajanja: preglednik odlazi na Google / Apple (prijava na drugi račun), pri uspjehu se ne vraća ovamo
  async function zusammenlegen() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await kontenStarten(oauthAnbieter());
      window.setTimeout(() => setLaeuft(false), 5000);
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
      setLaeuft(false);
    }
  }
  if (frage)
    return (
      <div className="konto-hinweis-hg" role="dialog" aria-modal="true">
        <div className="konto-hinweis">
          <p>{t("konto.zwei_konten")}</p>
          {meldung && <p className="meldung">{meldung}</p>}
          <div className="zeile konto-links">
            <button className="knopf haupt" disabled={laeuft} onClick={zusammenlegen}>
              {laeuft ? "…" : t("konto.zusammenlegen")}
            </button>
            <button className="knopf" disabled={laeuft} onClick={() => setFrage(false)}>
              {t("allgemein.abbrechen")}
            </button>
          </div>
        </div>
      </div>
    );
  if (!teile) return null;
  const text = hinweisText(teile);
  function schliessen() {
    try {
      sessionStorage.removeItem(HINWEIS_KEY);
    } catch {}
    setTeile(null);
  }
  return (
    <div className="konto-hinweis-hg" role="dialog" aria-modal="true" onClick={schliessen}>
      <div className="konto-hinweis" onClick={(e) => e.stopPropagation()}>
        <p className="konto-ok">{text}</p>
        <button className="knopf haupt" onClick={schliessen} autoFocus>
          {t("allgemein.ok")}
        </button>
      </div>
    </div>
  );
}

// Sprint 15 (A1): s „titel“ (Fahrgast) kutija sama piše naslov odjeljka – „Anmelden“ za gosta, „Konto“ kad je prijavljen –
// s id-om fg-konto (skok iz poveznica). Kompaktna verzija (Tagesbilanz, A5) otvara obrazac na mjestu.
export function KontoBox({ kompakt = false, titel = false }: { kompakt?: boolean; titel?: boolean }) {
  const [konto, setKonto] = useState<Konto | null>(null);
  const [offen, setOffen] = useState(!kompakt);
  const [email, setEmail] = useState("");
  const [code, setCode] = useState("");
  const [art, setArt] = useState<CodeArt | null>(null);
  const [ab16, setAb16] = useState(false); // 105-06: račun tek od 16 godina – bez kvačice nema ni koda ni Googlea / Applea
  const [laeuft, setLaeuft] = useState(false);
  const [meldung, setMeldung] = useState<string | null>(null);
  const [fertig, setFertig] = useState<string | null>(null);
  // 26. 12. 2026 (C5b): prijavljeni račun dodaje način prijave. wege = što račun već ima (null dok se ne učita);
  // zusatz: code = kod s nove adrese · frage = adresa već ima svoj račun, spojiti? · konten = kod drugog računa (spajanje)
  const [wege, setWege] = useState<Anmeldeweg[] | null>(null);
  const [zusatz, setZusatz] = useState<"code" | "frage" | "konten" | null>(null);
  useVersionSperre(art != null || zusatz != null || laeuft || email !== "" || code !== ""); // Sprint 40: prijava u tijeku (kod)

  useEffect(() => {
    if (!SERVER_AKTIV) return;
    kontoLaden()
      .then((k) => {
        setKonto(k);
        if (!k.anonym && !kompakt) anmeldewegeLaden().then(setWege, () => setWege(null));
      })
      .catch(() => setKonto(null));
  }, [kompakt]);

  // Test 24. 11. 2026: povratak s Googlea tipkom „natrag“ – gumbi opet uključeni (vidi mitOAuth)
  useEffect(() => {
    const zurueck = () => setLaeuft(false);
    const sichtbar = () => document.visibilityState === "visible" && setLaeuft(false);
    window.addEventListener("pageshow", zurueck);
    document.addEventListener("visibilitychange", sichtbar);
    return () => {
      window.removeEventListener("pageshow", zurueck);
      document.removeEventListener("visibilitychange", sichtbar);
    };
  }, []);
  if (!SERVER_AKTIV || !konto) return null;

  const kopf = (ueberschrift: string) =>
    titel ? (
      <h3 id="fg-konto" className="fg-titel">
        {ueberschrift}
      </h3>
    ) : null;

  async function senden(ev?: React.FormEvent) {
    ev?.preventDefault();
    const e = email.trim().toLowerCase();
    if (!ab16) return;
    if (!EMAIL.test(e)) return setMeldung(t("konto.email_ungueltig"));
    setLaeuft(true);
    setMeldung(null);
    try {
      await ab16Merken(); // potvrda mora biti u bazi prije nego što račun nastane
      setArt(await codeSenden(e));
      setEmail(e);
      setCode("");
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
    } finally {
      setLaeuft(false);
    }
  }

  async function bestaetigen(ev: React.FormEvent) {
    ev.preventDefault();
    if (!art || !/^\d{6,10}$/.test(code.replace(/\s/g, ""))) return setMeldung(t("konto.code_eingeben"));
    setLaeuft(true);
    setMeldung(null);
    try {
      const r = await codeBestaetigen(email, code, art);
      if (art === "verbinden") {
        // isti igrač, sada s e-poštom: povijest je već tu
        setKonto({ anonym: false, email });
        setFertig(t("konto.email_verbunden"));
      } else {
        // poruka se pokaže nakon osvježavanja (KontoHinweis) i ostaje do OK; igra učitava službene vožnje računa
        hinweisMerken(anmeldeHinweisTeile(r));
        window.location.reload();
      }
      setArt(null);
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
    } finally {
      setLaeuft(false);
    }
  }

  // Sprint 25-0: odlazak na Google; pri uspjehu se stranica napušta, pa se „laeuft“ vraća samo kod greške.
  // Test 24. 11. 2026 (Kresimir, mobitel): ako igrač s Googlea dođe natrag tipkom „natrag“, preglednik vrati stranicu iz
  // memorije sa starim stanjem – gumbi su ostali isključeni („Code senden“ nije radio dok se dijalog ne otvori ponovo).
  // Zato se „laeuft“ vraća i kad se stranica opet pokaže, i ako odlazak na Google za nekoliko sekundi ne uspije.
  async function mitOAuth(anbieter: OAuthAnbieter) {
    if (!ab16) return;
    setLaeuft(true);
    setMeldung(null);
    try {
      await ab16Merken();
      await oauthStarten(anbieter);
      window.setTimeout(() => setLaeuft(false), 5000);
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
      setLaeuft(false);
    }
  }

  // ---- 26. 12. 2026 (C5b): još jedan način prijave na prijavljenom računu ----
  // Google / Apple: preglednik odlazi pružatelju; ishod (povezano ili „već ima svoj račun“) javlja KontoHinweis nakon povratka
  async function wegDazu(anbieter: OAuthAnbieter) {
    setLaeuft(true);
    setMeldung(null);
    try {
      await oauthZusatz(anbieter);
      window.setTimeout(() => setLaeuft(false), 5000);
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
      setLaeuft(false);
    }
  }

  // e-pošta uz skrivenu Appleovu adresu: kod na novu adresu, ili pitanje o spajanju ako adresa već ima svoj račun
  async function zusatzSenden(ev?: React.FormEvent) {
    ev?.preventDefault();
    const e = email.trim().toLowerCase();
    if (!EMAIL.test(e)) return setMeldung(t("konto.email_ungueltig"));
    setLaeuft(true);
    setMeldung(null);
    try {
      if (zusatz === "konten") await kontenCodeSenden(e);
      else setZusatz((await emailZusatzSenden(e)) === "code" ? "code" : "frage");
      setEmail(e);
      setCode("");
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
    } finally {
      setLaeuft(false);
    }
  }

  // „Spojiti“: kod ide na adresu drugog računa – tek točan kod dokazuje da je i taj račun igračev
  async function kontenCode() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await kontenCodeSenden(email);
      setCode("");
      setZusatz("konten");
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
    } finally {
      setLaeuft(false);
    }
  }

  async function zusatzBestaetigen(ev: React.FormEvent) {
    ev.preventDefault();
    if (!/^\d{6,10}$/.test(code.replace(/\s/g, ""))) return setMeldung(t("konto.code_eingeben"));
    setLaeuft(true);
    setMeldung(null);
    try {
      if (zusatz === "konten") {
        // drugi račun je spojen i obrisan: igra se učitava iznova (vožnje, lige, dueli), poruka ostaje do OK
        const r = await kontenCodeBestaetigen(email, code);
        const teile: HinweisTeil[] = [{ k: "konto.zusammengelegt" }];
        if (r.nicht_offiziell) teile.push({ k: "konto.nicht_offiziell", n: r.nicht_offiziell });
        hinweisMerken(teile);
        window.location.reload();
        return;
      }
      await emailZusatzBestaetigen(email, code);
      setKonto({ anonym: false, email, verborgen: false });
      setFertig(t("konto.email_verbunden"));
      anmeldewegeLaden().then(setWege, () => {});
      setZusatz(null);
      setEmail("");
      setCode("");
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
    } finally {
      setLaeuft(false);
    }
  }

  async function abmeldenJetzt() {
    setLaeuft(true);
    setMeldung(null);
    try {
      await kontoAbmelden();
    } catch (err) {
      setMeldung(err instanceof Error ? err.message : String(err));
      setLaeuft(false);
    }
  }

  // Sprint 25 (M3): prijavljeni ne vidi blok računa u Tagesbilanzu – samo u Fahrgast → Konto
  if (!konto.anonym && kompakt) return null;
  if (!konto.anonym) {
    // što računu još nedostaje: Google (ne u preglednicima unutar aplikacija), Apple; e-pošta samo uz skrivenu Appleovu adresu
    // (račun s pravom adresom već se može prijaviti kodom na nju)
    const mitGoogle = !!wege && !wege.includes("google") && googleMoeglich();
    const mitApple = !!wege && !wege.includes("apple");
    const mitEmail = !!wege && !!konto.verborgen;
    return (
      <>
        {kopf(t("konto.konto"))}
        <div className="kasten konto-box">
          {fertig && <p className="konto-ok">{fertig}</p>}
          <p>{konto.verborgen ? t("konto.apple_verborgen") : tx("konto.angemeldet_als", { email: <b key="e">{konto.email}</b> })}</p>
          {!zusatz && (mitGoogle || mitApple || mitEmail) && (
            <>
              <p className="leise klein">{t("konto.weiterer_weg")}</p>
              {mitGoogle && (
                <button className="knopf google-knopf" type="button" disabled={laeuft} onClick={() => wegDazu("google")}>
                  <img src={GOOGLE_ZEICHEN} alt="" width={40} height={40} />
                  <span>{t("konto.mit_google")}</span>
                </button>
              )}
              {mitApple && (
                <button className="knopf apple-knopf" type="button" disabled={laeuft} onClick={() => wegDazu("apple")}>
                  <img className="apple-hell" src={APPLE_ZEICHEN("white")} alt="" width={31} height={44} />
                  <img className="apple-dunkel" src={APPLE_ZEICHEN("black")} alt="" width={31} height={44} />
                  <span>{t("konto.mit_apple")}</span>
                </button>
              )}
              {mitEmail && (
                <form className="eingabe konto-form" onSubmit={zusatzSenden}>
                  <label className="konto-label" htmlFor="konto-email-z">
                    {t("konto.email")}
                  </label>
                  <input
                    id="konto-email-z"
                    type="email"
                    value={email}
                    onChange={(e) => {
                      setEmail(e.target.value);
                      setMeldung(null);
                    }}
                    placeholder={t("konto.email_platzhalter")}
                    autoComplete="email"
                    inputMode="email"
                  />
                  <button className="knopf haupt" disabled={laeuft || !email.trim()}>
                    {laeuft ? "…" : t("konto.code_senden")}
                  </button>
                </form>
              )}
            </>
          )}
          {zusatz === "frage" && (
            <>
              <p>{t("konto.zwei_konten")}</p>
              <div className="zeile konto-links">
                <button className="knopf haupt" type="button" disabled={laeuft} onClick={kontenCode}>
                  {laeuft ? "…" : t("konto.zusammenlegen")}
                </button>
                <button className="knopf" type="button" disabled={laeuft} onClick={() => setZusatz(null)}>
                  {t("allgemein.abbrechen")}
                </button>
              </div>
            </>
          )}
          {(zusatz === "code" || zusatz === "konten") && (
            <>
              <p>{tx("konto.code_geschickt", { email: <b key="e">{email}</b> })}</p>
              <form className="eingabe" onSubmit={zusatzBestaetigen}>
                <input
                  value={code}
                  onChange={(e) => {
                    setCode(e.target.value);
                    setMeldung(null);
                  }}
                  placeholder="123456"
                  inputMode="numeric"
                  autoComplete="one-time-code"
                  maxLength={12}
                />
                <button className="knopf haupt" disabled={laeuft || !code.trim()}>
                  {laeuft ? "…" : t("konto.bestaetigen")}
                </button>
              </form>
              <div className="zeile konto-links">
                <button className="knopf" type="button" disabled={laeuft} onClick={() => zusatzSenden()}>
                  {t("konto.neuer_code")}
                </button>
                <button
                  className="knopf"
                  type="button"
                  disabled={laeuft}
                  onClick={() => {
                    setZusatz(null);
                    setCode("");
                  }}
                >
                  {t("konto.andere_email")}
                </button>
              </div>
            </>
          )}
          <button className="knopf" disabled={laeuft} onClick={abmeldenJetzt}>
            {t("konto.abmelden")}
          </button>
          {meldung && <p className="meldung">{meldung}</p>}
        </div>
      </>
    );
  }

  if (!offen)
    return (
      <div data-vodic="racun" className="kasten konto-box kompakt">
        {/* 72-03: kartica ne stoji prazna – rečenica zašto */}
        <p className="konto-satz leise klein">{t("konto.anmelden_titel")}</p>
        {/* Sprint 25 (tekst, pravilo 1.7): jedan gumb govori oboje */}
        <button className="knopf" onClick={() => setOffen(true)}>
          {t("konto.fahrten_sichern")}
        </button>
      </div>
    );

  return (
    <>
    {kopf(fertig ? t("konto.konto") : t("konto.anmelden"))}
    <div className="kasten konto-box">
      {fertig && <p className="konto-ok">{fertig}</p>}
      {!fertig && !art && (
        <>
          <Ab16 an={ab16} setzen={setAb16} gast />
          {googleMoeglich() && (
            <button className="knopf google-knopf" type="button" disabled={laeuft || !ab16} onClick={() => mitOAuth("google")}>
              <img src={GOOGLE_ZEICHEN} alt="" width={40} height={40} />
              <span>{t("konto.mit_google")}</span>
            </button>
          )}
          <button className="knopf apple-knopf" type="button" disabled={laeuft || !ab16} onClick={() => mitOAuth("apple")}>
            <img className="apple-hell" src={APPLE_ZEICHEN("white")} alt="" width={31} height={44} />
            <img className="apple-dunkel" src={APPLE_ZEICHEN("black")} alt="" width={31} height={44} />
            <span>{t("konto.mit_apple")}</span>
          </button>
          <hr className="konto-trenner" />
        </>
      )}
      {!fertig && !art && (
        <p className="leise klein">{t("konto.kein_passwort")}</p>
      )}
      {!art && !fertig && (
        <form className="eingabe konto-form" onSubmit={senden}>
          <label className="konto-label" htmlFor={kompakt ? "konto-email-k" : "konto-email"}>
            {t("konto.email")}
          </label>
          <input
            id={kompakt ? "konto-email-k" : "konto-email"}
            type="email"
            value={email}
            onChange={(e) => {
              setEmail(e.target.value);
              setMeldung(null);
            }}
            placeholder={t("konto.email_platzhalter")}
            autoComplete="email"
            inputMode="email"
          />
          <button className="knopf haupt" disabled={laeuft || !ab16 || !email.trim()}>
            {laeuft ? "…" : t("konto.code_senden")}
          </button>
        </form>
      )}
      {art && (
        <>
          <p>
            {tx("konto.code_geschickt", { email: <b key="e">{email}</b> })}
          </p>
          <form className="eingabe" onSubmit={bestaetigen}>
            <input
              value={code}
              onChange={(e) => {
                setCode(e.target.value);
                setMeldung(null);
              }}
              placeholder="123456"
              inputMode="numeric"
              autoComplete="one-time-code"
              maxLength={12}
            />
            <button className="knopf haupt" disabled={laeuft || !code.trim()}>
              {laeuft ? "…" : t("konto.bestaetigen")}
            </button>
          </form>
          <div className="zeile konto-links">
            <button className="knopf" type="button" disabled={laeuft} onClick={() => senden()}>
              {t("konto.neuer_code")}
            </button>
            <button
              className="knopf"
              type="button"
              disabled={laeuft}
              onClick={() => {
                setArt(null);
                setCode("");
              }}
            >
              {t("konto.andere_email")}
            </button>
          </div>
        </>
      )}
      {meldung && <p className="meldung">{meldung}</p>}
    </div>
    </>
  );
}
