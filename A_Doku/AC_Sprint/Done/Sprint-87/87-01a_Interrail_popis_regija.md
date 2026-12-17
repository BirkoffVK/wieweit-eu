# Sprint 87-01a – Popis Interrail regija (razina 2)

Složeno 12. 12. 2026 (razgovor s Kresimirom); otvorena pitanja popisa odlučena isti dan (odjeljak „Odluke“).
Status: **dogovoren popis – bez koda i bez SQL-a.** Dio razrade `87-01_Koncept_Voznja_tri_razine.md`.
Naziv u igri: **Interrail** (razina 2 između zajedničkog i lokalnog).
Razina 3 (lokalno) je uvijek **cijela država** – i za SAD, Kanadu, Brazil i Australiju; ispod regija iz ovog popisa se ne dijeli (O9).

## Pravila popisa

- **Dijelovi karte** zadani su šiframa: države ISO 3166-1 (DE, AT …), dijelovi zemalja ISO 3166-2 (US-NY, CA-QC, BR-SP, AU-NSW, CH-GE …).
- **Svaki dio karte je u točno jednoj Interrail regiji** – jedina iznimka: **Švicarska** (francuski i talijanski dio i u susjednim regijama).
- **Jezici** = jezici koji se u regiji stvarno govore i na kojima igra ide. Stupci:
  - *naše oznake* – oznake jezika sadržaja koje već imamo (de, at, chd, chf, chi, hr, sr, bs, en, us, au, cae, caf, fr, it);
  - *još bez oznake* – jezici koje treba uvesti (ISO 639-1; naša oznaka se dogovara kad dođe na red; dogovoreno: **br** = brazilski portugalski);
  - *manjinski* – postoje, ali nisu jezik igre.
- Šifre regija (`IR-…`) po uzoru na `IR-ORIENT` iz 87 (K1).
- Brojevi stanovnika: zaokružene procjene (~2024).
- Izvan popisa: Rusija i Bjelorusija, Grenland, prekomorski teritoriji (FR, NL, GB osim Gibraltara, US, AU), Portoriko.

## Europa – 12 regija

| # | Šifra | Interrail | Dijelovi karte | Stan. (mil.) | Naše oznake | Još bez oznake | Manjinski |
|---|---|---|---|---|---|---|---|
| 1 | IR-DACH | DACH | DE, AT, CH, LI | 102 | de, at, chd, chf, chi | – | rm (CH) |
| 2 | IR-BENELUX | Benelux | NL, BE, LU | 30 | fr (BE, LU), de (BE, LU) | nl (NL, BE), lb (LU) | fy (NL) |
| 3 | IR-BRIT | Britanski otoci | GB (sa Sjevernom Irskom), IE | 73 | en | – | ga (IE), cy (Wales), gd (Škotska) |
| 4 | IR-FR | Francuska i Monako | FR (europski dio s Korzikom), MC + **francuski dio CH**: CH-GE, CH-VD, CH-NE, CH-JU, CH-FR, CH-VS | 68 (+2) | fr, chf | – | br, oc, co |
| 5 | IR-IBER | Iberija | ES (s Balearima i Kanarima), PT (s Azorima i Madeirom), AD, GI (Gibraltar) | 59 | en (GI) | es, pt, ca (ES, AD) | eu, gl |
| 6 | IR-APEN | Apenini i Malta | IT, SM, VA, MT + **talijanski dio CH**: CH-TI | 60 (+0,4) | it, chi, en (MT) | mt | – |
| 7 | IR-NORD | Sjever i Baltik | SE, NO (sa Svalbardom), DK, FO, FI (s Ålandom), IS, EE, LV, LT | 34 | – | sv (SE, FI), no, da, fi, is, et, lv, lt | fo, se (sámi) |
| 8 | IR-V4 | Srednja Europa i Ukrajina (O13) | PL, CZ, SK, HU, UA | 100 | – | pl, cs, sk, hu, uk | – |
| 9 | IR-EXYU | Ex-YU | HR, SI, BA, RS, ME, MK, XK | 20 (+ dijaspora DACH) | hr, sr, bs | sl, mk, sq (XK, MK) | crnogorski (= sr-ME, sučelje) |
| 10 | IR-JIE | Jugoistok | RO, MD, BG, GR, AL (bez CY – O10) | 51 | – | ro (RO, MD), bg, el, sq (AL) | – |
| 11 | IR-ISTOK | Kavkaz (O13) | AZ, GE, AM | 17 | – | az, ka, hy | – |
| 12 | IR-TR | Turska | TR | 85 | – | tr | ku |

