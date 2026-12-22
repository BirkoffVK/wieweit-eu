# V-42 Obiteljska piramida: Mali pobjeđuje sve (EP42)

**Stanje:** 22. 12. 2026., 3D scena v1 složena (`Video -2 krug/EP42_Dnevni_Obitelj_clean.blend`), hrvatski natpisi spremni (`build_ep42.py`); čeka Kresimirov render i pregled teksta.
**Vrsta:** oglas - **Platforma:** Facebook, Instagram - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Obiteljska piramida: Mali pobjeđuje sve (`Family` – 4 odvojena računa)*

- **Poruka i osjećaj za gledatelja:** Topla, duhovita obiteljska pobjeda „Davida protiv trojice Golijata“. Gledatelj bez ikakvog nabrajanja cijena odmah vidi i osjeća prednost obiteljskog igranja: četvero različitih ljudi, svatko na svom ekranu i svom računu, a najmanji klinac pomete sve odrasle jednim briljantnim odgovorom.
- **Ciljana publika:** Roditelji, obitelji s djecom i ekipe od 4 prijatelja (30–55 god., Facebook i Instagram).
- **Scena i kadriranje (ključno za mobitel!):** `SC_05 Dnevni boravak`. Gornjih 620 px zauzima mirni gornji zid iznad kauča. **NE slagati 4 lika u jedan široki red** (lica bi postala presitna, a 4. lik bi pao pod TikTok gumbe). Posložiti ih u **piramidu u dubinu unutar lijevo-središnjih 80% kadra**:
  - Prednji plan (najkrupnije): `FL107` (Little Q) sjedi naprijed na rubu kauča/stolića s kratkim nogama ispruženim ravno naprijed kao dijete i drži veliki tablet `FP011` (`A28 koristi tablet`).
  - Srednji plan (kauč): `FL100` (Wie, lijevo) i `FL127` (Weit, desno) sjede (`A04 sjedi`) s mobitelima (`A06`/`A07`).
  - Stražnji plan (u sredini iza naslona kauča, glava jasno vidljiva između Wiea i Weit): gostujući lik `60` stoji (`A01 stoji i diše`) s mobitelom. Sva 4 lica gledaju u 3/4 profilu prema kameri bez preklapanja glava.
- **Režija i gluma po fazama (408 f):**
  - **0,0–4,0 s (`f 1–96`) | Obiteljska koncentracija:** Sva četvorica istovremeno igraju (`A07 tipka po mobitelu`, Little Q `A28 koristi tablet`). Odrasli su samouvjereni i opušteni (Wie se čak nagne bočno u hvalisavom stilu `A181 naginje se u stranu sjedeći`, `F03 Zadovoljan`), dok mali Little Q u prednjem planu ozbiljno i skoncentrirano razmišlja (`F09 Razmišlja`).
  - **4,0–10,0 s (`f 96–240`) | Šokantni pobjednik:** U gornjoj 2×2 mreži otkrivaju se rezultati: odrasli redom dobivaju tek bicikl, bus i auto, a kartica malog Little Q-a zasvijetli zlatno (`🚀 SUPER RIJETKO!`). Little Q ponosno odloži tablet (`A26 odloži mobitel na stol`) i radosno podigne ruke u zrak (`A14 pobjeda`, ruke ispod y = 620 px, `F04 Smijeh`).
  - **10,0–17,0 s (`f 240–408`) | Kolektivni šok odraslih:** Kako bi reakcija trojice odraslih iza njega izgledala živo i komično, svaki reagira na svoj način u istom trenutku: `FL100` hvata glavu u nevjerici i bijesu (`A204 ruke na glavu`, neprekinuti `F07 Ljut` do `f 408`), `FL127` u čudu stavi šake pred usta (`A203 ruke na usta`, `F06 Iznenađen`), a lik `60` iza njih u očaju pokrije oči (`A205 pokrije oči`, `F06 Iznenađen`). U prednjem planu mali pobjednik Little Q sretno pogleda ravno u kameru (`A174 gleda u zadanu točku`, `F02 Veseo`).
