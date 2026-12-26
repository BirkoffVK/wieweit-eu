# Sprint 105 – igra radi ono što piše u pravnim dokumentima

Stanje (24. 12. 2026): **podsprintovi i D1–D4 odobreni**. Kod za **105-01 je gotov**, SQL je izveden 24. 12. (u `migrations/Done/`), čeka objavu koda i pregled Kresimira. Paddle još nije mijenjan.
Tablica u odjeljku 1 je stanje prije izmjena; ponovno se prolazi u 105-08.

## 0. Odobreno (Kresimir 24. 12. 2026) uz dopune
1. **D3:** otkaz odmah samo kod odobrenog **punog** povrata za tekuće razdoblje. Djelomičan povrat ne gasi pristup i ne otkazuje. Isti događaj dvaput ne radi ništa dvaput. Isprobati u Sandboxu.
2. **D2:** e-pošta samo platiteljima i samo za promjenu cijene. Slanje pokreće Kresimir iz admina, nikad automatski.
3. **105-02:** povrat neiskorištenog dijela samo izračunati i pokazati u adminu; novac vraća Kresimir u Paddleu.
4. **105-03:** dodati prijenos Skretnice i favorita kad se gost prijavi na postojeći račun.
5. **105-04:** uz riječi spojiti i položaj vlaka, pečate, dane i broj vožnji – ništa se ne gubi ni ne zbraja dvaput.
6. **105-05:** brisanje isključeno dok Kresimir ne vidi popis i ne odobri.
7. Tekstovi su ispravljeni (D1, D4, P3–P5 riješeni). P1 i P2 ostaju za Paddle i odvjetnika.

Nakon svakog podsprinta: stati i javiti. SQL tek nakon odobrenja; bez objave i pusha.

### 105-01 – napravljeno
- SQL (redom): `20261224200000_sprint105_01_recht_texte.sql` (tablice i funkcije), `20261224200100_recht_nacrti.sql` (15 tekstova kao nacrti, ništa objavljeno), `20261224200200_sprint105_01_texte.sql` (podnožje i admin, svi jezici). Tek kod otvaranja igre: `Kod-otvaranja/105_01_prototip_maknuti.sql`.
- Worker `src/recht.ts`; zajednički prikaz `web/lib/rechtText.ts`; admin **Rad › Pravne stranice** (`Recht.tsx`). Stare Next stranice su u `_arhiva/kod_2026-12-24/`.
- Novi tekst nakon Geminija i ChatGPT-a: u adminu, ili `node tools/recht/nacrti.mjs <oznaka vremena>` iz `B_App` (puni nacrt, objavljeno ne dira).
- Isprobano lokalno: SQL u bazi u memoriji (dvaput, prava, zabrane, buduća verzija), stranice u lokalnom Workeru (en, de, hr, it; 375 px i računalo), cijene iz Paddle Sandboxa. Nije isprobano: ekran u adminu (traži prijavu) i podnožje u samoj igri.

### Konačni tekstovi (24. 12.) – razlike i podsprintovi, ODOBRENO 24. 12.
Nalog: [105_PROMPT_2_Konacni_tekstovi.md](105_PROMPT_2_Konacni_tekstovi.md). Prijevodi na 36 jezika gotovi su 24. 12. (`Pravne-stranice/PRIJEVODI_izvjestaj.md`). 105-02 objaviti tek zajedno s 105-09.

**105-02 više ne odgovara tekstu**
| Tvrdnja | Novi tekst | Igra sada |
|---|---|---|
| 29 | blokada 8+ dana: povrat za **dane blokade**; trajna: ostatak razdoblja | i za blokadu od 30 dana računa cijeli ostatak i kaže adminu da otkaže pretplatu |
| 30–32 | platitelj ne može brisati dok plaćeno razdoblje traje; ranije e-poštom, uz povrat | otkazanu pretplatu pusti izbrisati odmah, uz poruku „ostatak se ne vraća“ (39 jezika) |
| 48 | odustanak na našoj stranici, bez prijave | gumb vodi na paddle.net |
| 26 | otkaz i bez prijave, na dnu svake stranice; godišnja nakon produljenja uz mjesec dana | samo u igri uz prijavu i u Paddleu |
| 42–43 | izjave i zapisi o povratu: 3 godine nakon kraja godine | nove tablice `paddle_zahlungen`, `paddle_anpassungen` uključiti u 105-05 |

**Ostale promjene:** 13/46 račun od 16 godina, potvrda i za Family poziv, sprema se vrijeme · 19–20 obavijest i gostu (tiho ograničenje gost sada ne vidi) · 28 cijena uz pristanak, bez koda · 33 uvjeti: nepovoljna promjena samo uz pristanak · novo: GB i BR zatvoreni, Québec francuski prvi.
**I dalje odgovara:** pun povrat gasi odmah (Family svima), djelomičan ne; trajna blokada i brisanje od admina = ostatak; član Familyja briše odmah.

**Prijedlog redoslijeda:** 105-09 ispravak 105-02 i brisanje računa → 105-10 otkaz i odustanak bez prijave → 105-11 povrati u adminu (godišnja uz mjesec dana, starost uplate) → 105-03 → 105-04 → 105-05 → 105-06 (izmijenjen) → 105-07 (i gost) → 105-12 zemlje (GB, BR, Québec) → 105-08.