Napomene:
- CH-FR (Fribourg) i CH-VS (Valais) su dvojezični kantoni – ulaze u IR-FR i ostaju u DACH-u.
- Talijanske doline Graubündena (CH-GR) za sada samo u DACH-u (kanton je pretežno njemački i retoromanski).

## SAD – 6 regija (granice po popisnim regijama SAD-a)

Španjolski kao **dodatni jezik** (kao chf / chi u CH) samo gdje je udio velik – odluka 12. 12.

| # | Šifra | Interrail | Dijelovi karte | Stan. (mil.) | Naše oznake | Dodatni (još bez oznake) | Manjinski |
|---|---|---|---|---|---|---|---|
| 13 | IR-US-NE | Sjeveroistok | US-CT, US-ME, US-MA, US-NH, US-RI, US-VT, US-NJ, US-NY, US-PA | 57 | us | – | es |
| 14 | IR-US-MW | Srednji zapad | US-IL, US-IN, US-MI, US-OH, US-WI, US-IA, US-KS, US-MN, US-MO, US-NE, US-ND, US-SD | 69 | us | – | – |
| 15 | IR-US-SE | Jugoistok | US-DE, US-DC, US-FL, US-GA, US-MD, US-NC, US-SC, US-VA, US-WV, US-AL, US-KY, US-MS, US-TN | 87 | us | es | – |
| 16 | IR-US-SC | Teksas i jug-sredina | US-TX, US-LA, US-OK, US-AR | 42 | us | es | fr (Louisiana) |
| 17 | IR-US-MT | Planinski zapad | US-AZ, US-CO, US-ID, US-MT, US-NV, US-NM, US-UT, US-WY | 26 | us | es | – |
| 18 | IR-US-PAC | Pacifik | US-CA, US-OR, US-WA (bez Aljaske i Havaja – odluka 12. 12.) | 52 | us | es | – |

## Kanada – 3 regije (francuski se ne govori svugdje)

| # | Šifra | Interrail | Dijelovi karte | Stan. (mil.) | Naše oznake | Manjinski |
|---|---|---|---|---|---|---|
| 19 | IR-CA-E | Istočna Kanada (Québec + Atlantska) | CA-QC, CA-NB, CA-NS, CA-PE, CA-NL | 11,5 | **caf** (QC, NB), **cae** (sve) | – |
| 20 | IR-CA-ON | Ontario | CA-ON | 16 | **cae** | caf (~4 %, franko-ontarijci) |
| 21 | IR-CA-W | Zapad i sjever | CA-MB, CA-SK, CA-AB, CA-BC, CA-YT, CA-NT, CA-NU | 13 | **cae** | caf (malo), iu (Nunavut) |

Napomena: **caf samo u Québecu i New Brunswicku** (NB službeno dvojezična, ~⅓ frankofona); Ontario i Zapad igraju na cae.

## Brazil – 4 regije (službene makroregije, Sjever + Središnji zapad spojeni)

| # | Šifra | Interrail | Dijelovi karte | Stan. (mil.) | Jezik |
|---|---|---|---|---|---|
| 22 | IR-BR-SE | Jugoistok | BR-SP, BR-RJ, BR-MG, BR-ES | 85 | br (još bez sadržaja) |
| 23 | IR-BR-NE | Sjeveroistok | BR-MA, BR-PI, BR-CE, BR-RN, BR-PB, BR-PE, BR-AL, BR-SE, BR-BA | 55 | br |
| 24 | IR-BR-S | Jug | BR-PR, BR-SC, BR-RS | 30 | br |
| 25 | IR-BR-NCO | Sjever i Središnji zapad | BR-AC, BR-AP, BR-AM, BR-PA, BR-RO, BR-RR, BR-TO, BR-GO, BR-MT, BR-MS, BR-DF | 33 | br |

## Australija – 2 regije

| # | Šifra | Interrail | Dijelovi karte | Stan. (mil.) | Naše oznake |
|---|---|---|---|---|---|
| 26 | IR-AU-E | Istok | AU-NSW, AU-ACT, AU-QLD | 15 | au |
| 27 | IR-AU-SW | Jug i zapad | AU-VIC, AU-SA, AU-TAS, AU-WA, AU-NT | 12 | au |

## Pregled

| Područje | Interrail regija | Spremno jezikom (osnovni jezik već imamo) |
|---|---|---|
| Europa | 12 | DACH, Britanski otoci, Francuska, Apenini (MT preko en) – djelomično Benelux (fr / de), Ex-YU (hr / sr / bs) |
| SAD | 6 | sve (us; es kao dodatni još bez oznake) |
| Kanada | 3 | sve (cae / caf) |
| Brazil | 4 | – (br) |
| Australija | 2 | sve (au) |
| **Ukupno** | **27** | **potpuno spremno: 15** (DACH, Brit, FR, Apenini, 6 × US, 3 × CA, 2 × AU) |

