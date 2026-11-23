# 21a — Procjena UI/UX: nalazi i prijedlog sprintova 25+

> **Od 23. 11. 2026 (16:05) ovaj izvještaj je dio mape `A_Doku/AC_Sprint/Sprint21 - prva kontrola/`** (prije: `A_Doku/AC_Sprint/21a_UX_nalazi_i_sprintovi_25plus.md`).
> Pregled mape: `00_README.md`. Odluke nakon odjeljka 11 vode se u `02_Odluke_Kresimira.md`, zlatno pravilo 1.7 i stroži
> prolaz po tekstu u `03_…`, a nalazi po sprintovima u `25_…` do `31_…` (ondje je raspored mjerodavan).

> Claude, 23. 11. 2026, po `21_Sprint_VAZNO_UI_UX_procjena.md` (zlatna pravila, odjeljak 1). Dozvola Kresimira 23. 11. 2026:
> build, preglednik i snimke zaslona; „sve se može i smije mijenjati“.
> **Ovo je nalaz i prijedlog – u kodu igre ništa nije mijenjano** (jedina iznimka: dev-postavka u `next.config.mjs`, vidi 8). Odluke donosi Kresimir; podjela na sprintove je prijedlog Claudea.
> Snimke: `21a_snimke/` (u ovoj mapi) (37 slika, brojevi u zagradama upućuju na njih; 21–30 su iz drugog kruga – odjeljak 8, 31–37 iz trećeg – odjeljak 9).
> **Ocjena prema zlatnim pravilima: odjeljak 10.**

## 1. Što je pregledano i kako
- **Kako:** igra na Kresimirovom računalu (`localhost:3000`, prava dev-baza) u ugrađenom pregledniku, kao **novi gost** –
  prvi dolazak, cijela vožnja (8 pitanja), Tagesbilanz, Freunde, cijeli duel (15 pitanja), Karte, Mehr, Fahrgast, Hilfe,
  Regio liga kao gost, neispravna pozivnica. Širine 360 / 380 / 1280 px, svijetla i tamna tema.
- **Automatske provjere** (vlastita skripta u stranici): kontrast teksta po WCAG AA, veličina dodirnih površina (< 44 px),
  imena kontrola, naslovi, sitan tekst, vodoravno prelijevanje – na 6 prikaza × 2 teme.
- **Glavni zadaci korak po korak:** prvi dolazak, dnevna vožnja, duel.

### Nije pregledano (treba drugi krug)
| Što | Zašto | Što treba |
|---|---|---|
| ~~Reisen i Bahnhöfe (Worker)~~ | **pregledano 23. 11. u drugom krugu → odjeljak 8.4** | – |
| ~~Prikazi prijavljenog igrača~~, **duel udvoje**, **Freundesliga udvoje**, Abo, podaci | **pregledano 23. 11. → odjeljci 8.2, 8.3, 9.2, 9.4.** Ostalo: izvršeno preuzimanje i brisanje, Paddle-stranice, admin | Sprint 31 |
| ~~Vožnja u Regio ligi~~ | **odigrana 23. 11. u trećem krugu → odjeljak 9.3** | – |
| Pravi mobitel: tipkovnica, zvuk, brzina | emulacija to ne pokazuje | Kresimirov test + test s ljudima (21b) |
| Brzina (Lighthouse, Core Web Vitals) | dev-server nije mjerodavan | mjeriti na produkcijskom buildu (Sprint 07/08) |
| Njemački tekstovi (zvuče li prirodno) | treba izvorni govornik | 21b |

### Tragovi u dev-bazi (od ovog pregleda)
Gost „Fahrgast-15716593“: 1 službena vožnja 23. 11. (Köln → München, 578 km, s testnim unosima) i 1 otvoreni duel
(9 točnih, čeka protivnika, istječe za 24 h). Vide se u statistici Sprinta 22 kao +1 gost.
Drugi krug: vidi 8.7 (taj otvoreni duel odigrao je Kresimirov račun, 2 : 9).

## 2. Sažetak – pet najvažnijih stvari
1. **Novi igrač ne dobije objašnjenje igre.** Glavno pravilo („je seltener, desto weiter“) stoji ispod karte, izvan
   zaslona. (A1)
2. **Kraj prve vožnje – najvažniji trenutak – ima tri greške odjednom:** Bahnpunkte se ne prikažu, „Im Vergleich“ kaže
   pogrešno „nur zum Spaß“, a u bazi nema nijednog aktivnog Erfolga. (C1, C2, C6)
3. **Na mobitelu se nakon svakog odgovora mora skrolati do gumba „Nächste Frage“** – 8 puta po vožnji; u duelu slično. (B1, E2)
4. **Nakon vožnje igra završava u slijepoj ulici:** „Ergebnis teilen“ je na samom dnu (3,4 zaslona niže), duel se nigdje
   ne nudi, a duel je uopće skriven u sredini stranice „Freunde“. (C3, C4, D1)
5. **Tekstovi proturječe odluci „Regio besplatno“:** Mehr i Abo i dalje kažu „mit dem Abo“, izbornik liga pokazuje 🔒. (F1)

## 3. Što je dobro (ne dirati)
Izgled je čist i prepoznatljiv (karta, boje vozila, kartice gradova „Tach! Bonn“); prepoznavanje tipfelera radi lijepo
(„Gezählt als Liechtenstein – du hast Lichtenstein geschrieben“); odbijeni odgovor ima jasnu poruku i što dalje; pitanje u
duelu je pregledno; tamna tema je dosljedna; raspored na računalu (dva stupca) je dobar; igra bez registracije; odbrojavanje
do novih karata; fokus tipkovnice je vidljiv; slike imaju alt, `lang="de"`; nema vodoravnog prelijevanja na 360 px.

## 4. Nalazi
Težina: **4** katastrofa · **3** veći · **2** manji · **1** kozmetika. U zagradi pravilo iz odjeljka 1 zlatnih pravila.

### A. Prvi dolazak
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| A1 | **3** | Novi igrač vidi odmah „Woher fährst du?“ i tri kolodvora. Rečenica koja objašnjava igru („8 Fragen – je seltener deine Antwort, desto weiter …“) je ispod karte, na mobitelu ≈ 1000 px niže (01, 02). (1.6 onboarding, heuristika 10) | Pri prvom dolasku kratki uvod u 3 koraka s primjerom (pitanje → rijedak odgovor → brže vozilo → osvojena polja), „Los geht's“. Glavno pravilo u jednoj rečenici **iznad** izbora kolodvora. |
| A2 | 2 | Pomoć „?“ je duga stranica teksta bez gumba za povratak; naslov „Hinfahrt“ (Rückfahrt više ne postoji); ne spominje Duell, Bahnpunkte, Erfolge, Regio, zvuk (03). | Skratiti, dodati primjer i gumb „Zurück zum Spiel“; uskladiti sa stanjem igre. |
| A3 | 2 | Pojmovi bez objašnjenja: „Tagesdreieck“, „Felder“, u zaglavlju tijekom vožnje „2.099 km² · 4 %“ (04). (heuristika 2) | Kratki opis pri prvom pojavljivanju; u zaglavlju „erobert“ uz broj. |
| A4 | 2 | Prije svakog pitanja 5 s polje za unos je zaključano („Lies die Frage …“). Tko brzo čita, čeka 8 × 5 s. (Doherty, heuristika 7) | Dopustiti tipkanje odmah; vrijeme za čitanje neka samo ne troši 30 s. |
| A5 | 2 | „Dein Logo hier? Sponsor werden“ stoji na početnom zaslonu svakom novom igraču (02). (heuristika 8) | Maknuti s početnog zaslona; ostaviti u Tagesbilanzu i dodati u Mehr („Werben bei Wie weit?“). |

### B. Vožnja na mobitelu
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| B1 | **3** | Nakon odgovora gumb „Nächste Frage“ je na 856 px, a zaslon ima 800 px (minus navigacija 60 px) – skrolanje nakon svakog od 8 odgovora (05, 06). Na manjim mobitelima još gore. (Fitts, heuristika 7) | Gumb uvijek vidljiv: fiksno iznad donje navigacije ili odmah ispod retka s vozilom. |
| B2 | 2 | Okvir „Mit der nächsten Antwort“ (8 redaka) pokriva oko trećine karte i imena mjesta (05, 07). (heuristika 8, Miller) | Zatvoren po zadanom („Wie weit komme ich?“), otvara se dodirom; ili samo 3 retka. |
| B3 | **3** ? | Pitanje + polje + tipkovnica: polje je na ≈ 540 px; uz otvorenu tipkovnicu (oko 300 px) pitanje i polje vjerojatno ne stanu zajedno na manjem mobitelu. **Provjeriti na pravom mobitelu.** | U fazi pitanja sakriti traku karte i sitne oznake, polje odmah ispod pitanja. |
| B4 | 2 | Nakon Rakete gumb „Nächste Frage“ pojavio se tek nakon nekoliko sekundi (animacija vožnje), bez mogućnosti preskakanja. (heuristika 3, 7) | Gumb odmah; dodir preskače animaciju. |
| B5 | 2 | Nakon odgovora vidi se vozilo, ali ne i **koliko je odgovor bio rijedak** – a to je srž igre. (heuristika 1, 1.6 povratna informacija) | Uz vozilo kratko „selten / häufig“ ili postotak (ako se smije pokazati prije ponoći – odluka). |
| B6 | 1 | Zaglavlje tijekom vožnje na 380 px: „Wie weit?“ i „23.497 km² · 45 %“ se dodiruju. | Tijekom vožnje samo logo bez natpisa. |
| B7 | 1 | Legenda vozila: 8 stupaca na 380 px, imena se dodiruju („zu Fuß Fahrrad“), brojevi bez jedinice (02). | Manji natpisi ili 2 × 4; „+79 km“. |

