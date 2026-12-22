# Sprint V-24 – Karta na stolu (EP24)

**Stanje:** korak 2 izveden 20. 12. - karta 10 m na podu, veliko zeleno dugme, makete (Kresimir: stol je premalen); čeka pregled. Korak 1 (stol) u Arhiva/
**Vrsta:** A – igra (prvi film s kartom i našom app)
**Scena:** karta DACH iz `blender/oglas/scena_oglas_sve.blend` (scena „Karta“) na velikom stolu; skripta `kompleti/ep24_karta_na_podu.py` (stol: `kompleti/Arhiva/ep24_karta_na_stolu_v1_stol.py`)
**Likovi:** cura 127, mali 107, srednji 100; figurica pješaka = lik 110 umanjen (8 %)
**Isporuka:** `AB_Art/Video-Karte/EP24_Karta_Pod.blend` (stol: `Video-Karte/Arhiva/EP24_Karta_Stol_v1_stol.blend`) (Kresimir 20. 12.: gotova karta ide u Video-Karte)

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

