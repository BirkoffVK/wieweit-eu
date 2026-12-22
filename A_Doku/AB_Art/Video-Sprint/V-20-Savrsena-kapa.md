# Sprint V-20 – Savršena kapa (EP20)

**Stanje:** **IZABRANA ZA SLJEDEĆI KRUG** (Kresimir 20. 12.: ima priču) - v2 20. 12. (po V-00 5.8: bez reza, kape stavljaju sami - A199/A200, scenarij pogleda, emocije jak, mirna kamera), čeka pregled
**Preduvjet:** `V-00-Pregled.md`
**Scena:** SC_05 Dnevni boravak (`SC_05_Living_Room.blend`, modul `dnevni.py`)
**Likovi:** 903 i 104
**Pitanje:** Koliko veliko?
**Cijena:** niska do srednja
**Veza:** odvojiva kapa iz ovog sprinta treba i sprintu V-21.

## Priča

Na stoliću su dvije kape. 903 se zagleda u najveću, 104 u najmanju. Nakon reza velika kapa pokriva cijelo lice lika 903, a mala jedva stoji na tjemenu lika 104. 903 zabaci glavu i ispod oboda provire oči. Obojica su oduševljena.

Kriva procjena: svaki bira veličinu koja mu ne odgovara. Nitko ne gubi, pa ovo nije priča s obrnutim ulogama.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–1,5 s | 001–036 | Dvije kape na stoliću. Dva lica se nagnu u kadar, na dvije visine. |
| 1,5–3,5 s | 037–084 | 903 pogledom izabere veliku kapu, 104 malu (A174). |
| 3,5–5,5 s | 085–132 | Rez: na velikoj glavi sićušna kapa, na maloj glavi vidi se samo obod. |
| 5,5–8 s | 133–192 | 903 zabaci glavu, ispod oboda provire oči. |
| 8–10 s | 193–240 | Pogledi se sretnu. 903 mrda ušima (A175), 104 sporo trepne (F13) i zadovoljno se osmjehne (F03). |

Gesta odmjeravanja se ovdje ne koristi.

## Postojeće

A01, A174, A175, F03, F04, F13. Stolić `DB_Stolic`.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| Dvije odvojive kape, vrlo velika i vrlo mala | niska do srednja | novi modeli; isti kroj u dvije veličine, različite boje |
| Likovi bez svoje kape | niska | kapa lika se u ovom filmu ne prikazuje |

## Što znamo (nije izmjereno)

- Kape su sada dio lika: mreža vezana na kost glave, uređuje se u LKU-u i dolazi izvozom. Odvojive kape ne postoje.
- Likove ne mijenjamo. Kapu lika u skripti epizode samo sakrij (pronađi je u kolekciji `Lik3_<broj>`); profil i izvoz ostaju isti.
- Uz kapu se obrve ne vide. Bez kape se vide; pogledaj kako lica izgledaju otkrivena.

## Koraci

### V-20-01: kape i proba na glavama

Prije scene napravi samo ovo i pokaži:

- dvije kape u kitu dnevnog boravka (`dnevni.py`, `bash gradi_kit.sh DB_Kit`) ili u zasebnom modulu rekvizita. `provjeri_zfight.py` = 0;
- likovi 903 i 104 bez svojih kapa;
- velika kapa na glavi lika 903, mala na glavi lika 104, vezane na kost glave.

Izmjeri i pokaži slikom:

- pokriva li velika kapa oči lika 903 kad gleda ravno, i vide li se oči kad zabaci glavu;
- ostaju li uši lika 903 vidljive ispod oboda (inače se A175 ne vidi);
- stoji li mala kapa na tjemenu lika 104 bez prolaska kroz glavu.

Ako oči ne provire ili uši nestanu, mijenjaj oblik oboda, ne glavu.

### V-20-02: scena i radnja

