import { t, aktuelleSprache, intlZahl } from "./texte";
import { versionSperre } from "./version";
import { OHNE_CENT, PLUS_STEUER, type PreisArt } from "./preis";
export type { PreisArt };
// Sprint 06b – Wie weit? Abo (odluke Kresimira 20. 11. 2026): Paddle checkout u pregledniku (Paddle.js v2 s CDN-a).
// Javni podaci (smiju u preglednik), u web/.env.local:
//   NEXT_PUBLIC_PADDLE_CLIENT_TOKEN  – client-side token (sandbox: test_…, pravi račun: live_…)
//   NEXT_PUBLIC_PADDLE_PREIS_MONAT   – price ID mjesečne cijene (pri_…)
//   NEXT_PUBLIC_PADDLE_PREIS_JAHR    – price ID godišnje cijene (pri_…)
//   NEXT_PUBLIC_PADDLE_PREIS_PAKET   – Sprint 37-04: price ID paketa Fahrscheina (jednokratno, ~30 €); prazno = nema prodaje
//   NEXT_PUBLIC_PADDLE_PREIS_FAMILIE_MONAT / _JAHR – Sprint 104: Family (4 računa) = 2 × Solo; prazno = Family se ne prodaje
//   (isti ID-jevi i u fahrschein_einstellungen paddle_family_preis_monat / _jahr – webhook po njima prepoznaje Family)
// Tajni API ključ i webhook secret NIKAD ovdje – samo Supabase secrets (Edge funkcije paddle i fahrt).
// Pravo pristupa ne daje preglednik: nakon kupnje Paddle šalje webhook → baza upisuje Abo; igra samo čeka stanje.

export const KASSE_EVENT = "wieweit-kasse"; // Paddle prozor otvoren (detail true) / zatvoren (false) – dijalog „Konto“ se dotad skloni
const kasse = (offen: boolean) => window.dispatchEvent(new CustomEvent(KASSE_EVENT, { detail: offen }));
export const ABO_WACHE_EVENT = "wieweit-abo-wache"; // 105-11: stranica pretplate otvorena – Spiel 30 min pazi na promjenu
export const LIGEN_OHNE_ABO = 3; // 106-11: vrijedi i na probi (baza liga_grenzen) – samo za tekst uz probu
export const ABO_EVENT = "wieweit-abo"; // stanje Aboa/probe promijenjeno (Spiel ponovno provjerava status)
// Sprint 104 (Kresimir 23. i 24. 12. 2026): Family = 2 × Solo, 4 igrača; velike zemlje plaćaju u svojoj valuti. Iznosi žive samo u Paddleu
// (upisuje ih tools/paddle/cijene.mjs) – igra ih čita preko preiseLaden(), nikad fiksno u kodu.

const TOKEN = process.env.NEXT_PUBLIC_PADDLE_CLIENT_TOKEN ?? "";
const PREIS = {
  monat: process.env.NEXT_PUBLIC_PADDLE_PREIS_MONAT ?? "",
  jahr: process.env.NEXT_PUBLIC_PADDLE_PREIS_JAHR ?? "",
};
export const KAUF_BEREIT = !!TOKEN && !!PREIS.monat && !!PREIS.jahr;
const PREIS_PAKET = process.env.NEXT_PUBLIC_PADDLE_PREIS_PAKET ?? "";
const PREIS_FAMILIE = {
  monat: process.env.NEXT_PUBLIC_PADDLE_PREIS_FAMILIE_MONAT ?? "",
  jahr: process.env.NEXT_PUBLIC_PADDLE_PREIS_FAMILIE_JAHR ?? "",
};
export const FAMILIE_BEREIT = !!TOKEN && !!PREIS_FAMILIE.monat && !!PREIS_FAMILIE.jahr;
export const PAKET_BEREIT = !!TOKEN && !!PREIS_PAKET;
const SANDBOX = TOKEN.startsWith("test_");

type PreisVorschau = {
  data: {
    currencyCode: string;
    address?: { countryCode?: string } | null;
    details: { lineItems: { price: { id: string }; totals: { subtotal: string; total: string } }[] };
  };
};
type PaddleJs = {
  Environment: { set(umgebung: string): void };
  Initialize(o: { token: string; eventCallback?: (e: { name?: string }) => void }): void;
  Checkout: { open(o: unknown): void };
  PricePreview(o: { items: { priceId: string; quantity: number }[] }): Promise<PreisVorschau>;
};
declare global {
  interface Window {
    Paddle?: PaddleJs;
  }
}

let laden: Promise<PaddleJs> | null = null;
let nachKauf: (() => void) | null = null;

function paddle(): Promise<PaddleJs> {
  if (!laden)
    laden = new Promise<PaddleJs>((ok, nein) => {
      const fertig = () => {
        const P = window.Paddle;
        if (!P) return nein(new Error(t("abo.paddle_fehler")));
        if (SANDBOX) P.Environment.set("sandbox");
        P.Initialize({
          token: TOKEN,
          eventCallback: (e) => {
            if (e?.name === "checkout.completed") nachKauf?.();
            if (e?.name === "checkout.closed") {
              versionSperre("paddle", false); // Sprint 40
              kasse(false);
            }
          },
        });
        ok(P);
      };
      if (window.Paddle) return fertig();
      const s = document.createElement("script");
      s.src = "https://cdn.paddle.com/paddle/v2/paddle.js";
      s.async = true;
      s.onload = fertig;
      s.onerror = () => nein(new Error(t("abo.paddle_fehler_spaeter")));
      document.head.appendChild(s);
    }).catch((e) => {
      laden = null;
      throw e;
    });
  return laden;
}

