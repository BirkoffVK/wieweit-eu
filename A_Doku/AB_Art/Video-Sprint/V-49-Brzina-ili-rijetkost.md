# V-49 Brzina vs. Rijetkost: Bicikl protiv Rakete (EP49)

**Stanje:** 22. 12. 2026., 3D v1 renderiran, hrvatski spojen (`Video-MPEG-proba/EP49-Oglas_hr.mp4`); Kresimir odobrio; jezici u drugoj sesiji (`PROMPT-EP47-48-49-svi-jezici.md`).
**Vrsta:** oglas - **Platforma:** Instagram Reels, Facebook - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Brzina vs. Rijetkost: Bicikl protiv Rakete*

- **Poruka i osjećaj za gledatelja:** U 15 sekundi bez ijedne rečenice pravila gledatelj usvaja najvažniju razliku WieWeit? u odnosu na sve druge kvizove: **ovdje ne pobjeđuje najbrži prst, nego najoriginalnija glava!** Cijeli osjećaj nosi drastičan kontrast tempa u 3D glumi: Wieova živčana, brzopleta bahatost naspram Weitine aristokratske mirnoće uz kavu.
- **Ciljana publika:** Ljubitelji pub-kvizova, opće kulture i putovanja (22–55 god., Instagram Reels i Facebook).
- **Scena i kadriranje:** `SC_03 Terasa kafića`. Gornjih 620 px zauzima mirna jednobojna tenda/fasada kafića. U donjih 67% krupan 3/4 kadar `FL100` (lijevo) i `FL127` (desno) za okruglim stolom (`A04 sjedi`), sa šalicama kave (1,8×) i mobitelima (2×), bez preklapanja šešira i glava.
- **Režija i gluma po fazama (408 f):**
  - **0,0–4,0 s (`f 1–96`) | Brzopleti „šampion“ (Wie):** Čim se pitanje pojavi, Wie manično i ubrzano lupa po mobitelu (`A07 tipka po mobitelu`, visoka brzina), ponosno lupi mobitel na stol (`A26 odloži mobitel na stol`) i samodopadno namigne u stranu (`A178 gesta odmjeravanja` + `F12 Namigivanje`, `F03 Zadovoljan`). Ali gore mu se za očiti odgovor pojavi tek sivi **`🚲 +15 km · Često!`** — izraz mu istog trena padne u zbunjeni šok (`F06 Iznenađen`).
  - **4,0–9,5 s (`f 96–228`) | Snaga mirnoće (Weit):** Za to vrijeme Weit uopće ne žuri — polako otpije gutljaj kave zatvorenih očiju (`A15 pije kavu za stolom`), spusti šalicu, nakratko duboko promisli s rukom uz bradu (`A11 razmišlja`, `F09 Razmišlja`), ležerno uzme mobitel sa stola (`A27 uzme mobitel sa stola`) i jednim jedinim mirnim dodirom (`A07 tipka po mobitelu`) pošalje rijedak odgovor. Gore eksplodira zlatno-zelena **`🚀 +87 km · SUPER RIJETKO!`** (`F02 Veseo`).
  - **9,5–13,0 s (`f 228–312`) | Nevjerica i bijes:** Wie se nagne da na svoje oči provjeri njezin ekran (`A10 pogleda u tuđi mobitel`), šokirano se trzne (`A206 trzne se`) i od `f 252` ulazi u **neprekinuti `F07 Ljut`** s `A204 ruke na glavu` (ruke ispod y = 620 px).
  - **13,0–17,0 s (`f 312–408`) | Tihi trijumf:** Weit izvede svoj potpisni `A189 spori treptaj` i sa zadovoljnim osmijehom pogleda ravno u kameru (`A174 gleda u zadanu točku`, `F03 Zadovoljan`), dok Wie ostaje bijesan (`F07 Ljut`) sve do zadnje sličice `f 408`.