### C. Tagesbilanz
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| C1 | **3** | **Greška:** odmah nakon vožnje nema bloka „+78 Bahnpunkte“; pojavi se tek nakon osvježavanja stranice (baza ih je izračunala – provjereno). Nagrada se ne vidi kad je najvažnija. (heuristika 1) | Učitati bodove tek kad je vožnja spremljena na serveru (ili ponoviti upit). |
| C2 | **3** | **Greška:** odmah nakon vožnje „Im Vergleich“ kaže „Du bist der erste Fahrgast heute … deine Fahrt nur zum Spaß, nicht in der Statistik“, a iznad piše „✅ Offizielle Fahrt gespeichert“ (09). Nakon osvježavanja ispravno („unter den ersten 2“). | Isto: osvježiti usporedbu nakon spremanja. |
| C3 | **3** | Stranica je duga 2740 px (3,4 zaslona); **„Ergebnis teilen“ je na samom dnu** (2443 px) (08–10). Dijeljenje je glavni izvor novih posjeta. (Fitts, heuristika 8) | Redoslijed: rezultat → **Teilen** → Bahnpunkte / Erfolg → usporedba → „Was jetzt?“ → Fahrtenbuch (zatvoren) → ostalo. |
| C4 | **3** | Nakon vožnje nema sljedećeg koraka: „Heute ist deine Fahrt vorbei“. Duel, Freundesliga i Regio lige se ne nude. (1.6 dnevna navika) | Blok „Noch Lust?“: ⚔️ Duell starten · 👥 Freunde einladen · Regio-Liga (uz prijavu). |
| C5 | 2 | Usporedba je prazna dok nema 20 vožnji („Ab 20 Fahrten …“). Na početku će to biti većina dana – glavni mamac igre ostaje prazan. | Niži prag ili zamjena: usporedba s vlastitim prosjekom / jučerašnjim danom svih igrača. |
| C6 | **3** | **Greška / podaci:** Fahrgast → Erfolge kaže „0 von 0 Erfolgen“ u obje kartice (15); baza za ovog igrača ne vraća nijedan Erfolg, ni „Erste Fahrt“ nije dodijeljen. Bahnpunkte i razine rade. | Provjeriti `select count(*), count(*) filter (where aktiv) from erfolge;` i ponovno pokrenuti `npm run supabase:erfolge`; naći zašto su se ugasili. |

### D. Navigacija i struktura
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| D1 | **3** | **Duel je skriven:** nalazi se u sredini stranice „Freunde“, ispod Freundesliga; u navigaciji ga nema (11). Za igrača bez prijatelja u igri to je jedini razlog da ostane nakon vožnje. (heuristika 6, Jakob) | Vlastito mjesto u navigaciji „⚔️ Duell“ (npr. umjesto „Karte“, koja ide u Fahrgast / Mehr) – odluka. |
| D2 | **3** | Prikazi (Heute, Freunde, Karte, Mehr, Fahrgast, Hilfe) ne ulaze u povijest preglednika. Tipka „natrag“ na mobitelu izlazi iz igre. (Jakob, heuristika 3) | Svaki prikaz dobije adresu (`?ansicht=…`) i unos u povijest. |
| D3 | 2 | 🔊 i 🌙 na mobitelu **nisu u zaglavlju** (skriveni), samo u Mehr → Darstellung. U Sprintu 24 napisao sam da je gumb u zaglavlju – na mobitelu to nije točno. | 🔊 na mobitelu u zaglavlje tijekom vožnje i duela (tamo zvuk svira). |
| D4 | 2 | Fahrgast ima 9 odjeljaka i 3159 px (prijava, Abo, Fahrtenbuch, Erfolge, Bilanz, ime, Heimat, podaci, pomoć). Skokovi na vrhu pomažu, ali to su dvije različite stvari. (Miller, Gestalt) | Podijeliti: **„Mein Spiel“** (Bilanz, Erfolge, Fahrtenbuch, Karte) i **„Konto“** (prijava, ime, Heimat, Abo, podaci). |
| D5 | 1 | Mehr: „Fahrplanänderungen“ staju 20. 11. (nema duela, bodova, zvuka); testni alati vidljivi (poznato, do objave); Impressum nedostaje (Sprint 07). | Dopuniti; „Werben“ kontakt. |

### E. Duell
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| E1 | **3** | Početak traži da igrač razumije dva pojma: „Zufälliger Gegner“ (traži online, „lass diese Seite offen“) i „Offenes Duell“, uz dva odlomka objašnjenja (12). (Hick, heuristika 8) | **Jedan gumb „Duell starten“:** igrač odmah igra; protivnika sustav nađe sam (tko je online ili tko dođe kasnije). |
| E2 | 2 | Nakon odgovora četiri objašnjenja guraju „Nächste Frage“ ispod donje navigacije (13) – skrolanje do 15 puta. | Gumb fiksno dolje; objašnjenje samo za točan i odabrani odgovor, ostala na dodir. |
| E3 | 2 | Kraj duela: dva odlomka teksta (14); nema „pošalji izazov prijatelju poveznicom“. | Kraće; gumb „Freund herausfordern“ (poveznica za WhatsApp) – i za rast posjeta. |
| E4 | 1 | Ime gosta „Fahrgast-15716593“ je dugo i lomi se u dva reda. | Kraće zadano ime (npr. „Fahrgast 4711“) i poziv da upiše nadimak. |
| E5 | 1 | Testno pitanje spominje „ICE“ (pravilo: bez marki). | Nestaje s testnim pitanjima; paziti u pravima. |

### F. Zastarjeli i nedosljedni tekstovi
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| F1 | **3** | **Regio besplatno** (odluka 23. 11.) nije provedeno u tekstovima: Mehr „Regio-Ligen … – mit dem Abo“ (16); Fahrgast → Abo „alle Regio-Ligen“; izbornik liga pokazuje 🔒; Fahrplanänderungen „Abo: alle Regio-Ligen“. Stranica Regio lige sama kaže „kostenlos“ (17). (heuristika 4) | Svugdje „kostenlos mit Konto“; umjesto 🔒 oznaka „mit Konto“ ili ništa. |
| F2 | 2 | Gostu piše „Du bist in 0 von 10 möglichen Freundesligen – mit dem Abo mehr“, iako bez računa ne može osnovati nijednu (11). | Gostu samo poziv na prijavu; granice tek prijavljenom. |
| F3 | 2 | Što Abo sada nudi? Nakon odluke o Regio ligama ostaje „cijeli Fahrtenbuch, više Freundesliga“ – tekst i ponuda nisu usklađeni. | Odluka Kresimira (tema „pretplata“ je odgođena) – do tada barem točan tekst. |
| F4 | 1 | Stranica Regio lige za gosta je prazna (samo tekst i dva gumba) (17). | Pokazati današnji trokut i kartu regije kao mamac. |

### G. Pristupačnost i izgled (automatske provjere)
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| G1 | 2 | **Kontrast, svijetla tema:** poveznice 3,5 : 1 (treba 4,5); žuti brojevi „+82 km“, odbrojavanje 3,9 : 1; „Stand: 14:53“ 2,8 : 1; podnožje 2,9 : 1; onemogućen gumb 2,9 : 1. Tamna tema: sitni „km²“ 3,45 : 1. (1.3) | Tamnije nijanse triju boja (poveznica, žuti tekst, sivi tekst) – jedna izmjena na jednom mjestu. |
| G2 | 2 | **Dodirne površine < 44 px:** gumbi u zaglavlju 34 × 34, izbornik liga 107 × 27, „Replay“ / „Kamera folgt“ 31–35 px, strelice kalendara, poveznice u tekstu 22 px. (Fitts) | Najmanje 44 px za sve gumbe; poveznice s većim razmakom. |
| G3 | 2 | **Sitan tekst:** natpisi donje navigacije 10,9 px, „Anzeige“ 9,9 px, podnožje 11 px. Starijim igračima premalo. | Najmanje 12 px, navigacija 12–13 px. |
| G4 | 2 | U CSS-u je petnaestak veličina slova između 0,7 i 1,35 rem (0,75 / 0,78 / 0,8 / 0,82 / 0,85 / 0,88 / 0,9 / 0,92 / 0,95 …). (heuristika 4, Gestalt) | Ljestvica od 5 veličina. |
| G5 | 2 | Nema naslova `h1`; „Heute“ ima samo dva `h3`. Čitači zaslona nemaju strukturu. | `h1` po prikazu, redom `h2` / `h3`. |
| G6 | 1 | Tamna tema: ikone 👥 i 👤 su tamne na tamnom (19). | Svjetlija podloga ikone ili vlastite ikone. |
| G7 | 1 | Logo sponzora u legendi je visok 14 px – nečitljiv (02); nakon odgovora 20 px (07). | U legendi samo „Anzeige“ + ime ili ništa; nakon odgovora 28–32 px. |

