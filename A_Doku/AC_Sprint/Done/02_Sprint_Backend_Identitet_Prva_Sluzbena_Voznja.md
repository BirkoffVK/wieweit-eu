# Sprint 02 — Backend, identitet i prva službena vožnja

## Cilj

Uvesti autoritativan identitet i trajni zapis tako da za jedan identitet i jedan dan postoji najviše jedna službena Hinfahrt, kojoj se kasnije pridružuje Rückfahrt. Više uređaja prijavljenog korisnika vidi isti zapis. Ponovljeni pokušaji ostaju samo privremena zabava u otvorenoj stranici.

## Ključna odluka

Službena nije prva započeta nego prva **uspješno dovršena i atomski prihvaćena** Hinfahrt. Igra se može nastaviti nakon prekida. Kod istodobnog završetka na dva uređaja baza priznaje jedan zapis; gubitnički uređaj dobiva službeni rezultat s poslužitelja i njegov lokalni pokušaj prelazi u nespremljeni način.

Anonimni uređaji nisu povezani IP adresom. Dva uređaja bez prijave mogu stvoriti dvije anonimne službene vožnje i to je prihvatljivo. Nakon prijave isti račun na svim uređajima dijeli jednu povijest.

## Predloženi model podataka

### `profiles`

- `id` — ID identiteta iz autentikacije;
- jezik, vremenska zona, datum stvaranja;
- javno nasumično ime samo ako se kasnije uvede, bez obveznog osobnog podatka.

### `daily_offers`

- `id`, lokalni datum, vremenska zona;
- tri ID-a stanica;
- verzija plana i pravila;
- status `draft/published/closed`;
- vremena objave i zatvaranja.

### `journeys`

- `id`, `owner_id`, `daily_offer_id`;
- polazište, odredište;
- status `in_progress/hin_completed/return_in_progress/completed/recalculated`;
- vremena početka i dovršenja smjerova;
- službena verzija izračuna;
- sažeci rezultata Hinfahrt/Rückfahrt;
- jedinstveno ograničenje `(owner_id, daily_offer_id)`.

### `journey_answers`

- `journey_id`, smjer, redni broj, pitanje/kategorija;
- sirovi odgovor, normalizirani odgovor, kanonski odgovor ako je priznat;
- status priznanja u trenutku igre;
- osvojena udaljenost/polja;
- vrijeme odgovora i verzija pravila.

### `journey_events`

Neizmjenjivi trag važnih događaja: početak, dovršenje, priključivanje povratka, preračun i promjena vlasništva pri povezivanju identiteta. Ne spremati svaki klik.

## Autentikacija i povezivanje računa

- Pri prvom dolasku stvoriti anonimnu Supabase sesiju.
- Ne koristiti IP adresu kao identitet.
- Omogućiti kasnije povezivanje anonimnog identiteta s e-poštom/OAuth računom bez gubitka povijesti.
- Ako se lokalna ili druga anonimna povijest spaja s računom koji već ima isti datum, službena ostaje najranije završena valjana vožnja. Druga se ne uvozi kao službena.
- Migraciju iz današnjeg `localStorage` tretirati oprezno: stari sažeci nemaju potpune odgovore i ne mogu postati potpuno dokaziva službena putovanja. Mogu se označiti kao `legacy_summary` i prikazati odvojeno ili samo prenijeti broj odigranih dana.

## Server-side operacije

### Početak/nastavak

`get_or_start_journey(day)` vraća postojeću službenu vožnju ili stvara `in_progress`. Poziv mora biti idempotentan.

### Dovršetak Hinfahrt

Jedna transakcija:

1. validira objavljeni dan, ponuđeni par i redoslijed pitanja;
2. ponovno izračuna rezultat iz poslanih odgovora;
3. pokušava zauzeti jedinstveni ključ korisnik+dan;
4. trajno sprema odgovore i izračun;
5. vraća autoritativnu službenu vožnju.

Klijent nikada sam ne proglašava službeni rezultat.

### Rückfahrt