- Stolić u prednjem planu, dvije kape jedna uz drugu. Likovi stoje iza stolića.
- Kamera 9:16: lica na dvije visine u istom planu, kape na stoliću ispod njih.
- Naginjanje u kadar: blagi nagib tijela naprijed.
- Rez na sličici 085: kape više nisu na stoliću, nego na glavama. Zamjena se ne animira.
- Zabacivanje glave lika 903: polako, s kratkom stankom kad se oči pojave.

### V-20-03: animatic

- Film 9:16.
- Posebno: razumije li se da je svaki izabrao krivu veličinu (pogledi u 037–084 moraju biti jasni), i vide li se oči ispod oboda na ekranu mobitela.

## Na što paziti

- Kape i glave dvaju likova ne smiju se dotaknuti.
- Oba lika su zadovoljna. Nema razočaranja.
- Kapu izradi tako da se može koristiti i izvan glave (na stoliću, u letu, u kovčegu): vlastito ishodište u dnu, bez ovisnosti o liku.

## Isporuka

`kompleti/ep20_savrsena_kapa.py`, `kompleti/EP20_Dnevni_Kapa.blend`, slike `renderi/ep20_*.png`, `renderi/EP20_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Odvojive kape u `POPIS_REKVIZITA.md` i popis asseta. U izvještaju: kako se kapa lika sakriva i kako se odvojiva veže na glavu (treba sprintu V-21).

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Pod | instanca `DB_Pod` | na njemu stoje oba lika |
| Stolić | instanca `DB_Stolic` | na njemu su kape u prvom kadru |
| Dvije odvojive kape | nove kape (velika i mala) iz V-20-01 | predmet priče, na stoliću pa na glavama |
| Zid iza lica | jedan zid iz `SC05_Soba` koji je u pozadini kadra (`DB_ZidStraga` ili `DB_ZidLijevo`, prema položaju `KAM_A`), samo ako bez njega iza lica ostaje prazno | čitljivost lica u niskom kadru prema gore |
| Kamere | `KAM_A`, `KAM_B` iz -kamera.md (imena u skripti npr. `CAM_EP20_*`) i ciljevi | dva kadra |
| Svjetla | sunce `Sunce_SC05_Kamere_Svjetlo` i svjetla sobe iz `SC05_Kamere_Svjetlo` | rasvjeta |
| Pomoćni | `KT_*`, ciljevi pogleda | nisu vidljivi |

**Van:** cijeli `SC05_Vrt` (drveće `PR_Drvo_Okruglo_*`, grmovi `PR_Grm_*`); iz `SC05_Soba` `DB_Strop`, `DB_Zavjese`, akcentni zid `DB_ZidDesno_Akcent` i zidovi koji nisu u kadru; cijeli `SC05_Namjestaj` osim stolića: `DB_Tepih`, `DB_Kauc`, `DB_Fotelja`, `DB_TVKomoda`, `DB_PolicaKnjige`, `DB_Lampa`, `DB_Biljka`, `DB_Biljka_Mala`, `DB_Slike`, `DB_Sat`, šalice `UL_Salica` i `EK_Telefon` sa stolića, `EK_Tablet_Lezi`; lik 106 iz osnovne scene; vlastite kape likova 903 i 104 (sakrivene, kako sprint već traži).
**Iznimke boje:** nema. Pitanje za Kresimira: sprint traži kape „različite boje"; po pravilu su obje bijele i razlikuju se samo veličinom. Kape nisu likovi - ostaju li bijele i na glavama (lik u boji, kapa bijela)?
**Za skriptu:** epizoda nije izvedena. Skripta `ep20_savrsena_kapa.py` nakon učitavanja `SC_05` sakriva sve objekte koji nisu na popisu (i vlastite kape likova), podu, stoliću, zidu i kapama daje `EP_Bijelo` i ispisuje popis vidljivih objekata.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep20_savrsena_kapa.py`, `Video-Out-blender/EP20_Dnevni_Kapa.blend`. Kape lokalno u skripti (kruna + obod 1,45 r + crna traka): EP20_Kapa_Velika r 0,17 m crvena, EP20_Kapa_Mala r 0,035 m plava; nisu u kitu. Sakrivena vlastita kapa L3_107_pletena (127 nema kape). Likovi stoje iza I_DB_Stolic, licem prema kameri. Pogledi: 903 velika 39, 104 mala 49. Rez 85: kape skoče na glave (Child Of na kost glava), velika spuštena preko lica. 903 zabaci glavu 135-169, stanka do 188, pogledi se sretnu 200; uši 206, spori treptaj 104 210 + F03. Kamere po V-20 kamera: CAM_EP20_9x16_A_Stolic (32 mm) i B_Dvojac (40 → 60 → 40 mm zum na oči 903). Nije provjereno: provire li oči ispod oboda, vide li se uši, prolazi li mala kapa kroz glavu.