### H. Posjete (bilježim za Sprint 07, ali vrijedi znati sada)
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| H1 | **3** | Nema slike za pregled poveznice (`og:image`) – podijeljena poveznica u WhatsAppu izgleda golo. Nema `manifest` ni ikone za „Zum Home-Bildschirm“ – a dnevna igra živi od ikone na mobitelu. | Slika za dijeljenje, manifest, ikone. |
| H2 | – | Brzina nije mjerena (vidi 1). Podaci igre su umjereni (spiel.json 337 kB, karte.json 145 kB, fontovi lokalno 4 × 8 kB). | Lighthouse na produkcijskom buildu. |

## 5. Prijedlog sprintova (od 25)
Redoslijed po načelu: prvo greške, zatim ono što odlučuje hoće li se igrač vratiti, na kraju uređivanje.

| Sprint | Naziv | Sadržaj (nalazi) | Veličina |
|---|---|---|---|
| **25** | **Greške, netočni i suvišni tekstovi** | C1, C2 (Bahnpunkte i usporedba nakon vožnje), C6 (Erfolge), F1 (Regio besplatno svugdje), F2, A2 (Hilfe), D3 (🔊 na mobitelu), D5 (Fahrplanänderungen) + **cijeli odjeljak 7 (manje teksta)** osim onoga što ide s preslagivanjem u 28 i 29 | srednji |
| **26** | **Tok vožnje i duela na mobitelu** | B1, B2, B3, B4, B6, B7, A4, E2 – gumb uvijek vidljiv, manje zaklanjanja karte, raspored uz tipkovnicu | srednji |
| **27** | **Prvi dolazak** | A1, A3, A5, B5 – uvod u 3 koraka, pravilo iznad izbora, objašnjenje pojmova, „koliko je rijedak odgovor“ | srednji |
| **28** | **Tagesbilanz i „što sad?“** | C3, C4, C5, E3, H1 – novi redoslijed, Teilen gore, blok „Noch Lust?“, izazov prijatelju poveznicom, slika za dijeljenje | srednji |
| **29** | **Navigacija i Duell** | D1, D2, D4, E1, E4 – Duell u navigaciji, tipka natrag, Fahrgast u dva dijela, jedan gumb za duel | veći |
| **30** | **Pristupačnost i dosljedan izgled** | G1–G7, F4 – boje, 44 px, veličine slova, naslovi, logo sponzora | srednji |
| **31** | **Reisen i Bahnhöfe + ostatak pregleda** | drugi i treći krug odrađeni 23. 11. (odjeljci 8 i 9); ovdje ostaju K1, K4, K5, K6, N2, N3, N4 i još nepregledano (vidi 9.5) | manji |
| **21b** | **Test s 5 ljudi + njemački tekstovi** | nakon 25–30, s pravim pitanjima; nalazi → Sprint 32 | – |

Zatim po dogovorenom redu: 07 → 08.

**Dopuna 23. 11. (drugi i treći krug):** novi nalazi I, J, K, L, M, N raspoređeni su po istim sprintovima – tablice u 8.6 i 9.5.

## 6. Odluke Kresimira 23. 11. 2026
„Slažem se sa svime što si naveo“ – prihvaćeno:
1. Nalazi i **redoslijed sprintova 25 → 30** kako je predloženo (odjeljak 5); zatim 31, 21b, 07, 08.
2. **D1:** „Duell“ ide u donju navigaciju umjesto „Karte“; Karte u „Mein Spiel“ (Fahrgast).
3. **E1:** jedan gumb „Duell starten“ umjesto „Zufälliger Gegner“ + „Offenes Duell“.
4. **B5:** nakon odgovora pokazati koliko je odgovor rijedak.
5. **A4:** tipkanje dopušteno već tijekom 5 s čitanja.
6. **Novo (Kresimir):** „igra ima previše nepotrebnog teksta“ – još jedan prolaz samo po tekstu → odjeljak 7.
7. Drugi krug (Sprint 31): Kresimir pokreće Worker i sam se prijavljuje u ugrađenom pregledniku (kod za prijavu upisuje
   on, ne Claude).

**Još otvoreno:** C5 – što pokazati u usporedbi dok nema 20 vožnji (prijedlog Claudea: broj današnjih vozača +
usporedba s vlastitim prosjekom; prag spustiti na 10).

## 7. Prolaz po tekstu: što maknuti i što skratiti (Claude, 23. 11. 2026)
Povod: dojam Kresimira da igra ima previše nepotrebnog teksta. Izbrojao sam riječi po prikazu (mobitel, gost, bez
zaglavlja, navigacije i podnožja) i za svaki duži tekst predlažem brisanje ili kraću verziju.
**Njemačke kraće verzije su prijedlog** – konačno ih čita izvorni govornik (21b).

### 7.1 Pravila za tekst (prijedlog za zlatna pravila, novi odjeljak 1.7)
1. **Jedan blok = jedna rečenica, najviše 12 riječi.** Druga rečenica samo ako bez nje igrač pogriješi.
2. **Ne objašnjavati ono što zaslon već pokazuje** (gumb, brojač, odbrojavanje).
3. **Ne ponavljati:** ista obavijest jednom po zaslonu, ne uz svaki redak.
4. **Pravila, granice, privatnost i tehnika idu u „?“ ili iza „ⓘ“**, ne u tok igre.
5. **Ne govoriti iz kuta programera** („auf dem Server“, „von diesem Gerät“, „Stand 14:53“).
6. **Natpis umjesto rečenice** gdje god može („Noch keine Mitspieler.“).

### 7.2 Koliko teksta ima sada i cilj
| Prikaz | Riječi sada | Cilj | Glavni zahvat |
|---|---|---|---|
| Početni zaslon (prije vožnje) | ≈ 45 | ≈ 15 | jedna rečenica pravila gore; dupla uputa van |
| Tagesbilanz | 342 | ≈ 150 | Fahrtenbuch: pitanje tek na dodir; ponavljanja van |
| Freunde (gost) | 90 | ≈ 30 | natpisi umjesto rečenica |
| Duell – početak | ≈ 95 | ≈ 5 | jedan gumb (E1) |
| Duell – kraj | ≈ 65 | ≈ 12 | jedna rečenica |
| Karte | 42 | ≈ 28 | fusnota iza ⓘ |
| Mehr | 405 | ≈ 80 | opisi uz gumbe van; Fahrplanänderungen zatvorene |
| Fahrgast | 252 | ≈ 120 | svaki odjeljak jedna kratka rečenica |
| Hilfe „So funktioniert's“ | 238 | ≈ 90 | 5 točaka; ostalo u „Mehr Details“ |
| **Ukupno** | **≈ 1570** | **≈ 530** | oko trećine današnjeg teksta |

### 7.3 Tekst po tekst
**Početni zaslon**
| Sada | Prijedlog |
|---|---|
| „Wähle zuerst deinen Startbahnhof – die anderen beiden sind deine möglichen Ziele.“ + sivi gumb „Wähle deinen Startbahnhof“ (isto dvaput) | Tekst van; ostaje gumb. |
| „8 Fragen – je seltener deine Antwort, desto weiter Richtung Ziel. Jedes Feld, in das dein Zug einfährt, gehört dir. Mehr: So funktioniert's“ (ispod karte) | Gore, iznad izbora: **„8 Fragen. Seltene Antworten bringen dich weiter.“** |
| „Dein Logo hier? Sponsor werden“ | Van s početnog zaslona (A5). |

**Pitanje i odgovor**
| Sada | Prijedlog |
|---|---|
| Opis ispod pitanja koji ponavlja pitanje („Nenne eine Musikrichtung“ → „Musikrichtungen und -genres.“) | Prikazati samo kad dodaje ograničenje (npr. „außerhalb Deutschlands“). |
| „„Frankreich“ ist nicht auf der Liste. Nach der Fahrt kannst du eine Antwort zur Prüfung einreichen.“ | **„„Frankreich“ zählt nicht – versuch's noch mal.“** Uputa o provjeri jednom, u Tagesbilanzu. |
| „✓ Gezählt als Liechtenstein – du hast „Lichtenstein“ geschrieben.“ | **„✓ Liechtenstein (statt „Lichtenstein“)“** |
| „Erobert: 5.426 km² 10 % von 51.785 km²“ ispod karte + isto u zaglavlju | Jednom (zaglavlje). |
| Okvir „Mit der nächsten Antwort“ – 8 redaka | Zatvoren po zadanom (B2). |
| Kartica grada („Tach! Bonn – Beethovens Geburtsstadt …“) | **Ostaje** – to je šarm igre; najviše 2 retka, ostalo na dodir. |

**Tagesbilanz**
| Sada | Prijedlog |
|---|---|
| „✅ Offizielle Fahrt gespeichert · Stand: 14:50“ | **„✅ Gespeichert“** |
| „Du bist unter den ersten 2 Fahrgästen heute. Ab 20 Fahrten siehst du hier, wie weit die anderen gekommen sind. Offizielle Fahrten heute: 2 · Stand 14:53“ | **„Du bist Fahrgast Nr. 2 heute.“** + ono što se odluči za C5. |
| „📱 Deine Fahrten auf allen Geräten – mit E-Mail anmelden, ohne Passwort.“ | **„Fahrten sichern“** + gumb „Anmelden“; tek od druge vožnje. |
| „Tippe auf einen Halt für die Frage und deine Antwort. Alle gültigen Antworten siehst du nach Mitternacht.“ | **„Tippe auf einen Halt. Alle Antworten gibt's nach Mitternacht.“** |
| U svakom od 8 redaka: tekst pitanja + „Alle 58 gültigen Antworten siehst du nach Mitternacht.“ | Redak: vozilo · mjesto · +km · odgovor. Pitanje tek na dodir; rečenica o ponoći van (stoji gore). |
| „Heute ist deine Fahrt vorbei – morgen gibt es neue Fahrkarten und neue Fragen.“ | Van – gore već piše „Neue Fahrkarten in 9 h“. Umjesto toga blok „Noch Lust?“ (C4). |

