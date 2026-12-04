# 45-02c2 – Blokada igrača, brisanje računa i povrat pretplate: pravila i postupak

Stanje: 29. 11. 2026 (razgovor Kresimir – Claude Code). **Pravila potvrdio Kresimir 29. 11. 2026 (vidi „Odluke“ na kraju); pravne točke čekaju odvjetnika.**
Ovo nije pravni savjet. Dio „Pravni okvir“ je orijentacija za razgovor s odvjetnikom (Sprint 50 – privatnost i operativa); odredbe i rokove mora potvrditi on.

Zašto dokument prije koda: o ovim pravilima ovisi kako alat mora raditi (smije li blokada biti „tiha“, kome se javlja razlog, što se briše, koliko se vraća).

## 1. Što u igri uopće može biti neprimjereno

Igrači **nemaju poruke ni kontakte** među sobom. Javno vidljiv sadržaj koji igrač sam upisuje je samo:

| Sadržaj | Tko ga vidi | Kako se nadzire |
|---|---|---|
| Spitzname | suigrači u Freundeslizi, protivnik u duelu | Spieler › Namen & Ligen (uklanjanje, 45-02c1) |
| naziv Freundeslige | članovi lige | Spieler › Namen & Ligen (preimenovanje, 45-02c1) |
| predloženi odgovor u vožnji | nitko dok ga admin / KI ne prizna | moderacija odgovora (Inhalte › Antworten) |

Uz to postoji ponašanje bez sadržaja: varanje (nemoguć rezultat, automatizirano igranje), zloupotreba pozivnica, masovno otvaranje računa.
To je mali opseg – većina slučajeva se rješava **uklanjanjem imena**, bez blokade igrača.

## 1a. Zašto uopće smijemo nekoga blokirati

Kratko: **zato što je igranje ugovor, a pravila su dio tog ugovora** – ne zato što „smijemo što hoćemo“.
- Tko igra, koristi našu uslugu pod našim uvjetima (Nutzungsbedingungen). To vrijedi i kad je igra besplatna i kad igrač nema račun – ali samo ako su mu uvjeti
  **stvarno pokazani prije igranja** (jasna rečenica s poveznicom pri prvom pokretanju i pri prijavi; poveznica skrivena u podnožju nije dovoljna). → zadatak za Sprint 50.
- Ako igrač prekrši pravilo iz uvjeta, smijemo primijeniti mjeru **koja u uvjetima piše**. Mjera koje nema u uvjetima nema ni temelj.
- U njemačkom pravu to se uz ugovor oslanja i na tzv. „virtuelles Hausrecht“ (pravo domaćina na vlastitoj platformi). Sudska praksa o velikim platformama (BGH, 29. 7. 2021,
  III ZR 179/20 i III ZR 192/20 – Facebook) traži: pravilo mora biti jasno i unaprijed poznato, mjera razmjerna, korisnik mora dobiti **razlog** i **priliku da se očituje**.
  Te su presude o društvenoj mreži i slobodi izražavanja – za malu igru vjerojatno vrijedi blaže, ali ista tri načela su dobra praksa i traži ih i DSA. (Potvrditi s odvjetnikom.)
- Zato naša pravila imaju: popis razloga, najblažu prikladnu mjeru, rok, obrazloženje i adresu za prigovor. Blokada „bez razloga“ ili „jer nam se ne sviđa“ ne postoji.
- Kod plaćene pretplate dodatno: ako uslugu uskratimo, ne smijemo zadržati novac za neisporučeno razdoblje → povrat razmjernog dijela (točka 6).

## 1b. Što je uobičajeno u igrama

