# Sprint 22 — Statistika i Mediadaten

> Nacrt: Claude, 23. 11. 2026. Odluke Kresimira 23. 11. 2026: odjeljci 2 i 8.
> Zlatna pravila UI/UX vrijede: `21_Sprint_VAZNO_UI_UX_procjena.md`, odjeljak 1.
> Plan: `PLAN_sljedeci_sprintovi.md` (redoslijed: 22 → 23 sponzorska mjesta → 24 zvuk → 21 → 07 → 08).

## 1. Cilj
Kresimir mora u svakom trenutku znati koliko se igra igra i kako se igrači vraćaju. Iz tih brojki kasnije nastaju
**Mediadaten**: ono što se pokazuje sponzoru koji kupuje mjesto na vozilu (Sprint 23). Posjete su osnova cijele zarade,
pa brojke moraju biti pouzdane, usporedive kroz vrijeme i bez kolačića (bez bannera za privolu).

## 2. Odluke Kresimira 23. 11. 2026
1. **Za sada samo admin.** Javna stranica `/mediadaten` dolazi tek kad imamo brojke kojima se možemo hvaliti.
2. **Dva izvora:** vlastita baza (igrači, vožnje, povratak) i **Cloudflare Web Analytics** (posjete, bez kolačića;
   radi tek online, u ovom sprintu se samo pripremi).
3. **Statistika za igrača ostaje kakva jest** (Fahrgast → Bilanz, Bahnpunkte, Erfolge). Procjena Claudea: to je dovoljno;
   ponovno se gleda u Sprintu 21.

## 3. Kako to rade drugi (pozadina)
- Velika njemačka izdanja imaju brojke koje ovjeravaju **IVW** (posjeti, prikazi stranica) i **AGOF** (doseg,
  demografija). To je skupo i za nas tek mnogo kasnije.
- Male stranice i igre šalju **Mediadaten-PDF**: mjesečni posjetitelji, posjeti, prikazi stranica, vrijeme zadržavanja,
  udio stalnih korisnika, uređaji, regije, oblici oglašavanja i cijene. Brojke dolaze iz alata za analitiku; neki
  pokazuju i javni dashboard.
- Za dnevnu igru najjače su brojke **stalnih igrača**: dnevno aktivni igrači, koliko ih se vraća, serije. Sponzorstvo
  vozila prodaje se po pravilu kao **paket po mjesecu** (fiksna cijena), a ne po tisuću prikaza; broj prikaza (Sprint 23)
  služi kao dokaz.

## 4. Što brojimo (prijedlog Claudea)
Dan = kalendarski dan po Europe/Berlin. **Aktivni igrač** = barem jedna vožnja ili barem jedan odgovoreni duel taj dan.

| Skupina | Mjera | Izvor |
|---|---|---|
| Doseg | aktivni igrači dan / 7 dana / 30 dana (DAU, WAU, MAU); udio DAU/MAU („ljepljivost“) | `journeys`, `duell_antworten` |
| Doseg | novi igrači po danu; gosti ↔ prijavljeni | prvi zapis igrača; `auth.users.is_anonymous` |
| Igra | vožnje po danu i po igri (`de`, svaka Regio liga); dovršene vožnje (Hin + Rück) | `journeys`, `daily_offers.country` |
| Igra | prosječni km i postotak; udio perfektnih dana | `journeys.hin_result` |
| Povratak | od igrača prvi put viđenih na dan X: koliko ih je igralo X+1, X+7, X+30 | `journeys`, duel |
| Povratak | serije: igrači sa serijom ≥ 7 i ≥ 30 dana | `fortschritt_stand` / `journeys` |
| Zajednica | lige: broj privatnih liga, članova, Regio igrača; dueli po danu (započeti / završeni) | `ligen`, `liga_mitglieder`, `duelle` |
| Sadržaj | prijedlozi odgovora i odluke moderacije po danu | `answer_entries`, `answer_reviews` |
| Pretplata | aktivni Abo (broj) | `entitlements` |
| Posjete (online) | posjetitelji, posjeti, prikazi stranica, uređaji, države, izvori (Google, izravno …), Reisen/Bahnhof stranice | Cloudflare Web Analytics |

Prikazi sponzora na vozilima dolaze u Sprintu 23 i tada se dodaju u istu statistiku.

## 5. Izvedba (prijedlog Claudea)
### Baza (migracija `…_sprint22_statistik.sql` + zeitplan)
- Tablica **`statistik_tag`** (datum, spiel, mjere kao stupci / jsonb): dnevni snimak, kako bi povijest ostala i kad se
  podaci kasnije počiste te kako bi admin bio brz.