**Odluke:** D5 automatski samo redovni otkaz na kraj plaćenog razdoblja, kad e-pošta odgovara točno jednoj pretplati · D6 godišnja uz mjesec dana: Paddle odmah bez produljenja, igra gasi pristup na dan prestanka · D7 GB i BR: zatvara se stranica igre, ne API · D8 otpada: u bazi su samo testni računi, potvrda 16+ samo za nove.

### 105-09 – SQL izveden 24. 12. (u Done/), kod čeka objavu zajedno s 105-02
- SQL (redom): `20261224220000_sprint105_09_erstattung.sql`, `20261224220100_sprint105_09_texte.sql`. Edge funkcija `fahrt` izmijenjena (brisanje računa).
- Blokada na određeno dulja od 7 dana: povrat za dane blokade, pretplata teče dalje. Skraćena ili ukinuta: stvarni dani; do 7 dana ukupno stavka se zatvara s 0. Trajna i brisanje: ostatak razdoblja; dani koji su već vraćeni ne računaju se opet. Zaokruženo u korist igrača.
- Brisanje računa: dok je pretplata plaćena, gumb pokazuje datum, „Abo kündigen“ i kontakt@wieweit.com; poslužitelj odbija i mimo sučelja. Član Familyja i igrač bez pretplate brišu odmah.
- Odustanak vodi na paddle.net dok ne bude 105-10.

### STANJE 24. 12. 2026. (pauza) – ovdje nastaviti
1. Osnivanje lige popravljeno: `Done/20261224250000_liga_gruenden_basis.sql` izveden 24. 12. (od 77-06a nitko nije mogao osnovati ligu; osnova = nacionalna igra osnivača).
2. Objavljeno 24. 12. (Kresimir): `vertrag`, `paddle`, `fahrt`, Worker i admin.
3. **Kresimir isprobava:** otkaz na test.wieweit.com/cancel/ (stiže li e-pošta); Paddle Sandbox: dozvole ključa `customer.read`, `subscription.read`, `subscription.write`, `transaction.read`; obavijesti `adjustment.created`, `adjustment.updated`, `transaction.completed`; probna kupnja, javiti prije povrata.
4. **Sljedeći kod:** 105-08 u tijeku (vidi odjeljak 105-08); sve ostalo u bazi i objavljeno 25. 12.
5. Ništa od Sprinta 105 nije commitano.
6. **Proba u Sandboxu 24. 12.:** odustanak obrascem (izjava, e-pošta) ✅; pun povrat → pristup i pretplata odmah prestaju ✅; ponovna kupnja nakon povrata ✅; djelomičan povrat (1,00 €) → pretplata teče dalje ✅. Još: `/cancel/` uživo.
7. Pouke: Paddle i pun povrat javlja kao `partial`, zato `Done/20261224260000_sprint105_02_voller_betrag.sql` gleda zbroj odobrenih povrata; povrat najprije čeka odobrenje (Sandbox nekoliko minuta); bez dozvole `transaction.read` funkcija `paddle` vraća 500, nakon ispravka treba ručni Replay.
8. **Kod, čeka objavu igre:** igra sama primijeti promjenu pretplate (`useAboWache` u `Spiel.tsx`; Kresimir: bez stalnih upita → samo 30 min nakon otvaranja stranice pretplate ili Paddleova portala, prestaje čim se nešto promijeni; `ABO_EVENT` osvježi Abo, karticu, Family, Učenje, statistiku, karte i ligu). Kartica pokazuje do kada je plaćeno, bez 3 dana rezerve. Provjereno samo `tsc`; uživo nakon objave.
9. Riješena izjava u adminu više ne piše „Obavi ručno u Paddleu“ (`Vertraege.tsx`, čeka objavu admina).

### 105-08 – završna provjera 25. 12. (igra objavljena)
Provjereno prema konačnim tekstovima: kod, baza (samo čitanje) i javne stranice. Tablica u odjeljku 1 je stanje PRIJE sprinta.

**U redu:** 195 tekstova u bazi = datoteke u `Pravne-stranice` (0 razlika) · naziv „Račun i pretplata“ u uvjetima = natpis u igri na svih 39 jezika · 300 + 60 karata, proba 7 dana jednom, lige 3 / 10 i 20 / 50, prve 3 stanice, Family najviše 4 · Google, Apple i kod uključeni · odgovori vožnje stariji od 15 dana: 0 · noćni poslovi bez greške 2 dana · brisanje računa ne ostavlja podatke igrača, dnevnik bez imena · platitelj ne može obrisati račun dok plaćeno traje · dva kolačića, bez vanjskih adresa osim Paddlea (i Cloudflare Analytics, isključen) · poveznice otkaza i odustanka u podnožju, obrasci rade bez prijave · pun povrat gasi, djelomičan ne (Sandbox 24. 12.).

**Još ne vrijedi – čeka uključivanje (Kresimir):**
1. Pravne stranice: objavljene 25. 12. (Kresimir), svih pet provjereno na webu na 6 jezika.
2. Rokovi brisanja isključeni (gost, ograničenja, plaćanja). Prvi dospijevaju u prosincu 2027. Posao u noći još nijednom nije radio (prvi put 26. 12.).
3. GB i BR nisu upisani (namjerno, G2).
4. Vremenska zona iz IP adrese: 0 od 39 profila je ima – vidi ispod.

