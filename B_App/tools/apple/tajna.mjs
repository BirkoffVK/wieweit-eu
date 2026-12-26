// Prijava s Appleom: iz ključa .p8 slaže tajnu (client secret, JWT) za Supabase → Authentication → Providers → Apple.
// Tajna ide ravno u međuspremnik (Ctrl+V u Supabaseu), ne ispisuje se. Vrijedi 180 dana (Apple dopušta najviše 6 mjeseci).
// Ključ .p8 drži se izvan repozitorija i nikad ne ide u chat ni u git.
//
//   node tools/apple/tajna.mjs "<put do AuthKey_XXXXXXXXXX.p8>" <Key ID>
//
import fs from "node:fs";
import crypto from "node:crypto";
import { spawnSync } from "node:child_process";

const TEAM_ID = "8B7T6DZXU9"; // Apple Developer → gore desno (nije tajna)
const CLIENT_ID = "com.wieweit.web"; // Services ID
const DANA = 180;

const [, , put, keyId, proba] = process.argv;
if (!put || !keyId) {
  console.error('Upotreba: node tools/apple/tajna.mjs "<put do .p8>" <Key ID>');
  process.exit(1);
}
if (!/^[A-Z0-9]{10}$/.test(keyId)) {
  console.error("Key ID ima 10 znakova (velika slova i brojke), npr. ABC123DEFG.");
  process.exit(1);
}

const kljuc = crypto.createPrivateKey(fs.readFileSync(put, "utf8"));
const b64 = (x) => Buffer.from(x).toString("base64url");
const sada = Math.floor(Date.now() / 1000);
const istek = sada + DANA * 24 * 3600;
const tijelo =
  b64(JSON.stringify({ alg: "ES256", kid: keyId, typ: "JWT" })) +
  "." +
  b64(JSON.stringify({ iss: TEAM_ID, iat: sada, exp: istek, aud: "https://appleid.apple.com", sub: CLIENT_ID }));
const potpis = crypto.sign("sha256", Buffer.from(tijelo), { key: kljuc, dsaEncoding: "ieee-p1363" });
const tajna = tijelo + "." + potpis.toString("base64url");

// provjera potpisa javnim ključem iz istog .p8
const ok = crypto.verify("sha256", Buffer.from(tijelo), { key: crypto.createPublicKey(kljuc), dsaEncoding: "ieee-p1363" }, potpis);
if (!ok) {
  console.error("Potpis nije ispravan – tajna nije složena.");
  process.exit(1);
}

if (proba !== "proba") {
  const r = spawnSync("clip", { input: tajna });
  if (r.status !== 0) {
    console.error("Međuspremnik nije dostupan (naredba clip).");
    process.exit(1);
  }
  console.log("Tajna je u međuspremniku. Zalijepi je u Supabase (Secret Key) i spremi.");
}
console.log(`Client ID: ${CLIENT_ID} · duljina tajne: ${tajna.length} znakova`);
console.log(`Vrijedi do: ${new Date(istek * 1000).toISOString().slice(0, 10)} – novu tajnu složi najkasnije dva tjedna prije.`);
