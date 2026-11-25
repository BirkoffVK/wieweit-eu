import type { Metadata, Viewport } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Wie weit? – das tägliche Bahn-Quiz",
  description: "Eine Fahrt am Tag mit acht Fragen – Bundesliga und Regio-Ligen. Je seltener deine Antwort, desto weiter fährt dein Zug – und desto mehr Fläche eroberst du.",
  robots: { index: false, follow: false }, // prototip: ne indeksirati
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
    <html lang="de" data-theme="hell" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themaSkript }} />
      </head>
      <body>
        {children}
        {CF_ANALYTICS ? (
          <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon={JSON.stringify({ token: CF_ANALYTICS })} />
        ) : null}
      </body>
    </html>
  );
}