**Bez koda, svjesno:** pristanak na višu cijenu (točka 6) – cijena postojećih pretplata se ne mijenja; prvo poskupljenje traži taj ekran.
**Ručno:** odgovor na prigovor u 14 dana, brisanje na zahtjev u 30 dana, povrat novca u Paddleu.

**Nije isprobano uživo:** kvačica 16+, poruka o nadimku, zatvorena zemlja, `/cancel/` do kraja, preuzimanje podataka, brisanje računa, Učenje na drugom uređaju.

### 105-12 – SQL izveden 25. 12. (u `Done/`), igra, Worker i admin čekaju objavu
- SQL (redom): `20261225130000_sprint105_12_laender.sql`, `20261225130100_sprint105_12_texte.sql` (2 teksta × 39 jezika, 5 admin tekstova).
- **Zatvorene zemlje:** admin › Regeln › „Zatvorene zemlje“ (`laender_gesperrt`, npr. GB,BR). Zadano prazno; uključuje Kresimir (PLAN_Izdanje G2). Worker umjesto igre daje kratku stranicu (451); pravne stranice, `/cancel/` i `/withdraw/` ostaju. API se ne zatvara (D7). Zemlja je po IP adresi, pa vrijedi i za igrača na putu u toj zemlji.
- **Québec:** pravne stranice uvijek najprije na francuskom, drugi jezik tek izborom na samoj stranici; početna vodi u francusku igru ako posjetitelj još nema zapamćenu.
- **16+ u `Konto.tsx`:** ugrađeno (Kresimir 25. 12.); bez kvačice nema Googlea, Applea ni koda.
- Usput: oznake cijena Familyja (`pri_…`) bile su tipa „broj“, admin ih ne bi dao spremiti → tekst.
- Provjereno: SQL lokalno 16/16, Worker s lažnim zemljama 49/49, `tsc` za sve tri aplikacije, izgled na statičnoj probi. Uživo ne.

### 105-07 – SQL izveden 25. 12. (u `Done/`), igra čeka objavu
- SQL (redom): `20261225120000_sprint105_07_massnahmen.sql`, `20261225120100_sprint105_07_texte.sql` (2 teksta × 39 jezika, 3 admin teksta). Nova igra ograničenje čita preko `meine_massnahmen()`.
- Uklonjen nadimak ili preimenovana liga (organizatoru): prozor u igri – što, razlog, prigovor; ostaje do OK. Tablica `massnahmen`; prelazi s gosta na račun, ulazi u izvoz podataka, briše se nakon 12 mjeseci (rok ograničenja iz 105-05, i dalje isključen).
- Tiho ograničenje sada vidi i gost (`meine_sperre`). Bilješka admina nikad ne ide igraču.
- Provjereno: SQL na lokalnoj bazi (19/19), `tsc`, izgled prozora na statičnoj probi. Uživo ne.

### 105-06 – SQL izveden 25. 12. (u `Done/`), igra, Worker i admin čekaju objavu
- SQL: `20261225110000_sprint105_06_bestaetigung.sql`, `20261225110100_sprint105_06_texte.sql` (39 jezika).
- Tablica `recht_bestaetigung` (i za goste): prikazani uvjeti (verzija, jezik, vrijeme), pristanak ili odbijanje, potvrda 16+ za račun i za Family. U izvozu podataka, prelazi na račun, briše se s profilom.
- Igra: `web/components/Bedingungen.tsx`: `BedingungenSatz` (prvi ekran), `BedingungenHinweis` (nova verzija uvjeta; baza se pita najviše jednom dnevno), `Ab16`. Dok uvjeti nisu objavljeni, ništa se ne prikazuje kao obavijest niti zapisuje.
- Nova verzija uvjeta: baza traži najmanje 30 dana najave (prva smije odmah). Kvačica „nepovoljna promjena“ traži pristanak; admin vidi koliko je vidjelo, pristalo i odbilo. Što nakon odbijanja (pretplata do kraja razdoblja) rješava Kresimir ručno.
- Worker: `/terms/?verzija=N` pokazuje najavljenu ili raniju verziju (bez indeksiranja).
- Family: `familie_beitreten(kod, ab16)`; stara igra bez kvačice više ne može pristupiti obitelji dok se nova ne objavi.
- **Otvoreno:** ugradnja u `Konto.tsx` (druga sesija): `<Ab16 an={ab16} setzen={setAb16} gast />` iznad gumba Google, Apple i „Pošalji kod“; gumbi isključeni dok nije označeno; prije slanja koda i prije `oauthStarten` pričekati `ab16Merken()` iz `lib/server.ts`.
- Cijena: bez koda, dok se cijene postojećih pretplata ne mijenjaju.
- Lokalno: 36 provjera na strukturi prave baze (jedna pala samo jer lokalna kopija nema prava; u pravoj bazi prava provjerena). Nije: ekrani uživo.

