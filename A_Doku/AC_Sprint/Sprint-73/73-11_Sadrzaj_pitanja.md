# 73-11 Sadržaj pitanja i odgovora (nije kod)

Pregled: [Sprint 73](73_Sprint_Ispravci_nakon_pregleda.md) · izvor: [pregled igre](../Sprint-72/72_Ponovljeni_pregled_test_2026-12-08.md), poglavlja 4.2 i 8.4.

**Ovo nije posao za kod.** Radi se u Editoru (admin › Editor › Katalog) ili u razgovoru s Claudeom, po pravilima sadržaja: master je njemački, prijevodi imaju isto značenje, pv se prepisuje iz njemačkog retka, odgovor vrijedi kako ga igrač doživljava.

Sve je viđeno u vožnji dana 38 (8. 12., Magdeburg → Saarbrücken). Osam pitanja tog dana (šifre iz admina › Odgovori dana):

| # | Pitanje (de) | Šifra |
|---|---|---|
| 1 | Nenne eine Stadt am Main. | `kat_dede_e01_01_01_04` |
| 2 | Nenne einen bekannten Gletscher in den Alpen. | `kat_dede_e01_04_02_07` |
| 3 | Nenne eine Therapieform. | `kat_dede_e01_11_03_06` |
| 4 | Nenne ein Kinderfahrzeug. | `kat_dede_e01_15_04_04` |
| 5 | Nenne eine deutsche, österreichische oder Schweizer Stadt mit einem „Tatort“-Team. | `kat_dede_e01_13_01_01` |
| 6 | Nenne eine Art von Auto. | `kat_dede_e01_10_01_15` |
| 7 | Nenne einen Bereich oder ein Bauteil eines Hauses. | `kat_dede_e01_06_05_01` |
| 8 | Nenne eine berühmte Brücke in Deutschland oder Europa. | `kat_dede_e01_03_06_04` |

## Nalazi – prijevod odgovora na hrvatski

| # | Nalaz | Snimka | Što provjeriti |
|---|---|---|---|
| 1 | **„Aletschgletscher“ nije preveden** (pitanje 2). | [odgovor hr](../Sprint-72/snimke/gost-hr-mob-07-odgovor1.jpg) | hr naziv „ledenjak Aletsch“; proći sve odgovore pitanja 2 na hr. |
| 2 | **„Saale most“** predložen kao odgovor (pitanje 8) – nespretno. | [saale most](../Sprint-72/snimke/gost-hr-mob-10-saale-most.jpg) | „most na Saali“ ili izvorni naziv mosta. |
| 3 | **„Stari most“ je odbijen** na hrvatskom (pitanje 8). | [saale most](../Sprint-72/snimke/gost-hr-mob-10-saale-most.jpg) | Stari most (Mostar) je poznat europski most – dodati kao odgovor / alias, na svim jezicima. |
| 4 | **Neujednačeno veliko / malo početno slovo:** „bobby car“, „kabriolet“, „romobil“, „pješice“ ↔ „Fizioterapija“, „Karlov most“. | [odgovor 8](../Sprint-72/snimke/gost-hr-mob-11-odgovor8.jpg) · [pogrešan](../Sprint-72/snimke/gost-hr-mob-08-pogresan.jpg) | Jedno pravilo prikaza za sve odgovore (prijedlog: veliko početno slovo u prikazu, neovisno o zapisu). Ako je to pravilo prikaza, postaje nalaz za kod – javiti. |

## Nalazi – procjene rijetkosti (pv)

| # | Nalaz | Snimka | Što provjeriti |
|---|---|---|---|
| 5 | **„krov“ ocijenjen kao „vrlo rijedak“** (pitanje 7). | [krov](../Sprint-72/snimke/gost-hr-mob-09-krov-vrlo-rijedak.jpg) | „Dach“ je među prvim odgovorima svakog igrača – pv u de retku. |
| 6 | „Fizioterapija“ (pitanje 3), „Münster“ i „Beč“ (pitanje 5) kao „rijedak“. | [odgovor 4 de](../Sprint-72/snimke/gost-de-mob-13-odgovor4.jpg) · [odgovor hr](../Sprint-72/snimke/gost-hr-mob-08-pogresan.jpg) | Najpoznatiji odgovori ne mogu biti rijetki. |
| 7 | „Am häufigsten:“ **Watzmanngletscher** (2), **Benziner** (6), **Estrich** (7), **Fahrrad, Traktor** (4). | [odgovor 2](../Sprint-72/snimke/gost-de-mob-11-odgovor2.jpg) · [odgovor 6](../Sprint-72/snimke/gost-de-mob-17-odgovor6.jpg) | Najčešći odgovor mora biti onaj koji igraču prvi padne na pamet (Aletsch, Kombi / SUV, Dach / Keller, Dreirad / Bobbycar). Proći pv cijelog pitanja. |

Admin › Odgovori dana za 8. 12. pokazuje i stvarne odgovore igrača uz rijetkost: [snimka](../Sprint-72/snimke/admin-hr-pc-04-odgovori-dana-otvoreno.jpg).

## Nalazi – pitanja duela (hrvatski)

| # | Nalaz | Snimka |
|---|---|---|
| 8 | Pitanje otkriva odgovor: „Kojim simbolom ≥ pišemo …“. | [duel pitanje](../Sprint-72/snimke/prij-hr-mob-04-duel-pitanje.jpg) |
| 9 | Nespretan izraz „izmjenjivač gravitacije“. | [duel pitanje 3](../Sprint-72/snimke/prij-hr-mob-07-duel-pitanje3.jpg) |
| 10 | Pitanje o Stihlu u području „Znanost“. | [duel netočno](../Sprint-72/snimke/prij-hr-mob-06-duel-netocno.jpg) |