**Freunde**
| Sada | Prijedlog |
|---|---|
| „Spiel jeden Tag mit Freunden, Familie oder Kollegen: alle fahren dieselbe Fahrt, eure Freundesliga zeigt, wer am weitesten gekommen ist.“ | **„Gleiche Fahrt, eigene Tabelle – spiel mit Freunden.“** |
| „Freundesligen gründen und Freunde einladen kannst du mit einem Konto (E-Mail). Jetzt anmelden“ | Gumb **„Anmelden und Freundesliga gründen“**. |
| „Du bist in 0 von 10 möglichen Freundesligen – mit dem Abo mehr.“ | Gostu van (F2); prijavljenom mali brojač „2 / 10“. |
| „Oder fordere jemanden aus Deine Mitspieler heraus. 1 von 5 Duellen laufen gerade.“ | Van – gumb ⚔️ stoji uz svakog Mitspielera; granica se spominje tek kad je dosegnuta. |
| „Sobald jemand deiner Freundesliga beitritt, erscheint er hier – das sind deine Freunde im Spiel.“ | **„Noch keine Mitspieler.“** |
| „Dein Online-Status ist aus. Ändern“ | U Konto. |

**Duell**
| Sada | Prijedlog |
|---|---|
| Početak: „Gesucht wird unter Spielern, die gerade online sind. Lass diese Seite offen …“ + „Niemand online? Starte ein offenes Duell: …“ (≈ 95 riječi) | Jedan gumb **„Duell starten“**, bez teksta (E1). |
| „Runde 1 von 5 – wähle ein Gebiet. Danach kommen gleich 3 Fragen, je 20 Sekunden.“ | **„Runde 1 von 5 · wähle ein Gebiet“** (20 s pokazuje brojač). |
| Nakon odgovora objašnjenje uz sva 4 odgovora | Samo uz točan odgovor; ostala na dodir (E2). |
| Kraj: „Offenes Duell: Sobald jemand einen Gegner sucht, bekommt er deine Fragen (noch 24 Std.) …“ + „Du musst hier nicht warten: …“ (≈ 65 riječi) | **„Fertig – 9 von 15. Wir melden uns, sobald dein Gegner gespielt hat.“** |

**Karte**
| Sada | Prijedlog |
|---|---|
| „Ein Feld zählt zu dem Bundesland, in dem der größte Teil seiner Fläche liegt.“ | Iza „ⓘ“. |

**Mehr**
| Sada | Prijedlog |
|---|---|
| „Anmeldung mit E-Mail, Abo, Fahrtenbuch, deine Bilanz, Name im Spiel, Heimat und deine Daten.“ | Van – gumb govori dovoljno. |
| „Wie das Tagesdreieck, die Fahrt und die Wertung funktionieren.“ | Van. |
| „Die Bundesliga ist kostenlos. Regio-Ligen: eigene Bahnhöfe und Karte je Region, 6 Fragen – mit dem Abo.“ | **„Regio-Ligen: kostenlos mit Konto.“** (i netočno je – F1) |
| Fahrplanänderungen: 3 otvorena unosa (≈ 60 riječi) + 14 starijih | Zatvoreno po zadanom; jedan redak po unosu. |
| „Test (Prototyp)“, „Alle gespeicherten Fahrten löschen“ | Van prije objave (poznato). |

**Fahrgast**
| Sada | Prijedlog |
|---|---|
| „Mit deiner E-Mail meldest du dich an oder legst ein Konto an – wir schicken dir einen Code. Kein Passwort, kein Newsletter. Ohne Anmeldung spielst du als Gast auf diesem Gerät.“ (30) | **„E-Mail eingeben, Code bekommen – fertig. Kein Passwort.“** |
| „1 offizielle Fahrt. Tippe auf einen Tag. Die Zahl im Tag sind deine Kilometer.“ | **„Tippe auf einen Tag (Zahl = km).“** |
| „0 von 0 Erfolgen erreicht. Tippe auf einen erreichten Erfolg, um ihn als Abzeichen neben deinem Namen zu zeigen (bis zu 3).“ | **„3 von 50 erreicht“**; uputa o značkama tek kad postoji barem jedan Erfolg: „Tippe auf einen Erfolg, um ihn als Abzeichen zu tragen (max. 3).“ |
| „Gezählt werden deine offiziellen Fahrten auf dem Server – bisher nur von diesem Gerät. Mit deiner E-Mail siehst du sie auf allen Geräten.“ | Van (poziv na prijavu već postoji). |
| „So sehen dich andere in deinen Freundesligen. Deinen echten Namen fragen wir nie. Ohne Spitzname heißt du Fahrgast-15716593.“ | **„So sehen dich andere. Deinen echten Namen fragen wir nie.“** |
| „Mitspieler aus deinen Freundesligen sehen dann 🟢, wenn du gerade spielst. Standard: aus.“ | **„Mitspieler sehen 🟢, wenn du spielst.“** |
| „Freiwillig. Wir speichern nur den Bahnhof und/oder den Ort mit Bundesland bzw. Kanton – keine Adresse, keine Postleitzahl.“ | **„Freiwillig – nur Bahnhof oder Ort, keine Adresse.“** |
| „Alles, was der Server über dich speichert: Fahrgast-Name, Heimat, deine offiziellen Fahrten und Antworten.“ | **„Alles, was wir über dich speichern.“** |
| Abo-tekst (33 riječi) | Ovisi o odluci F3. |

**Hilfe „So funktioniert's“** (238 → ≈ 90 riječi)
Pet točaka, sve ostalo u zatvorenom „Mehr Details“ (Raketen i Blitzer, kako računamo kilometre, provjera odgovora,
Freundesligen, Duell, Bahnpunkte):
1. „Wähle Start und Ziel.“
2. „8 Fragen, je 30 Sekunden – rate, so oft du willst.“
3. „Je seltener deine Antwort, desto weiter fährst du.“
4. „Jedes Feld auf deiner Strecke gehört dir. Gewertet wird die eroberte Fläche.“
5. „Pro Tag zählt eine Fahrt.“

### 7.4 Gdje se to radi
Čista brisanja i kraćenja (početni zaslon, pitanje, Freunde, Karte, Mehr, Fahrgast, Hilfe) idu u **Sprint 25**.
Fahrtenbuch-redak i blok „Noch Lust?“ idu u **28**, duel-tekstovi u **26 / 29** (zajedno s E1 i E2). Prikazi prijavljenog
igrača, Reisen i Bahnhöfe dobivaju isti prolaz u **Sprintu 31**.

## 8. Drugi krug: duel udvoje, prijavljeni igrač, Reisen i Bahnhöfe (Claude, 23. 11. 2026, 15:15–15:30)
> Kresimir se sam prijavio u ugrađenom pregledniku (`localhost:3000`) i pokrenuo Worker (`127.0.0.1:8787`). Treći prozor
> `127.0.0.1:3000` = zaseban gost (druga adresa → zasebna pohrana preglednika). Širina 380 × 800 px.
> Snimke 21–30 u `21a_snimke/`. Oznake nalaza: **I** duel udvoje, **J** prijavljeni igrač, **K** Reisen i Bahnhöfe.
> **Jedina promjena u kodu:** `B_App/web/next.config.mjs` – u `allowedDevOrigins` dodan `"127.0.0.1"` (bez toga dev-server
> ne pušta drugu adresu; vrijedi samo za `next dev`). Kopija prije: `web/_tmp/sprint21a-vorher-2026-11-23/next.config.mjs.txt`.

### 8.1 Što je odigrano
1. Prijavljeni → „Zufälliger Gegner“ → dobio otvoreni duel gosta iz prvog kruga → 15 pitanja → **2 : 9 verloren** (21).
2. Gost traži protivnika („Suche Gegner … 49 s“, 22) → prijavljeni klikne „Zufälliger Gegner“ → par nađen za < 5 s →
   oba potvrde „Mitspielen“ → gost bira područje i igra 5 rundi, prijavljeni čeka (23) → igra → **5 : 5 unentschieden**.
3. Prijavljeni → „Revanche“ → odigra 15 pitanja (24) → gost dobije crvenu brojku i traku „Du bist dran“ → otvori izazov
   (25) → **Ablehnen** → oba vide ishod.
4. Prijavljeni: Freundesliga (dan, Monat) (26), Fahrgast (Konto, Abo, Fahrtenbuch s danom (27), Erfolge, Bilanz (28), ime,
   Heimat, podaci). Worker: Reisen, dan 22. 11. (29), popis Bahnhöfe, Bahnhof Neuruppin (30).

**Što radi dobro (ne dirati):** par se nađe odmah; pregled rundi s ✓ / ✗ za oba igrača je jasan; rok „noch 24 Std.“
svugdje vidljiv; crvena brojka + traka „Du bist dran“ na Freunde; bodovanje ranga je razumno (2 : 9 → −16, 5 : 5 → ±1);
odbijanje i povlačenje rade; Fahrtenbuch-kalendar (km, lige, ⚔️) čitljiv; **sponzor ostaje uz staru vožnju** (logo +
„ANZEIGE“ uz Schnellzug u arhivi – Sprint 23 radi); Reisen i stranica dana su čiste, sa slikama i jednim jasnim gumbom;
nigdje vodoravnog prelijevanja.

