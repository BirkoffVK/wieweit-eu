# Sprint V-01 – Prečac kroz grmlje (EP01)

**Stanje:** V-01-01, 02 i 03 izvedeni 19. 12.; animatic čeka Kresimirovo odobrenje
**Preduvjet:** `V-00-Pregled.md`, izveden V-00a (A178)
**Scena:** SC_07 Park (`SC_07_Park.blend`, modul `park.py`)
**Likovi:** 100 i 104
**Pitanje:** Koliko je kraće?
**Cijena:** niska

## Priča

100 i 104 hodaju zavojitom stazom. 100 odmjeri zavoj, namigne i krene ravno kroz gusti grm. Grm se trese, 104 mirno prođe stazom i stigne prvi. 100 izađe iz grma i ugleda ga ispred sebe.

Kriva procjena: 100 misli da je ravno kraće i brže. Humor je u njegovoj odluci, ne u grmu.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–3 s | 001–072 | Oba lika na stazi pred zavojem. 100 odmjeri zavoj (A178), namigne (F12) i uđe u grm. |
| 3–7 s | 073–168 | Grm se trese na mjestu gdje je 100. 104 hoda stazom oko zavoja (A02). |
| 7–10 s | 169–240 | 100 izlazi iz grma. 104 već stoji ispred njega (A37, F13, F03). 100: F06, zatim A13. |

## Postojeće

A02 hoda, A37 zaustavi se, A174 pogled u točku, A13 razočaranje, F12, F06, F13, F03. Staza i grmovi u parku.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| A178 gesta odmjeravanja | niska | iz V-00a |
| Visoka živica ili veliki grm | niska | novi model u kitu parka ili prirode |
| Tresenje grma | niska | animacija predmeta, bez fizike |

## Što znamo o sceni (iz skripti, nije izmjereno)

- Postojeći grm `PR_Grm` širok je oko 0,8 m i visok 0,4–0,55 m. Lik 100 je visok 1,17 m.
- Novi grm mora biti viši od lika (najmanje 1,4 m) i dovoljno dubok da lik u njemu potpuno nestane.
- Kamera `9x16_sc07_staza` već postoji u sceni.

## Koraci

### V-01-01: scena

- Izmjeri stazu u SC_07: gdje je zavoj, koliko je dug put stazom, a koliko ravno kroz grm.
- Izradi veliki grm, postavi ga u zavoj. `provjeri_zfight.py` = 0.
- Kamera 9:16: staza po dubini, likovi hodaju prema kameri, grm u srednjem planu.
- Slike: prazan kadar i kadar s likovima u početnoj pozi. Brojke: duljina oba puta, vrijeme hoda lika 104.

### V-01-02: radnja

- 100 ulazi u grm hodom (A02). Čim ga grm potpuno pokrije, lik se više ne vidi (isključi vidljivost ili ga drži iza grma); skupi hod kroz granje se ne animira.
- Tresenje: grm se njiše i malo skuplja i širi dok je 100 unutra. Mjesto tresenja putuje prema izlazu.
- 104 hoda cijelo vrijeme istim tempom. Njegov dolazak mora biti prije izlaska lika 100, s jasnom razlikom (oko 1 s).
- 100 izlazi, stane (A37), pogleda 104 (A174), F06, A13.

### V-01-03: animatic

- Film 9:16. Provjera iz poglavlja 5.6 pregleda.
- Posebno: razumije li se bez zvuka da je 100 izabrao prečac namjerno (gesta prema zavoju) i da je ravni put bio sporiji.

## Na što paziti

- Ako hod stazom traje predugo za 4 s, skrati zavoj, ne ubrzavaj hod lika 104. On je miran.
- 104 ne slavi. Njegov potpis je spori treptaj i zadovoljan izraz.
- Grm ne smije sjeći lik na pola u trenutku ulaska: ulaz gledaj na slici.

## Isporuka

