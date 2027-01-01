# V-41 Dijaspora: 1 pitanje, 2 jezika (EP41)

**Stanje:** 22. 12. 2026., 3D scena v1 složena (`Video -2 krug/EP41_Aerodrom_Dijaspora_clean.blend`), hrvatski natpisi spremni (`build_ep41.py`); render v1 gotov i spojen: `Video-MPEG-proba/EP41-Oglas_hr.mp4`, hrvatski tekst odobren 22. 12.; upute za ostale jezike u `PROMPT-EP41-svi-jezici.md`.
**Vrsta:** oglas - **Platforma:** Facebook, Instagram Reels - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Dijaspora: 1 pitanje, 2 jezika (`AD_DUAL_LANG`)*

- **Poruka i osjećaj za gledatelja:** Gledatelj treba u tri sekunde osjetiti toplinu i zabavu zajedničkog igranja preko granica — „isto pitanje na mom i tvom jeziku, pa hajde da vidimo tko je pametniji!“. Bez ijedne riječi objašnjavanja osjeća se kontrast između Wieove samouvjerene, glasne hvalisavosti i Weitine smirene nadmoći.
- **Ciljana publika:** Dijaspora, putnici i dvojezične obitelji (25–55 god., Facebook i Instagram Reels).
- **Scena i kadriranje:** `SC_08 Aerodrom`. Postaviti kameru tako da gornjih 620 px pokriva tamniji gornji zid/info-ploču čekaonice (NE presvijetlu staklenu stijenu iza koje bi tekst nestao). U donjih 67% sjede dvoje putnika na 1. i 3. sjedalu blago dijagonalno u 3/4 profilu (dovoljan razmak između velikih glava i panama šešira), s koferima `FP009` uz noge koji odmah daju kontekst putovanja.
- **Likovi i prigušena paleta odjeće (suptilno sugeriraju dvije zemlje bez vrištećih boja):**
  - `FL100` (Wie, lijevo — prigušeni HR tonovi): tamnoplavi gornji dio `#2B466E`, prljavobijele hlače `#E4DFD6`, grimizna vrpca šešira `#A6343A`.
  - `FL127` (Weit, desno — prigušeni DE tonovi usklađeni s crvenom kosom): antracit gornji dio `#2E323A`, zagasito zlatno-oker `#C29638`.
- **Režija i gluma po fazama (408 f):**
  - **0,0–3,0 s (`f 1–72`) | Bahati početak:** Oboje sjede (`A04 sjedi`) i gledaju u mobitele (`A06 drži mobitel i gleda ga`). Wie je uvjeren da je već pobijedio: nagne se torzom, kratko izvede svoju potpisnu gestu `A178 gesta odmjeravanja` (u stranu prema ekranu + `F12 Namigivanje`), energično utipka očiti odgovor (`A07 tipka po mobitelu`) i ponosno okrene mobitel prema Weit (`A09 pokaže mobitel drugome`, `F03 Zadovoljan`) kao da kaže „probaj ti to nadmašiti“.
  - **3,0–6,0 s (`f 72–144`) | Smireni odgovor:** Weit uopće ne pada na provokaciju — samo proviri u njegov ekran (`A10 pogleda u tuđi mobitel`), lagano podigne obrve (`F15 Podizanje obrva`), izvede svoj potpisni `A189 spori treptaj` i zatim mirno, promišljeno utipka svoj odgovor na njemačkom (`A07 tipka po mobitelu`, `F09 Razmišlja`).
  - **6,0–12,0 s (`f 144–288`) | Preokret:** U gornjem UI-ju Wieov očiti odgovor dobiva tek skromni autobus, dok Weitin rijedak odgovor lansira raketu. Weit se iskreno nasmije i kratko proslavi (`A14 pobjeda`, ruke ostaju ispod y = 620 px, `F04 Smijeh` → `F02 Veseo`). Wie doživi hladan tuš: naglo se trzne unatrag torzom (`A206 trzne se`, `F06 Iznenađen`) i od `f 192` prelazi u duboki, neprekinuti bijes (`F07 Ljut`).
  - **12,0–17,0 s (`f 288–408`) | Poanta prema gledatelju:** Weit se smiri i sa zadovoljnim osmijehom pogleda ravno u kameru (`A174 gleda u zadanu točku`, `F03 Zadovoljan`); Wie ostaje pogrbljen u `F07 Ljut` i mrko prostrijeli kameru (`A174`).
