# Greške koje su se već dogodile

Dopunjuj nakon svake primjedbe: greška, gdje, kako se izbjegne.

| Greška | Gdje | Kako se izbjegne |
|---|---|---|
| Svi likovi leđima kameri cijeli film | EP30 prije kruga 2, EP29, EP14 | prvo odredi stranu kamere po licima, zatim postavi namještaj |
| Lampa se gasi, a na njoj se ne vidi | EP30 | žarulja viri ispod sjenila; dva kadra (prije i poslije) moraju se jasno razlikovati |
| Upaljena scena pregorjela, mrak siv | EP30 | vrijednosti svjetla iz `kamera-svjetlo.md` |
| Lik koji glumi u mraku se ne vidi | EP30 | slab plavi odsjaj na njega |
| Izraz se čita obrnuto (ljutnja kao osmijeh) | EP28, EP13 | ljutnja nikad s otvorenim ili širokim ustima; izraz drži `drzi_lice` od prave polazne vrijednosti |
| Lice se na kraju vrati u neutralno | EP25, EP28 | `drzi_lice` do zadnje sličice |
| Ključ animacije ostao u komentaru, pokreta nema | EP26 (nakrivljena kapa) | nakon izmjene pogledaj baš taj kadar |
| Objektiv odrezao glavu ili pola rekvizita | EP28, EP29 | glave i cijeli rekvizit u popis za kadar; ključni kadar pogledaj |
| Rekvizit bijel na bijelom ili premalen | EP13, EP14 | boja koja odskače, veličina 1,3-1,5 puta |
| Jedan lik zaklanja drugoga | EP27 | razmakni ih ili zakreni kameru 20-30° |
| Lik ili dio tijela prolazi kroz predmet | EP28 (noge), EP29 (stolica), EP26 (okvir vrata) | put oko predmeta; pogledaj kadar najbližeg prolaza |
| Obrat postoji, ali ga nitko ne vidi | EP26, EP27 | jači i dulji kraj, barem 1,5 s |
| Prazno hodanje i nošenje | EP14 (40 s → 27,5 s) | kraći put i brži hod |
| Lik klizi ili se polako okreće dok stoji | EP29 | okret samo kroz A20, zatim ključ položaja prije sljedećeg pokreta |
| Predmeti različitih proporcija jedan uz drugi | EP29 (stol i stolice) | svi modeli u stvarnoj veličini, isti `MJ` u sceni |
| Dio modela nedostaje (staklene police) | EP29 | prije gradnje popiši dijelove koje bi čovjek očekivao |
| Oglas bez logotipa i boja igre | EP24 promo | `aplikacija.md`, vizualni identitet |
| Tvrdnja „riješeno“ bez pogleda | EP28, EP30 | reci samo ono što si vidio na sličici |

