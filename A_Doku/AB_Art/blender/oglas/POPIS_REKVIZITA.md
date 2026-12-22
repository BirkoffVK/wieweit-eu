# Oglasi Wie weit? - što nam nedostaje (okoline i rekviziti)

18. 12. 2026. Izvor: 8 slika iz Nano Banane (likovi na slikama nisu bitni, gledamo okolinu i propse) + karta.
Cilj: sve scene snimiti iz Blendera (bez AI oznake na TikToku i Meti). Sve se radi proceduralno, u stilu vozila
(`vozila/vozila_lib.py`): čiste plohe, blago zaobljeni rubovi, low-poly drveće i oblaci, tople boje.

## Pravila izrade modela (obavezno za svaki novi model)

**Bez z-fightinga** (18. 12. 2026, nakon treperenja biljke, pročelja i vrata):

1. Dvije plohe **nikad u istoj ravnini** ako se preklapaju, ni kad se ne vide (unutarnje plohe, dna na tlu).
   - Dijelovi jedan ispred drugoga (okvir → vrata → staklo → kvaka): svaki sloj barem **4-6 mm** ispred prethodnoga.
   - Letvice i prečke malo kraće ili uže od stakla / vrata ispod njih (npr. `h - 0.006`), da im krajevi ne padnu u ravninu ruba.
   - Dna: zid, vrata i okviri počinju 1-1,5 cm iznad dna sokla, svaki na svojoj visini.
   - Zemlja u tegli niže od ruba; tegla šuplja (biljka `DB_Biljka`).
   - Ponovljeni dijelovi (pruge tende) se samo dodiruju, ne preklapaju; susjedni naizmjence 2-4 mm deblji ili ispred.
   - **Tende (19. 12.):** najniži rub (volan) uvijek iznad glave najvišeg lika (127, oko 1,4 m svijeta) s razmakom. `ulica.tenda_dio` nagib 12° (bio 22°), gornji rub 3,40 (kafić bio 3,35, izlozi 3,25) - rub kafića 1,83 m svijeta (bio 1,575); `kafic_unutra.tenda` pad 0,15 (bio 0,45). Kitovi UL i KU izgrađeni, z-fight 0.
2. **Instance u nizu** (kuće, stolovi, police) slažu se po stvarnoj širini s razmakom većim od svega što strši (vijenci kuća 17,5 cm sa svake strane → `ulica.SIRINE`, `RAZMAK_KUCA = 0.45`).
3. **Provjera prije spremanja**: `kompleti/provjeri_zfight.py` mora javiti 0 za svaki novi model (`blender -b <scena>.blend --python provjeri_zfight.py -- <početak imena>`); za nizove kuća i `kompleti/provjeri_kuce.py`.
4. Nakon izmjene kita: `bash kompleti/obnovi_sve.sh` (sve scene i filmovi, bez rendera).

## Što već imamo

| Što | Gdje |
|---|---|
| Parna lokomotiva + tender, moderni vlak (4 kola), autobus, auto, bicikl, avion, raketa + rampa | `vozila/*.blend` |
| Pruga s tucanikom i pragovima (24 m) | `vozila/pozornica.py` |
| Cesta s isprekidanom crtom, rubnik, pločnik | `vozila/pozornica_cesta.py` |
| Karta DACH s prugama, gradićima i vlakićem | `scena1_karta_vlak.blend` |
| 33 lika s kosturom i licem | `LKU/A_Art/Likovi3/blend/` |
| Sve zajedno | `scena_oglas_sve.blend` |
| **Finalni modeli** (21. 12.): likovi FL100/107/127, predmeti FP001-FP015, karta FK01 - zamjenjuju modele u kitovima i filmovima | `finalni/`, katalog `KATALOG_FINALNIH.md` |

## Scene sa slika

| # | Scena | Slika |
|---|---|---|
| S1 | Stari kolodvor, parni vlak, nadstrešnica | 1, 4 |
| S2 | Seoski put, bicikl | 2 |
| S3 | Mali kolodvor, moderni vlak | 3 |
| S4 | Gradska ulica, stajalište autobusa | 5 |
| S5 | Kafić uz more (Dalmacija) | 6 |
| S6 | Prigradska ulica, kuća i auto | 7 |
| S7 | Unutrašnjost vagona | 8 |
| K | Karta po kojoj se voze sva vozila | - |

