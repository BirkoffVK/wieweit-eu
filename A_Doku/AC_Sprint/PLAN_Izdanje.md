# Plan izdanja – WieWeit? na wieweit.com

Sastavljeno 24. 12. 2026. Cilj (Krešimir 28. 12. 2026.): javno online 1. 1. 2027.; igra se otvara kad su sve točke A–G označene. Oznake: `[x]` gotovo · `[~]` u tijeku · `[ ]` otvoreno.
Tko: **K** = Kresimir · **C** = Claude (ova sesija) · **VS** = sesija u VS Codeu.

## A. Pravne stranice
- [x] A1 Tekstovi en / de / hr konačni (Gemini, ChatGPT, odluke bez odvjetnika) – `A_Doku/AA_Strategija/Pravne-stranice/`
- [x] A2 Prijevod na 36 jezika igre, s neovisnom provjerom svakog jezika (zasebna sesija, 24. 12.: 36 mapa × 5 datoteka, struktura 0 razlika, 738 nalaza provjere, 735 uneseno; dvojbena mjesta, varijante i primjedbe na en / de / hr u `Pravne-stranice/PRIJEVODI_izvjestaj.md`) – C
- [x] A3 Nacrti svih 39 jezika u bazu (`tools/recht/nacrti.mjs`, dodati 36 mapa u `JEZICI`); tekstovi su spremni od 24. 12. – VS
- [x] A4 Pregled u adminu i objava stranica – K (objavljeno 25. 12., provjereno na webu)
- [~] A5 Ugovori o obradi podataka sklopljeni i spremljeni: Supabase, Cloudflare, Scaleway, Zoho – K (26. 12.: Scaleway, Cloudflare i Supabase spremljeni u `A_Doku/AA_Strategija/Ugovori-obrada/`, vrijede prihvaćanjem uvjeta, bez potpisa; Zoho: zahtjev predan, čeka odobrenje i potpis kroz Zoho Sign na kontakt@wieweit.com, zatim provjeriti je li obuhvaćena organizacija Zoho Maila) **28. 12. (Krešimir): ne čekati posebno, ne zadržava otvaranje.**
- [x] A6 Rok čuvanja podataka o plaćanju: riješeno (Krešimir 25. 12.: čuva sve dokumente; pitanje se vraća tek krajem 2029., vidi H6)
- [x] A7 Ime je Krešimir Gotovac; u Impressumu, uvjetima i zaštiti podataka ispravljeno 25. 12. (39 jezika)
- [x] A8 Zaštita podataka, redak Supabase: ugovorna strana je Supabase Pte. Ltd. (Singapur), pa „društvo sa sjedištem u Singapuru“ umjesto „matično društvo iz SAD-a“; 26. 12. ispravljeno u datotekama svih 39 jezika (struktura 0 razlika) i u bazi u verziji 1 (`Done/20261226100000_recht_supabase_singapur.sql`, 39 tekstova, provjereno na test.wieweit.com/privacy/) – C

## B. Igra radi ono što piše (Sprint 105)
- [x] B1 105-01 stranice i 105-02 pretplata i povrat: kod gotov, SQL izveden; čeka objavu
- [x] B2 105-09 ispravak povrata i brisanje računa platitelja: SQL izveden 24. 12., kod čeka objavu (zajedno s 105-02) – VS
- [x] B3 105-10 otkaz i odustanak bez prijave (`/cancel/`, `/withdraw/`): SQL u bazi, Worker i funkcije objavljeni 24. 12., odustanak isproban 28. 12., otkaz bez prijave s pravim Paddleom nije isproban (Krešimir 29. 12.: ne isprobava se više); Paddleov ključ treba `customer.read` i `subscription.read` – VS, K
- [~] B4 105-11 povrati u adminu (godišnja uz mjesec dana, starost uplate): SQL u bazi i kod objavljen 24. 12.; proba u Sandboxu otvorena – VS
- [x] B5 105-03 izvoz i brisanje podataka – VS
- [x] B6 105-04 napredak u Učenju na računu – VS
- [~] B7 105-05 rokovi brisanja (uključuje K nakon pregleda popisa) – VS, K
- [x] B8 105-06 prihvaćanje uvjeta, 16+, obavijesti 30 dana prije – VS; ugradnja u `Konto.tsx` – C
- [x] B9 105-07 obavijest o uklonjenom nadimku ili nazivu lige (i gostu) – VS
- [x] B10 105-12 zatvorene zemlje GB i BR, Québec francuski prvi – VS
- [~] B11 105-08 završna provjera tablice tvrdnji – VS
- [x] B12 Tekst zaštite podataka dopunjen 24. 12. u en, de, hr i svih 36 prijevoda (uz obrazac se spremaju i razlog, jezik i vremenska zona), zajedno s ispravcima nakon provjere prijevoda – C

