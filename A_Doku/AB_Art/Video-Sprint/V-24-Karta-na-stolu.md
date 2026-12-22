# Sprint V-24 – Karta na stolu (EP24)

**Stanje:** korak 3 izveden 20. 12. - cijela radnja animirana (≈ 29 s); **kamera otvorena** (Kresimir: „pusti sada kameru, to ćemo kasnije“). Korak 1 (stol) i 2 (scena bez radnje) u Arhiva/
**Vrsta:** A – igra (prvi film s kartom i našom app)
**Scena:** karta DACH iz `blender/oglas/scena_oglas_sve.blend` (scena „Karta“) na velikom stolu; skripta `kompleti/ep24_karta_na_podu.py` (stol: `kompleti/Arhiva/ep24_karta_na_stolu_v1_stol.py`)
**Likovi:** cura 127, mali 107, srednji 100; figurica pješaka = lik 110 umanjen (8 %)
**Isporuka:** `AB_Art/Video-Karte/EP24_Karta_Pod.blend` (stol: `Video-Karte/Arhiva/EP24_Karta_Stol_v1_stol.blend`) (Kresimir 20. 12.: gotova karta ide u Video-Karte) Oglas s pitanjima (promo) od 22. 12. 2026.: `Video -2 krug/EP24_Promo_3D.blend` (premješteno na Kresimirov zahtjev). Oglas na svim jezicima: vidi zadnji odjeljak.

## Ideja (Kresimir 20. 12.)

Karta IR-DACH na velikom stolu. Likovi postave pješaka, vlak, bus i auto, jedno za drugim. Svako vozi svoju vožnju; kad vožnja završi, tablet s našom app pokaže odgovor (najviše 1 s), pa kreće sljedeća vožnja.

## Scena (korak 1, izvedeno)

- Stol 2,4 × 2,0 m, ploča na 0,50 m (likovi 0,97-1,41 m). Karta u mjerilu 1 : 800 (1 m karte = 1,25 mm): list 1,20 × 1,43 m, DACH oko 1,04 × 1,36 m, uz sjeverni rub stola.
- Susjedne zemlje i more odrezani na rub lista; stari vlak s karte, letovi aviona i rakete skriveni.
- Likovi stoje uz sjeverni rub, licem prema kameri: cura (x -0,55), mali (-0,12, točno iza Hamburga), srednji (0,42). Hamburg je 0,23 m od ruba - u dosegu.
- Igračke parkirane na sjevernom rubu lista (Danska / more), svaka ispred svog lika: vlak 0,47 m (moderni vlak, 4 kola), bus 0,27 m, auto 0,17 m, figurica pješaka 8 cm.
- Tablet (`EK_Tablet` na stalku) u desnom donjem kutu stola, ekranom prema kameri: zaslon se u kadru čita bez reza.
- Kamera `CAM_EP24_9x16`: jedna, mirna, 35 mm, odozgo 48°, izračunata iz cijelog lista, likova i tableta (rub 5 %). Iza likova bijeli zid.

## Tijek (prijedlog, ≈ 30 s, jedan kadar)

Sve vožnje kreću iz Hamburga (ispred likova); vozilo vozi prema kameri, pa se daljina vidi u dubinu.

| Vrijeme | Radnja | Lice |
|---|---|---|
| 0-3 s | Mali uzme figuricu i stavi je na Hamburg (A147, A148). | mali znatiželjan, ostali ga gledaju |
| 3-5 s | **Pješak** hoda 2-3 cm i stane. Tablet: odgovor (1 s). | mali razočaran; cura se smiješi, srednji se smije |
| 5-8 s | Cura stavi vlak na Hamburg. | cura fokus, mali znatiželjan |
| 8-13 s | **Vlak** vozi Hamburg - Frankfurt - München - Wien (preko cijele karte, prema kameri). Tablet (1 s). | mali oduševljen, mrda ušima; srednji iznenađen; cura sporo trepne |
| 13-16 s | Srednji stavi bus, odmjeri (A178) i **namigne u kameru**. | srednji samouvjeren |
| 16-19 s | **Bus** vozi Hamburg - Hannover i stane. Tablet (1 s). | srednji razočaran, pa ljut; mali se smije |
| 19-22 s | Srednji stavi auto. | srednji fokus |
| 22-27 s | **Auto** vozi Hamburg - Kassel - Frankfurt - München. Tablet (1 s). | srednji oduševljen (A14); cura zadovoljna |
| 27-30 s | Završni pogledi: srednji u kameru, mali u curu, cura u kameru. | |

## Otvoreno (Kresimir)

