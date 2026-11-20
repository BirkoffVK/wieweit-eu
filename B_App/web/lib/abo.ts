// Sprint 06b – Wie weit? Abo (odluke Kresimira 20. 11. 2026): Paddle checkout u pregledniku (Paddle.js v2 s CDN-a).
// Javni podaci (smiju u preglednik), u web/.env.local:
//   NEXT_PUBLIC_PADDLE_CLIENT_TOKEN  – client-side token (sandbox: test_…, pravi račun: live_…)
//   NEXT_PUBLIC_PADDLE_PREIS_MONAT   – price ID mjesečne cijene (pri_…), 3,99 € / 3,99 CHF
//   NEXT_PUBLIC_PADDLE_PREIS_JAHR    – price ID godišnje cijene (pri_…), 29,99 € / 29,99 CHF
// Tajni API ključ i webhook secret NIKAD ovdje – samo Supabase secrets (Edge funkcije paddle i fahrt).
// Pravo pristupa ne daje preglednik: nakon kupnje Paddle šalje webhook → baza upisuje Abo; igra samo čeka stanje.

export const ABO_EVENT = "wieweit-abo"; // stanje Aboa/probe promijenjeno (Spiel ponovno provjerava Regio)
export const ABO_PREISE = { monat: "3,99 €", jahr: "29,99 €" };

const TOKEN = process.env.NEXT_PUBLIC_PADDLE_CLIENT_TOKEN ?? "";
const PREIS = {
  monat: process.env.NEXT_PUBLIC_PADDLE_PREIS_MONAT ?? "",
  jahr: process.env.NEXT_PUBLIC_PADDLE_PREIS_JAHR ?? "",
};
export const KAUF_BEREIT = !!TOKEN && !!PREIS.monat && !!PREIS.jahr;
const SANDBOX = TOKEN.startsWith("test_");

type PaddleJs = {
  Environment: { set(umgebung: string): void };
  Initialize(o: { token: string; eventCallback?: (e: { name?: string }) => void }): void;
  Checkout: { open(o: unknown): void };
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
        if (!P) return nein(new Error("Paddle konnte nicht geladen werden."));
        if (SANDBOX) P.Environment.set("sandbox");
        P.Initialize({
          token: TOKEN,
          eventCallback: (e) => {
            if (e?.name === "checkout.completed") nachKauf?.();
          },
        });
        ok(P);
      };
      if (window.Paddle) return fertig();
      const s = document.createElement("script");
      s.src = "https://cdn.paddle.com/paddle/v2/paddle.js";
      s.async = true;
      s.onload = fertig;
      s.onerror = () => nein(new Error("Paddle konnte nicht geladen werden. Bitte später noch einmal."));
      document.head.appendChild(s);
    }).catch((e) => {
      laden = null;
      throw e;
    });
  return laden;
}

// checkout kao prozor iznad igre; user_id ide u custom_data → webhook zna kome pripada Abo
export async function kaufen(plan: "monat" | "jahr", kunde: { uid: string; email: string }, danach: () => void) {
  if (!KAUF_BEREIT) throw new Error("Der Kauf wird gerade eingerichtet.");
  const P = await paddle();
  nachKauf = danach;
  P.Checkout.open({
    items: [{ priceId: PREIS[plan], quantity: 1 }],
    customer: { email: kunde.email },
    customData: { user_id: kunde.uid },
    settings: {
      displayMode: "overlay",
      locale: "de",
      allowLogout: false,
      theme: document.documentElement.dataset.theme === "dunkel" ? "dark" : "light",
    },
  });
}