## Što nedostaje - po kompletima

Kompleti su složeni tako da se jedan predmet koristi u više scena. Stupac „Scene“ pokazuje gdje se treba.

### A. Priroda i nebo (opće, prvo) - IZRAĐENO 18. 12.

Izrađeno u `kompleti/priroda.py` + `kompleti/priroda.blend` (izložba: `kompleti/izlozba_priroda.py`, slike `kompleti/renderi/priroda_*.png`).
Predmeti su kolekcije u `PR_Kit` (koriste se kao instance): 3 okrugla drva, 2 jele, 2 masline, 4 grma (2 cvjetna) i visoki grm `PR_Grm_Veliki` (19. 12., EP01: 1,7 × 2,2 m modela = 1,5 m svijeta, viši od svih likova; slaže se od više instanci), 3 busena trave,
3 vrste tulipana, 3 vrste cvjetića, 4 kamena, 3 oblaka; funkcije `brijeg`, `tlo`, `more`, `nebo`, `instanca`, `rasprsi`. Mjerilo MJ = 0,686 (svijet likova).

| Predmet | Scene | Napomena |
|---|---|---|
| Low-poly drvo (2-3 vrste: okrugla krošnja, čunjasto, maslina) | S1-S6, K | krošnja od nekoliko izlomljenih kugli, smeđe deblo |
| Grm, busen trave, cvijeće (tulipani, sitno cvijeće) | sve | razbacivanje po površini |
| Kamenčići | S2 | uz put |
| Brežuljci u pozadini (valovit teren) | S1-S3, S7 (kroz prozor) | 2-3 sloja, svjetlija boja u daljini |
| Low-poly oblaci | sve vanjske, S7 | |
| Nebo (plavi gradijent) | sve vanjske | sadašnji svijet je krem - za scene treba plavo nebo |
| More (voda), daleki otok | S5 | jednostavna voda s blagim valovima |

### B. Kolodvor (najviše scena: S1, S3, K) - IZRAĐENO 18. 12.

Izrađeno u `kompleti/kolodvor.py` + `kompleti/kolodvor.blend` (izložba i složeni kolodvor: `kompleti/izlozba_kolodvor.py`, slike `kompleti/renderi/kolodvor_*.png`).
Kolekcije u `KO_Kit`: KO_Peron, KO_Peron_Sredina, KO_Nadstresnica, KO_Zgrada (natpis KOLODVOR - tekst se mijenja), KO_Sat, KO_Svjetiljka, KO_Klupa,
KO_Kolica, KO_Koferi, KO_VozniRed, KO_Kiosk, KO_Tunel, KO_Zardinjera, KO_StupMreze, KO_TelegrafskiStup, KO_Ograda, KO_Kolosijek; žice: `zice(kol, tocke)`.
U stvarnim metrima x MJ; peron 0,55 iznad tračnice, rub 1,65 od osi pruge. Nije rađeno: stube perona, oglasna ploča (vozni red je tu).

| Predmet | Napomena |
|---|---|
| Peron: popločenje, rub perona (bijela crta), stube | pločnik iz `pozornica_cesta` kao početak |
| Nadstrešnica: lijevani željezni stupovi s ukrasnim konzolama, drveni krov | S1, slika 4 |
| Zgrada kolodvora: žbuka/cigla, lučni prozori, vrata, natpis KOLODVOR (tekst po jeziku) | |
| Kolodvorski sat na stupu s konzolom | S1, S3 |
| Stara ulična svjetiljka (fenjer) | S1, S3, S4, S5, S6 |
| Klupa (drvo + lijevano željezo) | S1, S3, S4 |
| Kolica za prtljagu s kutijama i koferima | S1 |
| Ploča s voznim redom, oglasna ploča | S1, S3 |
| Blagajna / kiosk (kućica s prozorčićem) | S3 |
| Tunel (portal od kamena) | S1 |
| Žardinjere s cvijećem | S1, S6 |
| Kontaktna mreža: stupovi i žice | S3, slika 4 |
| Telegrafski stupovi sa žicama | S2, S7 |
| Ograda (drvena seoska, s letvicama) | S2, S3, S6 |

