# **DOKUMENT 1 — Neovisna UI/UX procjena aplikacije Wie weit?**

Verzija 1.0 · 23. 11. 2026. · Dokument za planiranje redizajna i pripremu produkcijske verzije

## **1. Glavni zaključak**

Redizajn aplikacije ne bi trebao započeti izborom novih boja, kartica ili ikona. Prvo treba utvrditi **što korisnik mora razumjeti, što mora učiniti i koliko mu je koraka potrebno**.

Predlažem pet glavnih načela:

1. **Mobile-first:** mobilni uređaj je polazište dizajna, ne umanjena verzija desktopa.

2. **Minimalan tekst:** ukloniti sve što ne pomaže razumijevanju, odluci ili izvršenju radnje.

3. **Jedna glavna radnja:** na svakom zaslonu jasno istaknuti sljedeći korak.

4. **Dosljednost:** ista pravila navigacije, gumbi, poruka i vizualne hijerarhije kroz cijelu aplikaciju.

5. **Provjerljiva kvaliteta:** svaka promjena mora imati kriterije prihvaćanja i testove.

**Važno:** dokument Sprinta 21 pokazuje da su ova načela definirana kao zahtjevi. To još nije dokaz da su implementirana.

## **2. Procjena postojećih zlatnih pravila**

Status „Nije potvrđeno” znači da nemam dokaz o implementaciji, a ne da pravilo nužno nije provedeno.

| Područje                                     | Procjena dokumentiranih pravila                      | Što dodatno provjeriti                         |
| -------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------- |
| Nielsenovih 10 heuristika                    | Dobro definirano                                     | Primjena na svakom stvarnom zaslonu            |
| Fitts, Hick, Jakob, Miller, Doherty, Gestalt | Obuhvaćeno                                           | Mjerljivi kriteriji i testovi                  |
| WCAG 2.2 AA                                  | Obuhvaćeno, uz dopune                                | Fokus, tipkovnica, veličine ciljeva, pogreške  |
| Apple HIG / Material Design                  | Načelno obuhvaćeno                                   | Konzistentan dizajnerski sustav                |
| Core Web Vitals                              | Djelomično definirano                                | LCP, INP i CLS kao zasebne metrike             |
| Onboarding                                   | Obuhvaćeno                                           | Test stvarnog prvog korištenja                 |
| Povratne informacije                         | Obuhvaćeno                                           | Sva stanja radnji i prekida veze               |
| Nenametljiva motivacija                      | Obuhvaćeno                                           | Provjera pritiska, nagrada i poruka            |
| Minimalan tekst — pravilo 1.7                | Dobro definirano                                     | Sustavna revizija svakog zaslona               |
| Mobile-first                                 | Nedovoljno operativno razrađeno u osnovnom dokumentu | Layout, viewport, tipkovnica, dodir, safe area |
| Dizajnerski sustav                           | Nije zasebno definiran                               | Tokeni, komponente, stanja i dokumentacija     |
| Testiranje stvarnim korisnicima              | Predviđeno                                           | Protokol, rezultati i ponovni test             |

Iz toga proizlazi da Sprint 21 treba nadopuniti konkretnim standardima izvedbe, a ne samo popisom općih načela.

## **3. Dopune i ispravci pravila Sprinta 21**

Izvorni dokument

21_Sprint_VAZNO_UI_UX_procjena.md

sadrži dobru osnovu. Ipak, nekoliko pravila treba precizirati kako Claude kasnije ne bi pogrešno tumačio zahtjeve.

### **3.1 Veličina gumba**

Sprint 21 upućuje na dodirne površine od najmanje 44 px.

To treba zadržati kao **projektni standard za glavne mobilne kontrole**, ali razlikovati od formalnog WCAG zahtjeva:

- WCAG 2.2 AA propisuje najmanje 24 × 24 CSS px, uz definirane iznimke.

- WCAG 2.2 AAA ima stroži kriterij od 44 × 44 CSS px, također uz iznimke.

- Za Wie weit? preporučujem 44 × 44 CSS px kao praktični minimum za većinu interaktivnih kontrola i 48 px ili više za najvažnije radnje.

To je važna razlika između zakonske/normativne usklađenosti i dobre mobilne ergonomije.

W3C+1

### **3.2 Brzina aplikacije**

Umjesto općenitog zahtjeva da aplikacija reagira za manje od 200 ms, treba uvesti tri mjerljive metrike:

