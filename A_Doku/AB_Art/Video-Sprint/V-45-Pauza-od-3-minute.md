# V-45 Tajna pauza od 3 minute (EP45)

**Stanje:** 22. 12. 2026., renderirano (`EP45-Ured_v1_0001-0408.mp4`), hrvatski tekst odobren; GOTOVO na svim jezicima.
**Vrsta:** oglas - **Platforma:** Instagram Reels, Facebook - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Tajna pauza od 3 minute (`0/3` dnevne vožnje u uredu)*

- **Poruka i osjećaj za gledatelja:** Šarmantan, „kriv sam, ali vrijedilo je“ uredski humor koji bez dosadnog objašnjavanja prenosi veliku prednost aplikacije: **WieWeit? nije rupa bez dna za skrolanje — odigraš 3 brze dnevne vožnje za 3 minute, razbistriš glavu i vratiš se poslu.**
- **Ciljana publika:** Uredski zaposlenici i profesionalci koji traže kratki pametni predah tijekom radnog dana (25–50 god., Instagram Reels i Facebook).
- **Scena i kadriranje:** `SC_10 Ured`. **Stolove postaviti dijagonalno u dubinu**, NE jedan pokraj drugog u širinu. Gornjih 620 px je mirni gornji zid ureda. U donjih 67% `FL100` (Wie) je krupno u prednjem planu u 3/4 profilu na uredskoj stolici na kotačićima tako da se **komično jasno vide njegove kratke noge koje vise u zraku i ne dosežu pod**. `FL127` (Weit) sjedi u srednjoj dubini blago desno-centar za svojim stolom, okrenuta prema kameri i s čistim pogledom na Wiea.
- **Režija i gluma po fazama (408 f):**
  - **0,0–2,5 s (`f 1–60`) | Uredska letargija:** Wie jako pogrbljen (8 rezova torza!), pospanih kapaka (`F08 Pospan`), tromo i bezvoljno kuca po tipkovnici (`A04 sjedi`, `A17 tipka na računalu`). Gledatelj odmah osjeća onu popodnevnu pospanost u uredu.
  - **2,5–5,0 s (`f 60–120`) | Bijeg na mini-pauzu:** Odjednom mu se vrati život: jednim živahnim zamahom odgurne se na stolici od stola (`A190 odmakne se sa stolicom od stola`), spretno izvuče mobitel (`A08a vadi mobitel iz džepa`) i nestašno namigne (`F03 Zadovoljan` + `F12 Namigivanje`).
  - **5,0–11,5 s (`f 120–276`) | Tri brze vožnje:** U brzom, zaraznom ritmu triput utipka (`A07 tipka po mobitelu`), a gore se jedna za drugom zeleno pale tri velike značke (`1/3 Zemlja ✓` → `2/3 Interrail ✓` → `3/3 Europa ✓` + raketa). Na `f 240` Wie od oduševljenja izvede kratko, suzdržano slavlje (`A12 kratko veselje`, ruka ispod y = 620 px, `F02 Veseo`) pazeći da ne bude preglasan.
  - **11,5–17,0 s (`f 276–408`) | „Kao da ništa nije bilo“:** Čim je `3/3` gotovo, Wie munjevito spremi mobitel u džep (`A08b sprema mobitel u džep`), privuče se stolicom natrag stolu (`A191 primakne se sa stolicom stolu`) i nastavi „najmarljivije na svijetu“ tipkati (`A17 tipka na računalu`, `F03 Zadovoljan`). U pozadini Weit skrene pogled prema njemu (`A174 gleda u zadanu točku`), podigne obrve (`F15 Podizanje obrva`) i polako trepne u kameru (`A189 spori treptaj`) — zna točno što je radio.
- **2D UI (`NOVO` — `build_ep45.py`):** Tri velike, čitljive kružne značke sa zastavicama (`1/3 Zemlja ✓` · `2/3 Interrail ✓` · `3/3 Europa ✓`) i jasna oznaka `⏱ 3 min`. CTA (`13,0–17,0 s`): `3 brze vožnje dnevno · Bez skrolanja` / `Besplatna dnevna pauza → wieweit.com`.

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
| f 1-60 | Wie | pogrbljen, tromo tipka na računalu (A17) | pospan | monitor |
| f 60-120 | Wie | odgurne se sa stolicom (A190), izvadi mobitel (A08a), namigne | zadovoljan | mobitel, namig u stranu |
| f 120-276 | Wie | tri kratka tipkanja (A07), na f 240 tiho veselje (A12) | veseo | mobitel |
| f 276-408 | Wie | spremi mobitel (A08b), primakne se (A191), tipka (A17) | zadovoljan | monitor |
| f 1-276 | Weit | tipka za svojim stolom (A17) | mirna | svoj monitor |
| f 276-408 | Weit | pogleda Wiea, spori treptaj (A189) | F15 | Wie, pa kamera |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Uredski stol (2), stolica (2), računalo (2) | `FP040`, `FP041`, `FP042` | postoje | Wieova stolica se odmiče i primiče |
| Knjige i čaša s olovkama | `FP043` | postoji | - |
| Mobitel | `FP047`, u ruci `EK_Telefon` | postoji | - |

