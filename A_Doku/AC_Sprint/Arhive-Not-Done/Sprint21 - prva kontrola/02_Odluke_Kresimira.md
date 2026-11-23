# Odluke Kresimira uz procjenu UI/UX (Sprint 21, prva kontrola)

> Sve odluke su od 23. 11. 2026, redom kako su donesene. Oznake nalaza (A1, I4 …) su iz `01_Nalazi_cjeloviti_izvjestaj.md`.
> Prijedlog Claudea nije odluka; gdje je Claude odluku morao protumačiti, to piše u odjeljku 2.

## 1. Donesene odluke
| # | Odluka (riječima Kresimira gdje je kratko) | Nalaz | Sprint |
|---|---|---|---|
| 1 | Dozvola za build, preglednik i snimke zaslona; „sve se može mijenjati i smije“; nalaz u jednom dokumentu s prijedlogom sprintova, koji se nastavljaju od 25. | – | 21 |
| 2 | „Ne žurimo ići online“ – sve lokalno dok se ne prođe Sprint 21 i ne ispravi što on nađe; tek onda 07 i 08. | – | plan |
| 3 | „Slažem se sa svime što si naveo“ – prihvaćeni nalazi prvog kruga i redoslijed 25 → 30, zatim 31, 21b, 07, 08. | svi | 25–31 |
| 4 | „Duell“ ide u donju navigaciju umjesto „Karte“; Karte u „Mein Spiel“. | D1 | 29 |
| 5 | Jedan gumb „Duell starten“ umjesto „Zufälliger Gegner“ + „Offenes Duell“. | E1 | 29 |
| 6 | Nakon odgovora pokazati koliko je odgovor rijedak. | B5 | 27 |
| 7 | Tipkanje dopušteno već tijekom 5 s čitanja pitanja. | A4 | 26 |
| 8 | Regio lige su besplatne uz prijavu („ako smo besplatni, onda smo besplatni“); tekstovi se usklađuju. | F1, N1 | 25 |
| 9 | „Igra ima previše nepotrebnog teksta“ → poseban prolaz po tekstu. | odj. 7 | 25 |
| 10 | Trajno brisanje testnog gosta smije se izvršiti („da naravno“) – izvršeno, radi. | N6, N7 | 25 |
| 11 | **Čekanje u duelu:** „igra po rundama ako su oba online“. | I4 | 29 |
| 12 | **Teme u duelu:** ista tema se ne bira dvaput i ne nudi ponovno – „ako je jednom ponuđeno ne pojavljuje se više“; „imamo 24 teme kojima su generirana prva pitanja, zar nećemo imati iste 24 teme u duelu“. | I7 | 29 |
| 13 | **Pravila za tekst postaju zlatno pravilo 1.7**, uz dopunu: „još jednom razmisliti o svakoj riječi koja dolazi u igru. Uvijek je pitanje da li se može bez tih riječi i rečenica … sve što je samo po sebi jasno ili nije presudno, a igrač će to vidjeti kasnije i shvatiti, ja bih micao iz sučelja.“ | odj. 7 | dok. 21; 25 |
| 14 | „Ne krećemo još sa sprintom 25.“ | – | – |
| 15 | Sve što se tiče analize spremiti u jednu mapu (ova mapa). | – | 21 |

## 2. Kako je Claude razumio odluke 11 i 12 (ispraviti ako nije tako)

### 2.1 Odluka 11 – duel po rundama
- **Oba igrača online** (par nađen traženjem): igra se po rundama – prvi odigra rundu (3 pitanja), zatim drugi istu rundu,
  pa sljedeća runda. Nakon svake runde oba vide stanje.
- **Protivnik nije online** (otvoreni duel, izazov prijatelju, Revanche): ostaje kao sada – jedan odigra svih 5 rundi,
  drugi kad stigne (rok 24 h).
- U oba slučaja zaslon čekanja pokazuje gdje je protivnik („X spielt · Runde 2 von 5“) i osvježava se svakih 3–5 s.
- Otvoreno za izvedbu: što ako jedan igrač usred duela po rundama ode (prijedlog Claudea: duel prelazi u način „kad stigne“, rok 24 h).

### 2.2 Odluka 12 – 24 teme u duelu
**Stanje sada:** duel nudi 9 područja (Geografie, Natur & Tiere, Essen & Trinken, Sport, Kultur & Medien, Wissen & Technik,
Alltag, Bunt gemischt, Regional). Katalog pitanja ima **24 grupe** (144 podgrupe); pri uvozu se svaka grupa svodi na jedno
od tih područja. U `B_App/content/katalog/e01/gruppen.yaml` polje `bereich` je kod sve 24 grupe prazno – vrijedi privremeni
prijedlog editora.

**Odluka kako je Claude čita:** teme duela su 24 grupe Kataloga; u jednom duelu se tema koja je jednom ponuđena više ne
nudi. Račun izlazi: 5 rundi × 3 ponude = 15 različitih tema od 24.

| | | | |
|---|---|---|---|
| 01 Deutsche Städte & Regionen | 07 Berufe & Arbeitswelt | 13 Fernsehen, Serien & Kino | 19 Sportarten & Olympia |
| 02 DACH-Nachbarn & Europa | 08 Haushalt, Küche & Garten | 14 Musik & Festivals | 20 Tierwelt & Haustiere |
| 03 Verkehr, Bahn & Autobahn | 09 Essen, Trinken & Supermarkt | 15 Kindheit, Schule & Spiele | 21 Pflanzen, Bäume & Wald |
| 04 Natur, Berge & Gewässer | 10 Auto, Technik & Garage | 16 Digitales, Internet & Gaming | 22 Wissenschaft, Chemie & Weltall |
| 05 Reisen & Urlaub | 11 Gesundheit, Körper & Apotheke | 17 Traditionen, Feste & Jahreszeiten | 23 Geschichte & Politik |
| 06 Handwerk, Werkzeuge & Baustelle | 12 Kleidung, Mode & Accessoires | 18 Fußball & Bundesliga | 24 Sprache, Redewendungen & Bücher |

**Što to traži (Sprint 29):**
1. Baza: pitanje duela nosi grupu (01–24), ponuda u rundi ide po grupi; pamti se što je u duelu već ponuđeno.
2. Uvoz (`npm run supabase:duell`): grupu predati u bazu; svođenje na 9 područja više ne treba (`bereich` u `gruppen.yaml` može ostati prazan).
3. Sadržaj: tema se nudi tek kad ima dovoljno odobrenih pitanja (3 po rundi, bez ponavljanja istom igraču). Dok nema
   15 tema s dovoljno pitanja, pravilo „jednom ponuđeno“ ne može vrijediti doslovno – tada vrijedi „odigrana tema se više ne nudi“.
4. Sučelje: naziv teme na gumbu (najduži ima 33 znaka – stane u gumb pune širine); vlastiti znak po temi umjesto 9 današnjih.
5. Regio lige: ostaje li uz 24 teme i tema „Regional“ – otvoreno (odjeljak 3).

## 3. Još otvoreno
1. **C5** – što pokazati u usporedbi dok nema 20 vožnji (prijedlog Claudea: prag 10; ispod toga broj današnjih vozača + usporedba s vlastitim prosjekom).
2. Potvrda čitanja odluka 11 i 12 (odjeljak 2) i pitanje teme „Regional“ u Regio duelima.
3. **F3** – što pretplata nudi nakon što su Regio lige besplatne (tema pretplate je odgođena).
4. BFSG – vrijedi li izuzeće za male tvrtke; provjeriti prije objave (Claude nije pravnik).
5. Početak Sprinta 25 – na Kresimirov znak.