| Metrika                               | Cilj     |
| ------------------------------------- | -------- |
| LCP — učitavanje glavnog sadržaja     | ≤ 2,5 s  |
| INP — odziv na interakciju            | ≤ 200 ms |
| CLS — neočekivano pomicanje elemenata | ≤ 0,1    |

To su preporučeni pragovi Core Web Vitals, mjereni na 75. percentilu stvarnih posjeta, odvojeno za mobilne uređaje i desktop. Lighthouse ne može sam izmjeriti stvarni INP bez korisničkih interakcija.

web.dev+1

### **3.3 Pravilo minimalnog teksta**

Ograničenje od 12 riječi po bloku korisno je kao urednički cilj, ali ne smije biti apsolutno.

**Kratkoća nije važnija od razumljivosti.** Tekst mora ostati dovoljno dug kada korisnik potvrđuje brisanje, kupnju, otkazivanje pretplate ili neku nepovratnu radnju.

Posebno treba izbjeći zamjenu svih natpisa ikonama. Ikona bez teksta može biti manje razumljiva od jedne riječi.

### **3.4 Pet korisnika u testiranju**

Testiranje s pet korisnika dobar je početak za otkrivanje čestih problema, ali nije dokaz da je otkrivena većina svih problema u aplikaciji.

Preporučujem najmanje dva kruga po pet sudionika, s popravcima između krugova. Uključiti nove korisnike, iskusnije korisnike i osobe kojima je mobilno sučelje teže koristiti.

### **3.5 Zakoni psihologije**

Hickov, Millerov i Dohertyjev zakon ne smiju postati mehanička pravila.

Primjerice, nije uvijek bolje prikazati samo tri opcije. Ako se korisnik zbog toga mora vraćati kroz četiri dodatna zaslona, iskustvo može biti lošije. Potrebno je optimizirati **ukupan napor korisnika**, a ne samo broj elemenata na jednom zaslonu.

### **3.6 Pravni okvir**

Njemački BFSG primjenjuje se od 28. lipnja 2025. na određene proizvode i usluge. Za mikropoduzeća koja pružaju usluge postoji izuzeće, ali ono ne znači automatski da je svaka aplikacija izuzeta.

Prije objave treba provjeriti primjenjivost na konkretan poslovni model, osobito ako aplikacija ima pretplatu i sklapanje potrošačkih ugovora.

Das Barrierefreiheitsstärkungsgesetz (BFSG)+1

## **4. Registar preporučenih provjera i promjena**

Sljedeća tablica nije popis dokazanih grešaka. To je **prioritetni registar rizika** koje treba provjeriti na postojećoj aplikaciji.

Ocjena 4 označava potencijalno blokirajući problem, 3 velik problem, 2 manji problem, 1 kozmetički problem. Stvarna težina dodjeljuje se tek nakon reprodukcije.

| ID    | Rizik koji treba provjeriti                         | Potencijalna težina | Predloženo rješenje                |
| ----- | --------------------------------------------------- | ------------------- | ---------------------------------- |
| UX-01 | Novi korisnik ne razumije prvu radnju               | 3                   | Jedan jasan početni korak          |
| UX-02 | Glavni zadatak traži nepotrebne korake              | 3                   | Pojednostaviti korisnički tok      |
| UX-03 | Mobilni elementi se preklapaju                      | 4                   | Mobile-first raspored              |
| UX-04 | Tipkovnica skriva gumb ili polje                    | 3                   | Prilagodba vidljivom viewportu     |
| UX-05 | Previše objašnjenja na zaslonu                      | 2–3                 | Revizija po pravilu 1.7            |
| UX-06 | Korisnik ne zna je li radnja uspjela                | 3                   | Jasna stanja i potvrde             |
| UX-07 | Pogreška ili prekid mreže uzrokuje gubitak napretka | 4                   | Sigurno spremanje i oporavak       |
| UX-08 | Nedosljedni gumbi i navigacija                      | 3                   | Zajednički dizajnerski sustav      |
| UX-09 | Nedovoljan kontrast ili nevidljiv fokus             | 3                   | WCAG 2.2 AA provjera               |
| UX-10 | Nejasni troškovi ili otkazivanje                    | 4                   | Transparentan pretplatnički tok    |
| UX-11 | Sporo učitavanje ili pomicanje sadržaja             | 3                   | Optimizacija performansi           |
| UX-12 | Prazni zasloni bez korisne sljedeće radnje          | 2                   | Standardizirana prazna stanja      |
| UX-13 | Navigacija nije jasna na malom zaslonu              | 3                   | Revizija informacijske arhitekture |
| UX-14 | Dijalozi i obavijesti ometaju igru                  | 2–3                 | Smanjiti prekide                   |
| UX-15 | Nedovoljno testiranja na stvarnim telefonima        | 3                   | Obavezna mobilna testna matrica    |