## Odluke (Kresimir 12. 12. 2026)

| # | Pitanje | Odluka |
|---|---|---|
| O1 | Baltik (6 mil.) | spojen s Nordijskim → **IR-NORD Sjever i Baltik** |
| O2 | Atlantska Kanada (2,5 mil.) | spojena s Québecom → **IR-CA-E Istočna Kanada**; Kanada ima 3 regije |
| O3 | Australija | **2 regije**: Istok; Jug i zapad |
| O4 | Turska | **vlastita regija IR-TR**; Istok i Kavkaz bez nje |
| O5 | Španjolski u SAD-u | **dodatni jezik samo gdje je udio velik**: Jugoistok, Teksas i jug-sredina, Planinski zapad, Pacifik |
| O6 | Oznaka brazilskog portugalskog | **br** (pt ostaje Portugal) |
| O7 | Gibraltar | **u Iberiju** (en) |
| O8 | Švicarska | **i u FR / Apeninima**: francuski kantoni u IR-FR, Ticino u IR-APEN; ostaje i u DACH-u |
| O10 (14. 12.) | Cipar | **van iz IR-JIE** – „Cipar nema vlak barem što se nas tiče“ (baza: `Done/20261214240000_ir_jie_bez_cipra.sql`). Moldavija ostaje u IR-JIE (rumunjski). |
| O11 (14. 12.) | Turska – **Simplon liga** | IR-TR postaje posebna IR liga **Simplon** (europsko-turska): **Turska + zemlje turske dijaspore** (Njemačka i druge u zapadnoj Europi). Karta ima **prekid** – **preskače Bugarsku i ex-YU**. Turska ima svoje rute, zemlje dijaspore svoje; **rute se izmjenjuju po danu** (jedan dan Turska, drugi dan zapadna Europa). Zemlja smije biti u više liga (DE u DACH-u i Simplonu). Razlog (Kresimir): Turska se ne uklapa sa susjedima. Simplon se radi **prvi** od te dvije (prije veze preko JIE). **Otvoreno:** koje zemlje dijaspore osim DE (AT, NL, BE, FR, CH …), šifra (IR-TR ili nova), jezici (tr + de …). Baza još nepromijenjena. |
| O9 | Manje cjeline od regija | **ne** – razina 3 je nacionalna bez obzira na veličinu države; velike zemlje: razina 2 = regije iz ovog popisa, razina 3 = cijela zemlja |

## Za implementaciju (kasnije, Claude Code)

- Popis regija u bazi: regija (šifra, naziv po jeziku), dijelovi karte (ISO 3166-1 / 3166-2; dio može biti u više regija – CH), jezici (osnovni + dodatni, kao `zielgruppen.sprache` + `dodatni_jezici`) – uređivo u adminu.
- Obrisi: države postoje (89 obrisa, Sprint 78); provjeriti obrise **saveznih država / provincija / kantona** za SAD, Kanadu, Brazil, Australiju i Švicarsku (što već postoji uz zavičaj).
- Nove oznake jezika kad regija dođe na red: es, pt, br, nl, … (redoslijed prema planu jezika).

| O12 (14. 12.) | Cipar, Rusija, Bjelorusija | **Ne nude se nigdje** (ni IR, ni nacionalna igra). Ruski jezik u drugim državama je u redu (sučelje ru-RU postoji). |
| O13 (16. 12.) | Ukrajina | **Van iz IR-ISTOK, u IR-V4** („Srednja Europa i Ukrajina“, jezici pl, cs, sk, hu, uk). IR-ISTOK = **Kavkaz** (AZ, GE, AM), osnovni jezik **az**; skupina uk-ISTOK → **az-ISTOK** (161 pitanje ostaje, uk tekstovi u `B_App/_arhiva/ir_istok_uk_2026-12-16/`). Šifre regija ostaju. Baza: `Done/20261216300000_ir_kavkaz_v4_ukrajina.sql`. 17. 12.: pregled Kavkaza gotov – 152 teksta pitanja az/ka/hy bez Ukrajine, 749 odgovora samo za Ukrajinu isključeno (`Done/20261217100000_ir_kavkaz_bez_ukrajine.sql`). Otvoreno: uk prijevod i dopuna odgovora za pl-V4, obris i kolodvori obje karte u adminu. |