## C. Prijava s Appleom
- [x] C1 App ID `com.wieweit.quiz` i Services ID `com.wieweit.web` (domena `auth.wieweit.com`, povratak `https://auth.wieweit.com/auth/v1/callback`) – K
- [x] C2 Ključ `.p8` (Key ID L5V63C9PA2, u `C:\Users\novar\WieWeit-kljucevi`) i tajna u Supabaseu, Apple uključen 24. 12. 2026. **Tajna vrijedi do 22. 6. 2027.; novu složiti do 8. 6. 2027.** (`node tools/apple/tajna.mjs` iz `B_App`)
- [x] C3 Domena `mail.wieweit.com` i adresa `noreply@mail.wieweit.com` prijavljene Appleu 24. 12. 2026. (SPF potvrđen)
- [x] C4 Službeni Appleov znak: Kresimir preuzeo paket 24. 12., u igri nepromijenjene datoteke `public/anmelden/apple-logo-white.svg` i `apple-logo-black.svg`
- [x] C5 Gumb „Mit Apple anmelden“ objavljen, prijevodi u bazi; **prijava radi (Kresimir 24. 12. 2026)**
- [~] C5b Povezivanje računa kad igrač sakrije adresu (Apple pa kod ili Google = dva računa) – C. 26. 12. napisano oboje (opis: `B_App/pravila/igraci.md`, „Još jedan način prijave i spajanje dvaju računa“): 1) prijavljeni račun dodaje Google / Apple ili, uz skrivenu adresu, e-poštu (`web/lib/server.ts`, `web/components/Konto.tsx`); 2) spajanje dvaju računa (`supabase/migrations/Done/20261226110000_konto_merge.sql` – funkcija `konto_merge` je u bazi od 26. 12., poziva je samo `service_role`; radnja `konten_verbinden` u `supabase/functions/fahrt/index.ts`); šest novih tekstova na 39 jezika (`Done/20261226110100_konto_merge_texte.sql`, u bazi od 26. 12.: 234 retka, provjereno). Provjera tipova prolazi; dvije probe u bazi (poništene transakcije): par s pretplatom na oba računa odbijen (`konto:zwei_abos`); par s jednom pretplatom spojen bez greške (15 vožnji prešlo, 16 na računu koji ostaje, oba načina prijave preseljena, adresa se ne mijenja); brisanje drugog računa i tok u igri nisu isprobani. „Secure email change“ u Supabaseu isključen (Krešimir 26. 12.). Igra, Worker i funkcija `fahrt` objavljeni (Krešimir 26. 12.). **Ostaje:** proba s dva računa (C7) – K
- [ ] C6 Podsjetnik za obnovu tajne svakih 6 mjeseci (prva do 8. 6. 2027.) – C
- [~] C7 Proba: prijava radi na računalu i na iPhoneu (Kresimir 24. 12.); 25. 12. isprobano sve osim skrivene adrese – K