### 105-05 – SQL izveden 25. 12. (u `Done/`), admin čeka objavu; BRISANJE ISKLJUČENO
- SQL: `20261225100000_sprint105_05_loeschfristen.sql`, `20261225100100_sprint105_05_texte.sql`. Tablica `loesch_fristen` (gost 12 mj., ograničenje 12 mj., plaćanja 3 god. nakon kraja godine), svaki rok ima svoj prekidač, sva tri isključena.
- Admin **Rad › Sustav › Rokovi brisanja** (`Loeschfristen.tsx`): popis (koliko, čije, kada dolazi sljedeće), rok, prekidač. Uključiti se može tek nakon otvorenog popisa; upozori ako je rok dulji od onoga u pravilima privatnosti.
- Noćni posao `wieweit-loeschfristen` (1–4 h UTC, svakih 10 min): `loeschfristen_lauf()`, 50 gostiju po obroku. Gost se prije brisanja provjerava još jednom. Otvoreni povrati i izjave se ne diraju. Kraj pretplate: `abo_ende()`, i kad je račun već obrisan.
- Gost „bez korištenja“: najnovije od prijave, sesije, vožnje, duela, dana igranja i Učenja.
- Stanje 25. 12.: 34 gosta, 0 dospjelih (prvi najranije u prosincu 2027.); 0 ograničenja; prva plaćanja 1. 1. 2030.
- Lokalno: 35 provjera na strukturi prave baze. Nije: ekran u adminu uživo, noćno brisanje u pravoj bazi.

### 105-04 – SQL izveden 24. 12. (u `Done/`), igra čeka objavu
- SQL: `20261224280000_sprint105_04_lernen.sql` – tablica `lern_fortschritt` (igrač + jezik, bez izravnog pristupa), `lern_sync`, `lern_merge` (zove ga `ligen_merge`), Učenje u izvozu podataka. Prvo SQL, pa objava igre.
- Igra: `web/lib/lernSync.ts`, `Lernen.tsx`. Radi i bez veze; usklađuje se pri otvaranju Učenja, promjeni jezika, nakon vožnje i kad se veza vrati. Nakon vožnje jedan upis, samo promijenjene riječi.
- Spajanje: riječ i broj – više odgovora; pečat i vlak – veći; dani i broj vožnji – svaki uređaj ima svoj zbroj, pa se ništa ne broji dvaput.
- Napredak pamti čiji je: drugi igrač na istom uređaju ga ne vidi; neposlano se čuva za vlasnika. Postojeći napredak preuzima prvi igrač koji nakon objave otvori Učenje.
- Lokalno: 28 provjera (dva uređaja, bez veze, izgubljen odgovor, zajednički uređaj, gost → račun). Nije: prava baza, ekran.

### 105-03 – SQL izveden 24. 12. (u `Done/`), igra i admin čekaju objavu
- SQL: `20261224270000_sprint105_03_daten.sql` (ne briše postojeće podatke; u bazi nema siročadi).
- **Izvoz:** nova `spieler_daten(igrač)` slaže 40 cjelina; istu koriste preuzimanje u igri (`daten_export`) i izvoz u adminu. Novo: dueli s odgovorima, Skretnica, grupni dueli, karte, predloženi odgovori, favoriti, Family, uplate i povrati, izjave o otkazu (potvrđena e-pošta), podaci o korištenju, prijave i sesije, ograničenje. Igra dodaje ono što je samo na uređaju (Učenje, postavke). Interna bilješka uz ograničenje samo u izvozu admina.
- **Brisanje:** Skretnica vezana na profil (kaskadno); okidač `profil_vor_loeschen` za svaki put brisanja čisti dnevnik, bilješke o greškama i pokušaje pozivnica, a duele u tijeku odmah završava kao istekle, pa suparnik dobiva kartu natrag. Ostaju samo uplate, povrati i izjave (rok 3 godine, 105-05).
- **Prijava gosta na postojeći račun:** Skretnica (igra, odgovori, rang) i favoriti prelaze na račun; ponovljeno spajanje ništa ne udvostruči.
- **Family:** član bez nadimka je „Gast“ s brojem.
- Lokalno: SQL dvaput, 24 provjere na strukturi prave baze; nakon brisanja ID igrača nije ostao ni u jednoj tablici. `tsc` čist. Nije: prava baza, ekrani.

### 105-11 – SQL u bazi i kod objavljen 24. 12.
- SQL (redom): `20261224240000_sprint105_11_frist.sql`, `20261224240100_sprint105_11_texte.sql`. Edge funkcija `vertrag` izmijenjena (dan prestanka uzima iz baze; srpski datum latinicom).
- Godišnja nakon produljenja: pristup, i Familyju, prestaje mjesec dana nakon izjave; odmah nastaje stavka povrata za vrijeme nakon toga. Druga izjava ne pomiče dan. Poništen otkaz u Paddleu vraća pristup i zatvara stavku. Potvrdom povrata riješena je i izjava.
- Izjava koja nije prošla sama (više pretplata, Paddle nije odgovorio): gumb „Monatsfrist anwenden“ uz izjavu; radi tek kad je Paddle javio otkaz na kraj razdoblja.
- Blokada i otkaz zajedno su dvije stavke; trajna blokada i brisanje računa obuhvaćaju obje.
- Uz stavku i pri brisanju računa: datum uplate, način plaćanja, koliko je dana povrat još moguć preko Paddlea (kartica 120, PayPal 179), poslije „doznaka“. Način plaćanja se bilježi od ovog SQL-a nadalje.
- Lokalno: 40 novih provjera, i ponovno 77 (105-02/09) i 86 (105-10). Nije: Sandbox, ekrani admina.

