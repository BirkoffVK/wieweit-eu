import type { Metadata, Viewport } from "next";
import "./kopf.css"; // 37-11c: zaglavlje, navigacija, red liga – isti izvor kao Worker (prije globals.css, da posebna pravila igre imaju prednost)
import "./globals.css";

import { t, aktuelleSprache } from "@/lib/texte";
export const metadata: Metadata = {
  title: t("meta.titel"),
  // 29. 12. 2026: bez description i robots – piše ih samo Worker (ljuskaSeite). Što stoji ovdje, React pri pokretanju doda još jednom iz
  // builda: Google je uz „index“ vidio i „noindex“ i odbio stranicu, a opis je na svakom jeziku imao i njemački.
  // Sprint 28 (H1, odluka Kresimira 24. 11. 2026): slika za dijeljenje i ikone; manifest („Zum Home-Bildschirm“) od 109-11 upisuje Worker na jeziku igrača
  metadataBase: new URL("https://wieweit.com"),
  // 37-11b: ista ikona kao stranice Workera (SVG logo), PNG za starije preglednike
  icons: { icon: [{ url: "/wieweit-logo.svg", type: "image/svg+xml" }, { url: "/icon-192.png", sizes: "192x192", type: "image/png" }], apple: "/apple-touch-icon.png" },
  openGraph: {
    type: "website",
    locale: aktuelleSprache().replace("-", "_"), // Sprint 37: jezik glavne igre
    siteName: t("meta.seitenname"),
    title: t("meta.titel"),
    description: t("meta.og_beschreibung"),
    images: [{ url: "/og.png", width: 1200, height: 630, alt: t("meta.titel") }],
  },
  twitter: { card: "summary_large_image", images: ["/og.png"] },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  viewportFit: "cover", // safe-area za donju navigaciju na mobitelu
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#F5F6F3" },
    { media: "(prefers-color-scheme: dark)", color: "#0A0A0A" },
  ],
};

// Sprint 22: Cloudflare Web Analytics – brojanje posjeta bez kolačića (odluka Kresimira 23. 11. 2026).
// Token je javan (stoji u stranici); upisuje se u .env.local tek kod objave. Prazno (lokalno) = nema skripte.
const CF_ANALYTICS = process.env.NEXT_PUBLIC_CF_ANALYTICS_TOKEN ?? "";

// tema prije prvog crtanja, bez bljeska
const themaSkript = `try{document.documentElement.dataset.theme=localStorage.getItem("wieweit:theme")||"hell"}catch(e){document.documentElement.dataset.theme="hell"}`;

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang={aktuelleSprache().slice(0, 2)} data-theme="hell" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themaSkript }} />
      </head>
      <body>
        {children}
        {/* 109-02: tekst o igri za ovu zemlju – puni ga Worker (worker/src/landseite.ts), React sadržaj ne dira; vidljivost u Spiel.tsx */}
        <section id="landseite" className="landseite" suppressHydrationWarning dangerouslySetInnerHTML={{ __html: "" }} />
        {CF_ANALYTICS ? (
          <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon={JSON.stringify({ token: CF_ANALYTICS })} />
        ) : null}
      </body>
    </html>
  );
}