## Pokreti

- Sve šifre postoje. A17 traži da je lik postavljen za računalo (`za_racunalo`).
- A191 mora vratiti stolicu točno na početno mjesto, prije ponovnog tipkanja.
- F08 (pospan) samo kao izraz lica; umor nosi pogrbljen trup.

## Sadržaj iz aplikacije

- Tri dnevne vožnje (zemlja, Interrail, Europa) odgovaraju vodiču.
- **Bez „3 minute“:** jedna vožnja ima 8 pitanja, do 30 sekundi po pitanju, dakle tri vožnje su 24 pitanja. Tekst: „3 kratke vožnje“ i „Kratka pauza za mozak“.

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP45 SC_10_Office ep45_pauza.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP45_ZidTamni`), isto za svih 9.
- **Gornja trećina (y 0-620):** rješava se pomakom kamere (`shift_y`) kao u `ep24_promo.py`. Ruke kod slavlja ostaju ispod te crte: manji `intenzitet` za A12 i A14.
- **Emocije:** iz `kompleti/emocije.json`, uvijek `jak`. F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja.
  F08 (pospan) postoji samo kao izraz lica, bez jake verzije s tijelom u toj tablici. Ljutnja do kraja: `drzi_lice`.
- **Trzaj lika koji sjedi:** `A221_razbudi_se` (prazne ruke, kukovi ostaju na sjedalu). A206 je samo za lika koji stoji: sjedećem digne kukove.
- **Kamera i zid:** `oglas_kamera.py` (`slozi`, `upisi`), kao u `ep46_kava.py`.
- **Savijanje trupa** (8 rezova): `trup3.primijeni`.
- **2D sloj:** zaseban FFmpeg nemamo; slaže se kao `compose_ep24_promo.py` (Pillow slike + Blenderov montažni dio), s blokom `CONFIG`. **Jedna verzija od 408 sličica za sve mreže** (Kresimir 22. 12. 2026.; vrijedi umjesto dvije verzije iz dijela A). Zajedničku osnovu dovoljno je napraviti jednom, za prvu epizodu koja krene.
- **Izgled:** logo i boje iz `video-scena-reklama/aplikacija.md`, font Poppins.

## Otvoreno za Kresimira

- Ništa. Odobreni hrvatski tekst: „Popodne u uredu ...“, „Kratka pauza za mozak!“, „Gotovo za danas!“, značke Zemlja / Interrail / Europa, kraj „Kratka pauza bez skrolanja“ + „3 besplatne vožnje svaki dan“.

## Odluke i primjedbe

- 22. 12. 2026. Kresimir: kontekst spremiti sada, video se u tom razgovoru ne radi.
- 22. 12. 2026. Kresimir: sitne ispravke napraviti prema stanju u bazi; novog lika bira Claude, uz našu trojku smiju ponekad doći još dva ili tri lika.

## Datoteke

- 3D: `kompleti/ep45_pauza.py` → `Video -2 krug/EP45_Ured_Pauza_clean.blend` (kamera nagib -9, lens 48, slika spuštena `shift_y` -0,07). Bez novih modela i animacija.
- Natpisi: `kompleti/build_ep45.py`; render bez teksta: `Video-MPEG-proba/EP45-Ured_v1_0001-0408.mp4`.
- Odstupanja od dijela A: Weit je lijevo iza Wiea, ne desno; umjesto zastava u značkama su pribadača, vlak i raketa među zvjezdicama (isto za sve jezike).

## Oglas na 43 jezika (22. 12. 2026.)

- **Tekst po jeziku:** `kompleti/build_ep45.py` (`TEKST`). Naziv države na znački je iz aplikacije (`razina.nac`); samo latinski ima „Patria“, jer se „Terra“ čita i kao planet. Kopija prije izmjena: `kompleti/Arhiva/build_ep45_2026-12-22_prije-svih-jezika.py`.
- **Slaganje:** `kompleti/slozi_ep45_svi.py` u `Video-MPEG-proba/E45-Oglas-45/` (`EP45-Oglas_<kod>_1080.mp4`).
- **Stanje:** GOTOVO. 43 videa 1080×1920, složio Kresimir, pregledana po jedna sličica iz svakog.