Šifre pitanja duela nisu zabilježene pri pregledu – naći ih po tekstu u bazi.

## Ostalo

- Izbornik jezika u igri nudi 8 jezika (de-DE / AT / CH, en-AU / CA / GB / US, hr-HR) – u skladu s kvačicama u admin › Prijevod › Jezici u igri; nije greška, samo zabilježeno.
- U admin › Jezici u igri engleske varijante imaju „Odgovori Kataloga 98 %“ i „Duel 0 %“.

## Napomena o pouzdanosti

Koji je točno odgovor bio na kojoj snimci upisano je po sjećanju pregleda – prije izmjene otvoriti snimku i pitanje u Editoru.

## Izvedeno (8. 12. 2026)

SQL `20261208270000_sprint73_11_sadrzaj.sql` izveden → `migrations/Done/`. Mijenjana je skupina **de-DE, izdanje 01** (de / en / hr reci); kopije pitanja u drugim skupinama (de-AT, de-CH, hr-HR ed_02 …) nisu dirane. Rijetkost (`s`) upisuje se u dan pri stvaranju dana – nove procjene vrijede za dane stvorene od sada (dan 38 i već stvoreni dani ostaju).

**Uzrok rijetkosti:** pv je bio broj pregleda Wikipedije, a rijetkost se računa omjerom unutar pitanja – vrh popisa (Watzmanngletscher 12.000, Estrich 3.795, Benziner 11.985, Berlin 85.395 …) činio je poznate odgovore „rijetkima“. Nove procjene po ljestvici Editora (A 20.000 · B 6.000 · C 2.000 · D 600 · E 150 · F 40), isti broj u svim jezicima (de = master), `pv_quelle = 'claude'`, `pv_hinweis = '73-11: pogled igrača'`:

| Pitanje | Najčešće sada (A) | Spušteno |
|---|---|---|
| 04.02.07 Gletscher | Aletschgletscher; B: Rhonegletscher, Pasterze | Watzmanngletscher 12.000 → 300 |
| 11.03.06 Therapie | Physiotherapie; B: Psychotherapie, Ergotherapie, Massage, Chemotherapie | Beschäftigungstherapie / EMDR / Ergotherapie s vrha |
| 15.04.04 Kinderfahrzeug | Bobbycar, Dreirad; B: Laufrad, Roller, Kettcar, Fahrrad | Traktor 3.225 → 600 |
| 13.01.01 Tatort-Stadt | Münster, Köln; B: Ludwigshafen, Wien, Dortmund, Kiel, Hamburg, München, Berlin | ostali gradovi × 0,06 (veličina grada ≠ Tatort) |
| 10.01.15 Art von Auto | SUV, Kombi; B: Limousine, Cabriolet, Elektroauto, Kleinwagen, Sportwagen | Benziner → 2.000, oblici karoserije (Fließheck …) → 600 |
| 06.05.01 Haus | Dach, Keller; B: Wand, Fenster, Tür, Treppe, Küche, Bad, Wohnzimmer, Balkon, Garage, Dachboden, Toilette | Estrich 3.795 → 600, Loggia → 150 |
| 03.06.04 Brücke | B: Tower Bridge, Karlsbrücke, Hohenzollernbrücke; 4.000 Ponte Vecchio, Rialto | Saalebrücke → 40; prije „fehlt“ (1) dobili procjenu: Steinerne Brücke Regensburg 3.000, Stari Most 2.000, Alte Brücke Heidelberg, Krämerbrücke, Blaues Wunder, Kettenbrücke … |

Ukupno **297** odgovora (po svim jezicima skupine).

**Prijevodi (hr):** 46 naziva ledenjaka „ledenjak X“ (Aletschgletscher → ledenjak Aletsch, Rhonegletscher → ledenjak Rhône, Stubaier Gletscher → Stubaiski ledenjak …; vlastita imena -ferner / -kees ostaju). „Saale most“ → „most na Saali“. **Stari most:** odgovor postoji (`03.06.04_062`, bio pv 1) – dodani aliasi hr „Stari most; Mostar; most u Mostaru“, de „Stari Most; Brücke von Mostar; Alte Brücke Mostar“, en „Stari Most; Mostar Bridge; Old Bridge Mostar“.

**Duel (de / hr):** `D-22-06-07-038` – znak „≥“ izbačen iz pitanja (de „Mit welchem Zeichen schreibt man, dass die linke Zahl mindestens so groß ist wie die rechte?“, hr „Kojim znakom pišemo da je lijevi broj barem jednak desnom?“). `D-22-03-09-026` i isti izraz u `-016`, `-018`, `-019`: „izmjenjivač / izmjenjivačka čestica“ → „nositelj (gravitacijske / jake / slabe) sile“. `D-22-04-01-037` (Stihl, motorna pila) **nije mijenjano** – podskupina 22-04 su izumi/tehnika unutar područja Znanost; premještaj u drugo područje mijenja šifru (odluka).

**#4 veliko / malo slovo – odluka Kresimira:** hr nazivi obje vrste su pravopisno točni (opće imenice malim: „krov“, „bicikl“; vlastita velikim: „Karlov most“). Ujednačenje bi bilo pravilo prikaza u kodu (prvo slovo veliko u prikazu odgovora, zapis u bazi ostaje) – vrijedilo bi za sve jezike i za „pješice“ (73-09). Ne rađeno bez odluke.
