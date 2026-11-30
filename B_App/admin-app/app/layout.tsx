import type { Metadata, Viewport } from "next";
// Sprint 45-01a: izgled iz jednog izvora s igrom – zaglavlje/navigacija (kopf.css) i varijable, boje, font (globals.css) iz ../web;
// admin.css samo raspored admina. Redoslijed kao u igri: kopf.css prije globals.css.
import "../../web/app/kopf.css";
import "../../web/app/globals.css";
import "./admin.css";
import AdminApp from "@/components/AdminApp";
import { aktuelleSprache, t } from "@web/lib/texte";

export const metadata: Metadata = {
  title: t("admin.titel"),
  robots: { index: false, follow: false },
  icons: { icon: "/wieweit-logo.svg" },
};
export const viewport: Viewport = { width: "device-width", initialScale: 1, themeColor: "#1C6E8C" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang={aktuelleSprache().slice(0, 2)} data-theme="hell">
      <body>
        <AdminApp>{children}</AdminApp>
      </body>
    </html>
  );
}