| Tema | Uobičajena praksa | Kod nas |
|---|---|---|
| pravila ponašanja | kratak „Verhaltenskodex“ u uvjetima: imena, varanje, zloupotreba | nacrt odredbi u točki 7 |
| neprimjerena imena | filtar riječi pri upisu + prijava + **prisilno preimenovanje**; blokada tek kod ponavljanja | uklanjanje imena (mjera A) postoji; filtar riječi pri upisu – kasnije |
| ljestvica kazni | upozorenje → privremena (1, 3, 7, 30 dana) → trajna; teže stvari odmah više | 7 dana · 30 dana · trajno; kraće od 7 nema smisla za dnevnu igru |
| varanje | isključenje iz ljestvica (često tiho) ili trajna blokada; rezultati se brišu | tiha blokada = bez mjesta u tablicama; nemoguć rezultat igra kažnjava sama |
| obavijest i prigovor | poruka u igri ili e-pošta s razlogom; prigovor preko podrške | obavijest prijavljenima u igri; prigovor na kontakt@wieweit.com, odgovor u 14 dana |
| prijava drugog igrača | gumb „Melden“ uz ime | za početak adresa e-pošte; gumb uz ime / naziv lige – kasnije |
| kupnje kod blokade | veliki izdavači u pravilu **ne vraćaju** novac kod kršenja pravila | vraćamo razmjerni dio – blaže od prakse, u EU pravno sigurnije i jednostavnije |
| brisanje računa | na zahtjev igrača; podaci o kupnji ostaju kod platnog posrednika | isto; povrat razmjernog dijela i kad igrač sam briše (odluka Kresimira) |
| više računa | zabranjeno radi zaobilaženja blokade | u uvjetima; tehnički se gosta ne može spriječiti – zato tiha blokada |

## 2. Tri mjere (od najblaže)

| Mjera | Što igrač osjeti | Kada |
|---|---|---|
| **A. Uklanjanje sadržaja** (ime, naziv lige) | ime postaje „Gast-…“, liga dobiva neutralan naziv | neprimjeren Spitzname ili naziv – prva mjera, uvijek prije blokade |
| **B. Tiha blokada** | igra normalno; drugi ga ne vide: u tablicama Freundesliga je bez vožnje i bodova, nasumični duel ga ne spaja i ne može ga se izazvati, njegovi predloženi odgovori ne idu u moderaciju, ime mu je drugima „Gast-…“ (pozivnice ostaju – poveznicu dijeli sam, izvan igre) | ponavljanje nakon mjere A; varanje (rezultat ne smije kvariti tuđe tablice) |
| **C. Tvrda blokada** | ne može započeti službenu vožnju ni duel; vidi poruku s razlogom i adresom za prigovor | teško ili uporno kršenje; zloupotreba koja opterećuje sustav |

Brisanje računa **nije kazna** – to je zahtjev igrača (DSGVO) ili krajnja mjera nakon tvrde blokade (točka 5).

## 3. Predložena pravila (potvrditi)

1. **Razlog je obavezan i iz popisa:** `name` (neprimjereno ime), `liga` (neprimjeren naziv lige), `antworten` (zloupotreba predlaganja odgovora), `betrug` (varanje),
   `missbrauch` (zloupotreba sustava), `sonstiges` (uz obaveznu bilješku). Svaka mjera ulazi u dnevnik (`admin_protokoll`).
2. **Tiha blokada bez obavijesti samo za goste** (račun bez e-pošte – nemamo ga kako obavijestiti). **Prijavljenom igraču se razlog javlja**:
   obavijest u igri pri sljedećem otvaranju (i e-poštom, ako odvjetnik to traži). Razlog: točka 4, DSA čl. 17.
   Posljedica: za prijavljene igrače „tiha“ blokada nije tajna – i dalje je korisna jer ne kvari tuđe tablice, a igrač može igrati.
3. **Tvrda blokada uvijek pokazuje poruku** (razlog iz popisa + adresa za prigovor), i gostu.
4. **Rok:** blokada ima rok (7 dana, 30 dana ili trajno); istekom se sama gasi. Trajno samo uz bilješku.
5. **Prigovor:** jedna adresa e-pošte – **kontakt@wieweit.com** (jedina koju objavljujemo, za sve), odgovor u roku od 14 dana; odluku o prigovoru donosi čovjek. Admin može blokadu ukinuti jednim klikom (ulazi u dnevnik).
6. **Abo i blokada:** tiha blokada ne dira pretplatu. Tvrda blokada dulja od 7 dana = ne isporučujemo plaćenu uslugu → **povrat razmjernog dijela** (točka 6) ili skraćenje na 7 dana.
7. **Bahnpunkte, Erfolge, Fahrscheine** se blokadom ne oduzimaju (osvojeno ostaje); nakon isteka sve radi kao prije.
8. **Nemoguć rezultat** (iznad teorijskog maksimuma) i dalje rješava igra sama (kazna, ne cilj) – blokada je za ponavljanje.