Za svaki potvrđeni nalaz Claude mora zabilježiti zaslon, korake reprodukcije, širinu viewporta, temu, težinu, dokaz, uzrok, predloženi popravak i rezultat ponovnog testa.

## **5. Pravilo minimalnog teksta — kako ga stvarno provesti**

Ovo bih postavio kao jedno od najvažnijih pravila cijelog projekta.

### **5.1 Četiri razine informacija**

**Razina 1 — Obavezno vidljivo**

Glavna radnja, trenutno stanje, rezultat, pogreška koja traži reakciju. To je ono što korisnik mora odmah znati.

**Razina 2 — Na zahtjev**

Kratka pomoć, objašnjenje pravila, dodatne informacije o bodovima, rezultatu ili funkciji.

**Razina 3 — Detalji**

Potpuna pravila, povijest, statistika, opširnije upute. Dostupno kroz odgovarajuću stranicu, bez opterećivanja glavnog zaslona.

**Razina 4 — Ukloniti**

Ponavljanja, marketinške fraze bez informacijske vrijednosti, tehničke detalje koje korisnik ne treba i opise očitog.

### **5.2 Primjeri njemačkog microcopyja**

Ovo su prijedlozi formulacija, ne tvrdnje o tekstovima koji trenutno postoje u aplikaciji.

| Umjesto dugog objašnjenja                                | Predloženi tekst                              |
| -------------------------------------------------------- | --------------------------------------------- |
| „Klicke hier, um deine heutige Fahrt zu starten.“        | **Fahrt starten**                             |
| „Du hast deine heutige Fahrt erfolgreich abgeschlossen.“ | **Geschafft!**                                |
| „Bitte warte, während die Daten geladen werden.“         | **Lädt …**                                    |
| „Du kannst deine Freunde zu einer Liga einladen.“        | **Freunde einladen**                          |
| „Es ist ein Fehler beim Laden aufgetreten.“              | **Laden fehlgeschlagen** + „Erneut versuchen“ |
| „Deine Einstellungen wurden erfolgreich gespeichert.“    | **Gespeichert**                               |
| „Hier kannst du alle deine bisherigen Fahrten sehen.“    | **Fahrtenbuch**                               |

**Posebno pravilo:** kad je radnja nepovratna, ne koristiti samo „OK“. Gumb mora reći što radi, primjerice „Konto löschen“.

### **5.3 Što Claude treba napraviti**

Prije redizajna izvući sve korisnički vidljive tekstove u jedan inventar. Svaki tekst označiti kao: zadržati, skratiti, premjestiti u pomoć, spojiti s drugim tekstom ili ukloniti.

Nakon skraćivanja obavezno testirati razumijevanje bez dodatnog usmenog objašnjenja.

Ne skraćivati tekst samo radi postizanja određenog broja riječi. Posebno čuvati jasne upute, pristupačne nazive kontrola, cijene, rokove i posljedice radnji.

## **6. Mobile-first — obavezni zahtjevi**

### **6.1 Širine i uvjeti testiranja**

| Test               | Širina / uvjet      | Svrha                     |
| ------------------ | ------------------- | ------------------------- |
| Uski mobitel       | 320 px              | Donja granica i reflow    |
| Standardni mobitel | 360 px              | Primarni mobilni raspored |
| Mobitel            | 380 px              | Međukorak iz Sprinta 21   |
| Veći mobitel       | 414 px              | Provjera rasporeda        |
| Tablet             | 768 px              | Prijelaz na širi prikaz   |
| Desktop            | 1280 px             | Desktop iskustvo          |
| Povećanje          | 200% i 400%         | Reflow i čitljivost       |
| Dodatno            | Svijetla/tamna tema | Kontrast i dosljednost    |

Uz emulaciju obavezno testirati barem jedan stvarni Android i jedan iPhone, s otvorenom tipkovnicom, u portretnom i relevantnom pejzažnom načinu rada.

### **6.2 Navigacija**

Na mobitelu preporučujem donju navigaciju **samo ako odgovara stvarnoj strukturi aplikacije**.