### 8.2 I — Duel udvoje
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| I1 | **3** | **Greška:** igrač koji **sam odbije** izazov vidi „*Fahrgast-95819178 hat die Herausforderung abgelehnt.*“ – a odbio je on. Ispod mu se nudi „Revanche“ i poziv u ligu. (`Duell.tsx:440` ne razlikuje tko je odbio.) | Tko je odbio: „Du hast abgelehnt.“ bez Revanche. Izazivač: „X hat abgelehnt.“ + „Anderen Gegner suchen“. |
| I2 | 2 | Tekst za „Teilen“ kod poraza uvijek kaže „**knapp** verloren“ – i kod 2 : 9 (`Duell.tsx:571`). | „knapp“ samo kod razlike ≤ 2; inače „… 2 : 9 verloren. Wer fordert mich heraus?“ |
| I3 | 2 | Oba igrača kliknu „Zufälliger Gegner“, pa oba **još jednom** potvrđuju „Mitspielen? (noch 27 s)“. Onome tko je upravo kliknuo to je drugi klik za istu odluku. (heuristika 7, Hick) | Uz E1 (jedan gumb): potvrdu traži samo onaj tko čeka dulje od ~20 s; tko je upravo kliknuo, ulazi odmah. |
| I4 | 2 | „Živi“ duel nije živ: drugi igrač 1–3 min gleda stranicu dok prvi igra svih 15 pitanja; stranica se osvježava svakih 15 s, pa „Los geht’s“ kasni još do 15 s nakon što je prvi gotov (izmjereno: nakon 10 s još staro stanje, nakon 20 s novo). (23) (Doherty: > 400 ms bez povratne informacije) | **Manje:** dok čeka, „X spielt · Runde 2 von 5“ i osvježavanje svakih 3–5 s na toj stranici. **Veće (odluka):** drugi igra rundu čim je prvi završi (po rundama, ne nakon svih 5). |
| I5 | 2 | Nakon odigranog izazova piše „**Fertig!**“ i odmah ispod jedini gumb „**Zurückziehen**“ (24) – glavna radnja nakon završetka je povlačenje. (heuristika 5 – sprečavanje greške) | „Fertig – X ist dran (noch 24 Std.)“; „zurückziehen“ kao mala poveznica na dnu. |
| I6 | 1 | Popis duela: „Verloren · Rang -16“, „Unentschieden · Rang +1“ – čita se kao „rang −16“; rezultat je u drugom redu. | „Verloren 2 : 9 · −16“ (pravi minus), sve u jednom redu. |
| I7 | 1 | Prvi igrač bira područje u svakoj rundi i može 5× izabrati isto (odigrao sam 5× Geografie). | Odluka: izabrano područje ne nudi se u sljedećoj rundi (raznolikije, pravednije protivniku). |
| I8 | 1 | Crvena brojka „1“ na Freunde svijetli i igraču dok sam igra svoj duel. | Brojka = samo „netko čeka na tebe“, ne duel koji upravo igram. |
| I9 | 2 | Nakon **svakog** duela, i protiv slučajnog protivnika, najviše mjesta zauzima poziv u vlastitu Freundesligu (odlomak + izbornik lige + gumb) (21). | Jedan red „X in Freundesliga einladen ›“; izbor lige tek nakon dodira. |
| I10 | 2 | **Tekst** (isti prolaz kao odjeljak 7): pet zaslona duela udvoje ima ≈ 225 riječi objašnjenja; ime protivnika ponavlja se do 3× u jednom odlomku; dvije gramatičke greške. | Vidi 8.5 – cilj ≈ 45 riječi. |

### 8.3 J — Prijavljeni igrač
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| J1 | **3** | **Fahrtenbuch – dan na mobitelu je raspadnut** (27): pitanje je podebljano i najveće, „+82 km“ i „1 · Flugzeug · Alternative“ slijepljeni su u „+82 km1 · Flugzeug“, a igračev odgovor – ono što ga zanima – najsitniji je na kraju. Dva dana vožnji = 1580 px. | Redak: vozilo · **odgovor** · km desno; pitanje sitno ispod, u jednom redu. (Zajedno s kraćenjem retka iz 7.3 → Sprint 28.) |
| J2 | 2 | Fahrgast kod prijavljenog počinje s „Konto“ i velikim gumbom „**Abmelden**“; Erfolge su na 1200 px, Bilanz na 1660 px; stranica 3363 px, 492 riječi. | Potvrđuje D4: „Mein Spiel“ (Bilanz, Erfolge, Fahrtenbuch) gore; „Konto“ (prijava, Abo, ime, Heimat, podaci) zasebno, Abmelden na dnu. |
| J3 | 2 | Brojevi si proturječe: Fahrtenbuch „**6** offizielle Fahrten in allen Ligen“, Bilanz ispod „**3** Offizielle Fahrten“ (po svemu broji samo izabranu ligu – Bundesliga 17., 18. i 23. 11. – a to nigdje ne piše). | Naslov „Deine Bilanz · Bundesliga“ ili zbroj svih liga. |
| J4 | 2 | „**0 von 0 Erfolgen**“ i kod igrača s 411 Bahnpunkte – potvrđuje C6; značke se ne mogu pregledati dok tablica `erfolge` nije napunjena. | Kao C6 (provjera + `npm run supabase:erfolge`). |
| J5 | 1 | Blok Bahnpunkte lomi se u tri reda: „411 Bahnpunkte / · Stufe / Bus“ (28). | „411 Bahnpunkte“ u jednom redu, „Stufe Bus“ ispod. |
| J6 | 1 | Freundesliga – dan (26): datum piše dvaput; „‹“ ostaje u gornjem redu, a datum i „›“ padaju u novi; ruta je odrezana („Neuruppin → Köln · …“). | Jedan red „‹ Mo., 23.11. ›“, ispod „1 von 2 gefahren“; ruta u drugom redu retka. |
| J7 | 1 | Gramatika: „Dazu 1 Fahrt „nicht offiziell“ … – **zählen** nicht.“ → „zählt nicht“. „Zurück zu „Zuhause““ (Heimat) ne kaže što radi. | Ispraviti; „Heimat löschen“. |
| J8 | 1 | Prijavljeni igrač bez nadimka svugdje je „Fahrgast-95819178“ (liga, duel, tablica) – igra ga nigdje ne pozove da upiše ime. Uz E4. | Nakon prijave ili prvog ulaska u ligu jedno pitanje: „Wie sollen dich deine Freunde sehen?“ |
| J9 | 1 | Abo: „Abo aktiv · Monatsabo 3,99 € · Gekündigt zum 20. Dezember 2026“ – jasno. | Tekst uskladiti s F1 (što Abo još donosi). |

### 8.4 K — Reisen i Bahnhöfe (Worker)
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| K1 | 2 | Popis Bahnhöfe: 252 poveznice, 6512 px, **bez tražilice**; „Heute im Tagesdreieck“ je odlomak s 18 poveznica. | Polje „Bahnhof suchen“ (filtrira popis u pregledniku); Tagesdreieck kao 6 redaka, po jedan za ligu. |
| K2 | 1 | Stranica dana: uz pitanja stoje interne oznake „H1 … H8“ (`worker/src/seiten.ts:271`). | „Frage 1“ ili bez oznake. |
| K3 | 1 | Bahnhof – Steckbrief: „(Wikidata Q16085, Stand 31.12.2025)“ uz svaki podatak. | Jedan sitni red na dnu: „Daten: Wikidata, Stand 31.12.2025“. |
| K4 | 1 | Bahnhof je danas u Tagesdreieck, a statistika kaže „0 × im Tagesdreieck“ (broje se samo završeni dani). | „heute zum 1. Mal“ ili ubrojiti današnji dan. |
| K5 | 1 | Reisen: „16. November · Tag 909“ – testni dan u dev-bazi. | Očistiti prije objave (07). |
| K6 | 1 | Na Reisen i Bahnhof stranicama prijavljeni igrač izgleda odjavljen (👤 bez ✓, nema izbornika lige). | Mali skript koji znak prijave čita iz pohrane preglednika (bez poziva serveru). |