## 4. Pravni okvir – orijentacija za odvjetnika

**Digital Services Act (Uredba (EU) 2022/2065; u Njemačkoj provedba kroz Digitale-Dienste-Gesetz).** Igra pohranjuje i drugima prikazuje sadržaj igrača
(ime, naziv lige) – vjerojatno je „usluga smještaja informacija“ (hosting), pa vrijede osnovne obveze i za male pružatelje:
- **čl. 14:** uvjeti korištenja moraju jasno opisati ograničenja (što nije dopušteno, koje mjere postoje, kako se odlučuje);
- **čl. 16:** jednostavan način da netko prijavi nezakonit sadržaj (dovoljna je adresa e-pošte / obrazac);
- **čl. 17:** kad ograničimo vidljivost sadržaja ili račun, igraču dajemo **obrazloženje** (što, zašto, na temelju čega, kako se žaliti) – i za ograničenje vidljivosti
  („shadow ban“). Obveza vrijedi **kad su nam poznati elektronički kontaktni podaci** – dakle za prijavljene, ne za goste;
- **čl. 11–12:** kontaktna točka za vlasti i za korisnike (u Impressumu).
- Mikro i mala poduzeća su izuzeta od dodatnih obveza za „internetske platforme“ (čl. 19: interni sustav pritužbi, izvansudsko rješavanje, izvješća) –
  provjeriti jesmo li uopće „platforma“ u tom smislu i vrijedi li izuzeće.
- **Pitanje za odvjetnika:** je li tiha blokada prijavljenog igrača bez obavijesti dopuštena u ikojem slučaju (npr. varanje)? Ovaj dokument pretpostavlja da nije.

**DSGVO.**
- čl. 15 / 20: igrač ima pravo na kopiju svojih podataka → izvoz (već postoji u igri: Fahrgast → Daten; admin ga može napraviti na zahtjev);
- čl. 17: pravo na brisanje → igrač briše račun sam u igri; admin na zahtjev e-poštom, nakon provjere da zahtjev dolazi od vlasnika računa (odgovor s adrese računa);
- čl. 12(3): rok **mjesec dana** od zahtjeva;
- čl. 5(1)(e): dnevnik radnji ne smije trajno čuvati osobne podatke obrisanog igrača → pri brisanju se u dnevniku ime i e-pošta tog igrača zamjenjuju oznakom „gelöscht“
  (ostaje: kada, koji admin, koja radnja, razlog). **Pitanje:** koliko dugo čuvati zapise o blokadi (prijedlog: 12 mjeseci nakon isteka).
- Podaci koji ostaju nakon brisanja računa: samo zbrojevi (statistika dana, brojači) – bez veze s osobom. Račune i porezne dokumente čuva Paddle (točka 6).

**Ugovor i potrošačko pravo (Abo).** Načelo: unaprijed plaćeno razdoblje koje ne isporučimo se vraća razmjerno; jednostrani raskid s naše strane treba temelj u uvjetima korištenja
i u pravilu prethodnu opomenu (osim kod teškog kršenja). **Pitanje:** točna pravna osnova i formulacija u AGB-u; smije li se kod dokazane prijevare zadržati iznos (prijedlog: ne zadržavamo, vraćamo).

## 5. Brisanje računa – postupak

| Slučaj | Tko | Koraci |
|---|---|---|
| igrač sam | igra (Fahrgast → Daten) | postoji od Sprinta 06b: ako pretplata još traje i nije otkazana, igra traži da je prvo otkaže |
| zahtjev e-poštom | admin | 1. provjera vlasnika (odgovor s adrese računa) · 2. izvoz podataka ako ga traži · 3. pretplata: otkaz + povrat (točka 6) · 4. brisanje · 5. potvrda igraču |
| krajnja mjera | admin | samo nakon tvrde blokade i isteka roka za prigovor; isti koraci 3–5 |