- **2D UI (`NOVO` — `build_ep41.py`):** **Izbaciti `0/3` traku** kako bi poruka ostala kristalno čista. Umjesto dva uska stupca jedan kraj drugog, postaviti **dvije široke vodoravne kartice jednu ispod druge** (duplo veći font, čitljivo i starijoj FB publici):
  - Gornja kartica (`🇭🇷 HR`): `Grad na rijeci u Europi` → Wie: `Pariz` (`🚌 +25 km · Često`)
  - Donja kartica (`🇩🇪 DE`): `Stadt an einem Fluss in Europa` → Weit: `Passau` (`🚀 +134 km · SUPER RIJETKO!`)
  - CTA (`12,8–17,0 s`): `1 pitanje · 35 jezika · Igrajte zajedno` / `3 besplatne vožnje dnevno → wieweit.com`.

## Zajednički režijski okvir (isti za EP41-EP49)

- **Format i čitljivost na mobitelu:** 1080×1920 (9:16), 24 fps, 17,0 s (408 sličica), **jedan miran kadar bez rezova**. Otkrivamo u visinu i dubinu, nikad u širinu (da likovi ne postanu sitni).
- **Split-screen kompozicija:**
  - **Gornjih ~33% (y = 0 do 620 px):** mirna, tamnija kontrastna površina bez glava, šešira i podignutih ruku — tu ide čitav 2D UI i završni CTA (`wieweit.com`, bez navođenja cijene pretplate).
  - **Donjih ~67% (y = 620 do 1920 px):** krupni likovi u **3/4 profilu prema kameri** (lica moraju dominirati i biti čitljiva na malom ekranu). Desnih ~15% (TikTok/Reels tipke) i donjih ~20% (opisi) su rizične zone — ključna lica i rekvizite držati u čistom središnjem i lijevom dijelu.
- **Emocija i kontinuitet glume:** film mora biti jasan bez zvuka i bez govora. Aktivno koristi **8 horizontalnih rezova torza** (pogrbljenost, nagib naprijed, trzaj unatrag) kako bi se emocija čitala iz cijele siluete, ne samo iz lica. Kad lik uđe u ljutnju (`F07 Ljut`), drži je **neprekinuto do zadnje sličice `f 408`** bez zalutalih neutralnih ili nasmijanih sličica. `F15 Podizanje obrva` koristiti samo na `FL127` (kod `FL100` i `FL107` kapa pokriva obrve). Kod `A178 gesta odmjeravanja` ruka ide u stranu prema cilju (nikad ravno u kameru).
- **Dvije platformske verzije iz istog čistog 3D rendera (`EP<NN>_3D.mp4`, 0 teksta u 3D-u):**
  - Parametrizirana Python/Pillow/FFmpeg skripta (`CONFIG` na vrhu za brzu promjenu jezika/pitanja bez novog Blender rendera).
  - `tiktok`: ~17,0 s, brži ritam.
  - `facebook`: ~20,5 s, blago produženi mirni dijelovi za čitanje u FFmpeg-u + 14–15% veći font. Donji padding svake 2D kartice ≥ 28 px; završni CTA ostaje vidljiv do zadnje sličice.

# B. Provjera i priprema za izradu

## Likovi i pogledi