### 8.5 Tekst duela udvoje i prikaza prijavljenog (dopuna odjeljka 7.3)
| Gdje | Sada | Prijedlog |
|---|---|---|
| Kraj duela | „Revanche: Du spielst zuerst neue Fragen, X bekommt sie danach.“ + „X ist in keiner deiner Freundesligen. Lade X ein – dann spielt ihr täglich zusammen **und kannst du** X jederzeit herausfordern.“ (30 riječi, greška u redu riječi) | Gumbi „Revanche“ i „Teilen“ bez objašnjenja; jedan red „X in Freundesliga einladen ›“ |
| Traženje protivnika | dva odlomka, ≈ 55 riječi („Gesucht wird unter Spielern … Lass diese Seite offen …“, „Niemand online? Starte ein offenes Duell …“) | Nestaje s E1. Do tada: „Suche Gegner … 49 s“ + gumb „Ohne Warten spielen“ |
| Čekanje | „X spielt gerade seine Fragen – danach bist du dran.“ + „Du musst hier nicht warten: Sobald X fertig ist, siehst du eine rote Zahl bei 👥 Freunde. Tippe auf eine Runde unten, um deine Fragen und Antworten anzusehen.“ (≈ 38) | „X spielt · Runde 2 von 5. Danach bist du dran – du musst nicht warten.“ |
| Primljeni izazov | „X hat schon gespielt und fordert dich zum Duell heraus: 5 Runden, je 3 Fragen. Du bekommst dieselben Fragen – spiel, wann du willst, 20 Sekunden pro Frage, Pausen zwischen den Fragen sind erlaubt. Das Ergebnis seht ihr beide, sobald du fertig bist.“ + „noch 24 Std. Zeit zum Antworten.“ (≈ 48) | „X fordert dich heraus: 15 Fragen, je 20 Sekunden.“ · Annehmen · Ablehnen · „noch 24 Std.“ |
| Početak runde | „Runde 1 von 5 – wähle ein Gebiet. Danach kommen gleich 3 Fragen, je 20 Sekunden; X bekommt später genau dieselben.“ / „Runde 1 von 5 · Alltag. Je Frage 20 Sekunden ab dem Start – zwischen den Fragen kannst du unterbrechen und später weiterspielen.“ (≈ 42) | „Runde 1 von 5 – wähle ein Gebiet.“ / „Runde 1 von 5 · Alltag“ + „Los geht’s“ |
| Popis duela | „Oder fordere jemanden **aus Deine Mitspieler** heraus. 2 von 5 Duellen laufen gerade.“ (padež) | „2 von 5 Duellen laufen.“ |
| Freunde (prijavljen) | „2 von 20 eigenen Freundesligen. Bis 100 Mitglieder pro Liga.“ + „Du bist in 2 von 50 möglichen Freundesligen.“ | Maknuti; granicu reći tek kad je dosegnuta |
| Fahrgast · Konto | „Angemeldet als … Deine offiziellen Fahrten sind auf allen Geräten gespeichert.“ + „Nach dem Abmelden spielst du auf diesem Gerät als Gast weiter. Deine Fahrten bleiben in deinem Konto gespeichert.“ | „Angemeldet als …“ · Abmelden |
| Fahrtenbuch · uvod | „6 offizielle Fahrten in allen Ligen (B = Bundesliga, N/O/W/S/By = Regio). Tippe auf einen Tag. Die Zahl im Tag sind deine Kilometer.“ | „6 Fahrten · Zahl = Kilometer“ |
| Erfolge | „0 von 0 Erfolgen erreicht. Tippe auf einen erreichten Erfolg, um ihn als Abzeichen neben deinem Namen zu zeigen (bis zu 3).“ | „3 von 24 Erfolgen“; uputa tek kad postoji prvi: „Tippe für ein Abzeichen (max. 3).“ |
| Bilanz | „Gezählt werden deine offiziellen Fahrten auf dem Server.“ | Maknuti |

### 8.6 Kamo s nalazima (dopuna odjeljka 5)
| Sprint | Dodati |
|---|---|
| **25** greške i tekstovi | I1, I2, I6, J3, J5, J7, K2, K3 + tekstovi iz 8.5 koji su čisto kraćenje |
| **26** tok na mobitelu | I5, J6 |
| **28** Tagesbilanz i „što sad?“ | J1 (Fahrtenbuch-dan) |
| **29** navigacija i Duell | I3, I4, I7, I8, I9, J2, J8 (uz E1, D4) |
| **31** (novi sadržaj) Reisen i Bahnhöfe + ostatak pregleda | K1, K4, K5, K6; što je nakon trećeg kruga još nepregledano → 9.5 |

**Odluke koje čekaju Kresimira (novo):** I4 – čekanje u živom duelu (samo bolji prikaz ili igra po rundama);
I7 – smije li se isto područje birati više puta.

### 8.7 Tragovi u dev-bazi (drugi krug)
- Račun Kresimira (prijavljen): 3 nova duela – 2 : 9 izgubljen (protiv „Fahrgast-15716593“), 5 : 5 neriješen i odbijena
  Revanche (oba protiv „Fahrgast-29348332“); **Rang 1000 → 985**; duel 23. 11. vidi se u Fahrtenbuchu.
- Novi gost „Fahrgast-29348332“: 1 duel (5 : 5), Rang 999, bez vožnje.
- Nisu dirani: dva otvorena izazova Kresimira (prema „Fahrgast-71330955“ i „Fahrgast-32608477“), lige, ime, Heimat, Abo.
  Nijedna liga nije osnovana, nijedna pozivnica poslana, nijedna vožnja odigrana.

## 9. Treći krug: Freundesliga udvoje, Regio vožnja, Abo i podaci (Claude, 23. 11. 2026, 15:33–15:45)
> Povod: Kresimir – „treba pregledati i ovo što još nisi pregledao i kako stojimo prema zlatnim pravilima“.
> Isti prozori kao u odjeljku 8 (prijavljeni `localhost:3000`, gost `127.0.0.1:3000`), 380 × 800 px. Snimke 31–37.
> Oznake: **L** Freundesliga udvoje, **M** Regio vožnja, **N** Abo, podaci, admin. U kodu ništa nije mijenjano.

### 9.1 Što je odrađeno
1. Prijavljeni: Freunde → „Freundesliga gründen“ → ime „UX-Test“ → liga stoji, s gumbom za pozivnicu i kodom.
2. Gost otvara poveznicu `…/?einladung=KOD` (31) → upiše ime → „Mitspielen“ → tablica lige (32). Organizator: ✕ uz
   člana → pitanje (33) → **Abbrechen** (član nije uklonjen).
3. Prijavljeni: izbornik lige → Regio West → Minden → Saarlouis (34) → 6 pitanja (35) → Tagesbilanz (36).
4. Abo: prikaz u igri + cijeli kod (`Abo.tsx`). Podaci: pitanje prije brisanja otvoreno kod gosta (37) i zatvoreno s
   „Abbrechen“; kod preuzimanja i brisanja pročitan.

**Namjerno nije izvršeno:** „Endgültig löschen“ (trajno brisanje), „Meine Daten herunterladen“ (spremilo bi datoteku na
računalo), Paddle-stranica „Zahlung & Rechnungen“ (vanjska stranica, otvara se umjesto igre). **Admin** nije gledan u
pregledniku: treba pokrenut poslužitelj (`:8090`) i Kresimirova prijava s drugim faktorom.

**Što radi dobro (ne dirati):** osnivanje lige = ime + jedan dodir; pozivnica se otvara kao kartica na vrhu, s imenom
lige, poljem za nadimak i dva gumba; ulazak bez registracije u jednom dodiru; ✕ ima 44 × 44 px i pitanje prije
uklanjanja; promjena lige u dva dodira; Regio ima vlastitu kartu i vožnja se uredno sprema; brisanje podataka ima dva
koraka, crveni gumb, „Abbrechen“ prvi i jasno „lässt sich nicht rückgängig machen“; otkaz pretplate je jedan gumb iste
veličine kao „Zahlung & Rechnungen“ i vodi ravno na obrazac otkaza.

### 9.2 L — Freundesliga udvoje
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| L1 | 2 | Pozivnica glasi „**Fahrgast-95819178** lädt dich in die Freundesliga „UX-Test“ ein“ (31) – prijatelja poziva broj, ne osoba. Pojačava J8. | Prije prve pozivnice jedno pitanje „Wie sollen dich deine Freunde sehen?“; u pozivnici nadimak. |
| L2 | 2 | Novi član, čim uđe, iznad tablice čita „Ältere Tage und die ganze Liga-Geschichte gibt es mit dem Abo. Zum Abo“ (32). Prva rečenica u ligi je prodaja – i nije usklađena s F1 / F3. | Pokazati tek kad dodirne „Gestern“ ili stariji dan. |
| L3 | 2 | Nakon ulaska nema sljedećeg koraka: redak „Testgast · noch nicht“, bez gumba. (heuristika 6) | U vlastitom retku gumb „Heutige Fahrt starten“. |
| L4 | 1 | Organizatoru naslov ostaje „UX-Test · 1 Mitglied“, a tablica ispod već pokazuje „1 von 2 gefahren“. | Broj članova uzeti iz iste tablice. |
| L5 | 2 | Uklanjanje člana (33): pitanje se pojavi ispod gumba „Freunde einladen“, ne uz redak; **„Ja“ je glavni žuti gumb**, „Abbrechen“ sporedni. (heuristika 5) | Pitanje u retku člana; „Entfernen“ neutralno ili crveno, „Abbrechen“ glavni. |
| L6 | 1 | Kartica pozivnice ima ≈ 45 riječi („Jeden Tag dieselbe Fahrt wie alle in der Bundesliga – in eurer Freundesliga seht ihr …“, „Dein Name in der Tabelle (Spitzname – nicht dein echter Name):“, „Ohne Namen erscheinst du als …“). | „Gleiche Fahrt, eigene Tabelle. Kostenlos, ohne Anmeldung.“ + polje „Dein Spitzname“. |
| L7 | 1 | Izbornik lige: „✓ heute gefahren“ stoji uz Bundesligu i Regio West, ali ne uz Regio Nord, koja je danas vožena (Fahrtenbuch pokazuje N) – oznaka se čita iz preglednika, ne iz računa. (heuristika 1) | Oznaku uzeti s poslužitelja za prijavljenog igrača. |

