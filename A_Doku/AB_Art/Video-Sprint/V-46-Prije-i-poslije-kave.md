# V-46 Mozak prije i poslije prve kave (Jutarnji spot za Facebook) (EP46)

**Stanje:** 22. 12. 2026., gotovo na 43 jezika u 1080×1920 (odlomak „Svi jezici“ na kraju).
**Vrsta:** oglas - **Platforma:** Facebook - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Mozak prije i poslije prve kave (Jutarnji spot za Facebook)*

- **Poruka i osjećaj za gledatelja:** Topao, prepoznatljiv jutarnji osmijeh u kojem se svatko odmah pronađe („dok ne popijem kavu, mozak mi ne radi!“). Savršeno povezuje WieWeit? s jutarnjom navikom uz kavu (poput križaljke), a zahvaljujući samo jednom krupnom liku i velikim slovima pruža apsolutno najugodnije iskustvo gledanja starijoj Facebook publici.
- **Ciljana publika:** Odrasla i starija publika koja voli jutarnju kavu, križaljke i trening mozga (35–65 god., prvenstveno Facebook).
- **Scena i kadriranje:** `SC_09 Kuhinja`. Gornjih 620 px zauzimaju mirni gornji kuhinjski ormarići. U donjih 67% je **samo jedan lik** (`FL100` Wie) u jako krupnom 3/4 kadru za kuhinjskim stolom, sa šalicom kave i tanjurićem (1,8×) te mobitelom (2×). **BEZ tostera u kadru** (bio bi presitan i odvlačio bi pažnju od lica).
- **Režija i gluma po fazama (408 f):**
  - **0,0–4,5 s (`f 1–108`) | „Prije kave“:** Wie sjedi (`A04 sjedi`) krajnje pogrbljen (maksimalno iskoristiti 8 rezova torza za tešku, klonulu siluetu!), jedva drži oči otvorenima (`F08 Pospan`) i tromo tapne mobitel (`A07 tipka po mobitelu`). Gore ispadne najsporiji rezultat `🚶 pješke (+7 km)` — Wie utučeno klone glavom (`A13 razočaranje`, `F05 Tužan`).
  - **4,5–9,0 s (`f 108–216`) | Čarobni gutljaj:** Wie uzme svoju veliku šalicu i polako, s užitkom zatvorenih očiju otpije gutljaj kave (`A15 pije kavu za stolom`). Čim spusti šalicu (`f 192`), dogodi se drastična fizička transformacija: torzo mu se naglo „električno“ ispravi uz `A206 trzne se`, oči se širom otvore (`F06 Iznenađen`), a na licu zasja bistra energija (`F02 Veseo`).
  - **9,0–13,5 s (`f 216–324`) | „Poslije kave“:** Sad živahno i samouvjereno utipka odgovor (`A07 tipka po mobitelu`) → gore zasvijetli zlatna **`🚀 Raketa (+87 km)`**! Wie presretno podigne obje ruke (`A14 pobjeda`, ruke ispod y = 620 px, `F04 Smijeh`).
  - **13,5–17,0 s (`f 324–408`) | Topli završetak:** Smiri se i sa zadovoljnim jutarnjim osmijehom pogleda ravno u kameru (`A174 gleda u zadanu točku`, `F03 Zadovoljan`).
- **2D UI (`NOVO` — `build_ep46.py`):** Minimalan, izrazito kontrastan i čitljiv dizajn (u Facebook verziji +15% veći font!): prvo sivo-narančasta kartica `Prije kave: 🚶 pješke (+7 km)`, zatim velika zlatno-zelena kartica `Poslije kave: 🚀 Raketa (+87 km)`. CTA (`13,0–17,0 s`): `Jutarnji trening za mozak` / `3 besplatne vožnje svaki dan → wieweit.com`.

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
| f 1-108 | Wie | klonuo, tromo tapne (A07), klone glavom (A13), odloži mobitel (A26) | pospan, pa razocaran | mobitel |
| f 108-192 | Wie | pije kavu (A15) | zadovoljan, zatvorene oči | šalica |
| f 192-216 | Wie | naglo se ispravi (A221), uzme mobitel (A27) | iznenadjen, pa veseo | ispred sebe, pa mobitel |
| f 216-324 | Wie | brzo tipka (A07), slavi (A14) | odusevljen | mobitel, pa gore |
| f 324-408 | Wie | smiri se | zadovoljan | kamera (A174) |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Kuhinjski stol i stolica | `FP029`, `FP028` | postoje | - |
| Tanjurić | `FP005` | postoji, u sceni 1,8× | - |
| Šalica s kavom | `FP048` | postoji, u sceni 1,8× | diže se (A15) |
| Mobitel | `FP047`, u ruci `EK_Telefon` | postoji | - |