### C. Vozila - dopune (vagoni i para IZRAĐENI 18. 12.: `vozila/putnicki_vagoni.py`, spremljeno u `vozila/parna_lokomotiva.blend`, kolekcija PutnickiVagoni; Vagon_1..3 crveni/zeleni/žuti, para PL_Para_* animirana po frameu)

| Predmet | Napomena |
|---|---|
| Putnički vagoni za parnu lokomotivu (crveni, zeleni, žuti, s prozorima i vratima) | S1, slika 4 |
| Para / dim iz dimnjaka (low-poly oblačići, animirani) | S1 |
| Bicikl u mjerilu likova (i manji dječji) | S2, S3, S4 |
| Mali ribarski brodići, jedrilica | S5 |

### D. Ulica i grad (S4, S6) + SC_01 i SC_03 - IZRAĐENO 18. 12.

Kit `kompleti/ulica.py` (kolekcija UL_Kit): 5 kuća (UL_Kuca_Kafic, _Roza, _Krem, _Zuta, _Plava - boja, prizemlje izlog/lučno/kafić, tenda, škure, cvijeće),
UL_Cesta (kolnik + rubnici + pločnici), UL_Prijelaz, UL_Plocnik, UL_Stanica (staklena nadstrešnica, klupa, znak BUS), UL_StalakBicikl, UL_OkvirStabla,
UL_Stolica, UL_StolOkrugli, UL_StolOkrugliMramor, UL_StolCetvrtasti, UL_Salica, UL_Vazica, UL_TeglaGrm, UL_Terasa, UL_Stupic, lanac().
Scene (svaka svoja datoteka, gradi ih `kompleti/run_scena.py` u pozadinskom Blenderu iz `scene_ulica.py`):
`kompleti/SC_01_City_Bus_Stop.blend` i `kompleti/SC_03_Cafe_Terrace.blend`; kamere CAM_16x9_* i CAM_9x16_*, slike `kompleti/renderi/16x9_sc0*`, `9x16_sc0*`.
Autobus x 1,82, bicikl na skali MJ (model je u stvarnim metrima), po jedan lik iz LKU-a za mjerilo. Nije rađeno: prigradska kuća s trijemom, ograda od letvica, poštanski sandučić (S6).

| Predmet | Napomena |
|---|---|
| Gradske zgrade 2-3 kata u bojama, s izlozima i tendama | S4 (niz fasada, može samo prednja strana) |
| Stajalište autobusa: staklena nadstrešnica, klupa, znak | S4 |
| Pješački prijelaz, oznake na cesti | S4 |
| Prigradska kuća: trijem sa stupovima, ograda trijema, dvoslivni krov, garaža | S6 |
| Ograda od letvica (picket), poštanski sandučić | S6 |
| Cvjetne gredice, travnjak | S6 |

### E. Dalmatinska riva (S5)

| Predmet | Napomena |
|---|---|
| Kamena riva, kameni zid, bitva | |
| Kamene kuće s kupama kanalicama, škure | |
| Okrugli stol (mramorna ploča), drvene sklopive stolice | |
| Suncobran | |
| Šalica s tanjurićem, čaša vode, mobitel | sitni rekviziti |
| Teglice s pelargonijama, maslina u teglici, bugenvilija | |

### F. Unutrašnjost vagona (S7)

| Predmet | Napomena |
|---|---|
| Kutija vagona: drveni pod, zidovi, strop s rebrima | |
| Drvene klupe sa sjedalima, stolić uz prozor | |
| Police za prtljagu (mesing) s torbama | |
| Prozori s krajolikom koji prolazi (animirana pozadina) | |
| Stropne svjetiljke, grijalica, kofer na podu | |

### G. Rekviziti u ruci (sve scene)

Kofer (više boja), ručna torba, ruksak, karta za vlak, mobitel, šalica kave.

### K. Karta - dopune - IZRAĐENO 18. 12.