### 9.3 M — Regio vožnja (prijavljen, 380 px)
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| M1 | **3** | Gumb za dalje nakon odgovora, položaj na zaslonu visine 800 px: **832 · 1167 · 856 · 735 · 832 px**, „Zur Tagesbilanz“ 988 px. Vidljiv bez skrolanja bio je jednom u šest pitanja; nakon Rakete je zaslon i pol niže (kartice prijeđenih mjesta). Jača potvrda B1. | Kao B1: gumb fiksno iznad donjeg ruba; kartice mjesta ispod njega. |
| M2 | **3** | C1 i C2 ponovljeni kod **prijavljenog** igrača: nakon vožnje nema bloka Bahnpunkte, a pod „✅ Offizielle Fahrt gespeichert“ piše „Du bist der erste Fahrgast heute … deine Fahrt nur zum Spaß, nicht in der Statistik“ (36). Nije samo problem gosta. | Kao C1 / C2 (Sprint 25). |
| M3 | 2 | U Tagesbilanzu prijavljenog igrača, između usporedbe i karte, stoji cijeli blok računa: „Angemeldet als … Deine offiziellen Fahrten sind auf allen Geräten gespeichert.“ + gumb „**Abmelden**“ + još jedna rečenica. Odjava usred rezultata. (heuristika 8) | Van iz Tagesbilanza; račun samo u „Konto“. |
| M4 | 1 | Sadržaj, ne sučelje: 4 od 6 Regio pitanja nose primjere u samom pitanju („… (z. B. Mais, Raps, Kartoffel, Zuckerrübe)“). Pitanje zauzme 3–4 retka, a primjeri su upravo najčešći odgovori. | Za autore pitanja: primjeri u opis ispod pitanja ili bez njih. |
| M5 | 1 | Duga imena („Gummersbach“) dodiruju rub gumba u izboru triju kolodvora (34). | Manja slova za duga imena ili prijelom. |
| M6 | 1 | Tagesbilanz 2728 px, „Ergebnis teilen“ na 2430 px, 401 riječ – potvrda C3 i odjeljka 7. | Kao C3. |

### 9.4 N — Abo, podaci, admin
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| N1 | 2 | Abo-tekstovi proturječe odluci „Regio besplatno“ na pet mjesta u `Abo.tsx`: „Alle Regio-Ligen und dein ganzes Fahrtenbuch sind offen“, „Mit dem Abo: alle Regio-Ligen …“, proba „Wähle eine Regio-Liga“, „deine Heimat-Liga gibt es mit dem Abo“, „Regio … · 🏠 mit Abo“. Proširuje F1 / F3. | Dok nema odluke o pretplati (F3): igraču bez pretplate blok Abo ne prikazivati; postojećem samo stanje i dva gumba. |
| N2 | 1 | Nakon otkaza piše „Gekündigt zum 20. Dezember 2026“, bez mogućnosti „Abo fortsetzen“. | Poveznica „Doch behalten“ (preko Paddlea). |
| N3 | 2 | Pitanje prije brisanja računa ne kaže što biva s **aktivnom pretplatom** ni s **ligama koje igrač organizira**. | Dodati po rečenicu samo kad vrijedi: „Dein Abo endet sofort.“ / „Deine Freundesligen gehen an das nächste Mitglied.“ (provjeriti što poslužitelj stvarno radi). |
| N4 | 1 | „Zahlung & Rechnungen“ i „Abo kündigen“ otvaraju Paddle u **istom** prozoru – igrač napušta igru; povratak ovisi o Paddleovoj stranici (nije provjereno). | Provjeriti u Sprintu 31; po potrebi novi prozor. |
| N5 | – | Admin: interni alat za jednu osobu, nije gledan u pregledniku. | Najniži prioritet; pregled kad Kresimir otvori admin u ugrađenom pregledniku. |

### 9.5 Kamo s nalazima (dopuna 8.6)
| Sprint | Dodati |
|---|---|
| **25** greške i tekstovi | M2 (uz C1, C2), M3, L4, L6, N1 |
| **26** tok na mobitelu | M1 (uz B1), M5, L5 |
| **28** Tagesbilanz i „što sad?“ | L3, M6 |
| **29** navigacija i Duell | L1 (uz J8, E4), L2, L7 |
| **31** ostatak | N2, N3, N4; izvršiti preuzimanje i brisanje na testnom gostu; Paddle-stranice; admin |
| autori pitanja | M4 |

### 9.6 Tragovi u dev-bazi (treći krug)
- Račun Kresimira: nova Freundesliga **„UX-Test“** (kod WFAF3K, 2 člana) i **službena vožnja Regio West 23. 11.**
  (Minden → Saarlouis, 300 km do Cochema, 80 %) s pripadajućim Bahnpunkte.
- Gost „Fahrgast-29348332“ sada se zove **„Testgast“** i član je lige „UX-Test“.
- Ništa nije obrisano ni preuzeto; pretplata, Heimat i ime nisu dirani.

## 10. Kako stojimo prema zlatnim pravilima (Claude, 23. 11. 2026)
> Ocjena po `21_Sprint_VAZNO_UI_UX_procjena.md`, odjeljak 1, na temelju sva tri kruga (odjeljci 4, 8, 9).
> 🟢 dobro · 🟡 djelomično · 🔴 slabo · ⚪ nije mjereno. Ocjena je stručna procjena, ne mjerenje; u zagradi nalazi koji je nose.
> **Jedan nalaz ima težinu 4 (katastrofa): O1 – pad igre pri povratku iz Regio lige u Bundesligu (odjeljak 11.2), pronađen nakon ove ocjene.**

**Zbroj: 🟢 4 · 🟡 15 · 🔴 6 · ⚪ 1.** Svih šest crvenih ima svoj sprint (25–30). Uz to jedna greška težine 4 (O1) – prva stavka Sprinta 25.

### 10.1 Nielsenovih 10 heuristika (1.1)
| # | Pravilo | Stanje | Zašto | Sprint |
|---|---|---|---|---|
| 1 | Igrač vidi što se događa | 🟡 | Dobro: „Gespeichert“, brojači, odbrojavanje, rok duela. Loše: odmah nakon vožnje krivo stanje (C1, C2, M2), čekanje u duelu (I4), oznaka ✓ iz preglednika (L7). | 25, 29 |
| 2 | Jezik igrača | 🟡 | Dobro: „du“, kartice gradova. Loše: pojmovi bez objašnjenja (A3), „auf dem Server“, „Stand 15:36“, „H1“, „Wikidata Q16085“ (7.1, K2, K3). | 25, 27 |
| 3 | Kontrola i izlaz | 🔴 | Tipka „natrag“ izlazi iz igre (D2); animacija se ne može preskočiti (B4); pomoć bez povratka (A2). Dobro: odustajanje i povlačenje postoje svugdje. | 26, 29 |
| 4 | Dosljednost | 🟡 | „Regio besplatno“ protiv Abo-tekstova (F1, N1); 6 protiv 3 vožnje (J3); petnaestak veličina slova (G4); zaglavlje na Reisen bez znaka prijave (K6). | 25, 30 |
| 5 | Sprječavanje grešaka | 🟡 | Dobro: prepoznavanje tipfelera, dva koraka prije brisanja, pitanja prije izlaska iz lige. Loše: „Zurückziehen“ kao jedini gumb nakon završetka (I5), „Ja“ kao glavni gumb za uklanjanje (L5), krivi tekst nakon odbijanja (I1). | 25, 26 |
| 6 | Prepoznavanje umjesto pamćenja | 🔴 | Duel skriven u sredini „Freunde“ (D1); nakon vožnje i nakon ulaska u ligu nema sljedećeg koraka (C4, L3); slova B / N / O treba pamtiti. | 28, 29 |
| 7 | Brzi putevi | 🟡 | 5 s zaključanog polja (A4), dvostruka potvrda u duelu (I3), skrolanje do gumba (B1, M1). Dobro: Enter šalje odgovor, liga u dva dodira. | 26, 29 |
| 8 | Jednostavnost | 🔴 | ≈ 1570 riječi u igri + ≈ 225 u duelu udvoje (7.2, I10); Tagesbilanz 2700 px, Fahrgast 3363 px (C3, J2); okvir od 8 redaka preko karte (B2). | 25, 28, 29 |
| 9 | Jasne poruke o greškama | 🟢 | Odbijen odgovor, neispravna pozivnica i tipfeler imaju jasnu poruku i što dalje. | – |
| 10 | Pomoć gdje treba, kratka | 🟡 | Pomoć postoji, ali je duga i zastarjela (A2); nema uvoda pri prvom dolasku (A1). | 25, 27 |

### 10.2 Zakoni iz psihologije sučelja (1.2)
| Pravilo | Stanje | Zašto | Sprint |
|---|---|---|---|
| Fitts (veliko i blizu) | 🔴 | Gumb za dalje ispod ruba zaslona 5 od 6 puta (M1, B1); „Teilen“ na dnu (C3); gumbi zaglavlja 34 px (G2). Dobro: glavni gumbi su veliki. | 26, 28, 30 |
| Hick (manje izbora) | 🟡 | Tagesdreieck s tri kolodvora je uzoran. Loše: dva pojma za početak duela (E1), izbor lige nakon svakog duela (I9). | 29 |
| Jakob (kao druge stranice) | 🟡 | Navigacija dolje, račun gore desno – dobro. Tipka „natrag“ ne radi kako se očekuje (D2). | 29 |
| Miller (grupirati) | 🟡 | Fahrgast ima 9 odjeljaka (D4, J2); Tagesbilanz miješa rezultat, račun i arhivu (M3). | 28, 29 |
| Doherty (< 0,4 s) | 🟡 | Odgovori u vožnji djeluju trenutno (nije mjereno). Loše: do 15 s čekanja u duelu (I4), animacija prije gumba (B4). | 26, 29 |
| Gestalt (blizina, sličnost) | 🟡 | Kartice i razmaci su uredni. Loše: raspadnut redak u Fahrtenbuchu (J1), prelomi (J5, J6), pitanje daleko od retka (L5). | 26, 28 |