Ne treba automatski staviti svih osam područja u donju traku. Najčešće korištena odredišta trebaju biti neposredno dostupna, dok sekundarne funkcije mogu biti u području „Mehr“.

Točan broj i raspored odredišta treba odrediti na temelju učestalosti korištenja i testiranja, a ne pretpostavke.

### **6.3 Raspored elemenata**

- Jedan glavni stupac za najvažnije zadatke na mobitelu.

- Glavna radnja dostupna bez nepotrebnog skrolanja kada to sadržaj dopušta.

- Donji fiksni elementi moraju poštovati safe-area prostor.

- Sadržaj se ne smije skrivati iza navigacije, tipkovnice ili dijaloga.

- Izbjegavati vodoravno skrolanje stranice; iznimke su specifični interaktivni sadržaji poput karte.

- Kartice moraju imati jasnu hijerarhiju, ne jednaku vizualnu važnost svih informacija.

- Dodir ne smije ovisiti o preciznom pogađanju sitne ikone.

### **6.4 Ponašanje mobilnog preglednika**

Posebno provjeriti promjenu visine vidljivog prostora kada se pojavi ili nestane adresna traka, rad virtualne tipkovnice, `safe-area-inset-*`, `dvh` gdje je primjereno, povratak kroz povijest preglednika i očuvanje pozicije skrolanja.

**Kritični test:** korisnik mora moći završiti cijelu dnevnu vožnju jednom rukom na telefonu širine 360 px, bez slučajnih dodira i bez skrivene glavne kontrole.

## **7. Preporuke za pojedine dijelove aplikacije**

Ovdje slijedi predloženi cilj dizajna za svaki dio naveden u Sprintu 21.

| Zaslon        | Preporučeno ponašanje                                                                                                    |
| ------------- | ------------------------------------------------------------------------------------------------------------------------ |
| **Heute**     | Odmah pokazati današnji zadatak i jednu glavnu radnju. Napredak i Tagesbilanz trebaju biti jasni bez dugog teksta.       |
| **Freunde**   | Jasno razlikovati postojeće lige, ulazak u ligu i pozivanje prijatelja. Prazno stanje mora nuditi sljedeću radnju.       |
| **Duell**     | Jasno pokazati protivnika, status, pravila i rezultat. Ne koristiti samo boju za pobjedu ili poraz.                      |
| **Reisen**    | Vizualno naglasiti napredak i odredišta. Detalje koji nisu potrebni za sljedeću radnju sakriti iza dodatnog prikaza.     |
| **Bahnhöfe**  | Omogućiti brzo prepoznavanje postaja. Provjeriti treba li pretraživanje ili filtriranje, ovisno o stvarnom broju stavki. |
| **Karte**     | Osigurati čitljivost i kontrolu na dodir. Interaktivna karta ne smije biti jedini način pristupa bitnim informacijama.   |
| **Mehr**      | Logično grupirati sekundarne funkcije. Izbjegavati nepregledan popis bez hijerarhije.                                    |
| **Fahrgast**  | Jasno odvojiti račun, pretplatu, Fahrtenbuch i Erfolge. Korisnik mora lako pronaći postavke i upravljanje računom.       |
| **Abo**       | Cijena, razdoblje naplate, obnova i otkazivanje moraju biti razumljivi. Nema prikrivenih uvjeta.                         |
| **Regio**     | Zaključano stanje mora objasniti dostupnost funkcije bez stvaranja lažne hitnosti ili zbunjujućeg gumba.                 |
| **Pozivnice** | Pozivnica mora jasno pokazati čemu služi, tko poziva i što se događa prihvaćanjem. Provjeriti i nevažeće veze.           |
| **Prijava**   | Minimalan broj polja, jasne pogreške, očuvanje namjeravane radnje nakon uspješne prijave.                                |

### **7.1 Posebno važan tok: Heute**

Predlažem da se glavni zaslon promatra kao slijed:

Današnji zadatak

Korisnik odmah razumije što ga čeka

Jedna glavna radnja

Početak ili nastavak vožnje

Jasan napredak

Rezultat svake radnje bez suvišnih objašnjenja

Završetak i Tagesbilanz

Rezultat, osjećaj postignuća i jasan izlaz

Ako je dnevna vožnja glavna aktivnost aplikacije, sve ostalo na tom zaslonu treba podrediti tom toku.

### **7.2 Posebno važan tok: pretplata**