Može se dodati samo postojećoj službenoj Hinfahrt, nakon važećeg vremenskog pravila. Mora biti idempotentna. Drugi uređaj vidi isto stanje.

### Replays

Nakon što službena Hinfahrt postoji, `Neue Runde` jasno označava `Nur zum Spaß`. Odgovori i rezultat ostaju samo u memoriji/otvorenoj kartici. Ne šalju se u tablice odgovora, agregate, analitiku sadržaja ni moderacijski red.

## Row Level Security

- Korisnik može čitati samo vlastite privatne vožnje i odgovore.
- Klijent ne može izravno umetnuti ili mijenjati službeni rezultat.
- Javna uloga čita samo posebno pripremljene javne sažetke.
- Moderator ima ograničena prava za pregled nepoznatih odgovora, ne i cijelog profila bez potrebe.
- Administrativni ključevi nikada nisu u pregledniku.

## Promjene u sučelju

- Pokazati stanje `Wird gespeichert`, `Offizielle Fahrt gespeichert` ili `Nur zum Spaß`.
- Kod izgubljene utrke između uređaja objasniti: `Deine offizielle Fahrt wurde bereits auf einem anderen Gerät abgeschlossen.`
- Prijava mora naglasiti korist sinkronizacije, ali ne blokirati besplatnu igru.
- Offline prekid ne smije lažno prikazati konačnu službenu vožnju. Omogućiti ponovni pokušaj predaje istog idempotency ključa.

## Testovi

- Dva paralelna dovršetka za isti račun i dan: samo jedan `journey`.
- Ponovljen isti zahtjev ne stvara duplikat.
- Dva anonimna uređaja imaju odvojene vožnje.
- Prijava na drugom uređaju prikazuje istu službenu vožnju.
- Rückfahrt se ne može pridružiti tuđoj ili neslužbenoj vožnji.
- Replay ne stvara nijedan trajni redak.
- RLS testovi za anonimnog korisnika, prijavljenog korisnika, moderatora i javnost.
- Manipulirani rezultat klijenta odbija se i ponovno računa na serveru.
- Prekid mreže i ponovna predaja ne dupliciraju podatke.

## Kriteriji prihvaćanja

- Jedinstveno ograničenje u bazi, a ne samo provjera u UI-u, jamči jednu vožnju po identitetu i danu.
- Svi uređaji istog računa dobivaju isti autoritativni zapis.
- Službeni zapis sadrži potpune odgovore potrebne za budući preračun.
- Replay nema trajni utjecaj.
- Anonimna igra ostaje moguća.
- Postoji dokumentiran postupak povezivanja identiteta i rješavanja konflikta po datumu.

## Izvan opsega

Naplata, konačni Reisen dizajn, glasanje i automatsko objavljivanje stanica. Za početak se može koristiti razvojna Supabase instanca i feature flag.

## Stanje provedbe (Claude, 17. 11. 2026)

Odluke uz sprint (17. 11.): Cloudflare (statična stranica) + Supabase Frankfurt; **provjera odgovora na serveru** (popisi odgovora ne idu u preglednik); računi na dabrory.games. Projekt `wieweit-dev` (ref `fjbgvvpywfjjprdkdnxv`), anonimna prijava uključena.

**02a – baza ✅ (pokrenuto 17. 11.)** – `B_App/supabase/migrations/Done/20261117170000_sprint02_basis.sql`
- Tablice kao u modelu gore: `profiles`, `daily_offers` (javni dan **bez** odgovora), dodatno `daily_offer_content` (puni dan, čita samo server), `journeys`, `journey_answers`, `journey_events` (neizmjenjivo).
- Odstupanje od modela: redak u `journeys` nastaje tek pri **dovršetku** Hinfahrta (atomski insert uz `unique (owner_id, daily_offer_id)`), nedovršena igra živi u pregledniku – zato nema `get_or_start_journey` ni statusa `in_progress`. Tako je službena uvijek prva dovršena vožnja.
- RLS: igrač čita samo svoje; javnost samo objavljene dane do danas; upis samo preko funkcija za `service_role`: `upsert_day`, `complete_hin` (official / repeat / other_device), `complete_rueck`.
- `npm run supabase:tage` učitao 19 dana (Tag 2–20).