Izrađeno u `kompleti/karta_dopune.py` (`izgradi()`), u sceni "Karta" u `scena_oglas_sve.blend`, kolekcija "Karta_Dopune"; slike `kompleti/renderi/karta_*.png`.
**Karta je povećana 100 puta**: sve je vezano na prazni objekt `Karta_Mjerilo` (skala 100) - veličina cijele karte mijenja se tim jednim brojem.
DACH je sada oko 750 m, AT 562 m. Stare pruge i stari vlakić ZAMIJENJENI 18. 12. (`zamijeni_pruge_i_vlak()`): kolosijek u stvarnoj veličini
(KD_Nasip, KD_Pragovi, KD_Tracnice) uzduž svih pruga; naš parni vlak + 3 vagona (kolekcija KD_Vlak, x 1,82) vozi po KD_Ruta_Vlak s animacijom
starog vlakića (ključevi na ParnaLok.001, ostali prate driverom, kotači se okreću). Stari objekti samo skriveni; Trag (žuta traka) sužen na 5,6 m;
okrugli kolodvori spušteni na razinu nasipa.
Putanje za vozila (Follow Path): KD_Put_Bicikl (Frankfurt-Heidelberg), KD_Put_Autobus (Frankfurt-Würzburg), KD_Put_Auto (Frankfurt-Stuttgart-München),
KD_Let_Avion (zračna luka zapadno od Frankfurta - Beč), KD_Let_Raketa (rampa kod Cuxhavena, izlazi s karte). Ceste 5 m, biciklistički put, Alpe sa snijegom,
brežuljci, šume (stabla iz kompleta A u stvarnoj veličini), pribadače odredišta (Wien, Bern, Hamburg, Berlin, München).
Ideja (Kresimir): karta kao igraća ploča na velikom stolu; male scene na istoj karti s istim objektima i likovima, zoom kamere.

Sadašnja karta ima samo pruge i gradiće. Da bi se po njoj vozila sva vozila, treba još:

| Predmet | Napomena |
|---|---|
| Ceste na karti (za autobus i auto) | uže trake, druga boja od pruga |
| Biciklistički put | kratka, isprekidana trasa |
| Zračna luka (pista) i let aviona (luk iznad karte, sjena na tlu) | |
| Lansirna rampa na karti i let rakete (najdalje, izlazi s karte) | jackpot |
| Drveće, brda, jezera na karti | iz kompleta A, umanjeno |
| Oznake odredišta (pribadača ili zastavica) | da se vidi „koliko daleko“ |

### L. Uređaji s ekranom iz igre - IZRAĐENO 18. 12.

- `kompleti/uredjaji.py`, kit **EK_Kit**: EK_Telefon (leži), EK_Telefon_Stoji, EK_Tablet (na stalku), EK_Tablet_Lezi, EK_Laptop.
- Ekran = zasebna ploha s UV-om, materijal `EK_Ekran_<vrsta>` svijetli slikom ili videom iz `oglas/ekrani/` (upute: `ekrani/UPUTA.md`).
- Isti ekran dobili su monitor `UR_Racunalo` (monitor.png) i televizor `DB_TVKomoda` (tv.png).
- U scenama: SC_03 (telefon na stolu), SC_04 (telefon, tablet, laptop na stolićima), SC_05 (TV, telefon, tablet + kamere TV i Telefon), SC_06 (telefon, tablet), SC_10 (laptop, tablet, telefon na stolu za sastanke + kamere Uredjaji i Monitor).

## Mjerilo (sljedeći korak, nakon izrade)

- Likovi su visoki 0,86-1,33 m. Vozila su sada u mjerilu igračke za kartu (auto visok oko 0,7 m).
- Prijedlog: sve nove propse graditi u stvarnim metrima s jednim zajedničkim faktorom mjerila u `vozila_lib.py`.
  Tako se poslije cijeli svijet prilagodi likovima promjenom jednog broja.
- Za kartu ostaje zasebno, umanjeno mjerilo, kao sada.

## Scene po prijedlogu iz drugog razgovora (18. 12.)

