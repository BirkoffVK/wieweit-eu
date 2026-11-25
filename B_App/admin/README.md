# Wie weit? – Admin (Sprint 03c)

Zasebna stranica za moderaciju odgovora (odluka Kresimira 18. 11. 2026): **potpuno odvojen ulaz i prijava, isti podaci**
(ista Supabase baza). Statične datoteke, bez builda.

| datoteka | sadržaj |
|---|---|
| `index.html`, `admin.css`, `admin.js` | stranica: prijava (lozinka + TOTP), red za pregled, odluke |
| `statistik.js` | Sprint 22: kartica „Statistik“ – zbirne brojke po danu / tjednu / mjesecu, CSV, ispis u PDF (`admin_statistik`) |
| `texte.js` | Sprint 37: tekstovi stranice – **generira se** iz `web/texte/de-DE.json` (ključevi `admin.*`, `server.*`, `fahrzeug.*`): `npm run texte:admin` u `web/`; ne uređivati ručno. U HTML-u `data-t="ključ"`, u JS-u `T("ključ")` |
| `config.js` | javni podaci (URL i publishable ključ) – smiju u preglednik; tajni ključ nikad |
| `vendor/supabase.js` | supabase-js 2.119.0 (UMD, kopija iz `web/node_modules`) – nema CDN-a |
| `_headers` | sigurnosna zaglavlja na Cloudflareu (CSP, bez okvira, `noindex`) |
| `.assetsignore` | ovo se ne objavljuje (README) |

## Zaštita (tri sloja)

1. **Cloudflare Access** na `admin.wieweit.com`: stranica se ne učita bez koda poslanog na Kresimirovu e-poštu.
2. **Prijava u stranicu:** e-pošta + lozinka, zatim **kod iz aplikacije za autentifikaciju** (TOTP).
3. **Baza:** funkcije `admin_*` rade samo za račun iz tablice `admins` koji je prijavljen s drugim faktorom (`aal2`).
   Igrači ne mogu čitati tuđe upise ni bez ove stranice.

## Postavljanje (jednom)

1. **Admin račun** (odvojen od igračkog): Supabase → Authentication → Users → **Add user → Create new user** –
   e-pošta (npr. `kontakt@wieweit.com`), jaka lozinka, ✓ **Auto Confirm User**.
2. **Uloga admin** – SQL Editor (e-poštu zamijeniti):
   ```sql
   insert into public.admins (user_id, note)
   select id, 'Kresimir' from auth.users where email = 'kontakt@wieweit.com';
   ```
3. **TOTP** mora biti uključen: Supabase → Authentication → Multi-Factor → TOTP: Enabled (zadano je uključeno).
4. **Lokalno:** iz `B_App/admin`: `python -m http.server 8090` → <http://localhost:8090>.
   Prvi put: prijava → QR kod → skenirati u aplikaciji (Google/Microsoft Authenticator, Aegis …) → upisati kod.

## Objava na web

1. Cloudflare → **Workers & Pages → Create → Upload** (statične datoteke): ime **`wieweit-admin`**,
   upload **sadržaja** mape `admin` (bez `README.md`).
   Rezerva iz mape `admin`: `npx wrangler deploy --assets . --name wieweit-admin`.
2. Worker → Settings → **Domains & Routes → Custom domain:** `admin.wieweit.com`.
3. **Cloudflare Access:** Zero Trust → Access → Applications → **Add → Self-hosted** → domena `admin.wieweit.com`
   → policy „Kresimir“: Action Allow, Include **Emails** = tvoja adresa; login: **One-time PIN**.
   (Zero Trust Free do 50 korisnika; Cloudflare ponekad i za besplatni plan traži karticu.)

## Rad

- **Status:** Offen (zadano) · Heute gültig · Dauerhaft · Alias · Falsch · Alle; **ab Datum** (zadano: jučer).
- Popis: dan → uvijek 8 paketa kao u LLM-Hilfe (Hin 1–2 … Rück 7–8, natpisi u 4 boje, prazni „leer“) → pitanja po
  poziciji. Klik na natpis paketa zatvara/otvara paket (pamti se u pregledniku). Uz pitanje granice i broj odgovora na popisu; uz upis broj pojavljivanja, broj igrača,
  vrijeme prvog upisa i koliko će se vožnji preračunati.
- Polje uz upis: ime odgovora za **Heute gültig / Dauerhaft** (zadano: upis igrača), za **Alias von …** odabrati
  postojeći odgovor (popis se nudi dok tipkaš). **zurück** poništava odluku.
- Nakon odluke stranica odmah pokrene preračun (Edge Function `fahrt`, `preracun`); ako ne uspije, igrač ga dobije
  čim otvori igru.
- Osvježavanje: pri povratku na stranicu i svake 2 minute; broj otvorenih upisa gore desno i u naslovu kartice.
- **LLM-Hilfe (03g):** 8 fiksnih grupa (Hin 1–2 … Rück 7–8). „Prompt kopieren“ → zalijepiti u LLM (npr. Claude Haiku)
  → odgovor zalijepiti u polje → „Anwenden“. Siguran Alias i sigurno „falsch“ provode se odmah („Vorschlag LLM“),
  novi točni odgovori i nesigurno ostaju u redu s prijedlogom. Najviše 150 upisa po promptu; ostatak: isti gumb ponovno.
  Migracija: `supabase/migrations/20261118230000_sprint03g_llm.sql`. Filter „Erledigt (alle)“ + „zurück“ za poništavanje.
- **Dauerhaft → YAML:** odluka odmah vrijedi u igri; upis u `content/kategorien/*.yaml` priprema Claude
  (skripta dolazi), Kresimir sprema i radi git.