**02b – Edge Function `fahrt` ✅ (postavljeno 17. 11.)** – `B_App/supabase/functions/fahrt/`
- Akcije `antwort` (prepoznavanje, ništa se ne sprema), `hin`, `rueck` (server iz sirovih upisa ponovno izračuna cijelu vožnju; klijent nikad ne šalje rezultat), `fahrt` (vlastita vožnja s rješenjima za drugi uređaj).
- Logika ista kao u igri: novi `web/lib/fahrt.ts`; `npm run supabase:sync` kopira `web/lib` na server.
- Vremensko pravilo Rückfahrta po Europe/Berlin; Testmodus na serveru preko secreta `WIEWEIT_TESTMODUS=1`.

**02c – igra ↔ Supabase 🟡 napisano 17. 11., čeka test** – `web/lib/server.ts`, `Spiel.tsx`
- Prekidač u `web/.env.local`: Supabase način (URL + publishable key) ili lokalni prototip (`NEXT_PUBLIC_WIEWEIT_LOKAL=1`).
- U Supabase načinu `spiel.json` nema popisa odgovora (`anzahl_antworten`); puni podaci u `data/spiel-voll.json` (za upload/sync).
- Anonimna sesija pri prvom otvaranju; svaki upis prepoznaje server, pogodak vraća ime i rijetkost (vozilo i km računa igra kao prije).
- Predaja Hin/Rück s `request_id`; paket čeka u localStorage do potvrde („Erneut senden“, ili pri sljedećem otvaranju) – bez duplikata.
- Stanja u sučelju: „Wird gespeichert“, „Offizielle Fahrt gespeichert“, „… bereits auf einem anderen Gerät abgeschlossen“, „Nur zum Spaß“ (svaka runda nakon službene i dani osim današnjeg), „Nicht gespeichert“.
- Pri otvaranju dana igra učita vlastitu službenu vožnju sa servera (sinkronizacija; između uređaja tek uz prijavu računom).
- Rückfahrt tek nakon spremljene Hinfahrt. Edge Function `antwort` vraća odgovor `{n, s, j}`, prihvaća `ja` (Meinst du) i provjerava `frage_id`.
- Poznato ograničenje: pitanja (bez odgovora) svih dana još su u bundleu; dohvat dana iz `daily_offers` kasnije.

**02d – račun i spajanje ✅ postavljeno i testirano 18. 11. 2026**
- Odluke Kresimira 17. 11.: **prijava samo e-poštom, 6-znamenkastim kodom** (bez lozinke; Google/Apple ne za sada – Apple traži Developer Program, a bez Applea ni Google, da svi igrači budu jednaki); igra ostaje igriva anonimno.
- Spajanje istog dana: **ranije dovršena vožnja ostaje službena, mlađa ostaje spremljena kao „nicht offiziell“** (`superseded_at`) i ne broji se nigdje. Obične „Nur zum Spaß“ runde se ne spremaju.
- E-pošta igre (odluka 17. 11.): automatske poruke preko **Scaleway Transactional Email** (Francuska, EU) s poddomene `mail.wieweit.com` (`noreply@mail.wieweit.com`); ljudska pošta `kontakt@wieweit.com` preko **Google Workspace Business Starter** (~6,80 €/mj); ne preko info@dabrory.games.
- Kod: `migrations/Done/20261117200000_sprint02_konto.sql` (partial unique index, `merge_accounts`), Edge Function `zusammenfuehren`, `web/lib/server.ts` (updateUser → kod; postojeći račun → signInWithOtp + spajanje), `web/components/Konto.tsx` (Mehr + Tagesbilanz), predlošci `supabase/templates/`.
- Odstupanje od plana: nema OAuth-a; dokaz vlasništva starog identiteta je njegov osvježeni token (sprema se lokalno samo dok traje prijava).

