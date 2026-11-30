# 45-02c2 – Blokada igrača, brisanje računa i povrat pretplate: pravila i postupak

Stanje: 29. 11. 2026 (razgovor Kresimir – Claude Code). **Prijedlog pravila – čeka potvrdu Kresimira; pravne točke čekaju odvjetnika.**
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

## 2. Tri mjere (od najblaže)

| Mjera | Što igrač osjeti | Kada |
|---|---|---|
| **A. Uklanjanje sadržaja** (ime, naziv lige) | ime postaje „Gast-…“, liga dobiva neutralan naziv | neprimjeren Spitzname ili naziv – prva mjera, uvijek prije blokade |
| **B. Tiha blokada** | igra normalno; drugi ga ne vide: nema ga u tablicama Freundesliga ni u nasumičnom duelu, ne može slati pozivnice, njegovi predloženi odgovori ne idu u moderaciju, ime mu je drugima „Gast-…“ | ponavljanje nakon mjere A; varanje (rezultat ne smije kvariti tuđe tablice) |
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
5. **Prigovor:** jedna adresa e-pošte (npr. `hilfe@wieweit.com`), odgovor u roku od 14 dana; odluku o prigovoru donosi čovjek. Admin može blokadu ukinuti jednim klikom (ulazi u dnevnik).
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
- **Kada vraćamo:** kad mi prekidamo uslugu (brisanje kao krajnja mjera, tvrda blokada dulja od 7 dana). Kad igrač sam briše račun: prijedlog – isto vraćamo razmjerni dio
  (jednostavnije i poštenije od rasprave); zakonsko pravo odustanka u prvih 14 dana rješava Paddle prema svojim uvjetima.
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
> unter [E-Mail-Adresse] Beschwerde eingelegt werden; wir antworten innerhalb von 14 Tagen. Über Beschwerden entscheidet ein Mensch.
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

## Otvorena pitanja za Kresimira

1. Adresa za prigovore i prijave (npr. `hilfe@wieweit.com`)?
2. Vraćamo li razmjerni dio i kad igrač **sam** briše račun (prijedlog: da)?
3. Rokovi blokade 7 / 30 dana / trajno – u redu?
4. Tko je odvjetnik i kada ide pregled (Sprint 50)? Do tada alat radi po pravilima iz točke 3.
