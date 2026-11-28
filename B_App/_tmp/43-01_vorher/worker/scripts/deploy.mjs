// Objava Workera (posao prije objave – pokreće samo Kresimir): podaci → wrangler deploy s javnim ključem kao varijablom.
// Prije toga u web/: `npm run build` (igra u web/out).
import { spawnSync } from "node:child_process";
import { PUBLISHABLE_KEY, WEB_ENV } from "./vorbereiten.mjs";

if (!PUBLISHABLE_KEY) throw new Error("nema javnog ključa (NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY u web/.env.local)");
const url = WEB_ENV.NEXT_PUBLIC_SUPABASE_URL || "https://fjbgvvpywfjjprdkdnxv.supabase.co";
const r = spawnSync("npx", ["wrangler", "deploy", "--var", `SUPABASE_PUBLISHABLE_KEY:${PUBLISHABLE_KEY}`, "--var", `SUPABASE_URL:${url}`], {
  stdio: "inherit",
  shell: process.platform === "win32",
});
process.exit(r.status ?? 1);