Brisanje je nepovratno i kaskadno: račun, vožnje, Bahnpunkte, Erfolge, Fahrscheine, članstva u ligama (liga ostaje; ako je bio vlasnik, vlasništvo prelazi po postojećem pravilu).
U adminu: potvrda upisivanjem imena igrača, razlog iz popisa, zapis u dnevnik bez osobnih podataka.

## 6. Povrat pretplate

Naplatu vodi **Paddle** kao prodavatelj (Merchant of Record): račun kupcu izdaje Paddle, povrat se radi **u Paddleu** (nadzorna ploča ili API), ne iz naše baze.
- **Iznos:** plaćeni iznos × (neiskorišteni dani / dani razdoblja), zaokruženo na cent. Mjesečni Abo 3,99 €: npr. 12 od 30 dana preostalo → 1,60 €. Godišnji 29,99 €: 200 od 365 → 16,43 €.
- **Kada vraćamo:** kad mi prekidamo uslugu (brisanje kao krajnja mjera, tvrda blokada dulja od 7 dana) **i kad igrač sam briše račun** (odluka Kresimira 29. 11. 2026 –
  jednostavnije i poštenije od rasprave); zakonsko pravo odustanka u prvih 14 dana rješava Paddle prema svojim uvjetima.
- **Alat:** kartica igrača pokazuje aktivnu pretplatu, razdoblje i **izračunat prijedlog povrata**; brisanje računa s aktivnom pretplatom traži potvrdu „Erstattung in Paddle veranlasst“
  (iznos i Paddle-oznaka povrata upisuju se u dnevnik). Otkaz pretplate i povrat ostaju ručni korak u Paddleu dok se ne odluči o automatizaciji (Paddle API u Edge funkciji – kasnije).
- Paket Fahrscheina (jednokratna kupnja): prijedlog – vraća se razmjerno neiskorištenim Fahrscheinima iz paketa.

## 7. Dokumenti koji moraju postojati prije lansiranja (Sprint 50)

| Dokument | Što mora sadržavati iz ovoga | Stanje |
|---|---|---|
| **Nutzungsbedingungen / AGB** | što nije dopušteno (imena, nazivi liga, varanje, zloupotreba); mjere A–C i rokovi; obrazloženje i prigovor; raskid i povrat razmjernog dijela | nacrt odredbi niže – odvjetnik |
| **Datenschutzerklärung** | podaci računa, moderacija i dnevnik radnji (svrha, pravna osnova, rok čuvanja), Paddle kao zaseban voditelj za naplatu, prava i kako ih ostvariti | Sprint 50 |
| **Impressum + kontakt** | kontaktna točka (DSA), adresa za prijavu sadržaja i za prigovore | Sprint 50 |
| **Interni postupak** (ovaj dokument, točke 2–6) | tko odlučuje, rokovi, što se bilježi | ovaj dokument |
| **Predlošci poruka igraču** | obavijest o mjeri, odgovor na prigovor, potvrda brisanja, potvrda povrata | nacrti niže |

### Nacrt odredbi za Nutzungsbedingungen (njemački – za odvjetnika)

