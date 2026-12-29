// Sprint 109-05 (O5, Krešimir 28. 12. 2026): nevidljiva provjera robota (Cloudflare Turnstile). Supabase Auth, kad je zaštita uključena,
// token traži na SVAKOM /signup, /otp i /token s lozinkom (ne na osvježavanju sesije, verifyOtp, updateUser ni Googleu / Appleu) – zato ga
// šalju gost, kod e-poštom i prijava u admin. Token vrijedi jednom, 5 minuta.
// Ključ stranice je javan: NEXT_PUBLIC_TURNSTILE_SITEKEY (web/.env.local, admin-app/lib/config.ts). Bez ključa se ništa ne učitava.
// Widget je „Managed“ s appearance „interaction-only“: vidi se samo kad Cloudflare baš traži klik (tada dolje na sredini).
type Widget = {
  render: (el: HTMLElement, o: Record<string, unknown>) => string;
  remove: (id: string) => void;
  reset: (id: string) => void;
};
const SKRIPTA = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
const FRIST = 12000; // bez odgovora: prijava bez tokena (prolazi dok zaštita u Supabaseu nije uključena)
const FRIST_KLIK = 300000; // igrač mora kliknuti (109-08: istekla kvačica se u tom roku sama obnovi)

let geladen: Promise<Widget> | null = null;
function laden(): Promise<Widget> {
  if (!geladen)
    geladen = new Promise<Widget>((ok, fehler) => {
      const s = document.createElement("script");
      s.src = SKRIPTA;
      s.async = true;
      s.onload = () => {
        const w = (window as unknown as { turnstile?: Widget }).turnstile;
        if (w) ok(w);
        else fehler(new Error("turnstile"));
      };
      s.onerror = () => {
        s.remove();
        fehler(new Error("turnstile"));
      };
      document.head.append(s);
    }).catch((e) => {
      geladen = null; // sljedeći pokušaj učitava iznova
      throw e;
    });
  return geladen;
}

/** token za jednu prijavu; undefined = nema ključa ili provjera nije uspjela (o prijavi tada odlučuje server) */
export async function roboterToken(sitekey: string, aktion: string, sprache?: string, hinweis?: string): Promise<string | undefined> {
  if (!sitekey || typeof document === "undefined") return undefined;
  // 109-08 (A3): okvir preko cijele širine – s „left:50%“ je na mobitelu ostajalo pola ekrana i kvačica (300 px) je bila odrezana;
  // rečenica iznad (na jeziku igrača) vidi se samo kad treba kliknuti
  const el = document.createElement("div");
  el.style.cssText = "position:fixed;left:0;right:0;bottom:16px;z-index:2147483000;display:flex;flex-direction:column;align-items:center;gap:8px;pointer-events:none";
  const satz = document.createElement("p");
  satz.setAttribute("role", "status");
  satz.style.cssText = "display:none;margin:0 8px;padding:8px 12px;max-width:300px;border-radius:12px;background:#fff;color:#1b1b1b;text-align:center;box-shadow:0 1px 6px rgba(0,0,0,.25);pointer-events:auto";
  const feld = document.createElement("div");
  feld.style.pointerEvents = "auto";
  el.append(satz, feld);
  let w: Widget | undefined;
  let id: string | undefined;
  let uhr: ReturnType<typeof setTimeout> | undefined;
  try {
    return await new Promise<string | undefined>((ok) => {
      const ohne = () => {
        console.warn("turnstile: kein Token"); // prijava ide bez tokena; uz uključenu zaštitu je Supabase odbija
        ok(undefined);
      };
      uhr = setTimeout(ohne, FRIST);
      laden().then((x) => {
        w = x;
        document.body.append(el);
        let versuche = 0;
        let wartet = false;
        id = x.render(feld, {
          sitekey,
          action: aktion,
          language: sprache || "auto",
          appearance: "interaction-only",
          callback: (token: string) => ok(token),
          // jedan novi pokušaj (kratak prekid mreže, Cloudflareova greška 600…), pa tek onda bez tokena
          "error-callback": () => {
            if (versuche++ || !id) ohne();
            else x.reset(id);
            return true;
          },
          "timeout-callback": () => (id ? x.reset(id) : ohne()), // nije kliknuto na vrijeme: nova kvačica (do FRIST_KLIK)
          "unsupported-callback": ohne,
          "before-interactive-callback": () => {
            if (!wartet) {
              wartet = true; // rok teče od prve kvačice, obnovljena ga ne produljuje
              clearTimeout(uhr);
              uhr = setTimeout(ohne, FRIST_KLIK);
            }
            if (hinweis) {
              satz.textContent = hinweis;
              satz.style.display = "block";
            }
          },
        });
      }).catch(ohne);
    });
  } finally {
    clearTimeout(uhr);
    try {
      if (w && id) w.remove(id);
    } catch {}
    el.remove();
  }
}