## D. Plaćanje (Paddle)
- [x] D1 Family cijene unesene; gumbi čitaju cijenu iz Paddlea („+ tax“ za SAD i Kanadu) – kod čeka objavu
- [x] D2 Probna kupnja Family u Sandboxu (104-07) – K (25. 12.: u Paddleu ispitano sve osim Live)
- [x] D3 Obavijesti `adjustment.created` i `adjustment.updated` u Paddleu, proba povrata u Sandboxu (uz 105-02) – K
- [~] D4 Paddle Live – račun radi (Krešimir 26. 12.), **ali igra još naplaćuje kroz Sandbox (provjereno 28. 12.):** u objavljenoj igri i `web/.env.local` je probni ključ (`test_…`) s probnim cijenama, na serveru nema `PADDLE_UMGEBUNG=live`, Family cijene u bazi nisu Live, zadnji Paddleov događaj je iz Sandboxa 24. 12. Metode plaćanja u Live računu uključene (PayPal, Apple Pay, Google Pay, iDEAL, Bancontact; 28. 12.); ranije istog dana: račun i domena test.wieweit.com odobreni, podaci za isplatu predani, proizvodi Solo i Family s 4 cijene stvoreni (`tools/paddle/cijene.mjs`; Solo `pri_01mas0vsr5jnxm9p8hz1yv8yyc` / `pri_01mas0vswtz8ebt129j8n8h28t`, Family `pri_01mas0vt1acwaqqr091mb6q67e` / `pri_01mas0vt62v1dsftw9abmcn10f`, mjesečno / godišnje). Ostaje: Family cijene u bazu, wieweit.com prijaviti, ključ (`customer.read`, `subscription.read`, `subscription.write`, `transaction.read`), webhook (svi `subscription.*`, `transaction.completed`, `adjustment.created`, `adjustment.updated`; iz Sandboxa se ne prenosi); provjera domene traži objavljene pravne stranice na wieweit.com – K uz C **28. 12. navečer:** `wieweit.com` odobren, zadana poveznica `https://wieweit.com/` spremljena; igra otvara plaćanje iz Paddleove poveznice (`?_ptxn=`, `zahlungAusLink` u `web/lib/abo.ts`, čeka objavu); SQL `20261228370000_paddle_live_family_cijene.sql` IZVEDEN; tri tajne u Supabaseu i `.env.local` prebačeni na Live. Objavljeno; uživo provjereno 28. 12.: Live ključ i sve četiri cijene (DE, HR, CH, US, AU, MX). **Prva prava kupnja uspjela 28. 12.** (Solo mjesec 3,99 EUR, PayPal; obavijest stigla za 2 s, pretplata odmah aktivna). Otkaz, vraćanje otkaza i izjava o odustanku (br. 2, pretplata nađena, potvrda poslana) rade. Povrat odobren za 3,5 min, pristup i pretplata ugašeni sami. Family (7,98 EUR, PayPal) kupljena i prepoznata. Poziv u Family radi (proba7 plaća, proba8 član, 2 od 4). Član je u Putniku i dalje vidio „Otključaj pretplatom“ (kartica gledala samo vlastitu pretplatu): ispravljeno u `FahrgastKarten.tsx`, čeka objavu igre. Slijede povrat Family (gasi li se i članu). Uplata karticom se ne provjerava posebno (Krešimir 28. 12.: to je Paddleov dio). Poveznica u dojavi vlasniku ispravljena na /betrieb/abos/ (čeka `functions deploy vertrag`). Poveznica `?_ptxn=` sada se otvara prije izbora zemlje i provjere robota (`Spiel.tsx`), čeka sljedeću objavu igre. Tri aktivne probne (Sandbox) pretplate ostaju u bazi do G1: njihov otkaz i portal na Live više ne rade. API ključ treba i dozvolu `customer_portal_session.write`.
- [ ] D6 Paddle API ključ `wieweit-server-2026-12` **istječe 28. 3. 2027.**; novi složiti do 14. 3. 2027. i zamijeniti `PADDLE_API_KEY` u Supabaseu; bez ključa ne rade otkaz, povrat i portal
- [x] D5 Paket karata (jednokratna kupnja) ostaje isključen (Krešimir 29. 12.); za uključivanje bi trebalo dopuniti uvjete i pravila o povratu na svim jezicima