### Nacrti na 39 jezika (A3) – U BAZI 24. 12.
- `tools/recht/nacrti.mjs` sam uzima sve mape `xx-XX`; složen `20261224230200_recht_nacrti.sql` (195 tekstova, 5 stranica × 39 jezika). Puni samo nacrt verzije 1; ništa ne objavljuje. Nacrti u bazi nisu mijenjani u adminu, pa se ništa ne gubi.
- Lokalno: SQL dvaput bez greške, tekst jednak datotekama, prikaz svih 195 iste strukture kao engleski, bez vidljivih oznaka `[[…]]`.
- Izbor jezika na pravnoj stranici je sada padajući (39 jezika; `worker/src/recht.ts`, `stil.ts`); datum u latinskom ide engleski umjesto po jeziku sustava. Izgled izbornika nije gledan.

### 105-10 – SQL u bazi 24. 12., Worker i funkcije objavljeni
- Funkcije `vertrag`, `paddle`, `fahrt` i Worker objavljeni su 24. 12. oko 14:05 (Kresimir).
- Na dnu svake stranice „Verträge hier kündigen“ (`/cancel/`) i „Vertrag widerrufen“ (`/withdraw/`). Obrasci su bez prijave i rade bez JavaScripta (`worker/src/vertrag.ts`). „Konto & Abo“ u prvih 14 dana vodi na `/withdraw/`.
- Edge funkcija `vertrag`: izjava prvo u bazu (`vertrag_erklaerungen`), zatim pretplata, potvrda e-poštom i dojava na kontakt@ bez osobnih podataka.
- Sam se provodi samo redovni otkaz uz točno jednu pretplatu (D5), na kraj plaćenog razdoblja. Traži se po e-pošti u Paddleu i po e-pošti računa u igri. Sve ostalo je otvoren zadatak: Danas i Rad › Sustav.
- Godišnja nakon produljenja: produljenje se isključi odmah, vlasnik dobiva dan mjesec dana nakon izjave, zadatak ostaje otvoren za povrat. Gašenje pristupa na taj dan i izračun povrata: 105-11.
- Dan prestanka piše u e-pošti, a ne na ekranu: na ekranu bi svatko mogao provjeriti ima li neka adresa pretplatu.
- Zaštita: 6 slanja u minuti po IP-u (broji Cloudflare, ne sprema se), 5 izjava dnevno po e-pošti, 60 potvrda na sat; tekst upisan u obrazac u e-pošti ne može postati poveznica.
- Paddleov ključ treba i `customer.read` i `subscription.read`. Bez njih izjave ostaju za ručnu obradu.
- Provjereno lokalno (lažna baza, Paddle i e-pošta): 86 provjera, obrazac i potvrda na 375 px. Nije: Sandbox, prava e-pošta, ekran admina.
- Tekst zaštite podataka (točka 3) je dopunjen (razlog, jezik, vremenska zona).
- Usput: tajna `WIEWEIT_ZONE_GEHEIM` u Workeru vjerojatno nije postavljena, jer nijedan profil nema zonu upisanu iz Workera (vidi 37-05).
- Isprobano: 77 provjera u bazi u memoriji, izgled poruke u četiri stanja (375 px, lažna baza). Nije isprobano: `fahrt` uživo, ekrani admina.

### 105-02 – napravljeno, SQL izveden 24. 12. (u `Done/`), čeka objavu
- SQL (redom): `20261224210000_sprint105_02_erstattung.sql` (povrat, izračun, blokada), `20261224210100_sprint105_02_texte.sql` (tekstovi). Edge funkcija `paddle` izmijenjena.
- Pun povrat za tekuće razdoblje: pristup prestaje odmah (Family svima), pretplata se u Paddleu otkazuje odmah; ne uspije li otkaz, pokušava se opet kad Paddle ponovi obavijest. Djelomičan povrat, povrat starog razdoblja, Chargeback i neodobren zahtjev samo se zabilježe. Isti povrat se primjenjuje jednom, i kad stigne kao drugi događaj.
- Neiskorišteni dio: tvrda blokada dulja od 7 dana (i produžena) ili brisanje od strane admina → stavka u Sustav › Povrati novca, iz stvarno naplaćenog iznosa i valute; nepoznata naplata → prazno, ne 0. Novac i otkaz pretplate kod blokade radi Kresimir u Paddleu.
- Igrač sam obriše račun → nema stavke povrata (uvjeti, odjeljak 7); prije brisanja to piše.
- Igra: što pretplata daje (brojevi iz postavki), 14 dana, „Vertrag widerrufen“ (paddle.net) prvih 14 dana, poveznice na uvjete, povrat i cijene uz svaku kupnju i uz pretplatu.
- Isprobano lokalno: 63 provjere (baza u memoriji + prava Edge funkcija s lažnim Paddleom), izgled na 375 px u četiri stanja. Nije isprobano: Paddle Sandbox (tek nakon SQL-a i objave funkcije), ekrani admina (traže prijavu).
- Pouka: probna stranica s `next dev` zove pravu bazu. Uvijek pokrenuti s `NEXT_PUBLIC_SUPABASE_URL` na lokalni lažni poslužitelj. Zbog toga su 24. 12. u 9:55 UTC nastala 4 prazna gostinjska računa (Kresimir 24. 12.: ostaju).

Nalog: [105_PROMPT_Pravne_stranice_u_igru.md](105_PROMPT_Pravne_stranice_u_igru.md). Tekstovi: `A_Doku/AA_Strategija/Pravne-stranice/en/`.

