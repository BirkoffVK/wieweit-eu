import { seiteErfolg, seiteErfolge } from "../../worker/src/erfolge";
import d from "./erfolge_probe.json";
import { writeFileSync } from "fs";
const u = { origin: "https://wieweit.com", supabaseUrl: "", publishableKey: "", indexieren: false };
writeFileSync("probe_alle.html", seiteErfolge(u, d as any));
writeFileSync("probe_km.html", seiteErfolg(u, (d as any).familien.find((f: any) => f.id === "kilometer")));
writeFileSync("probe_andenken.html", seiteErfolg(u, (d as any).familien.find((f: any) => f.id === "andenken")));
console.log("ok");