- **`statistik_tag_berechnen(datum)`**: idempotentno, iz izvornih tablica (ponovno izvođenje daje isti rezultat).
  **`statistik_nachholen(von, bis)`** popuni povijest od Tag 1 (16. 11. 2026).
- pg_cron noću (iza ponoći, nakon zatvaranja dana) računa jučerašnji dan.
- **`admin_statistik(von, bis, gruppierung)`** (dan / tjedan / mjesec) i **`admin_statistik_heute()`** (uživo za danas):
  security definer, samo za račun iz `admins` s `aal2`, kao ostale `admin_*` funkcije. Vraća samo zbirne brojke,
  nikad pojedinačne igrače.

### Admin (`B_App/admin`)
- Nova kartica **„Statistik“** uz moderaciju: pločice (DAU, MAU, novi, povratak D1/D7/D30, vožnje, dueli), krivulje kroz
  vrijeme, tablica po danu / tjednu / mjesecu, odabir razdoblja i igre.
- **Izvoz:** CSV i stranica za ispis („Als PDF speichern“ iz preglednika) – temelj za Mediadaten-PDF.
- Poveznica na Cloudflare Web Analytics dashboard (posjete se tamo gledaju, ne kopiraju se u bazu).

### Igra i Worker
- Cloudflare Web Analytics: skripta se uključuje samo ako je postavljen token (`NEXT_PUBLIC_CF_ANALYTICS_TOKEN` u igri,
  varijabla u Workeru za Reisen/Bahnhof). Lokalno nema tokena → nema skripte. CSP dopušta `static.cloudflareinsights.com`.
- Na Cloudflare Pagesu može se uključiti i bez skripte u kodu (jedan klik) – odluka u Sprintu 07/08.

## 6. Privatnost
- Bez kolačića, bez IP-adresa u bazi, bez praćenja pojedinca. Statistika su samo zbrojevi po danu.
- Male brojke (npr. Regio liga s 2 igrača) admin vidi, ali u Mediadaten idu samo zbirne brojke.
- Tekst za Datenschutz (Cloudflare Web Analytics, zbirna statistika) piše se u Sprintu 07.

## 7. Nije u ovom sprintu
Javna stranica `/mediadaten`; demografija (dob, spol – nemamo i ne skupljamo); prikazi sponzora (Sprint 23);
ovjera IVW/AGOF; statistika za igrača (ostaje kakva jest).

## 8. Odluke Kresimira 23. 11. 2026 (prijedlozi Claudea prihvaćeni)
1. **Aktivni igrač** = taj dan barem jedna vožnja **ili** barem jedno duel-pitanje; svaki igrač se broji jednom.
2. **Izvoz:** CSV (za Excel) i stranica za ispis („Als PDF speichern“); poseban generirani PDF tek kad imamo brojke
   kojima se hvalimo.
3. **Regije:** Regio lige kao približna slika (iz baze) + države DE/AT/CH iz Cloudflarea. Igrače ne pitamo gdje žive
   (možda kasnije dobrovoljno „Dein Bundesland?“).

## 9. Izvedeno (Claude, 23. 11. 2026)
**Baza** – `B_App/supabase/migrations/Done/20261124100000_sprint22_statistik.sql`, zatim `20261124100100_sprint22_zeitplan.sql`:
- `statistik_tag (datum, spiel, werte jsonb)` – snimak po danu: `alle` + svaka igra koja taj dan ima ponudu. Tablica je
  zatvorena za igrače (samo funkcije).
- `statistik_aktiv(von, bis)` – aktivnost (igrač, dan, igra): službena vožnja ili prikazano duel-pitanje (`duell`).
- `statistik_tag_werte(dan, spiel)` – brojke jednog dana; za `alle`: aktivni, novi, gosti / prijavljeni, WAU, MAU,
  vožnje (+ Rück), Ø km, Ø %, perfektne, duel-igrači, dueli novi / završeni, serije ≥ 7 / ≥ 30, prijedlozi odgovora,
  moderirano, lige (nove, aktivne, beitritti, članovi), aktivni Abo; za igru: aktivni (vozači), novi u toj igri, vožnje.
- `statistik_tag_berechnen(dan)`, `statistik_nachholen(von, bis)` (idempotentno), `statistik_nacht()` – pg_cron
  **23:35 UTC** (0:35 / 1:35 po Berlinu, nakon `fortschritt_nacht`): jučer i prekjučer. Migracija na kraju sama popuni
  povijest od prvog dana igre do jučer.