## E. Domena i tehnika
- [x] E1 wieweit.com vodi na igru (sada radi samo test.wieweit.com) – K uz C; `www` preusmjerava Worker (gotovo u kodu, Sprint 109-04); koraci u Cloudflareu su ondje **28. 12.: `wieweit.com` dodan Workeru, igra i pravne stranice rade, https radi, tražilice isključene; `www` preusmjerava (301); povratna adresa prijave u Supabaseu upisana. Ostaje: Site URL u Supabaseu na wieweit.com.**
- [x] E5 **Worker povremeno zapne (nađeno 28. 12., dokazano u živim zapisima):** zahtjevi dijele isto učitavanje (`LAEDT` u `worker/src/inhalt.ts`, `GELADEN` u `worker/src/texte.ts`); kad zahtjev koji učitava završi, ostali čekaju bez kraja („promise was created by a request that has since ended“). Uz to `worker_daten` povremeno prekorači dopušteno vrijeme u bazi (57014), a prvo učitavanje troši 200–600 ms procesora (besplatni plan: 10 ms). **Popravljeno 28. 12. (109-13), objavljeno; Workers Paid plaćen (K).** Provjereno uživo: 3 × 14 istodobnih zahtjeva, svi odgovorili, najduže 1,4 s, u zapisima nema te greške
- [~] E2 Objava koda: igra s gumbom za Apple objavljena 24. 12.; K potvrđuje što je od Sprintova 100–102 (zatim 102-02 SQL – C), 104 i 105 otišlo i što još čeka – K
- [x] E3 ~~Zaštita od robota pri anonimnoj prijavi~~ (uključena 28. 12.); ~~veće ograničenje slanja e-pošte~~ (postavljeno 28. 12.); ~~proba povrata sigurnosne kopije~~ (otpala 29. 12.: Supabase svaku noć sam sprema bazu i čuva 7 dana, a u kopiji projekta odmah bi krenuli i automatski poslovi) (Sprint 109-05, 109-06)
- [x] E6 Slike iz Supabase Storagea nisu u noćnoj kopiji: 29. 12. sve preuzeto u `C:\B_U_26\wieweit-rezerva` (izvan gita, upute u `PROCITAJ.md`); druga kopija na Google Driveu (Krešimir 29. 12.)
- [ ] E4 Sva pitanja i igre slažu se ponovno (Kresimir 25. 12.), uključujući lige ed_04 kroz čarobnjake – K

## F. Završni test
- [~] F1 Kupnja Solo i Family, poziv u Family, otkaz, povrat u 14 dana – K s testerima. 28. 12. na pravom Paddleu sve prošlo; još čeka Paddleovo odobrenje povrata Family
- [x] F2 Otkaz i odustanak bez prijave: ekran, e-pošta, admin – K. 28. 12. odustanak prošao (ekran, e-pošta, admin); otkaz bez prijave (`/cancel/`) s pravim Paddleom nije isproban (Krešimir 29. 12.: ostaje tako)
- [x] F3 Brisanje računa: gost, igrač, platitelj – K. 28. 12.: igrač (proba5) i član obitelji (proba8) obrisani, u bazi ništa ne ostaje (154 stupca); platitelj (proba7) ne može dok je plaćeno; dvostruka točka iza datuma ispravljena (`ersetzen` u igri i Workeru, čeka objavu); gost obrisan bez ostatka
- [ ] F4 Prijava: kod, Google, Apple; iPhone i Android – K
- [ ] F5 Dueli i lige s pravim ljudima – K s testerima (Krešimir 28. 12.: nema posebnog kruga testera; umjesto toga završni pregled ChatGPT + Claude, Sprint 109-08)