SC_01 City Bus Stop - IZRAĐENO; SC_03 Cafe Terrace - IZRAĐENO; SC_04 Train Interior - IZRAĐENO (`kompleti/vlak_unutra.py`, kit VL_Kit: VL_Pod, VL_Stjenka (lijeva; desna = rot 180°), VL_StropSvjetla, VL_Celo, VL_Celo_Puno,
VL_Sjedalo2, VL_Stolic, VL_StalakPrtljaga, VL_KoferiPolica_1..4; datoteka `kompleti/SC_04_Train_Interior.blend`; krajolik vani na SC04_Krajolik_Pomak,
animiran 250 kadrova prema -x; dijelovi školjke su zasebni pa se mogu sakriti zbog kamere).
SC_02 Bus Interior - IZRAĐENO (`kompleti/bus_unutra.py`, kit BU_Kit: BU_Pod, BU_OznakePoda, BU_Stjenka, BU_Stjenka_Vrata (dvoja dvokrilna vrata), BU_StropOprema
(svjetla, žute šipke, ručke), BU_Celo, BU_Celo_Puno, BU_Sjedalo2, BU_Sjedalo2_BezStupa, BU_KlupaStraga, BU_Stup, BU_RukohvatZid, BU_Ponistavac;
datoteka `kompleti/SC_02_Bus_Interior.blend`; ulica vani (kuće iz UL_Kit) na SC02_Ulica_Pomak, animirana 250 kadrova prema -x).
SC_05 Living Room - IZRAĐENO (`kompleti/dnevni.py`, kit DB_Kit: DB_Pod (daske), DB_ZidStraga (prozor), DB_ZidLijevo, DB_ZidDesno_Akcent, DB_Strop, DB_Zavjese,
DB_Kauc, DB_Fotelja, DB_Stolic, DB_PolicaKnjige, DB_TVKomoda, DB_Lampa, DB_Tepih, DB_Biljka, DB_Biljka_Mala, DB_Slike, DB_Sat;
datoteka `kompleti/SC_05_Living_Room.blend`; vrt s kućom iza prozora; prednja strana sobe otvorena za kameru).

Drugi val scena (18. 12., po 5 slika): zajednički dijelovi u `kompleti/interijer.py` (IN_Kit: zid s otvorima - prozor, lučni prozor, vrata, lučni prolaz -
s letvama; podovi pločice/daske; strop sa svjetlima; drvce, grm, grm u kocki, lisnata, viseća biljka, viseća lampa, slike, vaze s tulipanima, otirač,
blagovaonski stol s trkačem, drvena stolica; prigusi_nebo() za unutarnje scene; staklo_cisto() za staklene stijene).
- SC_06 Cafe Interior - IZRAĐENO (`kafic_unutra.py`, KU_Kit: šank, aparat za kavu, vitrina s kroasanima i muffinima, zidne police, klupa uz prozor, stol, stolica, ostava s regalom, tenda).
- SC_07 Park - IZRAĐENO (`park.py`, PK_Kit: fontana s mlazovima, gredica s tulipanima, ograda s kamenim stupovima, stup, popločeni trg; staze po krivulji u sceni).
- SC_08 Airport - IZRAĐENO (`aerodrom.py`, AE_Kit: niz od 3 sjedala plavi/tirkizni, info zaslon, šalter, kolica za prtljagu, stupići s trakom, stup, rukav, čunj, kofer na kotačićima; vani naš avion x 5,5).
- SC_09 Kitchen - IZRAĐENO (`kuhinja.py`, KH_Kit: donji/gornji ormarić, otvorena polica, sudoper, štednjak, napa, hladnjak, ploča, kuhalo-toster-staklenke, kuhače, hodnik, stol, stolica, tepih).
- SC_10 Office - IZRAĐENO (`ured.py`, UR_Kit: radni stol s ladičarom, uredska stolica, računalo, sitnice, komoda s kavom, zidna polica, vješalica s kaputom, zavjese, stol za sastanke).
Svaka scena je svoja datoteka `kompleti/SC_0x_*.blend`; gradi ih `run_scena.py -- sc06` ... `sc10`.

## Prijedlog redoslijeda

1. A Priroda i nebo - koristi se svugdje.
2. B Kolodvor + C vagoni i para - najviše scena (S1, S3) i tema igre.
3. K Dopune karte - osnovna ideja oglasa.
4. D Ulica i grad (S4, S6).
5. G Rekviziti u ruci.
6. E Riva (S5) i F Vagon iznutra (S7).
7. Mjerilo svih objekata prema likovima.