- Admin (samo `admins` + `aal2`): `admin_statistik(von, bis, gruppe, spiel)` (dani prije danas iz snimka, danas uživo;
  redovi po danu / tjednu / mjesecu, glavne brojke, povratak D1/D7/D30 – broje se samo igrači kojima je taj dan prošao,
  igre u razdoblju), `admin_statistik_spiele()`, `admin_statistik_nachholen(von, bis)` (najviše 400 dana).
- Obrisani račun ne mijenja spremljene dane (osim zadnja dva, koja se noću ponovno računaju).

**Admin** (`B_App/admin`): navigacija **Moderation | Statistik** u zaglavlju; nova datoteka `statistik.js`. Filtri
(von / bis, Tag / Woche / Monat, igra, brzi izbor 7 / 30 / 90 dana / seit Start), pločice, krivulja aktivnih igrača,
tablica tijeka, igre u razdoblju (Regio = približne regije), **CSV (Excel)**, **Drucken / PDF** (ispis bez zaglavlja i
filtara), „Zeitraum neu berechnen“, poveznica na Cloudflare Web Analytics.

**Cloudflare Web Analytics** (bez kolačića): igra `web/app/layout.tsx` – skripta samo ako postoji
`NEXT_PUBLIC_CF_ANALYTICS_TOKEN`; Worker (Reisen, Bahnhöfe) – varijabla `CF_ANALYTICS_TOKEN` u `wrangler.jsonc` (prazno).
Token je javan (stoji u stranici), postavlja se kod objave (Sprint 07/08). Igra i Worker trenutno nemaju CSP zaglavlje,
pa ga ne treba mijenjati; admin ostaje bez skripte za brojanje.

**Lokalna provjera** (Claude, Postgres 16 u kontejneru): 32 provjere prošle – popunjavanje povijesti, aktivni (vožnja ili
duel), novi, gosti, serije, Regio redovi, idempotentnost, pristup (igrač i admin bez drugog faktora odbijeni), dan / tjedan
/ mjesec, filtar igre, povratak, obrisani račun. `tsc --noEmit` igra i Worker prolaze.
Kopije prije promjena: `B_App/web/_tmp/sprint22-vorher-2026-11-23/`.

## 10. Testna lista (Kresimir)
**Prije testa (SQL Editor):** `20261124100000_sprint22_statistik.sql`, zatim `20261124100100_sprint22_zeitplan.sql`.
Deploy nije potreban (nema promjena u `fahrt`). Admin lokalno: iz `B_App/admin` → `python -m http.server 8090` →
<http://localhost:8090>.

1. **SQL:** nakon prve migracije `select datum, werte->>'aktive' aktive, werte->>'neue' neue from statistik_tag where
   spiel = 'alle' order by datum;` – po jedan red od prvog dana igre do jučer; brojevi odgovaraju onome što znaš o
   svojim testnim igračima.
2. `select jobname, schedule from cron.job;` → postoji `wieweit-statistik-nacht` `35 23 * * *`.
3. **Admin:** prijava (lozinka + kod) → u zaglavlju **Moderation | Statistik**; Moderation radi kao prije.
4. **Statistik:** otvara se sa zadnjih 30 dana; pločice (Aktive heute, Ø aktive pro Tag, WAU, MAU, Klebrigkeit, Spieler
   gesamt, Neue, Fahrten, Duelle, Rückkehr 1/7/30, Serie, Ligen, Abo) pokazuju brojke ili „–“, ništa ne puca.
5. Odigraj danas vožnju ili duel s nekim računom → „Neu laden“ → „Aktive heute“ i današnji red se povećaju (danas uživo).
6. Gruppierung **Woche** i **Monat** → manje redova, zbroj vožnji isti kao po danima.
7. Spiel → **Regio …** → samo brojke te lige; pločice Duelle / Serie / Ligen / Abo nestaju (vrijede samo za sve igre).
8. **7 Tage / 90 Tage / seit Start** mijenjaju razdoblje.
9. **CSV (Excel)** → datoteka se otvara u Excelu (stupci odvojeni, decimalni zarez, njemački naslovi).
10. **Drucken / PDF** → pregled ispisa bez zaglavlja i filtara; „Als PDF speichern“ daje urednu stranicu.
11. **Zeitraum neu berechnen** → poruka „N Tag(e) neu berechnet“.
12. Krivulja: prelazak mišem preko točke pokazuje datum i broj aktivnih.
13. Igra lokalno i Reisen/Bahnhof stranice: u izvoru stranice **nema** `cloudflareinsights` (token je prazan).
14. Sutra ujutro: `select max(datum), max(berechnet) from statistik_tag;` → jučerašnji dan je noću spremljen.
