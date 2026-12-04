# 43-01 – Podsprint: igra, Worker, admin i skripte na `https://auth.wieweit.com`

> **Stanje: ✅ GOTOV 28. 11. 2026 (20:16)** – Claude Code izveo, Kresimir promijenio `.env.local`, build + deploy; **prijava Googleom radi** (test Kresimira).
> Ostale točke odj. 5 provjeravaju se usput kroz zatvoreni test (41/42). Dokument u `Done/`.
> Pozadina: 28. 11. navečer Supabase Pro + Custom Domain `auth.wieweit.com` (CNAME na `fjbgvvpywfjjprdkdnxv.supabase.co`), aktivno i
> testirano (Google „Sign in to wieweit.com“, prijava kodom radi). Odluke: `A_Doku/AA_Strategija/odluke_2026-11-28_jezici_abo_domene_prijava.md`, odj. 5.

## 1. Zašto
- Obje adrese rade (`…supabase.co` i `auth.wieweit.com`). Ali ako sve koristi `auth.wieweit.com`, pri prelasku na novi Supabase projekt
  (Sprint 51) **mijenja se samo CNAME u Cloudflareu – kod, Worker, admin i skripte ostaju isti.**
- Jedna adresa svugdje (CSP, poveznice na slike u Storageu, zapisi).

## 2. Što je pronađeno (pregled 28. 11., bez izmjena)
| Mjesto | Danas | Napomena |
|---|---|---|
| `web/.env.local` → `NEXT_PUBLIC_SUPABASE_URL` | `…supabase.co` | **mijenja Kresimir** (datoteka s tajnama – Claude Code je ne otvara); iz nje čitaju igra (`web/lib/server.ts`), skripte `web/scripts/*.mjs` i Worker deploy |
| `worker/wrangler.jsonc` → `vars.SUPABASE_URL` | `…supabase.co` | deploy ionako prepisuje iz `.env.local` (`worker/scripts/deploy.mjs`); vrijednost uskladiti |
| `worker/scripts/deploy.mjs`, `worker/scripts/vorbereiten.mjs` | zadana vrijednost `…supabase.co` | zadanu vrijednost promijeniti u `https://auth.wieweit.com` |
| `admin/config.js` | `url: "…supabase.co"` | promijeniti |
| `admin/_headers` (CSP) | `img-src`, `connect-src`, `wss://` samo `…supabase.co` | **dodati** `https://auth.wieweit.com` i `wss://auth.wieweit.com` (stare ostaviti do Sprinta 51) |
| `supabase/functions/fahrt`, `paddle` | `Deno.env.get("SUPABASE_URL")` | ne dirati – Supabase sam postavlja unutarnju adresu |
| `web/lib/server.ts` | `storageKey: "wieweit-auth"` | ✅ ključ sesije ne ovisi o adresi → **promjena ne odjavljuje igrače** |

Claude Code na početku još jednom pretraži cijeli `B_App` (bez `node_modules`, `.next`, `out`, `.wrangler`, `_tmp`) na `supabase.co` i
`fjbgvvpywfjjprdkdnxv` – i u Workerovim zaglavljima/CSP-u igre, ako postoje – i javi što je još našao.

## 3. Što radi Claude Code
1. Izmjene iz tablice (osim `.env.local`), kopije prije izmjene u `_tmp`.
2. Provjera: `tsc --noEmit` (web, worker). Ništa drugo se ne pokreće.
3. U „Stanje provedbe“ na dnu ovog dokumenta: popis izmijenjenih datoteka i koraci za Kresimira.

## 4. Što radi Kresimir (nakon Claude Codea)
1. `web/.env.local`: `NEXT_PUBLIC_SUPABASE_URL=https://auth.wieweit.com` (samo taj redak).
2. `web/`: `npm run build` → `worker/`: `npm run deploy`.
3. Admin (lokalno): samo ponovno učitati stranicu.
4. **Ne sada:** Paddle webhook u Paddle nadzornoj ploči i dalje smije gledati na `…supabase.co/functions/v1/paddle` – prebacuje se u Sprintu 51.