| Kad | Tko | Radi (šifra) | Emocija | Gleda |
|---|---|---|---|---|
| f 1-72 | Wie | sjedi, odmjeri i namigne (A178 s `namig=True`), tipka (A07), pokaže mobitel (A09) | zadovoljan | Weit |
| f 72-144 | Weit | pogleda njegov ekran (A10), spori treptaj (A189), tipka (A07) | mirna, F15, razmislja | njegov ekran, pa svoj |
| f 144-288 | Weit | slavi (A14, mobitel ostaje u ruci) | odusevljen, pa veseo | gore, pa Wie |
| f 144-408 | Wie | trzne se (A206, `uzmak=0`), pogrbi se | iznenadjen, od f 192 ljut do kraja | Weit, na kraju kamera |
| f 288-408 | Weit | smiri se | zadovoljan | kamera (A174) |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Kofer (2) | `FP009` | postoji | - |
| Red od tri sjedala | `AE_Sjedala3` iz kompleta | nema finalni model (novi FP) | - |
| Mobitel | `FP047`, u ruci `EK_Telefon` | postoji | - |

## Pokreti

- Sve šifre postoje. A04 ima izbor mjesta (`mjesto=1` i `mjesto=3`).
- **A178 traži praznu ruku**, a Wie drži mobitel objema rukama. Rješenje: gesta prije nego primi mobitel drugom rukom, ili mobitel u jednoj ruci.
- Wie pri trzaju (A206) još drži mobitel: prije f 144 ga spusti u krilo, jer A26 traži stol, kojeg na aerodromu nema.
- Vrpca šešira nema zaseban materijal po imenu (postoji `L3_100_panama_Boja`); pri izradi pogledati može li se obojiti odvojeno.

## Sadržaj iz aplikacije