Provjera je rađena čitanjem koda i stvarnih definicija funkcija, prava i poslova u bazi (samo čitanje). Ništa nije isprobano klikanjem u igri.
Oznake: **DA** = radi · **DIO** = djelomično · **NE** = ne radi · **RUČNO** = obećanje koje ispunjava čovjek, ne kod · **ČEKA** = na drugome.

## 1. Tablica tvrdnji

### Stranice i Impressum
| # | Tvrdnja | Gdje je | Stanje |
|---|---|---|---|
| 1 | pet stranica s pravim tekstom | `web/components/Rechtliches.tsx`: samo `/impressum/` i `/datenschutz/`, „Lorem ipsum“ | NE |
| 2 | poveznice `/terms/`, `/refunds/`, `/privacy/` (i `/pricing/`) | ne postoje; Worker vraća 404 | NE |
| 3 | cijene u cjeniku za zemlju igrača, „+ tax“ u SAD-u i Kanadi | `usePreise.ts` i `lib/abo.ts` to rade u igri; stranice cjenika nema | DIO |
| 4 | izvori karte i mjesta; autor i licenca uz sliku kolodvora | podnožje; `worker/src/bahnhof.ts` | DA |
| 5 | prijava neprimjerenog sadržaja na kontakt@wieweit.com | adresa je u poruci o blokadi; Impressuma s adresom još nema | DIO |

### Uvjeti korištenja
| # | Tvrdnja (točka) | Gdje je | Stanje |
|---|---|---|---|
| 6 | početkom igre ili prijavom igrač prihvaća uvjete (1) | uvjeti se nigdje ne pokazuju prije igre (`Willkommen.tsx`, `Konto.tsx`) | NE |
| 7 | dnevne vožnje, dueli, lige, Učenje; osnovna igra besplatna (2) | igra; `recht('spiel')` uvijek dopušta | DA |
| 8 | igranje kao gost, prijava kodom e-poštom ili Googleom (3) | `lib/server.ts` | DA |
| 9 | prijava Appleom (3) | druga sesija | ČEKA |
| 10 | s računom se napredak čuva na svim uređajima (3) | vožnje, dueli, lige, bodovi u bazi | DA |
| 11 | … i napredak u Učenju (3) | samo `localStorage` (`lib/lernen.ts`) | NE |
| 12 | gosti bez igranja 12 mjeseci se brišu (3) | nema posla u `cron.job` | NE |
| 13 | ispod 16 samo uz dopuštenje roditelja (3) | nigdje se ne kaže u igri | NE |
| 14 | predloženi odgovori se provjeravaju prije nego što vrijede (4) | moderacija `answer_reviews` | DA |
| 15 | uklanjanje nadimka i naziva lige (5.1) | `admin_spitzname_entfernen`, `admin_liga_umbenennen` | DA |
| 16 | ograničena vidljivost: bez mjesta u ligi, bez nasumičnih duela (5.2) | `sperre_stufe` u `liga_tabelle`, `liga_monat`, `duell_blockiert` … | DA |
| 17 | blokada 7 / 30 dana ili trajno (5.3) | `admin_sperre_setzen`, okidači za vožnju, duel i grupu | DA |
| 18 | osvojeno ostaje (5) | blokada ne dira bodove ni karte | DA |
| 19 | igraču s računom kažemo što, zašto i koliko dugo – blokada i vidljivost (5) | `meine_sperre`, `SperreHinweis` na „Danas“ i u duelu | DA |
| 20 | … i za uklonjen nadimak ili naziv lige (5) | ide samo u `admin_protokoll`; igrač ne sazna ništa | NE |
| 21 | prigovor e-poštom, odgovor čovjeka u 14 dana (5) | adresa je u poruci; rok je na tebi | RUČNO |
| 22 | što pretplata daje i cijena prije kupnje (6) | `Abo.tsx`: jedna rečenica, bez Fahrscheina i Učenja | DIO |
| 23 | Family do 4 računa, svatko svoje, platitelj poziva (6) | Sprint 104 | DA |
| 24 | proba 7 dana, jednom, bez kartice, sama završava, ne za Family (6) | `probe_starten`, `probe_tage = 7` | DA |
| 25 | proba otključava putni dnevnik i statistiku (6) | da, ali otključava i **sve stanice Učenja** (`useAbo`); u tekstu toga nema | DIO |
| 26 | otkazivanje u igri ili preko Paddlea, pristup do kraja razdoblja (6) | `portal("kuendigen")`, webhook | DA |
| 27 | Family: platitelj otkaže → članovi to vide i mogu preuzeti (6) | `FamilieHinweis`, `familie_pretplata` | DA |
| 28 | promjena cijene: obavijest najmanje 30 dana prije (6) | nema načina slanja ni prikaza | NE |
| 29 | blokada dulja od 7 dana: povrat neiskorištenog dijela (7) | `admin_sperre_setzen` ne stvara stavku za povrat | NE |
| 30 | brisanje računa: povrat neiskorištenog dijela (7) | okidač `erstattung_abo` upiše stavku, ali iznos računa uvijek kao Solo u eurima (3,99 / 29,99) – krivo za Family i druge valute | DIO |
| 31 | prije brisanja otkazati i pisati nam (7) | otkaz se traži; da treba pisati prije brisanja, igra ne kaže | DIO |
| 32 | brisanje računa u igri u svakom trenutku (9) | `konto_loeschen` | DA |
| 33 | obavijest 30 dana prije promjene uvjeta (12) | ne postoji | NE |