1. Odgovori na tabletu: 4 snimke zaslona app (jedna po vožnji) - koje? Do tada probna `oglas/ekrani/tablet.png`.
2. Rute i redoslijed daljina (koje vozilo stiže najdalje) i tko postavlja koje vozilo.
3. Ceste: bus i auto voze po novim putanjama iz Hamburga (postojeće ceste na karti kreću iz Frankfurta).

## Izvještaj 20. 12. - korak 1

Scena složena i spremljena (`EP24_Karta_Stol.blend`, kamera `CAM_EP24_9x16`). Visine likova izmjerene u sceni: 1,41 / 0,97 / 1,27 m. Igračke postavljene po stvarnom obujmu iz depsgrapha (kolekcije vozila nisu u ishodištu). Animacija nije rađena.

## Korak 2 - karta na podu (Kresimir 20. 12.)

> „karta je velika i da bi bila velika treba je staviti da bude 10 m velika na podu. ako cemo staviti nase likove u video onda karta treba biti dovoljno velika da oni dodju svtako otrci do jedne tocke i tamo stave svoje makete i veliko zeleno dugme koje svi troje stisnu play.“

- **Karta na podu:** list 8,4 × 10 m (1 : 115), DACH oko 7,3 × 9,5 m. Visine spljoštene na 30 % (kopno 3 cm, Alpe do 12 cm) da likovi mogu hodati po karti. Polazišta i ciljevi u sceni: Hamburg (-0,88, 3,38), Hannover (-1,14, 2,25), Frankfurt (-1,73, -0,14), München (0,18, -2,11), Beč (3,25, -2,04).
- **Zeleno dugme (play):** stalak s rubom, zeleni gumb r 0,22 m s bijelim trokutom, vrh na 0,42 m (u visini ruku sva tri lika), 1,3 m ispred južnog ruba karte.
- **Likovi** stoje iza dugmeta licem prema kameri: cura, mali (u sredini), srednji.
- **Makete na podu uz likove:** vlak 0,74 m (uz curu), bus 0,58 m i auto 0,39 m (uz srednjeg), pješak 0,25 m (umanjeni lik 110, uz malog).
- **Tablet** (2,2 ×) na sivom stalku desno od likova, ekranom prema kameri.
- **Kamera** `CAM_EP24_9x16`: 24 mm, odozgo 34°, izračunata iz likova, dugmeta, tableta, maketa i svih polazišta i ciljeva vožnji (rub 5 %). Lica su u prvom planu, karta iza njih.

### Tijek (prijedlog, jedan kadar)

| Korak | Radnja |
|---|---|
| 1 | Svaki lik digne svoju maketu, otrči do svog polazišta na karti, spusti je i vrati se do dugmeta. |
| 2 | Sva trojica zajedno stisnu dugme (play): dugme se spusti 3 cm. |
| 3 | Vozila voze jedno za drugim (pješak, vlak, bus, auto); nakon svake vožnje tablet 1 s pokaže odgovor. |
| 4 | Likovi gledaju vožnje i reagiraju (emocije jak, scenarij pogleda), završni pogled u kameru. |

**Novo:** A173 trčanje (gotovo nije, nova animacija), pritisak na dugme (gesta ruke), kamera koja prati vožnju preko 10 m karte (mirna kamera vidi likove i kartu, ali vozila daleko su mala).

## Izvještaj 20. 12. - korak 3 (radnja)

**Datoteke:** `AB_Art/Video-Karte/EP24_Karta_Pod.blend`, skripta `blender/oglas/kompleti/ep24_karta_na_podu.py`
(prijašnje verzije skripte u `kompleti/Arhiva/ep24_karta_na_podu_v2_scena.py`, `_v3a_jug.py`, `_v3b_istok.py`).

**Nove animacije:** A173 trčanje (A02 s parametrima trka), A201 pritisni dugme; A148 dobio `simetrican=False` (spuštanje uz puni zakret).
Provjera kataloga „U REDU“, sljedeća šifra A202.

**Raspored (v3b):** likovi, dugme i veliki tablet (5 ×, ekran ≈ 0,7 m) stoje uz istočni rub karte kod Beča, okrenuti prema jugozapadu.
Makete su prave mreže (vlak 0,74 m, bus 0,58 m, auto 0,39 m), a pješak je umanjeni lik 110 u nevidljivoj kutiji.