- **2D UI (`NOVO` — `build_ep49.py`):** **NE prikazivati svih 8 vozila** (na mobitelu je presitno!). Prikazati 1 kratko pitanje + **samo 2 ogromne, trenutno čitljive kontrastne kartice rezultata**: lijevo Wie `🚲 +15 km · Često!`, desno Weit `🚀 +87 km · SUPER RIJETKO!`. CTA (`12,8–17,0 s`): `Ne pobjeđuje najbrži — nego najrjeđi!` / `Igraj besplatno → wieweit.com`.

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
| f 1-96 | Wie | ubrzano tipka (A07), odloži mobitel (A26), odmjeri i namigne (A178) | zadovoljan, pa iznenadjen | mobitel, pa gore |
| f 1-96 | Weit | pije kavu (A15) | zadovoljan, zatvorene oči | šalica |
| f 96-228 | Weit | uzme mobitel (A27), razmisli (A11), jedan dodir (A07) | razmislja, pa veseo | gore u stranu, pa mobitel |
| f 228-312 | Wie | nagne se prema njezinu ekranu (A10), trzne se (A206, `uzmak=0`), ruke na glavu (A204) | iznenadjen, od f 252 ljut do kraja | njezin ekran |
| f 312-408 | Weit | spori treptaj (A189) | zadovoljan | kamera (A174) |
| f 312-408 | Wie | ostaje pogrbljen | ljut | Weit, pa kamera |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Okrugli stol na terasi, stolice (2) | dijelovi kompleta terase | nemaju finalni model (novi FP); može poslužiti `FP017` i `FP018` | - |
| Šalica s kavom (2) | `FP048` | postoji, u sceni 1,8× | diže se (A15) |
| Mobitel (2) | `FP047`, u ruci `EK_Telefon` | postoji, u sceni 2× | na stol i sa stola |

## Pokreti

- Sve šifre postoje.
- **Redoslijed kod Weit je promijenjen:** A11 traži da druga ruka drži mobitel, pa ga uzme (A27) prije razmišljanja, ne poslije.
- A15 traži praznu ruku: Weitin mobitel na početku leži na stolu.
- Da se vidi razlika u tempu, Weit pije već dok Wie lupa po mobitelu.

## Sadržaj iz aplikacije

- **Pitanje** (izdanje 04, `02.06.30`): „Navedi državu u Europi.“
  Njemačka = `🚌 +29 km · Srednje` (najčešći odgovor), **San Marino** = `🚀 +87 km · Raketa!` (zamjena: Lihtenštajn). Obje brojke vrijede za istu rutu od oko 497 km.