- **EP46: predmeti lebde iznad stola.** Kitov stol ima ukrase pa skripta uzme krivu visinu. Finalni stol (`FP029`) staviti u scenu odmah, ne tek u čistoj sceni.
- **EP46: šešir sakrije lice pogrbljenog lika.** Trup pogrbiti, a glavu nakon pogleda dignuti (`digni_glavu` u `ep46_kava.py`); kamera nisko.
- **EP46: laktovi u tijelu.** Zadnji korak svake epizode s rukama: `alati.popravi_laktove(L, drzi=[predmeti])`.
- **EP46: mobitel se na stolu polako okrene.** Predmet koji leži mora mirovati; usporedi njegov kut na dvije sličice. Uzrok (skok kuta -180/+180) ispravljen u `_kljuc_mobitel`.
- **EP46: šalica na rubu stola.** Tanjurić cijeli na ploči, barem 10 cm od ruba (kamera je niska pa se rub čini bliže). Prazne šake sjedećeg lika leže na stolu, ne vise uz tijelo.
- **EP46: udvojene ruke u usporenom videu.** `usporeno` u `build_epNN.py` samo gdje lik gotovo miruje (šalica na ustima, završni osmijeh), nikad preko pokreta.
- **EP41: sjedećem liku se vide potplati.** Na dubokom sjedalu A04 ispruži kratke noge prema kameri; za oglas `noge="na_rubu"`.
- **EP41: pokazani mobitel se ne vidi, druga ruka ide kroz trup.** Kod dva lika jedan do drugoga `A09(..., ruka="L"/"R", otvori=0.9)` (ruka bliža drugome).
- **EP41: boje odjeće iz scenarija zaboravljene.** Prije prvog slaganja upisati ih u `oglas_kamera.upisi(..., odjeca={materijal: "#hex"})`.
- **EP42: šake promaše glavu ili oči.** Nagib trupa (`_savij_trup`) upisati PRIJE gesti A203-A205, jer se šake računaju prema glavi u toj slici. Uz šešir A204 ide na sljepoočnice (`_sake_kod_glave`, uzor `ep42_obitelj.py`).
- **EP42: `popravi_laktove` odmakne prazne šake s lica.** Kad likovi drže ruke na glavi, `pomak=0.0`.
- **EP42: slika ista kao prije ispravka.** Gradnja je pala na sintaksi, a slagala se stara datoteka; `krug2.sh` sada staje i na `SyntaxError`/`IndentationError`.
- **EP43: lik koji sjedi ustane kad premješta predmet.** A213 je vraćala trup u stojeći položaj; sada sjedeći ostaje na sjedalu. `bok` pomakne šaku na rub da ne prekrije predmet.
- **EP43: dvoje za stolom nasuprot = čisti profil.** Stolice staviti u luk iza stola (oko 52°), uzor `ep43_dvoboj.py`.
- **EP43: mobiteli na maloj ploči vise preko ruba.** Mjesto zadati ručno (`AN._mjesto_na_stolu = ...`).
- **EP43: kartica koja se mijenja u koracima** smije iskočiti samo prvi put (`skok` = False za korake), inače se vidi dvostruko.
- **EP44: na karti neke zemlje samo obris, bez plohe.** Blenderova 2D krivulja ne ispuni razvedenu obalu (Italija, Grčka …); ploha ide kroz `delaunay_2d_cdt`, uzor `finalni/karte/FK02_Karta_Europe.py`.
- **EP44: velik predmet sprijeda smanji likove.** Dulji objektiv (70 umjesto 42) i niža kamera povećaju lica bez pomicanja predmeta.
- **EP47: ispod nakrivljenog šešira proviri glava.** Šešir se ne naginje oko svojeg ishodišta (tjeme), nego oko središta kugle glave: `_kapa_oko_glave` u `animacije.py` (A223 i A224 ga već zovu). Nagib oko 11°, kod većeg uho probije obod.
- **EP13-EP29: svjetlo u svakom videu drugačije ili prejako.** Čista scena naslijedi svjetla kita (okolno 1,0, sunce 4-5, stropna do 70 W). Skečevi idu kroz `skec_svjetlo.py` (okolno 0,60 + jedno sunce 1,6 prema kameri); `krug2.sh` ga zove sam za epizode s popisa `SKECEVI`.
- **EP25: treperenje kao z-fighting.** Nisu bile plohe nego sjene: previše svjetala, Blender javlja `Shadow buffer full` i sjene se pale i gase. Najviše 1-3 svjetla sa sjenom; ta poruka u logu = greška.
- **EP26: ispod nakrivljenog šešira strši glava (opet, kao EP47).** Kapa se UVIJEK okreće oko središta kugle glave: nakon ključeva zakreta pozvati `AN._kapa_oko_glave(L, kapa, f0, f1)`; A208, A223 i A224 to rade same. Nagib najviše oko 11°.
- **EP51: Kresimir ne vidi sjenu, a na sličicama je ima.** Gledao je u prikazu Material Preview, koji ne koristi svjetla scene. `krug2.sh` sada zadnjim korakom (`prikaz_rendered.py`) postavi Material Preview sa svjetlima i svijetom scene, kroz kameru (način Rendered Blender pri otvaranju uvijek vrati na Solid).
- **EP28: televizor izvan kadra, a on nosi priču.** Kamera je računata samo po likovima i kauču. Predmet koji se u priči pali, gasi ili gleda mora biti cijeli u kadru i zaslonom prema kameri.
- **EP27: hod izgleda kao usporena snimka.** Na kratkom putu (oko 1 m) `A02_hoda` napravi samo dva duga koraka, a uz `brzina=1.0` to traje 2,5 s. Kratak put: `brzina` oko 2,0, a sve iza hoda pomaknuti ranije.
- **EP27: svi lebde, sjene odvojene od nogu.** `clean_epizoda.py` stavi pod ispod najniže točke, a to je bila lopta držana prenisko (i kutija zakrenute lopte je veća od lopte). Na sličicama pogledaj dodiruje li sjena stopala; ako ne, visina poda ide u `PLOHA_Z`. Cilj hoda uvijek na visinu tla, ne na `location` predmeta.
