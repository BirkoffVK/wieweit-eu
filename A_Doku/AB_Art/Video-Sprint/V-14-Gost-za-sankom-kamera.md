# V-14 kamera – Gost za šankom (EP14)

**Uz sprint:** `V-14-Gost-za-sankom.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su usklađena s izvedenom radnjom (izvještaj V-14, `ep14_gost_za_sankom.py`): rez na oči 063 (2,6 s), rez na visoko 085, bočni 133, lica 193.

## Načelo

Sadašnja skripta ima tri kamere: `CAM_EP14_1_Sank` (32 mm, za sva tri stanja gosta), `CAM_EP14_2_Bocno` (20 mm) i `CAM_EP14_3_Lica` (20 mm). Na slici `ep14_radnja_020` barista nije u prvom kadru (po proračunu je oko 39° od osi kamere, a pola širine kadra je 17,5°), pa se „barista pogleda dolje" (037–049) ne vidi. Prijedlog: ista kamera šanka za sva tri stanja gosta, kako sprint traži, a između prvog i drugog stanja kratki kontraplan baristina lica odozdo. Bočni kadar otkriva postolje mirno, zatim polagano prilazi pogledu bariste. Završni kadar ostaje dvojac u profilu s vrlo sporim prilazom.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,5 s | 001–036 | uzak duž šanka: muffin lijevo, vrh kape gosta desno iza ruba ploče | `CAM_EP14_1_Sank` (2,62; 1,2; 1,175), cilj pomaknut na (2,12; 0,0; 1,20) umjesto (2,2; 0,0; 1,125) | 32 mm | mirno | rez na 037 |
| 2 | 1,5–2,6 s | 037–062 | kontraplan: barista od prsa gore, odozdo, gleda dolje prema kapi (A174 na 037–049) | novi `KAM_R`: s gostove strane šanka, oko (2,2; 0,3; 1,05), 5–8 cm iznad ploče, oko 0,9 m od baristinih očiju, cilj na oči lika 104 | 35 mm | mirno | rez na 063 |
| 3 | 2,6–3,5 s | 063–084 | isti kadar kao 1: oči gosta tik iznad ruba, uprte u muffin | `CAM_EP14_1_Sank`, isto kao 1 | 32 mm | mirno | rez stanja na 085 (ista kamera) |
| 4 | 3,5–5,5 s | 085–132 | isti kadar kao 1: gost visoko, lice u gornjoj trećini | `CAM_EP14_1_Sank`, isto kao 1 | 32 mm | mirno | rez na 133 |
| 5 | 5,5–8 s | 133–192 | široki bočni: cijelo postolje, gost na njemu, barista iza šanka | `CAM_EP14_2_Bocno` (0,55; -1,65; 1,05), cilj (2,2; 0,1; 0,95) | 20 → 24 mm | 133–150 mirno (otkriće); 151–192 spori zum, cilj klizi prema (2,45; 0,1; 1,25), između glave gosta i lica bariste | rez na 193 |
| 6 | 8–10 s | 193–240 | srednji dvojac u profilu: barista dolje lijevo, gost gore desno, muffin između | `CAM_EP14_3_Lica` (2,5; 1,45; 1,5), cilj (2,5; 0,1; 1,35) | 20 → 22 mm | vrlo spori prilaz: kamera 0,15 m prema -y kroz cijeli kadar | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | `CAM_EP14_1_Sank` (2,62; 1,2; 1,175) | 32 mm | (2,12; 0,0; 1,20) |
| 037 | `KAM_R` oko (2,2; 0,3; 1,05) | 35 mm | oči lika 104 (`L3_127_ANCHOR_eyes`) na sličici 049 |
| 063 | `CAM_EP14_1_Sank`, bez promjene | 32 mm | (2,12; 0,0; 1,20) |
| 133 | `CAM_EP14_2_Bocno` (0,55; -1,65; 1,05) | 20 mm | (2,2; 0,1; 0,95) |
| 150 | isto | 20 mm | isto |
| 192 | isto | 24 mm | (2,45; 0,1; 1,25) |
| 193 | `CAM_EP14_3_Lica` (2,5; 1,45; 1,5) | 20 mm | (2,5; 0,1; 1,35) |
| 240 | (2,5; 1,30; 1,5) | 22 mm | (2,5; 0,1; 1,35) |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 150–192; linearno na 193–240 (spori prilaz bez zastoja); ostalo konstantno. Rezovi = markeri s kamerom na 001, 037, 063, 133, 193. Rez stanja na 085 nije marker (ista kamera, mijenja se samo postolje). Cilj se može voditi praznim objektom s Track To ili, kao sada, zakretom iz `kamera(ime, lens, loc, cilj)` s ključnim sličicama rotacije.

## Zašto ovako

- Prva tri stanja gosta (kapa, oči, visoko) moraju biti u istom kadru da se vidi da je isto mjesto i isti gost. Kamera 1 se zato ne miče, samo joj je cilj malo pomaknut: kapa nije više odrezana desnim rubom, a lice gosta u stanju 3 (`ep14_radnja_105`, oči oko 18 % od vrha) spušta se na oko 24 %.
- Kontraplan 037–062 pokazuje baristu kako gleda dolje. Bez njega gledatelj ne zna da netko gleda gosta, pa ni zašto je smiješno kad je gost sljedeći put iznad njega. Rez na oči (063) tada je odgovor na baristin pogled.
- Bočni kadar je šala priče (postolje). Prvih 18 sličica mirno da se otkriće pročita, zatim spori zum prati baristin pogled od dna do vrha (137–183) i povećava mu lice.
- U završnici su potpisi oba lika u istom kadru: uši lika 903 (205) i spori treptaj lika 104 (203–219), pa F03 (221). Spori prilaz drži kadar živim bez novog reza.

## Provjera na slici

- Sličica 020: muffin i cijeli vrh kape u kadru, kapa iznad donjih 15 %.
- Sličica 045: lice bariste u središnjoj trećini, oči jasno gledaju dolje; vitrina `KU_Vitrina` i aparat ne zaklanjaju lice (položaj `KAM_R` izmjeriti u koraku 01).
- Sličica 105: oči gosta ispod gornjih 15 %; postolje se ne vidi.
- Sličica 192: barista gleda gore, vidi se barem gornja polovica postolja.
- Sličice 205 i 211: uši lika 903 i zatvoreni kapci lika 104 vidljivi na 540 piksela širine; oba lica izvan gornjih i donjih 15 %.