`kompleti/ep01_precac_kroz_grmlje.py`, `kompleti/EP01_Park_Precac.blend`, slike `renderi/ep01_*.png`, `renderi/EP01_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Novi grm u `POPIS_REKVIZITA.md` i u popis asseta. Redak u katalogu, poglavlje 8.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Tlo | `SC07_Trava` (ploha tla, bez raspršene trave) | likovi hodaju po njemu |
| Staza sa zavojem | `EP01_Staza_Zavoj` | 104 obilazi zavoj; bez staze nema usporedbe dvaju putova |
| Veliki grm | `EP01_Grm_1`, `EP01_Grm_2` (instance `PR_Grm_Veliki`) | prečac lika 100, tresenje |
| Kamera | `CAM_EP01_9x16_Precac` | kadar epizode |
| Svjetlo | `Sunce_SC07_Kamere_Svjetlo` | rasvjeta |
| Kontakti | `KT_*` | pomoćne točke |

**Van:** trg i fontana (`PK_Trg`, `PK_Fontana`), ostale staze (`SC07_Staza_Lijevo`, `SC07_Staza_Desno`, `SC07_Staza_Straga`), gredice s tulipanima (`PK_Gredica`, `PK_Gredica_Mala`, i pomaknuta `I_PK_Gredica.001`), klupe `KO_Klupa`, svjetiljke `KO_Svjetiljka` (i pomaknuta `I_KO_Svjetiljka.001`), drveće `PR_Drvo_*`, mali grmovi `PR_Grm_1`/`PR_Grm_2`, kamenje `PR_Kamen_*`, raspršena trava `PR_Trava_*`, ograda `PK_Ograda` i stupovi `PK_Stup`, cijela kolekcija `SC07_Ulice` (ceste, prijelaz, kuće, pločnici, drveće, `SC07_Brijeg_A`/`_B`, oblaci).
**Iznimke boje:** nema.
**Za skriptu:** u `ep01_precac_kroz_grmlje.py` nakon preslagivanja sakriti sve u `SC07_Park` i `SC07_Ulice` što nije na popisu (pomak svjetiljke i gredice tada otpada), preostalim objektima dati `EP_Bijelo` (grm je povezan iz `PR_Kit`: materijal zamijeniti u epizodi, kit se ne mijenja) i ispisati vidljive objekte. Epizoda je izvedena: animatic ponoviti s čistom scenom.

## Izvještaj

- **Nova podjela 19. 12. (večer):** uloga 104 = lik 127, 100 = novi lik 100 (`LIK` u skripti). Ponovno izvedeno: klizanje 0,17 / 0 mm, sudari 0, z-fight 0; doseg stopala u hodu 5,2 cm (bilo 3,7: duže noge, isti omjer koraka; stražnja noga pri odrazu ispružena, peta malo odignuta - na slici prirodno). Probano spuštanje kukova u hodu na ravnom: ne smanjuje doseg, a donosi klizanje - nije uzeto. `ep01_lice_*.png` su još sa starim likovima.
- Napravljeno: scena (staza sa zavojem, visoki grm, kamera 9:16), A178 `odmjeri` za lika 100 (Kresimir 19. 12.: samo A178 za 100, ne cijeli V-00a), radnja po jezgri, animatic 10 s.
- Datoteke: `kompleti/ep01_precac_kroz_grmlje.py` (scena|radnja|film|spremi), `A_Doku/AB_Art/Video-Out-blender/EP01_Park_Precac.blend`, `kompleti/renderi/ep01_scena_*.png`, `ep01_radnja_*.png`, `ep01_lice_*.png`, `renderi/EP01_10s_H01_C01_9x16_INT_animatic.mp4` (540 × 960, 240 sličica). Pomoćne: `ep01_mjeri.py`, `ep01_grm_mjere.py`, `ep01_provjera_dosega.py`, `ep01_doseg_saka.py`, `ep01_lice_krupno.py`, `ep01_pregled_slika.py`. Novo u kodu: `odmjeri` (A178), `razocaranje` praznih ruku, `spremi_blend(..., mapa=)`, model `PR_Grm_Veliki` (`priroda.py`, PR_Kit izgrađen).
- Vremena (sličice): 100 odmjeri 6-26, namig 34, nestane u grmu 122, grm se trese 98-174 (straga pa sprijeda), 104 stigne 149 (6,2 s), 100 kreće iz grma 152 i vidi se oko 165, stane 205, F06 213, A13 216-240; 104 spori treptaj 215, zadovoljan 229.
- Izmjereno: klizanje stopala 0 (104) / 0,22 mm po kadru (100); sudari šake i tijela ostalo 0; z-fight model 0, scena 0; doseg šaka 0 cm u svim kadrovima (`ep01_doseg_saka.py`; prije ispravka A13 bio 6,7 cm). Doseg stopala do 3,7 cm na početku i kraju svakog hoda: isto u FILM_11, dolazi iz A02, nije od EP01.
- Odstupanja od sprinta i zašto: (1) `.blend` u Video-Out-blender (Kresimirov zahtjev). (2) A178 izrađen ovdje, samo za lika 100; A57 samostalno (`kimni`) i 104/107 ostaju za V-00a. (3) 104 kreće odmah na početku (ne u 3. s): staza od njegova mjesta je 4,5 m = 5,6 s hoda, a tempo se ne ubrzava. (4) Razlika dolazak 104 - pojava 100 je oko 0,7 s, ne 1 s: duže bi skratilo A13 ispod 1 s. (5) Kamera visoko (2,5 m svijeta): niža skriva likove iza grma. (6) Lik 100 počinje lijevo od grma, a cilj geste je podignut, jer je ispružena ruka prije bila iza grma.
- Što proba pokazuje o priči: bez zvuka se razumije da 100 cilja zavoj, namigne i krene ravno, da je 104 stazom stigao prvi i da je 100 razočaran. Slabo: lik 100 je na početku malen u kadru (lice oko 20 piksela na 540), pa se namig i zatvoreno oko na mobitelu jedva vide; tresenje grma je blago (4°).
- Pitanja za Kresimira: je li 100 na početku dovoljno velik ili kadar početi bliže (npr. kamera se polako odmiče, ili rez)? Treba li jače tresenje grma i lišće koje leti?



### Međuizvještaj V-01-01 (19. 12.)

- Ulazna staza SC07_Staza_Ulaz u skripti epizode zamijenjena stazom sa zavojem `EP01_Staza_Zavoj` (širina 1,3 m); svjetiljka i desna gredica pomaknute, trava na stazi maknuta. Osnovna scena SC_07 nije dirana.
- Novi model `PR_Grm_Veliki` u `priroda.py` (PR_Kit izgrađen, z-fight 0): 1,7 × 1,7 × 2,2 m modela (1,5 m svijeta, lik 100 = 1,15 m, 104 = 1,28 m). Grm u kadru su dvije instance (dvije gromade, tresenje može putovati od jedne do druge).
- Izmjereno: staza oko zavoja od mjesta lika 104 4,22 m = 5,3 s hoda (0,8 m/s); ravno kroz grm 4,21 m. 104 zato kreće odmah na početku i stiže oko 5,5 s; ravni put lika 100 je od njegova mjesta kraći od staze, ali ga grm uspori.
- Kamera `CAM_EP01_9x16_Precac` sprijeda, visoko (2,5 m svijeta), 24 mm: oba lika vidljiva iznad i uz grm, staza vidljivo obilazi grm. Niža kamera (1,5 m) skrivala je likove iza grma.
- Odstupanje: spremanje `.blend` u `A_Doku/AB_Art/Video-Out-blender/` (Kresimirov zahtjev), zato `AN.spremi_blend(..., mapa=)`; veze na kitove relativne i provjerene.
- `provjeri_zfight_scena.py` (EP01_, SC07_, PK_) = 0.