## G. Otvaranje
- [x] G1 Ukloniti testne igrače i testne oglase; `Kod-otvaranja/105_01_prototip_maknuti.sql` – C priprema, K odobrava; postojeća baza ostaje pod istim nazivom `wieweit-dev`, nova se ne kupuje (Krešimir 28. 12., Sprint 109-06) **Izvedeno 29. 12. 2026.:** 5 probnih računa, 54 gosta, 17 vožnji, 11 duela i 3 lige obrisani, oznaka „prototip“ maknuta (`Done/105_00…01`). Ostaje proba7 (obrisati nakon Paddleova povrata).
- [x] G1b Pravne stranice: datum = dan otvaranja, još uvijek verzija 1, probni zapisi o uvjetima brišu se: `Kod-otvaranja/105_02_pravne_stranice_datum.sql` – C izvodi, K odobrava **Izvedeno 29. 12. 2026.:** vrijedi od 29. 12. 2026., 32 probna zapisa obrisana.
- [x] G2 Uključeno zatvaranje GB i BR 27. 12. 2026. (SQL, na zahtjev Krešimira) Greška 28. 12.: UK se još mogao izabrati u popisu zemalja – popravljeno i objavljeno 28. 12. (Sprint 109-01)
- [x] G3 Uključiti tražilice – C priprema; stranice zemalja objavljene 28. 12.; mapa stranica potpuna, 1200 adresa (Sprint 109); prekidač je samo `INDEXIEREN` u `worker/wrangler.jsonc` i vrijedi samo za wieweit.com, 109-04 ([Sprint 109](Sprint-109/109_Sprint_Izgled_na_internetu.md)) **29. 12.: `INDEXIEREN` je u kodu „1“, objavljeno i provjereno uživo: 67 stranica zemalja `index, follow`, mapa 1283 adrese, test.wieweit.com skriven.** Isti dan ispravljeno: pokrenuta igra dodavala je drugu oznaku „noindex“ iz builda (Google odbio zahtjev); objavljeno i provjereno i u pokrenutoj stranici. Google Search Console (domena, mapa, zahtjevi za najveće zemlje) i Bing prijavljeni 29. 12. (Krešimir).
- [x] G3b Ugasiti Testmodus: isprazniti popis testera (admin, Regeln › Test) i `npx supabase secrets set WIEWEIT_TESTMODUS=0 --remote=fjbgvvpywfjjprdkdnxv`; secret ne brisati (Sprint 109-07) – K **29. 12.: popis prazan, secret je 0 (provjereno).**
- [x] G4 Objava – K **IGRA OTVORENA 29. 12. 2026.** (igra, Worker, admin)

## H. Nakon otvaranja
- [ ] H1 Ujedinjeno Kraljevstvo: predstavnik za zaštitu podataka (čl. 27 UK GDPR), zatim otvoriti
- [ ] H2 Brazil (Kresimir 24. 12.: za početak bez njega): prepreka je pravni zastupnik u Brazilu (ECA Digital čl. 40, bez praga korisnika); stroga provjera dobi (čl. 9) vrijedi samo za sadržaj neprimjeren mlađima od 18. Prije otvaranja pročitati uredbe 12.622 i 12.880 (čl. 39: obveze prema veličini pružatelja) i čl. 21 (kontakt među igračima); Paddle ima Pix i za pretplate
- [ ] H3 Podsjetnik prije produljenja za mjesečne pretplate dulje od 12 mjeseci (Kalifornija) – najkasnije 12 mjeseci nakon prve prodaje
- [ ] H4 Australija: nova pravila za pretplate od 1. 7. 2027.
- [ ] H5 Obnova Appleove tajne svakih 6 mjeseci (prva do 8. 6. 2027.); Apple Developer članarina 28. 11. 2027.
- [ ] H6 Krajem 2029.: rok čuvanja podataka o plaćanju (prvi zapisi dolaze na red za brisanje 1. 1. 2030.)