| Sličica | Radnja |
|---|---|
| 1-24 | pogled u kameru, veselo |
| 25-184 | svatko digne svoju maketu (A147), otrči (A173 + A146), spusti je (A148): mali pješaka, cura vlak, srednji bus s autom na krovu, pa skine auto i postavi ga |
| 184-239 | trče natrag do dugmeta i okrenu se prema kameri |
| 264 | sva trojica zajedno stisnu dugme (A201), dugme se spusti 3 cm |
| 274-332 | pješak izađe iz kutije i hoda 15 cm; tablet 333-356 |
| 358-459 | vlak po pruzi do Hamburga; tablet 460-483 |
| 485-528 | bus do Linza; namig srednjeg u kameru (471); tablet 529-552 |
| 554-621 | auto preko Salzburga do Münchena; tablet 622-645 |
| 646-693 | završne reakcije, pogled u kameru |

Svaki korak ima svoju jaku emociju i promatrači reagiraju na svaku vožnju. Glave su zaglađene (`zagladi_kost`).

**Tablet:** odgovor je ploha preko ekrana s podlogom `Video-Karte/odgovori/odgovor_1..4.png`; dok tih slika nema, prikazuje se `oglas/ekrani/tablet.png`.
**Treba od Kresimira:** četiri slike odgovora iz app (pješak, vlak, bus, auto).

**Kamera - otvoreno (ostavljeno za kasnije):**
- Trenutni kadar je dijagonalan (s jugozapada), likovi su sitni u gornjem desnom kutu, a pola kadra je prazan pod.
- Na jugu (v3a) kadar je bio dobar, ali likovi gledaju vožnje leđima okrenuti kameri.
- Započet prijedlog v3c (`kompleti/Arhiva/ep24_karta_na_podu_v3c_saska_nedovrseno.py`, nije pokretan):
  - likovi, dugme i tablet stoje NA karti kod Chemnitza, a kamera snima s juga, s kartom uspravnom;
  - vožnje su između likova i kamere, pa im se lica vide:
    - pješak kod Passaua;
    - vlak München - Beč;
    - bus Nürnberg - München;
    - auto Nürnberg - Stuttgart.

## Oglas na 43 jezika (22. 12. 2026.)

- **Upute i odobreni odgovori po zemlji:** `PROMPT-EP24-svi-jezici.md`. Render: `Video-MPEG-proba/EP24-Promo_0001-0408.mp4` (1080×1920).
- **Tekst po jeziku:** `kompleti/build_ep24.py` (`TEKST`). `compose_ep24_promo.py` je starija proba s njemačkim tekstom.
- **Slaganje:** `kompleti/slozi_ep24_svi.py` u `Video-MPEG-proba/E24-Oglas-24/` (`EP24-Oglas_<kod>_1080.mp4`).
- **Stanje:** GOTOVO. 43 videa 1080×1920, složio Kresimir, pregledana po jedna sličica iz svakog. Instrumenti za deset zemalja uneseni.

### Instrumenti: izmjene za deset zemalja

**Odluka Kresimira 22. 12. 2026.: „Da, unesi svih deset“.** Uneseno u `build_ep24.py` i u tablicu u `PROMPT-EP24-svi-jezici.md`.

Redom često, rijetko, super rijetko. Većina je iz znanja, bez izvora.

| Kod | Prije | Uneseno | Zašto |
|---|---|---|---|
| da | Harmonika, Violin, Nøgleharpe | Harmonika, Violin, Rummelpot | nøgleharpe je danas švedski instrument (da.wiki) |
| fi | Haitari, Kantele, Jouhikko | Kantele, Haitari, Jouhikko | kantele je najpoznatiji |
| et | Akordion, Kannel, Torupill | Kannel, Akordion, Torupill | kannel je najpoznatiji |
| lv | Akordeons, Kokle, Stabule | Kokle, Akordeons, Stabule | kokle je najpoznatiji |
| lt | Armonika, Kanklės, Skudučiai | Kanklės, Armonika, Skudučiai | kanklės su najpoznatije |
| nb | Trekkspill, Hardingfele, Munnharpe | Hardingfele, Trekkspill, Munnharpe | hardingfele je najpoznatija |
| sv | Dragspel, Nyckelharpa, Mungiga | Nyckelharpa, Dragspel, Mungiga | nyckelharpa je najprepoznatljivija |
| sk | Husle, Fujara, Drumbľa | Fujara, Husle, Drumbľa | fujara je nacionalni simbol |
| de-CH | Handorgel, Alphorn, Trümpi | Alphorn, Handorgel, Trümpi | alphorn je prva asocijacija |
| is | Harmonika, Fiðla, Langspil | Langspil, Harmonika, Íslensk fiðla | langspil je vjerojatno najpoznatiji |

Nije odobreno i ostaje kako jest - slabije sigurno, treći odgovor možda nije dovoljno rijedak: bg Двоянка, el Τσαμπούνα, ga Cnámha, hy Բլուլ, ca Tarota, cs Fanfrnoch, mk Шупелка, sr i bs Dvojnice; mt Żaqq je možda najpoznatiji.
