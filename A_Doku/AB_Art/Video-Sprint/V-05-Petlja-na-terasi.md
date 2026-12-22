# Sprint V-05 – Petlja na terasi (EP05)

**Stanje:** V-05-01, 02 i 03 izvedeni 19. 12.; animatic čeka Kresimirovo odobrenje
**Preduvjet:** `V-00-Pregled.md`
**Scena:** SC_03 Terasa kafića (`SC_03_Cafe_Terrace.blend`, funkcija `sc03` u `scene_ulica.py`)
**Likovi:** 104 i 903
**Pitanje:** Koliko dugo čekati?
**Cijena:** bez novoga
**Uloga sprinta:** prva priča. Na njoj se provjerava cijeli postupak iz pregleda, od scene do animatica.

## Priča

104 sjedi za stolom, pred njim je šalica kave, i gleda na sat. Zaključi da je dovoljno čekao, ustane i ode. Dok on odlazi na jednu stranu, 903 već dolazi s druge. 903 zastane kod biljke, sjedne za isti stol uz tuđu šalicu i sam počne gledati na sat.

Kriva procjena: svaki je uvjeren da onaj drugi kasni. Gledatelj vidi da su se mimoišli za nekoliko sekundi.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | 104 pogleda na sat (A03), ustane (A05b) i ode (A02). U dubini kadra već se vidi 903 kako dolazi. |
| 3–7 s | 073–168 | 903 dođe (A02), zastane (A37) i zagleda se u biljku (A174, A175). Zatim sjedne za isti stol (A05a). |
| 7–10 s | 169–240 | 903 pogleda na sat (A03). Zadnja sličica odgovara prvoj: lik za stolom gleda na sat (petlja). |

## Postojeće

A04 sjedi, A15 pije kavu, A03 čeka, A05b ustaje, A02 hoda, A37, A05a sjeda, A174, A175. Stolovi sa stolicama, šalica s tanjurićem, tegle s grmom.

## Novo

Ništa. Dvije stvari dosad nisu probane:

- A03 (`ceka`) je proban samo stojeći. Funkcija traži samo praznu ruku, pa bi sjedeći trebala raditi.
- Ustajanje od stola pa hod: put ne smije voditi kroz stolicu i stol.

## Što znamo o sceni (iz skripti, nije izmjereno)

- Terasa je podignuta oko 0,31 m, sprijeda ima dvije stube, sa strane zidiće. Penjanje i silazak (A24, A25) nisu izrađeni. **Likovi izlaze iz kadra, ne s terase.**
- U sceni je pet stolova. Proba `proba_kava.py` (`FILM_08_Terasa_Kava.blend`) koristi četvrtasti stol sprijeda i pokazuje kako se lik smjesti za stol (`odmakni_od_stola`, `salica_pred`).
- Uz stražnji rub terase stoje četiri tegle s grmom (`UL_TeglaGrm`). To je „vaza" iz priče, osim ako neki stol već ima vazu: provjeri zadnji parametar `stol_sa_stolicama`.

## Koraci

### V-05-01: scena

- Izaberi stol na kojem su stolica, lice lika i prolaz iza stola vidljivi u okomitom kadru. Prolaz mora biti otvoren po dubini na obje strane.
- Šalica lika 104 stoji na stolu cijelo vrijeme, i nakon što on ode.
- Izmjeri: put lika 104 od stolice do ruba kadra, put lika 903 od ruba kadra do biljke i do stolice, trajanje oba hoda.
- Kamera 9:16: stol u sredini, lice lika koji sjedi u gornjoj polovici.
- Slike: prazan kadar, 104 za stolom, 903 za istim stolom (isti kadar).

### V-05-02: radnja

- 104: `ceka` sjedeći, skraćeno na oko 1,2 s. Ruka kojom gleda na sat nije ona uz šalicu.
- 104 ustane, okrene se i ode. Kad izađe iz kadra, 903 je već na trećini puta.
- 903 hoda kratkim koracima; ako mu put traje dulje od 2,5 s, skrati put, ne ubrzavaj ga.
- 903 sjeda na istu stolicu. Stolica je namještena za velikog lika: provjeri `sjeda` za malog (noge, doseg, sudar sa stolom).
- 903 na kraju pogleda na sat u istoj pozi kao 104 na početku. Za petlju usporedi sličice 001 i 240.

### V-05-03: animatic

