// Sprint 12 (odluka Kresimira 20. 11. 2026): ulazne stranice Regio liga – ista igra kao /, s odabranom ligom.
// Statično za svaku Regio ligu iz content/spiele.yaml (popis ugrađen u data/spiel.json); igrač ligu mijenja u igri.
import type { Metadata } from "next";
import Spiel from "@/components/Spiel";
import { LIGEN } from "@/lib/liga";

import { t } from "@/lib/texte";
const regio = () => LIGEN.filter((s) => s.art === "regio");
const ime = (pfad: string) => pfad.split("/").filter(Boolean).pop() ?? "";

export const dynamicParams = false;
export function generateStaticParams() {
  return regio().map((s) => ({ regio: ime(s.pfad) }));
}

export async function generateMetadata({ params }: { params: Promise<{ regio: string }> }): Promise<Metadata> {
  const { regio: r } = await params;
  const s = regio().find((x) => ime(x.pfad) === r);
  return { title: s ? t("meta.regio_titel", { name: s.name }) : t("meta.regio_titel_leer") };
}

export default async function RegioSeite({ params }: { params: Promise<{ regio: string }> }) {
  const { regio: r } = await params;
  const s = regio().find((x) => ime(x.pfad) === r);
  return <Spiel startLiga={s?.id ?? "de"} />;
}
