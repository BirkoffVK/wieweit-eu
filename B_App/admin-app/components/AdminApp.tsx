"use client";
// Sprint 45-01a: ulaz u admin – prijava kao u starom adminu (e-pošta + lozinka → TOTP, prvi put postavljanje aplikacije za kodove),
// provjera u bazi (is_admin + aal2), jezik sučelja iz admin računa (44-06; ?sprache=xx = pseudo-jezik), izabrana igra, zatim ljuska.
// 107-04: provjera prijave, admin račun i tekstovi idu usporedno i jednom; tekstovi iz pamćenja preglednika (lib/texteSpeicher.ts), novija
// verzija dočita se nakon prikaza.
import { useCallback, useEffect, useMemo, useState, type FormEvent, type ReactNode } from "react";
import { AdminKontext, gemerktesSpiel, rpc, sb, spielMerken, type AdminIch, type AdminStand } from "@/lib/admin";
import { igraNaziv, igreMerken, kartaIgre, karteMerken } from "@/lib/igre";
import { adminTexteDa, texteHolen, texteOsvjezi, texteVergessen } from "@/lib/texteSpeicher";
import Shell from "./Shell";
import { adminTexte, PSEUDO, spracheBereit, spracheSetzen, t, texteLader, texteNeuLaden, uiGespeichert, uiSpracheSetzen } from "@web/lib/texte";
import { roboterToken } from "@web/lib/turnstile";
import { TURNSTILE_SITEKEY } from "@/lib/config";
import deAdmin from "@web/texte-admin/de-DE.json";

// 45-03j: tekstovi admina (admin.*) su odvojeni od igre – de-DE ugrađen, en-GB / hr-HR iz /daten/texte-admin/ (vorbereiten.mjs)
adminTexte(deAdmin);
// 78-00d (sadržaj bez builda): tekstovi igre i admina iz baze – admina tek nakon prijave (admin_ui_texte vraća null bez admin prava)
texteLader(
  (s) => texteHolen("spiel", s),
  (s) => texteHolen("admin", s),
);
// tekstovi jednom po otvaranju; prijava tek sada → dočitaju se samo tekstovi admina
let TEXTE: Promise<void> | null = null;
const texteBereit = () => (TEXTE ??= spracheBereit().catch(() => {}));

type Phase =
  | { art: "laedt" }
  | { art: "login" }
  | { art: "mfa"; faktor: string }
  | { art: "enroll"; faktor: string; qr: string; secret: string }
  | { art: "bereit"; ich: AdminIch; email: string };

const text = (e: unknown) => (e instanceof Error ? e.message : String(e));

