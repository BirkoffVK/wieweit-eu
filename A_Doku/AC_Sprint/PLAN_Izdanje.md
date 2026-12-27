# Plan izdanja – WieWeit? na wieweit.com

Sastavljeno 24. 12. 2026. Roka nema; igra se otvara kad su sve točke A–G označene. Oznake: `[x]` gotovo · `[~]` u tijeku · `[ ]` otvoreno.
Tko: **K** = Kresimir · **C** = Claude (ova sesija) · **VS** = sesija u VS Codeu.

## A. Pravne stranice
- [x] A1 Tekstovi en / de / hr konačni (Gemini, ChatGPT, odluke bez odvjetnika) – `A_Doku/AA_Strategija/Pravne-stranice/`
- [x] A2 Prijevod na 36 jezika igre, s neovisnom provjerom svakog jezika (zasebna sesija, 24. 12.: 36 mapa × 5 datoteka, struktura 0 razlika, 738 nalaza provjere, 735 uneseno; dvojbena mjesta, varijante i primjedbe na en / de / hr u `Pravne-stranice/PRIJEVODI_izvjestaj.md`) – C
- [x] A3 Nacrti svih 39 jezika u bazu (`tools/recht/nacrti.mjs`, dodati 36 mapa u `JEZICI`); tekstovi su spremni od 24. 12. – VS
- [x] A4 Pregled u adminu i objava stranica – K (objavljeno 25. 12., provjereno na webu)
- [~] A5 Ugovori o obradi podataka sklopljeni i spremljeni: Supabase, Cloudflare, Scaleway, Zoho – K (26. 12.: Scaleway, Cloudflare i Supabase spremljeni u `A_Doku/AA_Strategija/Ugovori-obrada/`, vrijede prihvaćanjem uvjeta, bez potpisa; Zoho: zahtjev predan, čeka odobrenje i potpis kroz Zoho Sign na kontakt@wieweit.com, zatim provjeriti je li obuhvaćena organizacija Zoho Maila)
- [x] A6 Rok čuvanja podataka o plaćanju: riješeno (Krešimir 25. 12.: čuva sve dokumente; pitanje se vraća tek krajem 2029., vidi H6)
- [x] A7 Ime je Krešimir Gotovac; u Impressumu, uvjetima i zaštiti podataka ispravljeno 25. 12. (39 jezika)
- [x] A8 Zaštita podataka, redak Supabase: ugovorna strana je Supabase Pte. Ltd. (Singapur), pa „društvo sa sjedištem u Singapuru“ umjesto „matično društvo iz SAD-a“; 26. 12. ispravljeno u datotekama svih 39 jezika (struktura 0 razlika) i u bazi u verziji 1 (`Done/20261226100000_recht_supabase_singapur.sql`, 39 tekstova, provjereno na test.wieweit.com/privacy/) – C

## B. Igra radi ono što piše (Sprint 105)
- [x] B1 105-01 stranice i 105-02 pretplata i povrat: kod gotov, SQL izveden; čeka objavu
- [x] B2 105-09 ispravak povrata i brisanje računa platitelja: SQL izveden 24. 12., kod čeka objavu (zajedno s 105-02) – VS
- [~] B3 105-10 otkaz i odustanak bez prijave (`/cancel/`, `/withdraw/`): SQL u bazi, Worker i funkcije objavljeni 24. 12., proba s pravom e-poštom otvorena; Paddleov ključ treba `customer.read` i `subscription.read` – VS, K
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
- [x] D4 Paddle Live – **radi (Krešimir 26. 12.)**; ranije istog dana: račun i domena test.wieweit.com odobreni, podaci za isplatu predani, proizvodi Solo i Family s 4 cijene stvoreni (`tools/paddle/cijene.mjs`; Solo `pri_01mas0vsr5jnxm9p8hz1yv8yyc` / `pri_01mas0vswtz8ebt129j8n8h28t`, Family `pri_01mas0vt1acwaqqr091mb6q67e` / `pri_01mas0vt62v1dsftw9abmcn10f`, mjesečno / godišnje). Ostaje: Family cijene u bazu, wieweit.com prijaviti, ključ (`customer.read`, `subscription.read`, `subscription.write`, `transaction.read`), webhook (svi `subscription.*`, `transaction.completed`, `adjustment.created`, `adjustment.updated`; iz Sandboxa se ne prenosi); provjera domene traži objavljene pravne stranice na wieweit.com – K uz C
- [ ] D5 Odluka o paketu karata (jednokratna kupnja): ostaje isključen ili se dopunjuju uvjeti i povrat – K

## E. Domena i tehnika
- [ ] E1 wieweit.com vodi na igru (sada radi samo test.wieweit.com) – K uz C
- [~] E2 Objava koda: igra s gumbom za Apple objavljena 24. 12.; K potvrđuje što je od Sprintova 100–102 (zatim 102-02 SQL – C), 104 i 105 otišlo i što još čeka – K
- [ ] E3 Zaštita od robota pri anonimnoj prijavi; veće ograničenje slanja e-pošte; proba povrata sigurnosne kopije – C i K
- [ ] E4 Sva pitanja i igre slažu se ponovno (Kresimir 25. 12.), uključujući lige ed_04 kroz čarobnjake – K

## F. Završni test
- [ ] F1 Kupnja Solo i Family, poziv u Family, otkaz, povrat u 14 dana – K s testerima
- [ ] F2 Otkaz i odustanak bez prijave: ekran, e-pošta, admin – K
- [ ] F3 Brisanje računa: gost, igrač, platitelj – K
- [ ] F4 Prijava: kod, Google, Apple; iPhone i Android – K
- [ ] F5 Dueli i lige s pravim ljudima – K s testerima

## G. Otvaranje
- [ ] G1 Ukloniti testne igrače i testne oglase; `Kod-otvaranja/105_01_prototip_maknuti.sql` – C priprema, K odobrava
- [ ] G1b Pravne stranice: datum = dan otvaranja, još uvijek verzija 1, probni zapisi o uvjetima brišu se: `Kod-otvaranja/105_02_pravne_stranice_datum.sql` – C izvodi, K odobrava
- [ ] G2 Uključiti zatvaranje GB i BR – K u adminu
- [ ] G3 Uključiti tražilice (isključene na dva mjesta) – C priprema
- [ ] G4 Objava – K

## H. Nakon otvaranja
- [ ] H1 Ujedinjeno Kraljevstvo: predstavnik za zaštitu podataka (čl. 27 UK GDPR), zatim otvoriti
- [ ] H2 Brazil (Kresimir 24. 12.: za početak bez njega): prepreka je pravni zastupnik u Brazilu (ECA Digital čl. 40, bez praga korisnika); stroga provjera dobi (čl. 9) vrijedi samo za sadržaj neprimjeren mlađima od 18. Prije otvaranja pročitati uredbe 12.622 i 12.880 (čl. 39: obveze prema veličini pružatelja) i čl. 21 (kontakt među igračima); Paddle ima Pix i za pretplate
- [ ] H3 Podsjetnik prije produljenja za mjesečne pretplate dulje od 12 mjeseci (Kalifornija) – najkasnije 12 mjeseci nakon prve prodaje
- [ ] H4 Australija: nova pravila za pretplate od 1. 7. 2027.
- [ ] H5 Obnova Appleove tajne svakih 6 mjeseci (prva do 8. 6. 2027.); Apple Developer članarina 28. 11. 2027.
- [ ] H6 Krajem 2029.: rok čuvanja podataka o plaćanju (prvi zapisi dolaze na red za brisanje 1. 1. 2030.)
