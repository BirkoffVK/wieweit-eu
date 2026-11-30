import path from "node:path";
import { fileURLToPath } from "node:url";

// Sprint 45-01a (odluke Kresimira 28./29. 11. 2026): admin je zasebna aplikacija na osnovi igre – statični export za admin.wieweit.com.
// Izgled (kopf.css, globals.css) i tekstovi (texte.ts, texte/<jezik>.json) dolaze izravno iz ../web – jedan izvor, bez kopiranja;
// zato je korijen za Turbopack cijeli B_App. Kod admina se gradi ovdje i nikad ne ulazi u paket igre.
const B_APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

/** @type {import('next').NextConfig} */
export default {
  output: "export",
  trailingSlash: true,
  images: { unoptimized: true },
  turbopack: { root: B_APP },
  outputFileTracingRoot: B_APP,
};