- **Bus umjesto bicikla:** nijedan odgovor u bazi ne počinje dan kao bicikl. Naslov je zato „Bus protiv rakete“.
- Rijetkost je izračunata kao na početku dana u igri (iz posjećenosti odgovora, stanje baze 22. 12. 2026.); kasnije je pomiču stvarni odgovori igrača.
- Pitanje je iz izdanja 04; objava oglasa o tome ne ovisi (Kresimir 22. 12. 2026.).

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP49 SC_03_Cafe_Terrace ep49_brzina.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP49_ZidTamni`), isto za svih 9.
- **Gornja trećina (y 0-620):** rješava se pomakom kamere (`shift_y`) kao u `ep24_promo.py`. Ruke kod slavlja ostaju ispod te crte: manji `intenzitet` za A12 i A14.
- **Emocije:** iz `kompleti/emocije.json`, uvijek `jak`. F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja.
  F08 (pospan) postoji samo kao izraz lica, bez jake verzije s tijelom u toj tablici. Ljutnja do kraja: `drzi_lice`.
- **Trzaj lika koji sjedi:** `A221_razbudi_se` (prazne ruke, kukovi ostaju na sjedalu). A206 je samo za lika koji stoji: sjedećem digne kukove.
- **Kamera i zid:** `oglas_kamera.py` (`slozi`, `upisi`), kao u `ep46_kava.py`.
- **Savijanje trupa** (8 rezova): `trup3.primijeni`.
- **2D sloj:** zaseban FFmpeg nemamo; slaže se kao `compose_ep24_promo.py` (Pillow slike + Blenderov montažni dio), s blokom `CONFIG`. **Jedna verzija od 408 sličica za sve mreže** (Kresimir 22. 12. 2026.; vrijedi umjesto dvije verzije iz dijela A). Zajedničku osnovu dovoljno je napraviti jednom, za prvu epizodu koja krene.
- **Izgled:** logo i boje iz `video-scena-reklama/aplikacija.md`, font Poppins.

## Otvoreno za Kresimira

- Kafićki stol i stolice koji postoje ili novi modeli s terase (trebaju i za EP31).

## Odluke i primjedbe

- 22. 12. 2026. Kresimir: kontekst spremiti sada, video se u tom razgovoru ne radi.
- 22. 12. 2026. Kresimir: sitne ispravke napraviti prema stanju u bazi; novog lika bira Claude, uz našu trojku smiju ponekad doći još dva ili tri lika.
- 22. 12. 2026. Izrada v1: kafić kao EP43 (FP017, FP018), ali Weit lijevo, Wie desno. Šalica FP048 u sceni 1,35 x MJ (1,8 joj je prekrivala lice). Weit pokaže ekran (A09), Wie ga pogleda (A10) i trzne se (A221).
- Natpisi: „Tko će stići dalje?“, Najbrži odgovor Njemačka +29 km, „Ona još razmišlja ...“, Najrjeđi odgovor San Marino +87 km. Završna kartica bez „Igraj besplatno“: „3 besplatne vožnje svaki dan“.
- 22. 12. 2026. Kresimir: oglas ne čeka izdanje 04. Blizina glava oko sličice 20 ostaje kakva jest.

## Datoteke

3D: `kompleti/ep49_brzina.py` -> `A_Doku/AB_Art/Video -2 krug/EP49_Kafic_Brzina_clean.blend`. Natpisi: `kompleti/build_ep49.py`.

## Oglas na svim jezicima (22. 12. 2026.)

- **Tekst po jeziku:** `kompleti/build_ep49.py` (`TEKST`, 43 jezika). Kopija prije izmjena: `kompleti/Arhiva/build_ep49_2026-12-22_prije-svih-jezika.py`.
- **Slaganje:** `kompleti/slozi_ep49_svi.py` u `Video-MPEG-proba/E49-Oglas-49/` (`EP49-Oglas_<kod>_1080.mp4`); render `EP49-Kafic_v1`. Pokreće Kresimir.
- **Odgovori:** najbrži je svugdje Njemačka (najčešći odgovor u bazi na svim jezicima, zato +29 km i bus vrijede). Raketu imaju samo San Marino i Lihtenštajn: svugdje San Marino, samo talijanski ima Lihtenštajn.
- **Stanje:** prijevodi upisani i pregledani na sličicama; slaganje pokreće Kresimir, zatim pregled po jedne sličice iz svakog. Odgovori potvrđeni preko glavne sesije 22. 12. 2026.

| Jezik | Najbrži | Najrjeđi |
|---|---|---|
| hr | Njemačka | San Marino |
| de | Deutschland | San Marino |
| az | Almaniya | San-Marino |
| bg | Германия | Сан Марино |
| bs | Njemačka | San Marino |
| ca | Alemanya | San Marino |
| cs | Německo | San Marino |
| da | Tyskland | San Marino |
| de-CH | Deutschland | San Marino |
| el | Γερμανία | Άγιος Μαρίνος |
| en | Germany | San Marino |
| es | Alemania | San Marino |
| es-AR | Alemania | San Marino |
| et | Saksamaa | San Marino |
| fi | Saksa | San Marino |
| fr | Allemagne | Saint-Marin |
| ga | An Ghearmáin | San Mairíne |
| hu | Németország | San Marino |
| hy | Գերմանիա | Սան Մարինո |
| is | Þýskaland | San Marínó |
| it | Germania | Liechtenstein |
| ka | გერმანია | სან-მარინო |
| la | Germania | Sanctus Marinus |
| lb | Däitschland | San Marino |
| lt | Vokietija | San Marinas |
| lv | Vācija | Sanmarīno |
| mk | Германија | Сан Марино |
| mt | Ġermanja | San Marino |
| nb | Tyskland | San Marino |
| nl | Duitsland | San Marino |
| pl | Niemcy | San Marino |
| pt-BR | Alemanha | San Marino |
| pt-PT | Alemanha | São Marinho |
| ro | Germania | San Marino |
| ru | Германия | Сан-Марино |
| sk | Nemecko | San Maríno |
| sl | Nemčija | San Marino |
| sq | Gjermania | San Marino |
| sr | Nemačka | San Marino |
| sr-ME | Njemačka | San Marino |
| sv | Tyskland | San Marino |
| tr | Almanya | San Marino |
| uk | Німеччина | Сан-Марино |