Prije potvrde korisnik mora razumjeti što plaća, koliko, koliko često i kako može otkazati. Ne smije biti iznenađenja nakon plaćanja.

Otkazivanje mora biti lako pronaći, a poruka nakon otkazivanja mora razlikovati **otkazanu obnovu** od **trenutačnog gubitka pristupa**. Te dvije stvari nisu nužno iste.

Izvorni dokument navodi da je otkazivanje jednim klikom već predviđeno ili izvedeno, ali to treba funkcionalno provjeriti.

## **8. Pristupačnost kao dio redizajna**

Pristupačnost ne treba dodavati na kraju kao zaseban kozmetički prolaz.

Svaka zajednička komponenta mora od početka podržavati tipkovnicu, vidljiv fokus, čitač zaslona, ispravno označavanje kontrola i stanja, odgovarajući kontrast te smanjene animacije.

Dodatno treba testirati WCAG 2.2 kriterije koji se često propuste: fokus koji nije zaklonjen, alternativu povlačenju, veličine ciljeva, razumljivu pomoć i izbjegavanje nepotrebnog ponovnog unosa.

w3.org+1

Kod igre je posebno važno provjeriti odbrojavanje. Ako vrijeme utječe na rezultat, treba razlikovati ono što je bitno pravilo igre od onoga što je nepotrebno vremensko ograničenje sučelja.

## **9. Što treba izmjeriti prije redizajna**

Bez početnog mjerenja nećemo moći objektivno znati je li redizajn bolji.

Predlažem početnu i završnu usporedbu sljedećih pokazatelja:

| Pokazatelj                     | Cilj                                                   |
| ------------------------------ | ------------------------------------------------------ |
| Razumijevanje prve radnje      | Novi korisnik je prepoznaje bez pomoći                 |
| Završetak prve dnevne vožnje   | Bez blokirajućih prepreka                              |
| Broj koraka za ključne zadatke | Ne povećavati bez opravdanja                           |
| Mobilni layout                 | Bez nenamjernog preklapanja i horizontalnog skrolanja  |
| Kritične pogreške              | Nijedna otvorena prije objave                          |
| WCAG 2.2 AA                    | Bez poznatih neotklonjenih kršenja u testiranom opsegu |
| Core Web Vitals                | Ciljevi iz poglavlja 3.2                               |
| Razumijevanje pretplate        | Korisnik zna cijenu, obnovu i način otkazivanja        |
| Tekst                          | Svaki vidljivi tekst ima opravdanu funkciju            |

Za korisničke testove bilježiti uspješnost zadatka, vrijeme, pogreške, traženje pomoći i korisnikove komentare. Ne postavljati umjetni cilj skraćivanja teksta za određeni postotak: ponekad je uklanjanje pet riječi izvrsno, a ponekad štetno.

## **10. Završna kontrolna lista Nielsenovih 10 heuristika**

Svaka od ovih provjera mora se provesti na stvarnoj aplikaciji, a ne samo na dizajnerskim prikazima.

| Heuristika               | Obavezna provjera                                                            |
| ------------------------ | ---------------------------------------------------------------------------- |
| 1. Vidljivost stanja     | Učitavanje, spremanje, rezultat i pogreške uvijek su razumljivi.             |
| 2. Jezik korisnika       | Nema nepotrebnog tehničkog žargona ni nejasnih izraza.                       |
| 3. Kontrola i sloboda    | Postoje povratak, odustajanje i poništavanje gdje je primjereno.             |
| 4. Dosljednost           | Jednaki elementi izgledaju i ponašaju se jednako.                            |
| 5. Prevencija pogrešaka  | Spriječeni su dvostruki klikovi, slučajna brisanja i pogrešni unosi.         |
| 6. Prepoznavanje         | Korisnik ne mora pamtiti prethodne informacije ili skrivene mogućnosti.      |
| 7. Učinkovitost          | Iskusni korisnik ne mora stalno prolaziti onboarding ili nepotrebne potvrde. |
| 8. Minimalizam           | Svaki element opravdava svoju prisutnost.                                    |
| 9. Oporavak od pogrešaka | Poruka kaže što se dogodilo i nudi sljedeći korak.                           |
| 10. Pomoć                | Kratka, kontekstualna i dostupna bez napuštanja zadatka kada je to moguće.   |

Za svaku heuristiku treba napraviti zapis: **prolazi / ne prolazi / nije primjenjivo / nije testirano**. Samo takav zapis omogućuje stvarnu kontrolu primjene zlatnih pravila.