// Sprint 104-07: cijene za zemlju igrača (Paddle je određuje po IP adresi, isto kao u naplati)
type Preis = { betrag: number; waehrung: string; plusSteuer: boolean }; // betrag u najmanjoj jedinici valute
export type PreisListe = Partial<Record<PreisArt, Preis>>;
let preise: Promise<PreisListe> | null = null;

export function preiseLaden(): Promise<PreisListe> {
  if (!preise)
    preise = (async () => {
      const ids: [PreisArt, string][] = [
        ...(KAUF_BEREIT ? ([["monat", PREIS.monat], ["jahr", PREIS.jahr]] as [PreisArt, string][]) : []),
        ...(FAMILIE_BEREIT ? ([["familie_monat", PREIS_FAMILIE.monat], ["familie_jahr", PREIS_FAMILIE.jahr]] as [PreisArt, string][]) : []),
      ];
      if (!ids.length) return {};
      const P = await paddle();
      const { data } = await P.PricePreview({ items: ids.map(([, priceId]) => ({ priceId, quantity: 1 })) }).catch(() => {
        throw new Error(t("abo.paddle_fehler_spaeter"));
      });
      const plusSteuer = PLUS_STEUER.includes(data.address?.countryCode ?? "");
      const liste: PreisListe = {};
      for (const [art, id] of ids) {
        const z = data.details.lineItems.find((x) => x.price.id === id);
        if (z) liste[art] = { betrag: Number(plusSteuer ? z.totals.subtotal : z.totals.total), waehrung: data.currencyCode, plusSteuer };
      }
      return liste;
    })().catch((e) => {
      preise = null; // sljedeće otvaranje pokušava ponovno
      throw e;
    });
  return preise;
}

/** Cijena u zapisu jezika sučelja: „3,99 €“, „$3.99 + tax“, „2.990 $“ (bez decimala kad ih valuta nema ili je iznos cijeli). */
export function preisText(p: Preis): string {
  const betrag = OHNE_CENT.includes(p.waehrung) ? p.betrag : p.betrag / 100;
  const stellen = Number.isInteger(betrag) ? 0 : 2;
  const preis = new Intl.NumberFormat(intlZahl(), { style: "currency", currency: p.waehrung, minimumFractionDigits: stellen, maximumFractionDigits: stellen }).format(betrag);
  return p.plusSteuer ? t("abo.plus_steuer", { preis }) : preis;
}

// 28. 12. 2026: Paddleova poveznica za plaćanje (Checkout settings › Default payment link = https://wieweit.com/): iz e-pošte o neuspjeloj
// naplati ili promjeni kartice kupac stiže na /?_ptxn=txn_…. Paddle inače učitavamo tek pri kupnji, pa se prozor ovdje otvara sam.
export function zahlungAusLink(danach: () => void) {
  const q = new URLSearchParams(window.location.search);
  const id = q.get("_ptxn");
  if (!id) return;
  q.delete("_ptxn"); // osvježavanje stranice ne otvara prozor ponovno
  window.history.replaceState(window.history.state, "", `${window.location.pathname}${q.toString() ? `?${q}` : ""}${window.location.hash}`);
  if (!TOKEN || !/^txn_[a-z0-9]+$/.test(id)) return;
  paddle()
    .then((P) => {
      nachKauf = danach;
      versionSperre("paddle", true);
      kasse(true);
      P.Checkout.open({
        transactionId: id, // bez locale: jezik igre tada još nije učitan, Paddle uzima jezik preglednika
        settings: { displayMode: "overlay", theme: document.documentElement.dataset.theme === "dunkel" ? "dark" : "light" },
      });
    })
    .catch((e) => console.error("paddle", e));
}

// checkout kao prozor iznad igre; user_id ide u custom_data → webhook zna kome pripada Abo
// Sprint 104: familie_monat / familie_jahr – Family; familieId = preuzimanje plaćanja postojeće obitelji (član plaća dalje)
export type KaufPlan = "monat" | "jahr" | "paket" | "familie_monat" | "familie_jahr";
/** Jezici čija se Paddleova oznaka razlikuje od prva dva slova naše. */
const PADDLE_JEZIK: Record<string, string> = { "nb-NO": "no", "pt-BR": "pt-BR" };

export async function kaufen(plan: KaufPlan, kunde: { uid: string; email: string }, danach: () => void, familieId?: string) {
  const familie = plan === "familie_monat" || plan === "familie_jahr";
  if (plan === "paket" ? !PAKET_BEREIT : familie ? !FAMILIE_BEREIT : !KAUF_BEREIT) throw new Error(t("abo.kauf_eingerichtet"));
  const preis = plan === "paket" ? PREIS_PAKET : plan === "familie_monat" ? PREIS_FAMILIE.monat : plan === "familie_jahr" ? PREIS_FAMILIE.jahr : PREIS[plan];
  const P = await paddle();
  nachKauf = danach;
  versionSperre("paddle", true); // Sprint 40: ne osvježavati dok je naplata otvorena
  kasse(true);
  P.Checkout.open({
    items: [{ priceId: preis, quantity: 1 }],
    customer: { email: kunde.email },
    customData: { user_id: kunde.uid, ...(familie ? { familie: "1", ...(familieId ? { familie_id: familieId } : {}) } : {}) },
    settings: {
      displayMode: "overlay",
      locale: PADDLE_JEZIK[aktuelleSprache()] ?? aktuelleSprache().slice(0, 2), // Sprint 37: jezik igre; što Paddle nema, prikaže na engleskom
      allowLogout: false,
      theme: document.documentElement.dataset.theme === "dunkel" ? "dark" : "light",
    },
  });
}