- **Postavljanje 18. 11.:** Scaleway (račun info@dabrory.games, projekt `wieweit`, TEM `mail.wieweit.com` Verified – SPF/DKIM/DMARC/MX u Cloudflareu; IAM aplikacija `wieweit-supabase-smtp`, policy samo `TransactionalEmailEmailSmtpCreate`; API ključ istječe 18. 11. 2027.), Supabase custom SMTP + oba predloška, Email OTP length 6, SQL, sync + deploy. Detalji: `B_App/supabase/README.md`.
- **Gmail izvornik 18. 11.:** SPF PASS, DKIM PASS (mail.wieweit.com), DMARC PASS; isporuka za 1 s.
- **Test Kresimira 18. 11.:** spajanje e-pošte (PC) ✅, drugi uređaj + sukob istog dana ✅ (ranija Sylt→Bonn službena, kasnija Dresden→Sylt `superseded_at`), Abmelden ✅, krivi kod → „Der Code ist abgelaufen oder falsch.“ ✅, ponovna prijava ✅.
- **Nakon testa (odluke Kresimira 18. 11.):** obavijest nakon prijave u prozoru s gumbom OK (ostaje do zatvaranja, i kad spajanje dovrši otvaranje igre) ✅ testirano; ikona računa 👤 u zaglavlju (siva = anonimno, zelena kvačica = prijavljen); logo vodi na Heute; naziv u zaglavlju se smanjuje umjesto prelamanja.

**02e – Fahrgast (podaci o putniku) ✅ postavljeno i testirano 18. 11. 2026** – odluke Kresimira 18. 11.:
1. **Skriveni ID:** postojeći UUID (`auth.users.id` = `profiles.id` = `journeys.owner_id`) – nikad se ne prikazuje.
2. **Javno ime:** svaki putnik automatski dobiva jedinstveni **`Fahrgast-` + 8 nasumičnih znamenki**; može ga zamijeniti vlastitim **Spitznameom** (jedinstven bez obzira na velika/mala slova, filtar uvredljivih riječi). **Pravo ime ne pitamo nikad.**
3. **Heimat:** zadano **„Zuhause“** bez ikakvih podataka; po želji **Heimatbahnhof** samo s naših stanica i/ili **Ort** iz popisa mjesta s PLZ-om (izvor **GeoNames Postal Codes**, CC BY 4.0). PLZ služi samo za pretragu/razlikovanje; sprema se **samo mjesto i Bundesland**.
4. **Anonimni** putnik može sve ispuniti; kod prijave na postojeći račun vrijedi profil računa, prazna polja dopune se s uređaja.
5. **Stranica Fahrgast** (otvara je ikona 👤; Mehr ostaje za pravila, temu i promjene): javno ime, Heimat, bilanca (službene vožnje, Streckenmeister, % Njemačke, geblitzt, niz dana), e-pošta, Abmelden, izvoz podataka, brisanje računa (DSGVO).
- Izrada: `migrations/Done/20261118130000_sprint02_fahrgast.sql`, Edge Function akcije `profil` i `konto_loeschen` (`_shared/fahrgast.ts` provjera imena, `_shared/orte.ts` popis mjesta), `web/components/Fahrgast.tsx`, `web/lib/server.ts` (profil, vožnje, izvoz, brisanje), `web/lib/regionen.ts`, `web/public/orte/*.json`, `tools/orte_plz.py` (GeoNames DE/AT/CH: 14.576 / 14.185 / 3.965 mjesta). `tsc` i `deno check` prolaze.
- Poznato: ako anonimni uređaj ima Spitzname, a račun već ima svoj, ime ostaje na starom anonimnom profilu (zauzeto) – riješiti kad bude čišćenje starih anonimnih profila.

**Otvoreno:** uloga moderatora (Sprint 03). Stari `localStorage` se ne prenosi (igrali samo testeri).
Testovi iz odjeljka „Testovi“ ne pišu se automatski (odluka Kresimira); Claude daje popis za ručni test.
