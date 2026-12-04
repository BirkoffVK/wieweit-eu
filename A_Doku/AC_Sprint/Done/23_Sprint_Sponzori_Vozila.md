# Sprint 23 — Sponzorska mjesta na vozilima

> Claude, 23. 11. 2026. Odluke Kresimira 23. 11. 2026: odjeljak 2. Zlatna pravila UI/UX: `21_Sprint_VAZNO_UI_UX_procjena.md`, odj. 1.
> Plan: `PLAN_sljedeci_sprintovi.md` (22 → **23** → 24 zvuk → 21 → 07 → 08). Pozadina: `IDEJA_besplatno_sponzori.md`.
> Pravilo projekta (`B_App/CLAUDE.md`): bez tuđih marki u igri – vozila neutralna, marka samo kao označeni sponzor.

## 1. Cilj
Zarada igre dolazi od sponzora vozila. Treba mjesto za logo uz vozilo, jasna oznaka reklame, jednostavan unos zakupa i
brojke koje sponzoru dokazuju koliko je puta njegov logo viđen – bez praćenja igrača i bez kolačića.

## 2. Odluke Kresimira 23. 11. 2026 (prijedlozi Claudea prihvaćeni)
1. **Mjesto = jedno vozilo u jednoj ligi.** Bundesliga 8 (zu Fuß, Fahrrad, Bus, Auto, Zug, Schnellzug, Flugzeug, Rakete),
   svaka Regio liga svojih 8 (ukupno 48). Razine Bahnpunkte (nazivi vozila kao razina igrača) **bez sponzora**.
2. **Gdje se vidi:** nakon odgovora uz vozilo, u Tagesbilanzu, u legendi vozila. **Ne** u tekstu za dijeljenje, ne u duelu.
3. **Izgled:** emoji i ime vozila ostaju; uz njih mali logo, ime i oznaka **„Anzeige“**; klik otvara stranicu sponzora u
   novoj kartici. Konačni tekst oznake: pravna provjera u Sprintu 07.
4. **Slobodno mjesto:** „Dein Logo hier? Sponsor werden“ – samo u Tagesbilanzu i legendi (ne nakon svakog odgovora);
   prekidač za isključivanje.
5. **Unos:** `content/sponsoren.yaml` + logo u `web/public/sponsoren/` → jedna naredba + deploy (kao kod Erfolgea).
   Obrazac u adminu možda kasnije.
6. **Brojanje:** prikazi na serveru iz vožnji (vozilo po pitanju), klikovi preko baze (+1 po danu) – samo zbrojevi.
7. **Izvještaj** za sponzora u adminu (Statistik → Sponsoren): prikazi i klikovi po danu, CSV i ispis u PDF.
8. **Povijest ostaje** (Kresimir): tko je 23. 11. vozio Schnellzug sa sponzorom Flixtrain, to tako ostaje zauvijek – u
   Fahrtenbuchu i u brojkama. Tehnički: **knjiga zakupa** (mjesto + razdoblje) koja se nikad ne briše; vožnja pamti vozilo
   i dan, pa se sponzor stare vožnje uvijek zna. Logo se nikad ne prepisuje. Prekidač „u arhivi sakrij“ ako bivši sponzor
   to zatraži. Zato se sponzor prikazuje i u **Fahrtenbuchu** (stare vožnje).

Cijene i ugovori nisu dio ovog sprinta.

## 3. Izvedeno (Claude, 23. 11. 2026)
**Baza** – `B_App/supabase/migrations/Done/20261124110000_sprint23_sponsoren.sql` (nakon Sprinta 22; noćni raspored iz 22 vrijedi i ovdje):
- `sponsor_buchungen` (knjiga zakupa: id, spiel, fahrzeug, name, url, logo + sha256, von, bis, `archiv_ausblenden`,
  `storniert`, `test`) – nikad se ne briše. `sponsor_klicks` (zakup × dan), `sponsor_konfig` (slobodno mjesto, kontakt,
  popis vozila), `statistik_fahrzeug_tag` (prikazi po danu, igri i vozilu – noću uz snimak iz Sprinta 22; povijest od
  prvog dana popunjava migracija). Sve tablice zatvorene za igrače.
- `sponsoren_laden(p)` (samo tajni ključ): odbija – zakup koji nedostaje u YAML-u, preklapanje istog mjesta, kod
  započetog zakupa promjenu igre / vozila / početka / logotipa (i sadržaja datoteke). Testni zakupi se kod
  `--ohne-test` storniraju (ne brišu).
- Igra: `sponsoren(spiel)` – svi zakupi lige koji su počeli (bez storniranih i sakrivenih isteklih); `sponsor_klick(id)` –
  +1 samo ako zakup danas vrijedi.
- Admin: `admin_sponsoren(von, bis)` – zakupi s prikazima i klikovima po danu (danas uživo) + **ponuda**: svako mjesto
  (liga × vozilo) s prikazima u razdoblju, današnjim i sljedećim zakupom.