export default function AdminApp({ children }: { children: ReactNode }) {
  const [phase, setPhase] = useState<Phase>({ art: "laedt" });
  const [meldung, setMeldung] = useState<string | null>(null);
  const [laeuft, setLaeuft] = useState(false);
  const [spiel, setSpiel] = useState("");
  const [offen, setOffen] = useState<number | null>(null);
  const [abosOffen, setAbosOffen] = useState<number | null>(null);
  const [textStand, setTextStand] = useState(0); // novija verzija tekstova stigla nakon prikaza → stranica se iznova iscrta

  const pruefen = useCallback(async () => {
    const { data: s } = await sb().auth.getSession();
    if (!s.session) {
      await texteBereit();
      return setPhase({ art: "login" });
    }
    const { data: aal, error: e1 } = await sb().auth.mfa.getAuthenticatorAssuranceLevel();
    if (e1 || aal.currentLevel !== "aal2") await texteBereit();
    if (e1) {
      setMeldung(e1.message);
      return setPhase({ art: "login" });
    }
    if (aal.currentLevel !== "aal2") {
      const { data: f, error: e2 } = await sb().auth.mfa.listFactors();
      if (e2) {
        setMeldung(e2.message);
        return setPhase({ art: "login" });
      }
      const fertig = f.all.find((x) => x.factor_type === "totp" && x.status === "verified");
      if (fertig) return setPhase({ art: "mfa", faktor: fertig.id });
      // nedovršeni pokušaji postavljanja smetaju novom – brišu se (kao u starom adminu)
      for (const x of f.all) if (x.factor_type === "totp" && x.status !== "verified") await sb().auth.mfa.unenroll({ factorId: x.id });
      const { data: en, error: e3 } = await sb().auth.mfa.enroll({ factorType: "totp", friendlyName: `WieWeit Admin ${Date.now()}` });
      if (e3 || !en) {
        setMeldung(e3?.message ?? "");
        return setPhase({ art: "login" });
      }
      const totp = (en as unknown as { totp: { qr_code: string; secret: string } }).totp;
      return setPhase({ art: "enroll", faktor: en.id, qr: totp.qr_code, secret: totp.secret });
    }
    const [ist, ich] = await Promise.all([
      rpc<boolean>("is_admin").catch((e) => {
        setMeldung(text(e));
        return false;
      }),
      rpc<AdminIch>("admin_ich").catch((): AdminIch => ({ ui_sprache: null, alle: true, spiele: [] })),
      texteBereit(),
    ]);
    if (!ist) {
      setMeldung(t("admin.kein_admin"));
      await sb().auth.signOut();
      return setPhase({ art: "login" });
    }
    // jezik iz admin računa ima prednost (drugi uređaj); xx ostaje samo u pregledniku
    const ui = ich.ui_sprache ?? "";
    if (uiGespeichert() !== PSEUDO && ui !== uiGespeichert()) return uiSpracheSetzen(ui);
    const gem = gemerktesSpiel();
    setSpiel(ich.spiele.some((x) => x.id === gem) ? gem : "");
    if (!adminTexteDa()) await texteNeuLaden().catch(() => {}); // 78-00d: prije prijave samo ugrađeni de-DE
    setMeldung(null);
    setPhase({ art: "bereit", ich, email: s.session.user.email ?? "" });
    texteOsvjezi()
      .then((neu) => neu && setTextStand((n) => n + 1))
      .catch(() => {});
  }, []);

  useEffect(() => {
    // ?sprache=xx (pseudo-jezik) / ?sprache=hr-HR / ?sprache= – kao u starom adminu; iznova učita jednom
    const q = new URLSearchParams(window.location.search).get("sprache");
    if (q !== null && q !== uiGespeichert()) return uiSpracheSetzen(q);
    void pruefen();
  }, [pruefen]);

  const ich = phase.art === "bereit" ? phase.ich : null;
  const sel = ich ? (ich.spiele.find((x) => x.id === spiel) ?? ich.spiele[0]) : undefined;
  if (sel) spracheSetzen(sel.sprache, sel.zeitzone); // formati i zona po izabranoj igri (prije prikaza)

  const offenNeu = useCallback(() => {
    rpc<number>("admin_pending_count", { p_spiel: spiel || null })
      .then(setOffen)
      .catch(() => setOffen(null));
    rpc<number>("admin_abos_offen")
      .then(setAbosOffen)
      .catch(() => setAbosOffen(null));
  }, [spiel]);
  useEffect(() => {
    if (phase.art !== "bereit") return;
    offenNeu();
    // 45-P3: samo dok je kartica vidljiva, svakih 5 min (broj se ionako osvježi nakon svake odluke)
    const i = window.setInterval(() => document.visibilityState === "visible" && offenNeu(), 5 * 60_000);
    return () => window.clearInterval(i);
  }, [phase.art, offenNeu]);

  // 107-08: nazivi igara samo za prikaz (nacionalna = zemlja na jeziku admina); iznova kad stignu noviji tekstovi
  const ichNamen = useMemo<AdminIch | null>(() => {
    if (phase.art !== "bereit") return null;
    const spiele = phase.ich.spiele.map((x) => ({ ...x, name: igraNaziv(x.id, x.name) }));
    igreMerken(spiele);
    return { ...phase.ich, spiele };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [phase, textStand]);

  const stand = useMemo<AdminStand | null>(
    () =>
      phase.art === "bereit" && ichNamen
        ? {
            ich: ichNamen,
            email: phase.email,
            spiel,
            spielSetzen: (id) => {
              spielMerken(id);
              if (id) karteMerken(kartaIgre(id)); // 107-09: igra u zaglavlju postavlja i kartu
              setSpiel(id);
            },
            offen,
            offenNeu,
            abosOffen,
            abmelden: () => {
              texteVergessen();
              sb()
                .auth.signOut()
                .finally(() => setPhase({ art: "login" }));
            },
          }
        : null,
    [phase, ichNamen, spiel, offen, offenNeu, abosOffen],
  );

  async function anmelden(ev: FormEvent<HTMLFormElement>) {
    ev.preventDefault();
    const f = new FormData(ev.currentTarget);
    setLaeuft(true);
    setMeldung(null);
    const captchaToken = await roboterToken(TURNSTILE_SITEKEY, "admin"); // 109-05: Supabase ga traži i ovdje čim je zaštita uključena
    const { error } = await sb().auth.signInWithPassword({ email: String(f.get("email") ?? "").trim(), password: String(f.get("passwort") ?? ""), options: { captchaToken } });
    setLaeuft(false);
    if (error) return setMeldung(t("server.anmeldung_fehlgeschlagen", { grund: error.message }));
    await pruefen();
  }
  async function codePruefen(ev: FormEvent<HTMLFormElement>, faktor: string) {
    ev.preventDefault();
    const code = String(new FormData(ev.currentTarget).get("code") ?? "").trim();
    setLaeuft(true);
    const { error } = await sb().auth.mfa.challengeAndVerify({ factorId: faktor, code });
    setLaeuft(false);
    if (error) return setMeldung(t("admin.code_falsch", { grund: error.message }));
    await pruefen();
  }

  if (stand)
    return (
      <AdminKontext.Provider value={stand}>
        <Shell key={textStand}>{children}</Shell>
      </AdminKontext.Provider>
    );

  return (
    <main className="a-anmeldung">
      <div className="a-karte a-anmeldung-karte">
        <div className="a-marke">
          <img src="/wieweit-logo.svg" alt="" width={20} height={25} />
          <span>
            WieWeit<span className="gelb">?</span>
            {/* texte:ignore – ime igre (marka) */}
          </span>
          <span className="a-marke-admin">{t("admin.admin")}</span>
        </div>
        {meldung && (
          <p className="a-meldung" role="alert">
            {meldung}
          </p>
        )}
        {phase.art === "laedt" && <p className="a-leise">{t("allgemein.laedt")}</p>}
        {phase.art === "login" && (
          <form className="a-formular" onSubmit={anmelden}>
            <h1>{t("konto.anmelden")}</h1>
            <label>
              <span>{t("konto.email")}</span>
              <input name="email" type="email" autoComplete="username" required />
            </label>
            <label>
              <span>{t("admin.passwort")}</span>
              <input name="passwort" type="password" autoComplete="current-password" required />
            </label>
            <button type="submit" className="a-knopf haupt" disabled={laeuft}>
              {t("allgemein.weiter")}
            </button>
          </form>
        )}
        {phase.art === "mfa" && (
          <form className="a-formular" onSubmit={(e) => codePruefen(e, phase.faktor)}>
            <h1>{t("admin.mfa_titel")}</h1>
            <label>
              <span>{t("admin.code_6")}</span>
              <input name="code" inputMode="numeric" autoComplete="one-time-code" pattern="\d{6}" maxLength={6} required autoFocus />
            </label>
            <button type="submit" className="a-knopf haupt" disabled={laeuft}>
              {t("konto.bestaetigen")}
            </button>
          </form>
        )}
        {phase.art === "enroll" && (
          <form className="a-formular" onSubmit={(e) => codePruefen(e, phase.faktor)}>
            <h1>{t("admin.enroll_titel")}</h1>
            <p>{t("admin.enroll_text")}</p>
            <img src={phase.qr} alt={t("admin.qr_code")} className="a-qr" />
            <p className="a-leise">
              {t("admin.ohne_kamera")} <code>{phase.secret}</code>
            </p>
            <label>
              <span>{t("admin.code_6")}</span>
              <input name="code" inputMode="numeric" autoComplete="one-time-code" pattern="\d{6}" maxLength={6} required />
            </label>
            <button type="submit" className="a-knopf haupt" disabled={laeuft}>
              {t("admin.einrichten")}
            </button>
          </form>
        )}
      </div>
    </main>
  );
}