## 5. Što Kresimir testira
1. test.wieweit.com (računalo i mobitel): **ostaješ prijavljen** nakon novog deploya (bez ponovne prijave).
2. Odjava → prijava Googleom → „Sign in to wieweit.com“, povratak u igru prijavljen.
3. Odjava → prijava kodom e-poštom → radi.
4. Vožnja, Duell, Freunde, Fahrgast rade; logo partnera (vozilo Meta / Musterfirma) se vidi.
5. F12 → Network: zahtjevi idu na `auth.wieweit.com`, nema grešaka u konzoli (CSP).
6. Admin: prijava, Moderation i Partner (logo) rade.
7. `npm run supabase:tage -- --trocken` (web/) radi kao prije.

## 6. Prompt za Claude Code
```
Komunikacija na hrvatskom. Pročitaj B_App/CLAUDE.md i A_Doku/AC_Sprint/43-01_Sprint_Supabase_adresa_auth.md (cijeli).
Pravila: ne testiraj bez mog zahtjeva (samo tsc --noEmit), git, deploy i build radim ja, ništa ne briši (kopije u _tmp),
web/.env.local ne otvaraj – taj redak mijenjam ja.
Korak 1 (pa stani): pretraži B_App na "supabase.co" i "fjbgvvpywfjjprdkdnxv" i javi popis mjesta uz odj. 2.
Korak 2 nakon moje potvrde: izmjene iz odj. 2–3, tsc, „Stanje provedbe“ na dno dokumenta i što trebam pokrenuti.
```

## Stanje provedbe
**28. 11. 2026 – Claude Code: kod gotov, čeka Kresimira (odj. 4 i 5).**

**Pretraga (korak 1):** pronađeno je samo ono iz odj. 2, nema novih mjesta u kodu. Ni igra ni Worker nemaju vlastiti CSP,
CSP postoji samo u `admin/_headers`. Admin, kao i igra, ima stalan ključ sesije (`storageKey: "wieweit-admin"`), pa se ni admin ne odjavljuje.

**Izmijenjeno** (kopije prije izmjene: `B_App/_tmp/43-01_vorher/`):
| Datoteka | Izmjena |
|---|---|
| `worker/wrangler.jsonc` | `vars.SUPABASE_URL` → `https://auth.wieweit.com` |
| `worker/scripts/deploy.mjs` | zadana vrijednost (kad u `.env.local` nema adrese) → `https://auth.wieweit.com` |
| `worker/scripts/vorbereiten.mjs` | isto (piše `.dev.vars`) |
| `admin/config.js` | `url` → `https://auth.wieweit.com` |
| `admin/_headers` | CSP: `img-src` + `https://auth.wieweit.com`, `connect-src` + `https://auth.wieweit.com wss://auth.wieweit.com`; stare `…supabase.co` adrese ostaju do Sprinta 51 |
| `supabase/README.md` | javna adresa `auth.wieweit.com`; unutarnja adresa i oznaka projekta za CLI ostaju |

**Provjera:** `tsc --noEmit` web ✅, worker ✅. Ništa drugo nije pokrenuto.

**Namjerno nedirnuto:**
- `supabase/functions/fahrt`, `paddle`: `Deno.env.get("SUPABASE_URL")`.
- `supabase/migrations/Done/20261118210100_sprint03e_zeitplan.sql`: pg_cron zove `…supabase.co/functions/v1/fahrt`. Migracija je izvedena,
  poziv ide iz same baze i radi i dalje. **Sprint 51:** u novom projektu postaviti cron s novom adresom (zajedno s Paddle webhookom).
- `supabase/config.toml`, `supabase/.temp/`, CLI naredbe u README-u: oznaka projekta `fjbgvvpywfjjprdkdnxv`, a ne adresa.
- `admin/vendor/supabase.js`: biblioteka (popis hostova `*.supabase.co`, a host iz zadane adrese dodaje sama).

**Kresimir pokreće:**
1. `web/.env.local`: `NEXT_PUBLIC_SUPABASE_URL=https://auth.wieweit.com` (samo taj redak).
2. `web/`: `npm run build` → `worker/`: `npm run deploy`.
3. Admin lokalno: ponovno učitati stranicu. Ako admin radi na admin.wieweit.com (Cloudflare Pages), treba ga ponovno objaviti
   zbog `config.js` i `_headers`.
4. Testovi iz odj. 5.