- Film 9:16, 50 % rezolucije, 16 uzoraka.
- Posebno: razumije li se bez zvuka da 903 sjeda na mjesto s kojeg je 104 upravo otišao (ista šalica u kadru).
- Pokaži i sličice 001 i 240 jednu uz drugu.

## Na što paziti

- U 10 s nema mjesta za pijenje kave (A15 traje 2,5 s). Kava ide u verziju od 20 s.
- 104 odlazi mirno. Nije ljut; on je procijenio i odlučio.
- 903 kod biljke: pogled i uši, ne zaustavljanje dulje od 1 s.

## Isporuka

`kompleti/ep05_petlja_na_terasi.py`, `kompleti/EP05_Terasa_Petlja.blend`, slike `renderi/ep05_*.png`, `renderi/EP05_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Katalog, poglavlje 7: A03 radi sjedeći (ili što je trebalo promijeniti). Redak u poglavlju 8.

## Dodatno u izvještaju (samo ovaj sprint)

Kao prva priča, izvještaj neka kaže i što u `V-00-Pregled.md` nije odgovaralo stvarnom radu (naredbe, nazivi, provjere), da se pregled ispravi prije sljedećih sprintova.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Terasa | `I_UL_Terasa` | likovi hodaju i stoje po njoj |
| Stol | `I_UL_StolCetvrtasti` | za njim sjede oba lika |
| Stolica | `I_UL_Stolica.002` | ista stolica za 104 i 903 (petlja) |
| Šalica s tanjurićem | `I_UL_Salica.002` | ista šalica veže priču |
| Tegla s grmom | `I_UL_TeglaGrm.001` | biljka kod koje 903 zastane |
| Kamera | `CAM_EP05_9x16_Petlja` | kadar epizode |
| Svjetlo | `Sunce_SC03_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

**Van:** tlo `SC03_Trava` i pločnici `UL_Plocnik`, kuće `UL_Kuca_Kafic` (s tendom), `UL_Kuca_Roza`, `UL_Kuca_Plava`, svi ostali stolovi (`UL_StolOkrugliMramor`, `UL_StolOkrugli`, drugi `UL_StolCetvrtasti`) sa stolicama i šalicama, `EK_Telefon` na stolu, ostale tri tegle `UL_TeglaGrm`, žardinjere `KO_Zardinjera`, svjetiljke `KO_Svjetiljka`, stupići s lancem `UL_Stupic`, stabla i pozadina.
**Iznimke boje:** nema.
**Za skriptu:** u `ep05_petlja_na_terasi.py` uz postojeće uklanjanje prednje stolice i stola sprijeda sakriti sve što nije na popisu, preostalim objektima dati `EP_Bijelo` (u epizodi, ne u kitu) i ispisati vidljive objekte. Epizoda je izvedena: animatic ponoviti s čistom scenom.

## Izvještaj

