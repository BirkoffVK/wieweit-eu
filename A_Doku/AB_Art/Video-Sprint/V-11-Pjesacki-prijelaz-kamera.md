# V-11 kamera – Pješački prijelaz (EP11)

**Uz sprint:** `V-11-Pjesacki-prijelaz.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Skripte epizode još nema; vremena su iz jezgre sprinta, a sličice pojedinih pokreta su prijedlog za radnju (V-11-02).

## Načelo

Sprint propisuje glavni kadar preko ceste: 100 na klupi u prednjem planu, 104 prelazi u dubinu, autobus ulazi sa strane i staje u gornjem dijelu kadra. U tom kadru su lica sitna, a autobus u daljini (prvih 3 s) mora se vidjeti na mobitelu. Prijedlog: početak preko ramena lika 100 dužom žarišnom duljinom (autobus veći), rez na lice za namig i sjedanje, zatim glavni kadar iz sprinta koji se na kraju zumom približi liku 104 pred autobusom, i rez na lice lika 100 za zadnji pogled.

Raspored (iz sprinta): 100 i 104 stoje uz klupu i prijelaz na strani suprotnoj od stajališta; os ceste je na y = -9 jedinica modela (× MJ), kolnik oko 4,8 m. Nove položaje prijelaza i klupe slaže skripta epizode - izmjeriti u koraku 01.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,7 s | 001–040 | preko ramena: 100 (i 104 uz njega) gleda niz cestu, autobus u daljini u gornjoj trećini; ruka lika 100 ispružena prema autobusu (A178 oko 008–030) | iza i malo iznad desnog ramena lika 100, 1,5 m visoko, 0,8 m iza njega, gleda niz cestu prema autobusu | 50 mm | mirno | rez na 041 |
| 2 | 1,7–3,0 s | 041–072 | srednje krupni: lice lika 100 sprijeda, namig (oko 044), zatim sjeda na klupu (oko 048–070) | ispred lika 100 na pločniku, s njegove strane ceste, 1,1 m visoko, oko 1,5 m od lika | 45 mm | prati glavu dok sjeda: kamera se spusti 0,3 m i nagne dolje (048–070) | rez na 073 |
| 3 | 3,0–7,0 s | 073–168 | široki (kadar iz sprinta): 100 sjedi s mobitelom u prednjem planu (glava iznad donjih 15 %), 104 prelazi cestu u dubinu (oko 074–145), autobus ulazi sa strane (oko 073) i usporava | iza klupe, 1,6 m visoko, oko 1,5 m iza lika 100, gleda preko ceste prema stajalištu | 28 mm | mirno | bez reza |
| 3a | 7,0–8,5 s | 169–204 | od širokog do srednjeg: autobus stoji (169), 104 na pločniku se okrene prema 100 (A20 oko 172–186), spori treptaj (oko 188–200), F03 (oko 200) | ista točka | 28 → 55 mm | zum naprijed na 104 i prednji dio autobusa, ease-in-out (169–190), pa mirno | rez na 205 |
| 4 | 8,5–10 s | 205–240 | srednje krupni: 100 na klupi s mobitelom digne pogled (oko 212), F06 (oko 218) | na rubniku s njegove strane ceste, malo u stranu od njegova pogleda prema autobusu (pogled prolazi pokraj kamere), 1,0 m visoko, oko 1,6 m od lika. Ne s druge strane ceste: tamo autobus koji stoji zaklanja klupu | 45 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_1 (preko ramena 100) | 50 mm | autobus na početnom položaju |
| 040 | KAM_1 | 50 mm | isto |
| 041 | KAM_2 (pred likom 100, 1,1 m) | 45 mm | glava 100 stojeći |
| 048 | KAM_2 | 45 mm | isto |
| 070 | KAM_2, 0,3 m niže | 45 mm | glava 100 sjedeći |
| 073 | KAM_3 (iza klupe, 1,6 m) | 28 mm | sredina ceste pred stajalištem |
| 169 | KAM_3 | 28 mm | isto |
| 190 | KAM_3 | 55 mm | glava 104 na pločniku stajališta |
| 204 | KAM_3 | 55 mm | isto |
| 205 | KAM_4 (rubnik pred klupom, 1,0 m) | 45 mm | glava 100 sjedeći |
| 240 | KAM_4 | 45 mm | isto |

Interpolacija: Bézier s ravnim krajevima na 048–070 i na 169–190 (žarišna duljina i cilj zajedno); ostalo konstantno. Rezovi = markeri s kamerom na 001, 041, 073 i 205, kao u EP13.

## Zašto ovako

- Pitanje priče je „hoće li stići?", pa prvi kadar mora pokazati autobus i lika koji ga mjeri. Dulja žarišna duljina preko ramena povećava autobus u daljini (sprint to traži za ekran mobitela).
- Namig je potpis lika 100 i mora biti krupno; sjedanje u istom kadru pokazuje da je zadovoljan svojom procjenom.
- Glavni kadar iz sprinta ostaje za prelazak i dolazak autobusa: u njemu se vidi da 104 stiže točno na vrijeme. Zum na kraju daje spori treptaj lika 104 dovoljno veliko lice bez dodatnog reza.
- Zadnji kadar je pogled lika 100: njegov kraj je pogled, ne skok s klupe.

## Provjera na slici

- Sličica 001: autobus u daljini vidljiv na 540 piksela širine; ako je presitan, primaknuti početni položaj autobusa ili produljiti žarišnu na 70 mm.
- Sličica 044: namig čitljiv; lice izvan gornjih 15 %.
- Sličice 150–170: 104 je s kolnika prije nego što autobus prođe prijelaz ili stane pred njim; autobus u gornjem dijelu kadra, ali ne u gornjih 15 %.
- Sličica 194: spori treptaj lika 104 čitljiv; sličica 218: F06 lika 100 čitljiv, lice izvan gornjih i donjih 15 %.