- **2D UI (`NOVO` — `build_ep42.py`):** **2×2 mreža** (2 kartice gore, 2 dolje — krupne i čitljive) za 4 odvojena profila (`Wie 🚲`, `Weit 🚗`, `Gost 🚌`, i zlatno uokvireni `Little Q 🚀 SUPER RIJETKO!`) uz gornji bedž `4 zasebna računa`. CTA (`12,8–17,0 s`): `Jedna obitelj · 4 zasebna računa` / `Isprobaj besplatno → wieweit.com`.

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
| f 1-96 | Little Q | igra na tabletu (A06 s tabletom + A07) | razmislja | tablet |
| f 1-96 | Wie, Weit, gost | tipkaju (A07); Wie se nagne u stranu (A181) | zadovoljan | svoj ekran |
| f 96-240 | Little Q | odloži tablet (A26), slavi (A14) | odusevljen | gore, pa kamera |
| f 240-408 | Wie | ruke na glavu (A204) | ljut do kraja | Little Q |
| f 240-408 | Weit | ruke na usta (A203) | iznenadjen | Little Q |
| f 240-408 | gost | pokrije oči (A205) | iznenadjen | Little Q, pa ruke |
| f 240-408 | Little Q | sjedi mirno | veseo | kamera (A174) |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`, gost = `FL106`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Kauč | `FP021` | postoji | - |
| Tablet | `FP011` | postoji | - |
| Stolić u dnevnom boravku | `FP023` | postoji, treba za A26 | - |
| Mobitel (3) | `FP047`, u ruci `EK_Telefon` | postoji | - |
| Četvrti lik (gost) | `FL106` | postoji | - |

## Pokreti

- A28 nije zasebna funkcija: tablet se drži kroz A06 (`uredjaj="EK_Tablet_Lezi"`), a tipka kroz A07.
- A26 traži stol pred likom, pa Little Q treba sjediti uz stolić.
- A203, A204 i A205 trebaju obje ruke. Odrasli prije toga moraju maknuti mobitel (krilo ili A08b), inače mobitel ide s rukama pred lice.
- Pri podizanju ruku Little Q ne smije zakloniti lica iza sebe.

## Sadržaj iz aplikacije

- Vozila bus, auto, vlak i raketa postoje u pravilima igre. **Bicikl** se na početku dana ne pojavljuje ni kod jednog odgovora (hr-HR, izdanje 03), pa umjesto njega ide bus.
- „4 zasebna računa“ odgovara vodiču (Family = 4 odvojena računa).
- Završni poziv: „**Probaj besplatno** → wieweit.com“ (Kresimir 22. 12. 2026.: Family je plaćen, „Igraj besplatno“ uz 4 računa obećava previše; cijenu ne reklamiramo).

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP42 SC_05_Living_Room ep42_obitelj.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP42_ZidTamni`), isto za svih 9.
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
- 22. 12. 2026. Claude: četvrti lik je **106** (`FL106`): visok, duga sijeda kosa, okrugle naočale, plava majica, smeđe hlače. Bez šešira, pa se iza kauča dobro vidi, a siluetom se razlikuje od trojke. Dio A piše „lik 60“; vrijedi 106.

## Datoteke

`kompleti/ep42_obitelj.py` (3D), `kompleti/build_ep42.py` (2D natpisi, 2 x 2 kartice), scena `Video -2 krug/EP42_Dnevni_Obitelj_clean.blend`.

## Izvedeno (v1, 22. 12. 2026.)

- **Pitanje** (napisao Claude): „Navedi životinju s farme.“ Tata: Krava, autobus +49 km; Mama: Koza, auto +58 km; Baka: Puran, vlak +67 km; Mali: **Alpaka**, raketa +134 km. Auto (+58) je procjena između busa i vlaka; ostalo kao u EP41.
- Na karticama su uloge u obitelji (Tata, Mama, Baka, Mali) umjesto imena likova.
- Jezici: životinje se prevode izravno; u zemljama gdje je alpaka obična (npr. es-AR) treba druga rijetka životinja.
- Razlike od dijela A: mali sjedi na stoliću i odloži tablet u krilo (A222), ne na stol. Wie se ne naginje u stranu (A181 ne nosi mobitel sa sobom).
- Rezultati: 72., 96., 120. i 160. sličica; šok od 178.; završna ploča od 308.
- Boje samo ovdje: mali žuta majica, gost ljubičasta.

## Svi jezici (22. 12. 2026.)

- **Stanje:** GOTOVO. 43 videa 1080×1920 u `Video-MPEG-proba/E42-Oglas-42/` (`EP42-Oglas_<kod>_1080.mp4`), složio Kresimir skriptom `kompleti/slozi_ep42_svi.py`, pregledana po jedna sličica iz svakog. Tekst po jeziku: `build_ep42.py` (`TEKST`).
- **3D render:** `EP42-Dnevni_v1_0001-0408.mp4` (1080×1920), novi ne treba.
- **Životinje:** izravan prijevod; samo es-AR ima noja (Avestruz). „Račun“ i vozila kao u aplikaciji. Podnaslov je „Probaj besplatno“ na svim jezicima; prvi hrvatski video s „Igraj besplatno“ je u `Video-MPEG-proba/Arhiva/`.