- **Ispravak 19. 12. (Kresimir, kasno):** lakat malog lika ulazio u tijelo pri pogledu na sat - ispravljeno u A03 (vidi KATALOG 7.19); tende podignute (rub kafića 1,575 -> 1,83 m svijeta, sve tende u kitovima UL i KU, POPIS_REKVIZITA). EP05 i EP01 ponovno spremljeni, animatici ponovno renderirani; z-fight 0.
- **Nova podjela 19. 12. (večer):** uloga 104 = lik 127, 903 = lik 107 (`LIK` u skripti). Ponovno izvedeno: odmak 41 cm, primak 18 cm, u stolu 0, sudari 0, klizanje 0 / 0,95 mm, doseg 3,5 / 3,7 cm, šalica 0, z-fight 0; 107 sjedne 7,5 s (181), primaknut 8,2 s (196).
- **Ispravak 19. 12. (Kresimir):** lik ne smije ustati ni sjesti u stol. Sada: 104 se sjedeći zajedno sa stolicom odmakne od stola (43 cm, `odmakni_se_od_stola`), tek onda ustane; 903 sjedne na odmaknutu stolicu pa se s njom primakne stolu (31 cm, `primakni_se_stolu`) - isti put natrag. Provjera „u stolu“ (tijelo u ploči) 0 kadrova za oba lika. Vremena: 104 odmak 33-45, ustaje 46-68; 903 sjeo 172, primaknut 187. Odgurivanje stolice pri ustajanju (`odgurni`) u EP05 više se ne koristi.
- Napravljeno: scena (četvrtasti stol iza, stolica licem prema kameri, šalica s tanjurićem, tegla s grmom desno; prednja stolica i stol sprijeda maknuti samo u epizodi), radnja po jezgri, animatic 10 s, petlja 001 = 240. Rađeno na kopiji u radnoj mapi pa prebačeno (Kresimir 19. 12.).
- Datoteke: `kompleti/ep05_petlja_na_terasi.py` (scena|radnja|film|spremi [pct] [radna_mapa]), `A_Doku/AB_Art/Video-Out-blender/EP05_Terasa_Petlja.blend`, `kompleti/renderi/ep05_scena_*.png`, `ep05_radnja_*.png` (+ `ep05_radnja_pregled.png`), `ep05_petlja_001_240.png`, `renderi/EP05_10s_H01_C01_9x16_INT_animatic.mp4` (540 × 960, 240 sličica).
- Novo u kodu (`animacije.py`): prijelazi sjedalo - hod `korijen_pod_noge` (nakon `ustaje`), `tocka_pred` i `korijen_na_sjedalo` (prije `sjeda`) - do sada nijedan film nije spajao ustajanje s hodom ni hod sa sjedanjem; `sjeda` za visoko sjedalo (mali lik: noge vise na rubu, u čučnju trup niže dok stopala ne dohvate pod - bilo 24,5 cm dosega).
- Vremena (sličice): 104 gleda na sat od prve sličice (`ceka` 1,6 s, počinje prije 1. sličice), ustane 31-53 i odgurne stolicu 32 cm, okrene se lijevo 55-66, posljednji dio lika u kadru 114 (sakriven 159); 903 hoda od 2. sličice, u kadru od 34, kod tegle 56, pogled i uši 57-73 (mrdne ušima 63), do stolice 135, okrene se, sjedne 151-173, diše, gleda na sat 230-240 (na 240 u istoj fazi kao 104 na 1).
- Izmjereno: klizanje stopala 0 (104) / 1,3 mm po kadru (903); sudari šake i tijelo ostalo 0; doseg stopala 3,7 cm (104, u hodu, kao svaki A02) i 2,5 cm (903); šalica se ne pomakne (0,0 cm od 1. do 240.); z-fight scena 0.
- A03 `ceka` radi i sjedeći bez izmjena (lijeva ruka, šalica uz desnu).
- Odstupanja od sprinta i zašto: (1) `.blend` u Video-Out-blender, ne u kompleti (pravilo od V-01). (2) Stolica se pri ustajanju odgurne 32 cm (`ustaje(odgurni=)`): bez toga lik 104 stoji trbuhom u ploči stola (stolica je na terasi gurnuta pod stol). Zato 903 sjedi dalje od stola; šalica mu je pred njim, ali izvan dosega - čita se kao tuđa šalica. (3) `ceka` skraćen na 1,6 s (ne 1,2): kraće ne stane uzdah i pogled u stranu („zaključi da je dovoljno čekao"). (4) 903 sjedne do 7,2 s (jezgra: 7 s). (5) 104 izlazi iz kadra tek na 4,75 s (jezgra: 3 s): hod je istim tempom za sve likove (0,8 m/s), a od stola do lijevog ruba kadra ima oko 1,1 m; brže bi tražilo ubrzan hod ili bliži izlaz.
- Što proba pokazuje o priči: bez zvuka se vidi da 104 ode lijevo dok 903 već stoji kod tegle desno, i da 903 sjedne na isto mjesto pred istu šalicu; petlja 240 → 001 se spaja (lik za stolom gleda u zapešće). Slabo: u kadru 9:16 su oba lika mala (stol u sredini, puno pločnika dolje); 903 iza stola vidi se samo od ramena gore.
- Što u `V-00-Pregled.md` nije odgovaralo stvarnom radu: (1) isporuka `kompleti/EPNN_*.blend` - stvarno `Video-Out-blender/`. (2) Nema pomoćnih funkcija za prijelaz sjedalo ↔ hod (sada postoje, gore). (3) `tlo()` na terasi treba `iznad` ispod tende (1,0 m svijeta), inače lik stoji na tendi. (4) `popravi_sudare(predmeti=[...])` gura predmete od tijela - za šalicu koja mora stajati na stolu ne zadavati. (5) `provjeri_zfight_scena.py` prima prefikse odvojene zarezom, ne razmakom.
- Pitanja za Kresimira: kamera bliže (oba lika veća, ali 104 brže izlazi iz kadra) ili ovako?