**Sadržaj i uvoz:** `content/sponsoren.yaml` (pravila u zaglavlju; testni zakup „Musterfirma“ – izmišljen, Schnellzug
Bundesliga, 16. 11. – 31. 12. 2026), `web/public/sponsoren/test-musterfirma.svg`, `npm run supabase:sponsoren`
(`-- --trocken`, `-- --ohne-test`; `web/scripts/supabase-sponsoren.mjs`, provjerava id, ligu, vozilo, datoteku, datume,
preklapanje).

**Igra:** `lib/sponsoren.ts` (učitavanje po ligi, izbor zakupa po datumu i vozilu, klik), `components/Sponsor.tsx`
(`SponsorMarke`, `SponsorFuer`, `SponsorFrei`); ugrađeno u `spiel/Partie.tsx` (nakon odgovora + legenda),
`spiel/Teile.tsx` (`Legende` s datumom), `spiel/Tagesbilanz.tsx` (uz svaki redak + „Dein Logo hier?“ ispod popisa),
`Fahrtenbuch.tsx` (stare vožnje, sponzor toga dana), `app/globals.css`. Bez servera (lokalni prototip) nema sponzora.

**Admin:** Statistik → **Sponsoren**: tablica zakupa (prikazi, klikovi, klikrate) s gumbima **Bericht / PDF** (cijeli
zakup, stranica za sponzora) i **CSV**; tablica **Plätze und Angebot** (slobodna / zakupljena mjesta s prikazima).

**Provjera:** Postgres 16 u kontejneru – 33 provjere prošle (povijest prikaza, uvoz i sva pravila „nikad ne brisati /
ne mijenjati započeto“, preklapanje, igra i gost čitaju zakupe, klikovi samo za važeći zakup, pristup, admin izvještaj i
ponuda, obrisani račun). `tsc --noEmit` igra prolazi. Kopije prije promjena: `B_App/web/_tmp/sprint23-vorher-2026-11-23/`.

## 4. Testna lista (Kresimir)
**Prije testa:** SQL Editor: (ako još nije) `20261124100000_sprint22_statistik.sql` i `…100100_sprint22_zeitplan.sql`,
zatim `20261124110000_sprint23_sponsoren.sql`. Iz `B_App/web`: `npm run supabase:sponsoren` (testni zakup Musterfirma).
Deploy `fahrt` nije potreban. Igra: `npm run mobil` (server ponovno pokrenuti).

1. `npm run supabase:sponsoren -- --trocken` → „1 zakup(a) (test 1 …)“, bez greške; zatim bez `--trocken` → „novih 1“.
2. Igra, Bundesliga: odgovori tako da dobiješ **Schnellzug** → ispod retka s vozilom „präsentiert von [logo] Musterfirma
   ANZEIGE“. Drugo vozilo → ništa.
3. Klik na logo → nova kartica example.com; igra ostaje gdje je bila.
4. **Legenda** vozila (prije vožnje): ispod Schnellzuga mali logo + „Anzeige“; ispod legende „Dein Logo hier? Sponsor
   werden“ (otvara e-poštu na kontakt@wieweit.com).
5. **Tagesbilanz:** u retku sa Schnellzugom mali logo; ispod popisa „Dein Logo hier?“ (ako je u vožnji i drugih vozila).
   Klik na logo ne otvara/zatvara redak. **Tekst za dijeljenje bez sponzora.**
6. **Fahrtenbuch:** stara vožnja sa Schnellzugom (od 16. 11.) pokazuje logo; Regio liga nema sponzora.
7. Regio liga: nigdje logo (zakup je samo za Bundesligu); „Dein Logo hier?“ u legendi da.
8. U `sponsoren.yaml` postavi `frei_hinweis: false` → `npm run supabase:sponsoren` → nakon osvježavanja nema „Dein Logo hier?“
   (vrati na `true`).
9. **Pravila povijesti:** u `sponsoren.yaml` promijeni kod testnog zakupa `fahrzeug: zug` → `npm run supabase:sponsoren`
   → baza odbija („zakup je već počeo …“), ništa se ne mijenja (vrati na `schnellzug`). Isto ako obrišeš zakup iz datoteke.
10. **Admin → Statistik → Sponsoren:** zakup Musterfirma s prikazima i klikovima (klik iz točke 3 vidljiv); „Plätze und
    Angebot“: 8 mjesta po ligi koja ima vožnje, Schnellzug Bundesliga „Musterfirma (bis 31.12.2026)“, ostalo „frei“.
11. **Bericht / PDF** → pregled ispisa samo s izvještajem za sponzora (bez zaglavlja i filtara); **CSV** se otvara u Excelu.
12. Sutra: `select * from statistik_fahrzeug_tag order by datum desc limit 10;` → jučerašnji prikazi spremljeni noću.
13. Prije objave (podsjetnik za 08): `npm run supabase:sponsoren -- --ohne-test` → testni zakup storniran (ostaje u bazi).