### Zaštita podataka
| # | Tvrdnja (točka) | Gdje je | Stanje |
|---|---|---|---|
| 34 | igra bez imena i e-pošte; sponzori dobivaju samo zbrojeve (1) | gost; statistika partnera je zbirna | DA |
| 35 | zona se izvodi iz IP adrese, a u profil se ne sprema IP (3) | `worker /api/zone` → `profiles.zeitzone` | DA, ali vidi P4 |
| 36 | online status samo ako ga igrač uključi (3) | `online_zeigen` | DA |
| 37 | drugi vide nadimak ili „Gast“ s brojem, nikad e-poštu (4) | `anzeige_name` | DA |
| 38 | članovi obitelji vide nadimke i tko plaća (4) | da; bez nadimka piše „ohne Namen“ umjesto „Gast“ s brojem | DIO |
| 39 | Paddle se spaja kad igrač otvori ponudu (5) | da, ali i kad postojeći pretplatnik otvori „Konto & Abo“ (cijena plana) | DIO |
| 40 | dva mala kolačića do godinu dana, bez oglasnih kolačića (6) | `wieweit_ui`, `wieweit_start`; Cloudflare Analytics isključen | DA |
| 41 | odgovori vožnje brišu se nakon 15 dana, osim ako se još provjeravaju (7) | `details_loeschen` | DA |
| 42 | zapisi o blokadi brišu se 12 mjeseci nakon isteka (7) | nema posla | NE |
| 43 | Paddleove obavijesti: 3 godine nakon kraja godine (7) | nema posla | NE |
| 44 | preuzimanje podataka (8) | nepotpuno. Dueli se u bazi pripreme, ali ih `datenExport` **ne upiše u datoteku**. Fale i grupni dueli, Skretnica, Fahrscheini, Family, predloženi odgovori, brojke o korištenju, blokade, Učenje, favoriti | DIO |
| 45 | brisanje računa briše podatke (8) | većina kaskadno; ostaju dijelovi iz odjeljka 2 | DIO |
| 46 | ispod 16 uz dopuštenje; roditelj može tražiti brisanje (9) | napomena fali (kao 13); brisanje u adminu postoji | DIO |

### Povrat novca i cjenik
| # | Tvrdnja | Gdje je | Stanje |
|---|---|---|---|
| 47 | puni povrat u 14 dana, i ako je korišteno | daje ga Paddle ili ti u Paddleu; vidi P1 | RUČNO |
| 48 | kako tražiti povrat: poveznica u računu ili paddle.net | u igri nema poveznice ni gumba za odustanak | NE |
| 49 | povratom pretplata prestaje, za Family svima | `paddle_ereignis` preskače sve osim `subscription.*` i kupnje paketa; povrat ne mijenja ništa | NE |
| 50 | račun i napredak ostaju nakon povrata | povrat ne dira igrača | DA |
| 51 | 300 + 60 karata mjesečno, i svakom članu Family | `abo_monat = 300`, `abo_gruppe = 60`, `fahrscheine_auffuellen` | DA |
| 52 | Učenje: prve 3 stanice besplatno | `PROBE_STATIONEN = 3` (na svakoj liniji) | DA |
| 53 | lige: 3 / 10 besplatno, 20 / 50 s pretplatom | `liga_grenzen` | DA |

## 2. Što ostane nakon brisanja računa

| Tablica | Što ostane | Prijedlog |
|---|---|---|
| `weiche_spiel`, `weiche_antworten`, `weiche_wertung` | redci s ID-jem igrača; tablice nemaju vezu na profil | brisati s računom |
| `admin_protokoll` | kad igrač sam briše račun, ostaju stari nadimak i ID (admin put ih čisti) | isto čišćenje na oba puta |
| `duelle`, `gruppen_duelle` | duel ostaje suparniku, igrač postaje prazan | u redu, provjeriti prikaz |
| `answer_reviews` | tekst prijedloga bez veze na igrača | u redu |
| `paddle_events` | cijela Paddleova obavijest s ID-jem igrača | rok iz tvrdnje 43 |
| `erstattungen` | Paddle oznake kupca i pretplate | rok nije u tekstu, vidi P3 |

## 3. Podsprintovi (redom izvođenja)

