# Wie weit? – web (prototip, Koncept 2: Bahn-Netz)

Statična Next.js igra. 78-00h2/h3 (10. 12. 2026): u igri nema ugrađenih podataka – popis igara, podaci igre, obris karte i nazivi kolodvora
dolaze iz Workera (`/daten/igre.json`, `/daten/igra/<igra>.json`, `/daten/karta/<KARTA>.json`, `/daten/orte/…`), koji ih slaže iz baze;
build (`prebuild`) samo registrira nove ključeve tekstova (`scripts/texte-sync.mjs`). `npm run dev` bez Workera ne može učitati igru.

## Pokretanje kod kuće

```
cd B_App/web
npm install        # samo prvi put
npm run dev        # http://localhost:3000
```

Na mobitelu u istoj WLAN mreži: `npm run dev -- -H 0.0.0.0`, pa na mobitelu `http://<IP računala>:3000`
(IP računala: `ipconfig` → IPv4).

Dan za test: izbornik „Testmodus · Tag“ na startu ili `?tag=1…7` u adresi.
„Tag zurücksetzen“ briše spremljeno stanje i rezultat dana.

## Naredbe

| Naredba | Što radi |
| --- | --- |
| `npm run dev` | lokalni server s automatskim osvježavanjem |
| `npm run build` | statične datoteke u `out/` (za Cloudflare Pages) |
| `npm run plan` | generira dane u `content/plan/de/` (Tagesdreieck: 3 stanice, 3 para, 8 + 8 pitanja) dok sadržaj dopušta, najviše 40; ispiše sažetak trokuta (postojeće ne dira; `-- --ueberschreiben` za sve) |
| ~~`npm run data`~~ | 78-00h3: ukinut (`build-data.mjs`, `felder.mjs` u `_arhiva/kod_2026-12-10/`) – podatke igre slaže baza, Worker ih poslužuje |
| `npm run plan:regio` | plan Regio igara u `content/plan/de-regio-*/` (6 pitanja iz `content/katalog-regio/`, samo Hinfahrt); `-- --spiel nord`, `-- --ueberschreiben`, `-- --opce` (test s posuđenim općim pitanjima) |
| `npm run regio -- nord mobil` | Regio igra lokalno (`ost`, `west`, `suedwest`, `bayern`; umjesto `mobil` i `build`, `data`) |
| `npm run build:alle` | za objavu: glavna igra u `out/` + spremne Regio igre u `out/de/regio/<ime>/` (basePath); `-- --test` i s testnim danima |
| ~~`npm run pruefen`~~ | 78-00a: u `_arhiva/kod_2026-12-10/` (čitao je stari YAML katalog; sadržaj je u bazi) |
| `npm run supabase:tage` | šalje dane iz `data/spiele/<igra>.json` u Supabase (`-- --spiel nord` za Regio; testne dane samo s `--test`) (javni dio bez odgovora + puni dan za server); `-- --trocken` samo pregled, `--alle` i prošli dani, `--entwurf` skica. Treba `.env.local` (vidi `../supabase/README.md`) |
| `npm run supabase:sync` | kopira `lib/` (prepoznavanje, polja, tijek vožnje) i pravila/mrežu u `../supabase/functions/_shared/` za Edge Function; pokrenuti nakon svake promjene u `lib/` ili pravilima, pa deploy |

## Struktura

- `app/` – stranica, layout (noindex dok traje prototip), CSS
- `components/Spiel.tsx` – tok igre: Tagesdreieck (1. polazište, 2. jedan od dva cilja), Hinfahrt, Endstation, Rückfahrt, Tagesbilanz (Fahrstrecke, Fahrtenbuch)
- `components/Navi.tsx` – navigacija s 5 gumba (mobitel: traka dolje, računalo: u zaglavlju)
- `components/Ansichten.tsx` – prikazi Karte (osvojena polja kroz dane, po Bundeslandu), Statistik, Stammtisch (bald), Mehr (pravila, tema, Fahrplanänderungen, test)
- `components/Teile.tsx` – zaglavlje, podnožje, Testmodus-redak
- `lib/spieldaten.ts` – zajednički podaci igre i formatiranje (km, km², %)
- Raspored: mobitel jedan stupac (mala karta iznad pitanja, skupi se kad je tipkovnica otvorena); od 900 px karta lijevo (fiksna), sadržaj desno
- `components/Karte.tsx` – Netzplan: polja (tarifne zone), cijela mreža, Hin i Rück trasa, dionice po vozilu, igrač
- `components/ThemeSchalter.tsx` – svijetla/tamna tema
- `lib/erkennen.ts` – normalizacija i prepoznavanje odgovora („Meinst du …?“)
- `lib/netz.ts` – najkraći put kroz mrežu (s težinama), položaj po km, manja mjesta uz put, vozilo (Hin i Rück isto: rjeđe = dalje)
- `lib/felder.ts` – polja duž puta, bodovanje površinom (km², % od mogućeg), Endstation, povratni put drugim putem
- `lib/speicher.ts` – spremanje rezultata dana u pregledniku (`wieweit:de:ergebnisse`)
- `scripts/felder.mjs` – Voronoi polja oko svih točaka mreže, odrezana granicom Njemačke, površina u km² (pri buildu)
- `data/karte_de.json` – obris Njemačke i susjeda (Natural Earth, javna domena), generirano s `scripts/karte_ne.py`
- `data/orte_klein.json` – manja mjesta DE/AT/CH (GeoNames, CC BY 4.0)
- `scripts/` – `plan.mjs`, `dreieck.mjs` (provjera trokuta), `build-data.mjs`, `pruefen.mjs` (provjera sadržaja), `supabase-tage.mjs` (dani → Supabase), `supabase-sync.mjs` (lib → server), `felder.mjs`, `karte_ne.py`
- `lib/dreieck.ts` – ciljevi polazišta i runtime provjera učitanog dana
- `components/Konto.tsx` – račun: prijava e-poštom kodom, odjava (u „Mehr“ i kratko u Tagesbilanz)
- `lib/server.ts` – Supabase: prekidač načina (`SERVER_AKTIV`), anonimna sesija, pozivi Edge Function `fahrt` (prepoznavanje, predaja Hin/Rück, vlastita vožnja)
- `lib/fahrt.ts` – tijek vožnje bez DOM-a (pitanja s lokalnim pitanjem, kraj Hin/Rück, radar, povratni put, Testmodus-broj, čekanje na Rückfahrt po Europe/Berlin); isti kod koristi server
