# Sprint V-16 – Samo još jedan vagon (EP16)

**Stanje:** v2 20. 12. (po V-00 5.8: lice vidljivo, scenarij pogleda, emocije jak), čeka pregled
**Preduvjet:** `V-00-Pregled.md`
**Scena:** nova kulisa – željeznički prijelaz (prijedlog naziva: `SC_11_Rail_Crossing.blend`)
**Likovi:** 100
**Pitanje:** Koliko još?
**Cijena:** srednja
**Posebnost:** vlakovi su tema igre. Ovo je najizravnija veza s Wie weit? među svim pričama.

## Priča

100 čeka iza spuštene rampe i gleda na sat. Prođe zadnji vagon, pogled se otvori, 100 se ozari i namigne. U tom trenutku drugim kolosijekom iz suprotnog smjera naiđe drugi vlak. 100 opet pogleda na sat.

Kriva procjena: „još samo ovaj vagon". Namig dolazi točno prije nego što se pokaže da nije.

## Jezgra 10 s

| Vrijeme | Sličice | Radnja |
|---|---|---|
| 0–1,5 s | 001–036 | Vagon prolazi iza rampe. 100 pogleda na zapešće (A03). |
| 1,5–3,5 s | 037–084 | Prati vagone pogledom (A174). Pojavi se kraj zadnjeg vagona. |
| 3,5–5,5 s | 085–132 | Zadnji vagon izađe, pogled se otvori. 100 se ozari (F02) i namigne (F12). |
| 5,5–8 s | 133–192 | Na sličici 133 iz suprotnog smjera ulazi moderni vlak i prekrije pogled. Osmijeh nestane (F05). |
| 8–10 s | 193–240 | Pogled na zapešće (A03). Zadnja poza jednaka je prvoj (petlja). |

Gesta odmjeravanja se ovdje ne koristi.

## Postojeće

A03 čeka, A174, A13, F12, F02, F03, F05. Parna lokomotiva s putničkim vagonima i moderni vlak (`vozila/`), kolosijek `KO_Kolosijek`, ograda `KO_Ograda`, telegrafski stup, teren i nebo iz kompleta prirode.

## Novo

| Što | Cijena | Napomena |
|---|---|---|
| Kulisa prijelaza s dva kolosijeka | srednja | složena iz postojećih kompleta: dva usporedna kolosijeka, cesta koja ih siječe, ograda, pozadina |
| Rampa | niska | novi model: stup, motka u crveno-bijelim poljima, spuštena |
| Usklađen prolazak dvaju vlakova | niska | pomak korijena vozila po ravnom kolosijeku |

## Što znamo (iz skripti, nije izmjereno)

- Željeznički prijelaz i rampa ne postoje ni u jednoj sceni.
- Vozila se u scenu dodaju funkcijom `dodaj_vozilo` (`scene_ulica.py`) u mjerilu `VS` = 1,82.
- Vožnja po krivulji (Follow Path) postoji samo na karti (`karta_dopune.py`). Ovdje je kolosijek ravan, pa je dovoljan pomak korijena po osi.
- Naziv `SC_11` je prijedlog. Ako kulisa ostane samo za ovu priču, može se graditi i u skripti epizode.

## Koraci

### V-16-01: kulisa

- Novi modul (npr. `prijelaz.py`) s funkcijom scene i unosom u `run_scena.py`, po uzoru na postojeće scene. Rampa ide u kit kolodvora (`kolodvor.py`, `bash gradi_kit.sh KO_Kit`). `provjeri_zfight.py` = 0, `provjeri_zfight_scena.py` = 0.
- Dva usporedna kolosijeka. Bliži: parni vlak. Dalji: moderni vlak, suprotan smjer.
- 100 stoji pred rampom, licem prema pruzi.
- Kamera 9:16, tričetvrtinski sa strane: lice u središnjoj trećini, vagoni prolaze u dubini iza rampe. Kamera ne može biti ravno ispred lika jer on gleda prema pruzi.
- Izmjeri duljinu vagona i odredi brzinu tako da zadnji vagon izađe iz kadra oko sličice 108.
- Slike: prazan kadar, kadar s vagonom iza rampe, kadar s otvorenim pogledom.

### V-16-02: radnja

- Na početku se vide samo vagoni; lokomotiva je već prošla.
- Nakon zadnjeg vagona pruga je prazna 8 do 12 sličica. Probaj obje vrijednosti i preporuči jednu.
- Namig: oko **bliže kameri**. Namig završava neposredno prije sličice 133.
- Moderni vlak ulazi točno na sličici 133 i pokriva pogled do kraja filma.
- Prvi vlak je parni, drugi moderni: razlikuju se oblikom i bojom i bez zvuka.
- Petlja: poza zapešća na sličici 240 jednaka je onoj na sličici 001. Na spoju se ne smije vidjeti promjena vlaka; uskladi što se iza rampe vidi na prvoj i zadnjoj sličici.

### V-16-03: animatic

- Film 9:16. Pusti ga i dvaput zaredom, da se vidi spoj petlje.
- Posebno: čita li se drugi vlak kao drugi vlak, a ne kao nastavak prvoga.

## Na što paziti

- Vagoni su veliki prema liku; rampa i lik moraju ostati čitljivi ispred njih.
- 100 se ne ljuti. Osmijeh nestane i on se vrati satu.
- Proširenje (104 stoji uz njega i uživa u vlakovima) nije dio jezgre.

## Isporuka