| # | Što | Zatvara |
|---|---|---|
| **105-01 Stranice** | tablica `recht_texte` (stranica, jezik, verzija, tekst, vrijedi od); stare verzije ostaju. Uređivanje u adminu. Stranice slaže Worker: bez prijave, bez builda, engleski uz napomenu dok prijevoda nema. Cjenik uzima cijene iz Paddlea. `/datenschutz/` → `/privacy/`; `/impressum/` ostaje. Pet poveznica u podnožju igre i Workera. „Prototyp“ pripremljen za micanje. Bez upisanog datuma stranica se ne objavljuje | 1–5 |
| **105-02 Pretplata i povrat** | webhook za povrat: pun povrat gasi pristup odmah i otkazuje pretplatu u Paddleu. Stalne poveznice Otkaži / Povrat / Odustanak, gumb „Vertrag widerrufen“ u prvih 14 dana, uvjeti i povrat uz gumbe za kupnju. Točan opis pretplate. Povrat za blokadu > 7 dana; iznos iz stvarno plaćene cijene i valute. Upozorenje prije brisanja računa | 22, 29–31, 48, 49 |
| **105-03 Izvoz i brisanje** | izvoz dopunjen svime iz tvrdnje 44; brisanje čisti ostatke iz odjeljka 2; Family pokazuje „Gast“ s brojem | 38, 44, 45 |
| **105-04 Učenje na računu** | `lern_fortschritt` (igrač + jezik, RLS). Jedan upis na kraju vožnje, samo promijenjene riječi. Spajanje po riječi: vrijedi zapis s više odgovora. Bez mreže se sprema lokalno i pošalje poslije. Lokalni zapis pamti čiji je, da se na zajedničkom uređaju ne prelije na tuđi račun | 11 |
| **105-05 Rokovi brisanja** | noćni posao u malim obrocima, **isključen** dok ne odobriš; prvo ispis koliko i čijih redaka. Rokovi su postavke u adminu | 12, 42, 43 |
| **105-06 Prihvaćanje i obavijesti** | rečenica s poveznicama na prvom ekranu; zasebna komponenta s napomenom za mlađe od 16 za prijavu (u `Konto.tsx` je ugrađuje druga sesija). Zapis verzije uvjeta. Obavijest u igri 30 dana prije promjene uvjeta ili cijene | 6, 13, 28, 33, 46 |
| **105-07 Obavijest o mjeri** | poruka igraču za uklonjen nadimak ili naziv lige: što, zašto, kamo s prigovorom | 20 |
| **105-08 Završna provjera** | tablica ponovno, RLS s dva igrača, brisanje na probnim podacima, 375 px i računalo, en / de / hr | sve |

Kako se računa „bez igranja“ za goste: najnovije od vožnje, duela, dnevne aktivnosti i zadnjeg osvježenja sesije. Sesija je potrebna jer gost
koji samo uči ne ostavlja drugi trag u bazi, a `last_sign_in_at` mu je dan prvog dolaska.

Danas bi noćni posao obrisao **0 redaka**: baza ima 25 gostiju, svi aktivni u zadnjih mjesec dana, nijednu blokadu i 6 Paddle obavijesti.

## 4. Odluke za Kresimira

| # | Pitanje | Prijedlog |
|---|---|---|
| D1 | Spremati koju je verziju uvjeta igrač vidio i kada? | Da, i za goste: jedan redak po igraču i verziji. Blokada gosta se oslanja na to da su mu uvjeti pokazani |
| D2 | Kako stiže obavijest 30 dana prije? | Uvjeti: u igri. Cijena: u igri **i e-poštom platiteljima**, jer netko tko mjesec dana ne otvori igru inače ne sazna. To je iznimka od odluke od 26. 11. da e-pošta ide samo za kod |
| D3 | Otkazuje li igra pretplatu u Paddleu nakon punog povrata? | Da. Paddleova dokumentacija koju smo pročitali ne kaže da se to dogodi samo; bez otkaza bi se mogla ponovno naplatiti |
| D4 | Proba otključava i sve stanice Učenja. | Ostaviti tako i dopisati u tekst (bolje za igrača) |

## 5. Mjesta gdje tekst treba pogledati (tekst nije mijenjan)

- **P1 – povrat „i ako je korišteno“:** Paddleova pravila su uža (povrat po njihovoj procjeni; pravo na odustanak ne vrijedi za digitalni sadržaj koji je
  započeo uz izričit pristanak). Ako Paddle odbije, naše obećanje moraš ispuniti ti ručno iz Paddlea. Potvrditi s Paddleom.
  Izvor: https://www.paddle.com/legal/refund-policy
- **P2 – gumb za odustanak:** Paddle ga ima u korisničkom portalu, za prvu uplatu. Je li to dovoljno za § 356a BGB, Paddle na pročitanim stranicama ne
  kaže. Pitanje za odvjetnika.
- **P3 – `erstattungen`:** evidencija povrata čuva Paddle oznake i nakon brisanja računa, a u tekstu je nema. Prijedlog: isti rok kao Paddleove obavijesti.
- **P4 – IP adresa:** Supabase uz svaku sesiju, i gostovu, sprema IP adresu i preglednik (`auth.sessions`, 39 od 39 sesija). Rečenica „We store the time zone in your profile,
  not the IP address“ zato može zavarati; u tablici točke 3 treba spomenuti sesije.
- **P5 – Paddle pri otvaranju „Konto & Abo“:** za pretplatnike se Paddle učita i bez otvaranja ponude. Prijedlog: dopuniti rečenicu u točki 5.

## 6. Čeka druge
- Apple prijava: radi (Kresimir 24. 12.), tvrdnja 9 time ispunjena; u 105-08 još provjeriti.
- Paddle: u postavkama obavijesti uključiti `adjustment.created`, `adjustment.updated` i `transaction.completed`; ključ treba dozvole transaction.read i subscription.write (Kresimir, uz 105-02).
- Porezni savjetnik: rok za `paddle_events`. Gemini i ChatGPT: pregled tekstova. Ostali jezici: prijevod nakon toga.
- Usput nađeno, izvan ovog sprinta: kad se gost prijavi na već postojeći račun, Skretnica (igre i rang) i favoriti ne prelaze na račun – funkcije spajanja ih ne spominju.