## Izvještaj 20. 12. - v2 (pravila V-00 5.8)

- **Bez reza (5.8.6):** kape ne skaču na glave. Cura (127) malu kapu stavi sama (**A199** `A199_stavi_na_glavu`: uhvati za obod, digne, nagne glavu, navuče, ruke dolje). Mali (107) ima ruku 0,23 m, a tjeme mu je 0,37 m iznad ramena: veliku kapu ne može držati iznad glave (izmjereno: šake 30 cm od kape), pa je **baci** (**A200** `A200_baci_na_glavu`: uhvati krunu sa strana, digne pred prsa, zamahne, kapa leti lukom i padne okomito preko lica).
- **Kape:** velika kruna r 0,235 (gotovo ravna, uši lika 107 su na 0,218 i ostaju unutra), obod 1,25 r; sjedne do brade. Mala r 0,035 na tjemenu. Mala ispred nje, velika ispred njega; obodi se ne dodiruju.
- **Oči provire:** od 140 zabaci glavu, kapa klizne natrag (prednji rub gore 22°), oči se vide 167-188 (provjera zrakom iz kamere: pogađa zjenicu).
- **Scenarij pogleda:** svatko gleda svoju kapu → pogledaju se (oduševljeni) → 107 namigne u kameru (48) → kape na glave (on 90, ona 101) → ona gleda njega pod kapom (iznenađena, pa se smije) → on zabaci glavu, oči provire → pogledi se sretnu, uši (205), njezin spori treptaj (211).
- **Emocije (jak), 107:** znatizeljan → odusevljen → namig → fokus → iznenadjen (pod kapom) → odusevljen. **127:** znatizeljan → veseo → fokus → zadovoljan → iznenadjen → veseo → znatizeljan → odusevljen → spori treptaj → zadovoljan.
- **Kamera:** jedna, mirna, izračunata iz cijelog filma (oba lika, kape i stolić), 32 mm, rub 5 %. Iza likova bijeli zid `EP20_Zid` (iza radnje nema praznine). Čista scena čuva kameru (`ZADRZI_ANIM`).
- Lica: 107 8-60° od kamere (76° samo dok se saginje), 127 17-64°. Ruke na kapi: velika ≤ 4 cm do puštanja, mala ≤ 6,5 cm. Nos lika 107 jedva dotakne krunu kad se sagne (1 točka).
- Nije provjereno: vidi li se mrdanje ušima (uši su pod krunom i kad kapa klizne natrag).

- **v2b (Kresimir 20. 12.: „izgleda baš fora“):** velika kapa šuplja (kruna bez dna, stijenka 1 cm, tamnija unutra, obod prsten), r 0,24 - kad se zabaci (od 167) lice lika 107 vidi se unutra (zraka iz kamere pogađa nos, oči, usta); uši (do 0,224) ostaju unutar unutarnje stijenke. Zdjela s voćem van: lokalna kopija stolića `EP20_Stolic` bez zdjele i voća (DB_Kit nepromijenjen); kape sada leže na pravoj ploči (0,305 - prije su stajale na visini zdjele, 0,36). A200: kapa ide prvo naprijed nisko, pa gore (lice ne ulazi u krunu); ruke na kapi ≤ 5 cm do zamaha; mala kapa ≤ 8 cm.