> **Spitznamen, Liganamen und vorgeschlagene Antworten.** Spitznamen und Namen von Freundesligen dürfen nicht beleidigend, diskriminierend, sexuell anstößig,
> gewaltverherrlichend oder irreführend sein, keine fremden Marken oder Namen realer Personen missbrauchen und keine Werbung enthalten. Vorgeschlagene Antworten
> werden vor der Veröffentlichung geprüft.
>
> **Faires Spiel.** Automatisiertes Spielen, das Ausnutzen von Fehlern und das Anlegen mehrerer Konten, um Ergebnisse oder Fahrscheine zu erschleichen, sind nicht erlaubt.
>
> **Maßnahmen.** Bei Verstößen können wir (a) einen Spitznamen oder Liganamen entfernen oder ändern, (b) die Sichtbarkeit eines Kontos für andere Spieler einschränken
> (keine Platzierung in Freundesligen, keine Duelle mit zufälligen Gegnern, keine Einladungen), (c) ein Konto vorübergehend oder dauerhaft sperren. Wir wählen die mildeste
> geeignete Maßnahme. Erreichte Bahnpunkte, Erfolge und Fahrscheine bleiben bestehen.
>
> **Begründung und Beschwerde.** Betroffene mit hinterlegter E-Mail-Adresse informieren wir über die Maßnahme, ihren Grund und ihre Dauer. Gegen jede Maßnahme kann
> unter kontakt@wieweit.com Beschwerde eingelegt werden; wir antworten innerhalb von 14 Tagen. Über Beschwerden entscheidet ein Mensch.
>
> **Abo bei Sperre oder Löschung.** Sperren wir ein Konto länger als sieben Tage oder löschen wir es, erstatten wir den Anteil des bereits bezahlten Abos, der auf die
> nicht genutzte Zeit entfällt. Die Erstattung erfolgt über unseren Zahlungsdienstleister Paddle auf dem ursprünglichen Zahlungsweg.

### Nacrti poruka igraču (njemački)

- **Mjera (u igri / e-pošta):** „Dein Konto wurde eingeschränkt: {Maßnahme} bis {Datum}. Grund: {Grund}. Du bist damit nicht einverstanden? Schreib an {Adresse} – wir antworten innerhalb von 14 Tagen.“
- **Tvrda blokada (u igri):** „Dieses Konto ist bis {Datum} gesperrt. Grund: {Grund}. Beschwerde: {Adresse}.“
- **Brisanje:** „Dein Konto und deine Spieldaten wurden gelöscht. Rechnungen bewahrt unser Zahlungsdienstleister Paddle nach den gesetzlichen Fristen auf.“
- **Povrat:** „Wir erstatten dir {Betrag} € für die nicht genutzte Zeit deines Abos. Die Gutschrift kommt über Paddle auf dem ursprünglichen Zahlungsweg.“

## 8. Što slijedi u kodu (nakon potvrde pravila)

| Korak | Što |
|---|---|
| **c2a** | baza: stanje blokade na profilu (stupanj, razlog, do kada), `admin_sperre_setzen` / ukidanje s dnevnikom, istek sam od sebe; kartica igrača pokazuje stanje |
| **c2b** | učinak u igri: tiha (tablice liga, nasumični duel, pozivnice, prijedlozi odgovora, ime) i tvrda (početak vožnje i duela – Edge `fahrt` + baza; poruka u igri; novi tekstovi) |
| **c2c** | obavijest prijavljenom igraču u igri (razlog, rok, adresa za prigovor) |
| **c2d** | DSGVO: izvoz podataka igrača iz admina (JSON); brisanje s potvrdom imenom, prijedlog povrata, potvrda „Erstattung veranlasst“, dnevnik bez osobnih podataka |

## Odluke Kresimira (29. 11. 2026)

1. Adresa za prigovore, prijave i sve ostalo: **kontakt@wieweit.com** – jedina objavljena.
2. Razmjerni dio pretplate vraćamo **i kad igrač sam briše račun**.
3. Rokovi blokade 7 dana · 30 dana · trajno – u redu („ako je to normalno u tom svijetu“; usporedba u točki 1b).
4. Prijavljeni igrač uvijek dobiva obavijest s razlogom; bez obavijesti ostaju samo gosti (nemamo adresu).
5. I tiha i tvrda blokada.

## Otvoreno

- Odvjetnik: pregled točaka 1a, 4 i 7 (Sprint 50). Do tada alat radi po pravilima iz točke 3.
- Uvjeti moraju biti pokazani prije igranja (rečenica s poveznicom pri prvom pokretanju i pri prijavi) – bez toga blokada gosta nema ugovorni temelj. Sprint 50.
- Maloljetnici (dob, privola roditelja za račun) – nije obrađeno ovdje; pitanje za odvjetnika uz Datenschutzerklärung.
