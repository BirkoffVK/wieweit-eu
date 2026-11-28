import fs from "node:fs";
import { PHASE_PRODUCTION_BUILD } from "next/constants.js";
// Sprint 12: jedna aplikacija za sve lige – bez basePatha (Regio lige su ulazne stranice /de/regio/<ime>/ iste igre).
// WIEWEIT_BASEPATH ostaje samo kao mogućnost (tada i NEXT_PUBLIC_WIEWEIT_BASEPATH za učitavanje liga, lib/liga.ts).
const basePath = process.env.WIEWEIT_BASEPATH || "";
// Sprint 40: oznaka verzije (vrijeme builda) – u kod (NEXT_PUBLIC_VERSION) i u public/version.json → out/version.json (lib/version.ts).
// U process.env da svi procesi istog builda dobiju istu oznaku.
process.env.WIEWEIT_VERSION ||= new Date().toISOString().replace(/\D/g, "").slice(0, 14);
/** @returns {import('next').NextConfig} */
export default function config(phase) {
  if (phase === PHASE_PRODUCTION_BUILD)
    fs.writeFileSync(new URL("./public/version.json", import.meta.url), JSON.stringify({ version: process.env.WIEWEIT_VERSION }) + "\n");
  return {
    output: "export",
    trailingSlash: true,
    images: { unoptimized: true },
    env: { NEXT_PUBLIC_VERSION: process.env.WIEWEIT_VERSION },
    ...(basePath ? { basePath } : {}),
    // dev server smije se otvoriti s mobitela u kućnoj mreži (npm run dev -- -H 0.0.0.0)
    // 127.0.0.1: drugi „origin“ na istom računalu = zaseban gost uz prijavljenog igrača (test duela, 21a)
    allowedDevOrigins: ["192.168.*.*", "10.*.*.*", "172.*.*.*", "127.0.0.1"],
  };
}