## Pokreti

- Nova animacija: **A221** (sjedeći se naglo ispravi) umjesto A206.
- **A15 traži praznu ruku.** Zato su dodani A26 prije kave i A27 poslije nje; Gemini ih ne spominje.
- F08 (pospan) samo kao izraz lica; umor nosi pogrbljen trup.
- Šalica u sceni povećana 1,8×: osnovni model ostaje stvarne veličine.

## Sadržaj iz aplikacije

- Raketa donosi 175 km na ruti od 1.000 km i raste s duljinom rute; ostali dobivaju 1,5-12,5 % rute prema rijetkosti (`regeln`, `web/lib/fahrt.ts`). Raketa +87 km odgovara ruti od oko 497 km, a pješke na toj ruti počinje s +7 km. **Obje brojke su točne za istu rutu.**
- Pješke je moguće samo kad isti odgovor da gotovo svatko; na početku dana ga u bazi nema ni jedan odgovor. Kao šala „prije kave“ je u skladu s pravilima.
- Pitanje (napisao Claude 22. 12.): „Nabroji topli napitak.“ Prije kave „Kava“ = pješice +7 km, poslije kave „Mate čaj“ = raketa +87 km. U aplikaciji se kaže „pješice“, ne „pješke“.

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP46 SC_09_Kitchen ep46_kava.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP46_ZidTamni`), isto za svih 9.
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

- 22. 12. 2026. Kresimir (v1): šalica više na stolu, laktovi ulaze u tijelo, mobitel na stolu mora mirovati; pitanja koja se pokazuju smije napisati Claude. Ispravljeno u v2.

- 22. 12. 2026. Natpisi: poziv počinje na 13,6 s umjesto 13,0 s, da rezultat s raketom ostane 2,6 s. Boje iz našeg identiteta umjesto Geminijevih sivo-narančaste i zlatno-zelene.

## Datoteke

Planirano: `kompleti/ep46_kava.py` (3D), `kompleti/build_ep46.py` (2D natpisi), render `EP46_3D.mp4` bez teksta, gotova scena u `A_Doku/AB_Art/Video -2 krug/`.

Napravljeno 22. 12.: `kompleti/ep46_kava.py`, `kompleti/oglas_kamera.py`, `FP047`, `FP048`, `A221`. Pregledano 8 sličica, jedan krug ispravaka (visina stola, lice pod šeširom, veličina lika, izraz pri drugom tipkanju).

Natpisi: `kompleti/oglas_natpisi.py` (zajednički za EP41-EP49) i `kompleti/build_ep46.py` (`CONFIG`). Nakon rendera `python build_ep46.py` daje `Video-MPEG-proba/EP46-Oglas_hr.mp4` (17 s).

Jezici: `python build_ep46.py --jezik de` (bez `--jezik` je hr). Novi jezik je novi blok u `TEKST`, bez novog rendera. Kresimir 22. 12.: njemački je izravan prijevod hrvatskog.

## Svi jezici (22. 12. 2026.)

- **Stanje:** GOTOVO. 43 videa 1080×1920 u `Video-MPEG-proba/E46-Oglas-46/` (`EP46-Oglas_<kod>_1080.mp4`), složio Kresimir skriptom `kompleti/slozi_ep46_svi.py`, pregledana po jedna sličica iz svakog.
- **3D render:** `EP46-Kuhinja_v2_0001-0408.mp4` (1080×1920).
- **Jezici:** az, bg, bs, ca, cs, da, de, de-CH, el, en, es, es-AR, et, fi, fr, ga, hr, hu, hy, is, it, ka, la, lb, lt, lv, mk, mt, nb, nl, pl, pt-BR, pt-PT, ro, ru, sk, sl, sq, sr, sr-ME, sv, tr, uk. Bez vlastitog videa: en-US, en-CA, fr-CA, es-MX.
- **Rijedak napitak:** salep u es-AR, pt-BR i pl (u Poljskoj je yerba mate vrlo raširena), drugdje mate.
- **Pismo:** kao u aplikaciji - Poppins, a znakovi koje nema iz Segoe UI (Kresimir 22. 12.).
