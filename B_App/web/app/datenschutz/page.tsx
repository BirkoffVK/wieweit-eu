import type { Metadata } from "next";
import { RechtSeite } from "@/components/Rechtliches";

import { t } from "@/lib/texte";
export const metadata: Metadata = { title: t("recht.datenschutz_meta") };

export default function Datenschutz() {
  return <RechtSeite titel="recht.datenschutz" />;
}
