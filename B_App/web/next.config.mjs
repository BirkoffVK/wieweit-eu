/** @type {import('next').NextConfig} */
// Sprint 12: jedna aplikacija za sve lige – bez basePatha (Regio lige su ulazne stranice /de/regio/<ime>/ iste igre).
// WIEWEIT_BASEPATH ostaje samo kao mogućnost (tada i NEXT_PUBLIC_WIEWEIT_BASEPATH za učitavanje liga, lib/liga.ts).
const basePath = process.env.WIEWEIT_BASEPATH || "";
const nextConfig = {
  output: "export",
  trailingSlash: true,
  images: { unoptimized: true },
  ...(basePath ? { basePath } : {}),
  // dev server smije se otvoriti s mobitela u kućnoj mreži (npm run dev -- -H 0.0.0.0)
  allowedDevOrigins: ["192.168.*.*", "10.*.*.*", "172.*.*.*"],
};
export default nextConfig;