- **Vrijedi (Kresimir 22. 12.: drugo pitanje za ovaj oglas):** „Navedi nešto što ide u kofer.“ / „Nenne etwas, das in den Koffer kommt.“ Wie: **Čarape**, autobus +49 km; Weit: **Ajvar**, raketa +134 km. Napisao Claude, Kresimir odobrio. U drugim jezicima rijedak odgovor je domaća stvar te zemlje, ne prijevod ajvara.
- **Promijenjeno 22. 12. 2026. (Kresimir, nakon Geminijeva pregleda):** odgovor na donjoj kartici uvijek je na jeziku te kartice: njemački „Wärmflasche“, a u oglasima `de` i `de-CH` engleski „Hot-water bottle“. „Ajvar“ i domaće stvari po zemlji više se ne prikazuju.
- **Promijenjeno 29. 12. 2026. (Kresimir):** u svim jezicima obje su kartice na jeziku oglasa: „Čarape“ i „Termofor“ (npr. pl „Skarpetki“ i „Termofor“). Njemačke i engleske donje kartice više nema. Riječi: `RAKETA` u `build_ep41.py`; stara 43 videa: `Video-MPEG-proba/Arhiva/E41-Oglas-41_njemacka-kartica_2026-12-22/`. Za provjeru izvornih govornika: ka, mt, lb, la.
- Zamijenjeno pitanje (izdanje 03, `02.03.01`): „Navedi europski glavni grad.“ / „Nenne eine europäische Hauptstadt.“
- **Wie: Berlin** (najčešći odgovor, jednako se piše na oba jezika): `🚌 +49 km · Srednje`. Pariz je u bazi rjeđi (vlak, +67 km), pa nije dobar primjer čestog odgovora.
- **Weit: Valletta** (u bazi raketa, jednako na oba jezika; zamjena: Vaduz): `🚀 +134 km · Raketa!`.
- Obje brojke vrijede za istu rutu od oko 766 km. Rijetkost je izračunata kao na početku dana u igri (iz posjećenosti odgovora, stanje baze 22. 12. 2026.); kasnije je pomiču stvarni odgovori igrača.
- U natpisu piše **39 jezika**: toliko jezika sučelja ima baza 22. 12. 2026. („35“ iz glavnog vodiča je starije).

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP41 SC_08_Airport ep41_dijaspora.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP41_ZidTamni`), isto za svih 9.
- **Gornja trećina (y 0-620):** rješava se pomakom kamere (`shift_y`) kao u `ep24_promo.py`. Ruke kod slavlja ostaju ispod te crte: manji `intenzitet` za A12 i A14.
- **Emocije:** iz `kompleti/emocije.json`, uvijek `jak`. F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja.
  F08 (pospan) postoji samo kao izraz lica, bez jake verzije s tijelom u toj tablici. Ljutnja do kraja: `drzi_lice`.
- **Trzaj lika koji sjedi:** `A221_razbudi_se` (prazne ruke, kukovi ostaju na sjedalu). A206 je samo za lika koji stoji: sjedećem digne kukove.
- **Kamera i zid:** `oglas_kamera.py` (`slozi`, `upisi`), kao u `ep46_kava.py`.
- **Savijanje trupa** (8 rezova): `trup3.primijeni`.
- **2D sloj:** zaseban FFmpeg nemamo; slaže se kao `compose_ep24_promo.py` (Pillow slike + Blenderov montažni dio), s blokom `CONFIG`. **Jedna verzija od 408 sličica za sve mreže** (Kresimir 22. 12. 2026.; vrijedi umjesto dvije verzije iz dijela A). Zajedničku osnovu dovoljno je napraviti jednom, za prvu epizodu koja krene.
- **Izgled:** logo i boje iz `video-scena-reklama/aplikacija.md`, font Poppins.

## Otvoreno za Kresimira

- Ništa; sve odlučeno 22. 12. 2026.

## Odluke i primjedbe

- 22. 12. 2026. Kresimir: kontekst spremiti sada, video se u tom razgovoru ne radi.
- 22. 12. 2026. Kresimir: sitne ispravke napraviti prema stanju u bazi; novog lika bira Claude, uz našu trojku smiju ponekad doći još dva ili tri lika.

## Datoteke

`kompleti/ep41_dijaspora.py` (3D), `kompleti/build_ep41.py` (2D natpisi, vlastiti raspored s dvije kartice), scena `Video -2 krug/EP41_Aerodrom_Dijaspora_clean.blend`.

## Izvedeno (v1, 22. 12. 2026.)

- Novi model FP049 (tri sjedala). A221 radi i s mobitelom u desnoj ruci. A09 dobio `ruka` i `otvori`: mobitel pruža ruka bliža drugome, ekran se vidi i s kamere.
- Wie gestu (A178) radi lijevom rukom dok desna drži mobitel; ne sprema ga u krilo, nego ga drži do kraja.
- Odjeća i vrpca šešira obojene samo u ovoj epizodi (`oglas_kamera.upisi(..., odjeca=...)`); finalni modeli su isti.
- Kartice: oba pitanja od početka, prvi odgovor od 52. sličice, drugi od 146., završna ploča od 308.

## Svi jezici (22. 12. 2026.)

- **Stanje:** GOTOVO. 43 videa 1080×1920 u `Video-MPEG-proba/E41-Oglas-41/` (`EP41-Oglas_<kod>_1080.mp4`), ponovno složena 22. 12. 2026. s odgovorom na jeziku donje kartice (Wärmflasche, u de i de-CH Hot-water bottle), pregledana po jedna sličica iz svakog. Skripta: `kompleti/slozi_ep41_svi.py`, tekst: `build_ep41.py`.
- **3D render:** `EP41-Aerodrom_v1_0001-0408.mp4` već je 1080×1920, novi ne treba. Skripta sama uzima najnoviji render pune veličine.
- **Rijedak odgovor:** domaća stvar po tablici u `PROMPT-EP41-svi-jezici.md`, ništa nije mijenjano. Dug odgovor: manji kilometri, po potrebi dva reda (cs, es-AR).
