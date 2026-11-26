import type { Metadata } from "next";
import { RechtSeite } from "@/components/Rechtliches";

import { t } from "@/lib/texte";
export const metadata: Metadata = { title: t("recht.impressum_meta") };

export default function Impressum() {
  return <RechtSeite titel="recht.impressum" />;
}