### 10.3 Pristupačnost – WCAG 2.2 AA (1.3)
| Pravilo | Stanje | Zašto | Sprint |
|---|---|---|---|
| Kontrast 4,5 : 1 | 🔴 | Poveznice 3,5 : 1, žuti brojevi 3,9 : 1, podnožje 2,9 : 1 (G1). | 30 |
| Tipkovnica i čitač zaslona | 🟡 | Dobro: vidljiv fokus, alt, `lang`, imena kontrola, obavijesti uživo u duelu. Loše: nema `h1` (G5); rezultat odgovora u vožnji ne najavljuje se čitaču (u `components/spiel` nema `aria-live`). Nije isprobano s pravim čitačem. | 30 |
| Ne samo boja | 🟢 | ✓ / ✗ uz boju, vozila imaju sliku i ime, lige slovo. | – |
| „Smanji pokrete“ | 🟡 | CSS to poštuje na tri mjesta; animacija vožnje i Replay (JavaScript) ne provjeravaju postavku. | 30 |
| BFSG (zakon) | otvoreno | Provjeriti prije objave vrijedi li izuzeće za male tvrtke (Claude nije pravnik). | 07 |

### 10.4 Platformske smjernice (1.4)
| Pravilo | Stanje | Zašto | Sprint |
|---|---|---|---|
| Apple HIG / Material | 🟡 | Dobro: donja navigacija, sigurni rub zaslona, kartice. Loše: dodirne površine 27–35 px (G2), tekst 10–11 px (G3). | 30 |

### 10.5 Brzina – Core Web Vitals (1.5)
| Pravilo | Stanje | Zašto | Sprint |
|---|---|---|---|
| < 2,5 s, < 200 ms, bez skakanja | ⚪ | Na dev-poslužitelju mjerenje ne vrijedi. Poznato: podaci igre umjereni (H2); blok Bahnpunkte dolazi naknadno i pomiče stranicu (C1). | mjeriti Lighthouseom na buildu za objavu (07 / 08) |

### 10.6 Igre posebno (1.6)
| Pravilo | Stanje | Zašto | Sprint |
|---|---|---|---|
| Prvi dolazak | 🔴 | Pravilo igre je ispod karte, izvan zaslona; nema uvoda (A1). | 27 |
| Povratna informacija na svaku radnju | 🟡 | Dobro: vozilo, animacija, zvuk, ✓ / ✗. Nedostaje: koliko je odgovor rijedak (B5), bodovi odmah nakon vožnje (C1), Erfolge „0 von 0“ (C6, J4). | 25, 27 |
| Dnevna navika bez pritiska | 🟢 | Serija bez prijetnji, mirno odbrojavanje do novih karata, nema lažne hitnosti. (Slabost je slijepa ulica nakon vožnje – C4 – ne pritisak.) | 28 |
| Bez manipulativnih obrazaca | 🟢 | Otkaz jednim gumbom, proba bez podataka o plaćanju i „es wird nichts abgebucht“, brisanje u dva koraka, igra bez registracije, sponzor označen „ANZEIGE“. Paziti: prodaja kao prva rečenica u ligi (L2), „Sponsor werden“ na početnom zaslonu (A5). | 25, 29 |

### 10.7 Glavni zadaci korak po korak (odjeljak 2 zlatnih pravila)
| Zadatak | Koraci | Gdje zapinje |
|---|---|---|
| Prvi dolazak | 0 uvoda | ne zna pravilo (A1) |
| Dnevna vožnja | start → cilj → „Abfahrt“ → 8 (6) odgovora | skrolanje do gumba (B1, M1); kraj bez sljedećeg koraka (C4) |
| Prijava | e-pošta → kod | obrazac viđen; slanje i unos koda radi Kresimir, nije promatrano |
| Osnivanje lige | Freunde → gründen → ime → „Gründen“ | glatko |
| Ulazak u ligu | poveznica → ime → „Mitspielen“ | glatko; zatim nema „vozi sad“ (L3) |
| Duel | Freunde → skrol → „Zufälliger Gegner“ → „Mitspielen“ → područje | skriven (D1), dva pojma (E1), dvostruka potvrda (I3), čekanje (I4) |
| Otkaz pretplate | Fahrgast → Abo → „Abo kündigen“ | u igri glatko (kod); Paddleov obrazac nije otvoren |

### 10.8 Što još nedostaje do potpune procjene
1. **Lighthouse / axe** na buildu za objavu (brzina i automatska pristupačnost) – 07 / 08.
2. **Pravi mobitel:** tipkovnica uz pitanje (B3), zvuk, brzina – Kresimirov test.
3. **Test s 5 ljudi** i čitanje njemačkih tekstova – 21b.
4. Ostatak iz 9.5 (Sprint 31): izvršeno preuzimanje i brisanje na testnom gostu, Paddle-stranice, admin.

## 11. Odluke Kresimira i dopune nakon trećeg kruga (23. 11. 2026, 15:50–16:00)

### 11.1 Odluke i što još čeka
1. **Trajno brisanje testnog gosta:** dozvoljeno („da naravno“) → izvršeno, vidi 11.3.
2. **I7 – izbor područja u duelu (odluka Kresimira):** isto područje se ne smije birati više puta i ne treba ga ni nuditi:
   „ako je jednom ponuđeno, ne pojavljuje se više“.
   *Napomena Claudea:* područja je 9 (Geografie, Natur & Tiere, Essen & Trinken, Sport, Kultur & Medien, Wissen & Technik,
   Alltag, Bunt gemischt, Regional), a 5 rundi × 3 ponude = 15. Doslovno „jednom ponuđeno – nikad više“ zato staje nakon
   treće runde. Izvedivo: **odigrano područje se više ne nudi**, a u svakoj rundi prednost imaju područja koja još nisu
   bila ponuđena (dok ih ima). Čeka potvrdu Kresimira.
3. **I4 – čekanje u živom duelu:** pitanje nije bilo jasno; objašnjeno u razgovoru, odluka čeka.
4. **Pravila za tekst (7.1) kao zlatno pravilo 1.7:** Kresimir tražio objašnjenje; dano u razgovoru, odluka čeka.
5. I dalje otvoreno: C5 (usporedba ispod 20 vožnji) i početak Sprinta 25.

### 11.2 Novi nalaz: igra se ruši pri povratku iz Regio lige u Bundesligu
| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| O1 | **4** | **Pad stranice:** prijavljeni igrač u izborniku lige prijeđe iz Regio lige (West, Ost) natrag u **Bundesligu** → „This page couldn’t load“. Ponovljeno **3 od 3 puta**; nakon ponovnog učitavanja stranice igra radi. Greška: `Cannot read properties of null (reading 'n')` u `lib/erkennen.ts:111` (`indexBauen`), pozvano iz `Partie.tsx:138` – u popisu odgovora pitanja nalazi se prazan unos. Smjer Bundesliga → Regio radi; gost koji se sa zaključane Regio stranice vrati gumbom „Zur Bundesliga“ ne ruši igru. Uzrok nije utvrđen (Bundesliga-vožnja toga dana bila je završena; nije isprobano s nezavršenom). | **Prvo u Sprintu 25:** naći uzrok; do tada `indexBauen` neka preskoči prazne unose, a igra dobije zaštitu od pada (poruka + „Neu laden“ umjesto prazne stranice). |

Ovo sam u trećem krugu previdio: nakon vožnje u Regio West vratio sam ligu na Bundesligu i nisam provjerio stranicu.
Zato rečenica „nijedan nalaz nema težinu 4“ iz odjeljka 10 više ne vrijedi – ispravljena je.

### 11.3 Brisanje podataka – izvršeno na testnom gostu „Testgast“
**Radi:** nakon „Endgültig löschen“ igra se vrati na početak s porukom „Gelöscht ✓ … Du spielst jetzt als neuer Fahrgast.“
i gumbom „OK“; u pregledniku ostaje samo nova gostujuća prijava; kod organizatora liga „UX-Test“ opet ima 1 člana.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| N6 | 1 | Gostu piše „Dein **Konto** und alle deine Fahrten sind entfernt“, iako račun nije imao. | Gostu: „Dein Profil und alle deine Fahrten sind gelöscht.“ |
| N7 | 1 | Kod protivnika se završeni dueli s obrisanim igračem zovu „**Offenes Duell** · Unentschieden · 5 : 5“ i „Offenes Duell · abgelehnt“. | „Gelöschter Fahrgast“ umjesto „Offenes Duell“. |

„Meine Daten herunterladen“ i dalje nije izvršeno (sprema datoteku na računalo) – ostaje za Sprint 31.

### 11.4 Kamo s nalazima i tragovi u dev-bazi
- **Sprint 25:** O1 (prvo), N6, N7. Sprint 29: I7 prema odluci iz 11.1.
- Dev-baza: gost „Testgast“ (bivši „Fahrgast-29348332“) je obrisan; u trećem prozoru sada je novi prazan gost.
  Liga „UX-Test“ (1 član) i vožnja Regio West ostaju u Kresimirovom računu.