`kompleti/prijelaz.py` (ako se radi kao scena), `kompleti/ep16_samo_jos_jedan_vagon.py`, `kompleti/EP16_Prijelaz_Vagon.blend`, slike `renderi/ep16_*.png`, `renderi/EP16_10s_H01_C01_9x16_INT_animatic.mp4`.

## Dokumentacija isti dan

Nova scena u popis asseta (poglavlje 5) i u `POPIS_REKVIZITA.md`, zajedno s rampom. Redak u poglavlju 8 kataloga.

## Čista scena (verzija 2, 19. 12. 2026.)

Po pravilu 5.7 iz `V-00-Pregled.md`: u sceni ostaje samo ovo, sve bijelo (`EP_Bijelo`), u boji su samo likovi.

| Ostaje | Objekt / kolekcija (ime iz skripte ili modula) | Zašto |
|---|---|---|
| Tlo | jedna ravna ploha tla (cesta pred rampom i pojas uz prugu) | na njemu stoji 100 |
| Rampa | novi model rampe (stup + spuštena motka) iz `KO_Kit` | ono pred čim lik čeka; bez nje nema priče |
| Dva kolosijeka | dvije instance `KO_Kolosijek` | po njima voze vlakovi, čitaju se kao pruga |
| Parni vagoni | putnički vagoni iz `vozila/` (`putnicki_vagoni.py`) | prvi vlak, zadnji vagon je okidač |
| Moderni vlak | `vozila/moderni_vlak.blend` | drugi vlak, obrat |
| Kamera | `CAM_EP16_9x16` (`KAM_A` iz -kamera.md) i njezin prazni cilj | jedini kadar |
| Svjetla | sunce scene | rasvjeta |
| Pomoćni | `KT_*`, ciljevi pogleda | nisu vidljivi |

**Van:** parna lokomotiva (prošla je prije sličice 001, ne vidi se), `KO_Ograda`, `KO_TelegrafskiStup`, teren, brijeg, drveće i ostalo iz kompleta prirode, cesta izvan pojasa ispod lika, sve kuće i ulični rekviziti ako se kulisa slaže iz `UL_Kit`.
**Iznimke boje:** nema. Pitanje za Kresimira: sprint traži da se parni i moderni vlak „razlikuju oblikom i bojom", a rampa je u crveno-bijelim poljima. Po pravilu su svi bijeli; razlika vlakova ostaje samo u obliku (parni vagoni niski i zaobljeni, moderni vlak dug i gladak), a rampa je bijela motka. Treba potvrditi da se drugi vlak i tako čita kao drugi vlak.
**Za skriptu:** epizoda nije izvedena. Kulisu za ovu priču složiti odmah samo od gornjih objekata (bez ograde, stupa i terena), vozila nakon `dodaj_vozilo` prebaciti na `EP_Bijelo` (sve podređene objekte), lokomotivu ne učitati ili sakriti; skripta ispisuje popis vidljivih objekata.

## Izvještaj

(piše se nakon izvedbe)

## Izvještaj 20. 12.

`kompleti/ep16_samo_jos_jedan_vagon.py`, `Video-Out-blender/EP16_Prijelaz_Vagon.blend`. Kulisa u skripti iz SC_07 (park obrisan, ostaje sunce): tlo, 2 × 15 instanci KO_Kolosijek (y 4,0 i 6,6), lokalna rampa (stup + spuštena motka, nije u KO_Kit). Putnički vagoni (PutnickiVagoni, bez lokomotive, 19 m) voze +x 3 m/s, kraj izlazi oko 108; moderni vlak (-x, 5 m/s) ulazi na 133 i pokriva do kraja. 100: sat 2, F02 104, namig L 113, F05 150, sat 193. Jedna kamera CAM_EP16_9x16 s ciljem (35 → 50 → 35 mm po V-16 kamera); kamera je iza-sa strane (55° od pogleda) da se pruga vidi iza lika - lice je zato u poluprofilu, provjeriti. Čista bijela scena (5.7) maknuta 20. 12. (Kresimir: najprije sve u boji, čista scena kasnije); osnovni materijali.py`). Petlja 001/240: poza i kamera iste, vlak iza rampe nije isti (001 parni, 240 moderni).

## Izvještaj 20. 12. - v2 (pravila V-00 5.8)

- **Lice:** u v1 lice je bilo 100-129° od kamere (vidio se zatiljak, namig nevidljiv). v2: 100 gleda niz prugu (smjer +x, 10° prema pruzi), kamera 30° desno od smjera pogleda (sprijeda-desno, 2,5 m, 1,0 m visoko, zum 35 → 50 → 35 ostaje); pruga s vagonima je iza njega lijevo u kadru. Lice 33-60° od kamere (tri četvrtine), najviše 74°; namig 5-11°.
- **Scenarij pogleda:** prati vagone kamo odlaze (34-82), pogled se otvori na praznu prugu (85-101), **namigne u kameru** (113, oko bliže kameri), okrene se natrag i ugleda moderni vlak koji dolazi iz smjera u koji gleda (137-190), pogleda sat (193).
- **Emocije (sve jak):** rezigniran (sat) → fokus (još malo) → iznenadjen (kraj vlaka, 86) → odusevljen (ozari se, 101) → namig → veseo → iznenadjen (drugi vlak?!, 138) → razocaran (153) → rezigniran (sat, 193 - isto kao početak, petlja).
- **Tajming vozila** po vrhovima u kadru: zadnji vagon nestane na 108, moderni se pojavi na 133 (skripta sama namjesti).
- Glava: disanje ne vodi glavu, na kraju `zagladi_kost` (6°/sl.). Čista scena čuva kameru epizode sa zumom i ciljem (`ZADRZI_ANIM` u clean_epizoda.py).

