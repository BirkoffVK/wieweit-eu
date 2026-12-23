# V-61 Odmor iz snova (SP61)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 1 - **Likovi:** Wie = `FL100` - **Polazna scena:** `SC_08`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP61 — „Jet2 Holiday / Travel Chaos“ (Odmor iz snova vs. pobjegao avion)*

- **Izvorni meme i osjećaj za gledatelja:** Najveći putni TikTok meme zadnje dvije godine — savršena „idemo na odmor!“ euforija koja se u jednoj sekundi razbije o zid putnog kaosa. Osjećaj koji šaljemo: **najbrži emotivni slom s 100 na 0 (`F04 Smijeh → F07 Ljut`), savršeno vezan uz putnički DNA aplikacije *WieWeit?*.**
- **Scena i kadriranje:** `SC_08 Aerodrom`. Solo epizoda s `FL100` (Wie) jako krupno u donjoj polovici kadra u 3/4 profilu (blizu kamere radi snažnog čitanja lica!). Uz njega su kofer `FP009` i aerodromski stupić s trakom. Kroz gornju polovicu velike staklene stijene iza njegovih leđa jasno se vidi **putnički avion** na pisti.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–4,5 s (`f 1–108`) | Razglednica s odmora:** Wie blista od sreće (`F04 Smijeh`), ponosno stoji uz svoj kofer i veselo, široko maše ravno u kameru kao da snima „Evo me, idem na more!“ (`A18 maše`, `A174 gleda u zadanu točku`).
  - **4,5–8,5 s (`f 108–204`) | Dvostruki udarac sudbine:** Wie se okrene da ponosno povuče kofer prema izlazu (`A31 vuče kovčeg na kotačićima`, `F02 Veseo`). U tom istom trenu kofer zapne za stupić s trakom i spektakularno se prevrne na bok (samostalna animacija kofera `FP009`). Taman kad se Wie šokirano okrene prema koferu (`A206 trzne se`, `F06 Iznenađen`), **točno iza staklene stijene u gornjoj polovici kadra njegov putnički avion krene i glatko nestane s piste!**
  - **8,5–15,0 s (`f 204–360`) | Potpuni slom:** Wie podigne pogled prema prozoru (`A174`), ugleda praznu pistu i rep aviona kako nestaje — široki osmijeh s početka u djeliću sekunde umire i pretvara se u čisti, neprekinuti očaj i bijes (`F07 Ljut` od `f 220` do `f 360`) dok hvata glavu objema rukama (`A204 ruke na glavu`) i na kraju očajno pogleda ravno u kameru (`A174`).
- **Postojeće:** `FL100`, `FP009` (kofer), stupići s trakom, avion u sceni; `A18 maše`, `A31 vuče kovčeg na kotačićima`, `A174 gleda u zadanu točku`, `A204 ruke na glavu`, `A206 trzne se`; izrazi `F02 Veseo`, `F04 Smijeh`, `F06 Iznenađen`, `F07 Ljut`.
- **Novo:** **0 novih animacija lika** — samo prevrtanje kofera `FP009` + klizanje/odlazak postojećeg aviona iza staklene stijene (niska cijena).

## Zajednički režijski okvir (isti za SP51-SP62)

- **Ovo NISU split-screen reklame, nego čisti organski nijemi skečevi za rast kanala:**
  - Rezolucija: **1080×1920 (9:16)**, **24 fps**, trajanje **15,0 s (360 sličica)** — osim `SP54` koje traje **16,0 s (384 sličice)**.
  - **Puni okomiti kadar bez gornjeg 2D UI-ja** i bez ikakvog teksta u 3D sceni! Tek u zadnjih **1,5 s** preko gotovog videa (u FFmpeg-u) ide nenametljivi logo **WieWeit?** (`wieweit.com`) u gornjem čistom dijelu kadra.
  - **Jedan miran kadar bez rezova.** Otkrivamo u visinu i dubinu, nikad u širinu (da lica ostanu krupna i čitljiva na malom ekranu mobitela).
- **Zlatno pravilo meme-skečeva:** Svaki skeč inspiriran je poznatim vizualnim TikTok memeom, ali **mora biti 100 % smiješan i razumljiv bez zvuka i bez ijedne riječi čak i gledatelju koji nikad nije vidio izvorni meme.**
- **Sigurne zone mobitela i gluma:**
  - Likovi ostaju u **3/4 profilu prema kameri** (bez okretanja leđa kameri), a ključna lica i rekviziti stoje izvan desnih ~15% (TikTok tipke) i donjih ~20% (opisi).
  - Aktivno koristi **8 horizontalnih rezova torza** (pogrbljenost, nagib naprijed, trzaj unatrag, opušteno zavaljeno držanje) kako bi se humor čitao iz cijele siluete.
  - Koristi isključivo finalne modele (`FL100` Wie, `FL127` Weit, `FL107` Little Q) i gotove šifre iz kataloga (`A01–A213`, izrazi `F01–F09`, `F12`, `F13`, `F15`).
  - `F15 Podizanje obrva` koristiti **SAMO na `FL127`** (kod `FL100` i `FL107` kapa skriva obrve). `A175` se NE koristi jer `FL107` nema uši. Kod `A178 gesta odmjeravanja` ruka ide u stranu (NE ravno prema kameri), trajanje ≤ 1 s.
  - **Kontinuitet završne emocije:** kad lik u završnom dijelu uđe u ljutnju (`F07 Ljut`), tugu (`F05 Tužan`) ili smireni pogled u kameru, drži tu emociju **neprekinuto do zadnje sličice** bez zalutalih neutralnih ili nasmijanih keyframeova.

# B. Provjera i priprema za izradu

## Likovi i pogledi

| Kad | Tko | Radi (šifra) | Emocija | Gleda |
|---|---|---|---|---|
| f 1-108 | Wie | stoji uz kofer i široko maše (A18, dva kruga) | odusevljen | kamera (A174) |
| f 108-140 | Wie | okrene se (A20) i povuče kofer (A02 + A31) | veseo | smjer izlaza |
| f 140-160 | - | kofer zapne za stupić i prevrne se | - | - |
| f 150-175 | Wie | trzne se (A206) | iznenadjen | kofer |
| f 165-230 | - | avion iza stakla krene i nestane iz kadra | - | - |
| f 185-220 | Wie | digne pogled prema prozoru (A174) | iznenadjen | avion, pa prazna pista |
| f 220-300 | Wie | ruke na glavu (A204, `do=`) | ljut | prazna pista, pa kamera |
| f 300-360 | Wie | ostaje tako | ljut, neprekinuto do f 360 | kamera (A174) |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Kofer | `FP009` | postoji, ima kotačiće; jaka boja | vuče se, zapne, prevrne se |
| Stupić s trakom | `AE_Stupici` iz kompleta | nema finalni model (novi FP, dijele ga SP57 i SP61) | trgne se kad kofer zapne |
| Avion | `vozila/avion.blend` (`vozila/avion.py`) | postoji kao vozilo, nema finalni model (novi FP) | klizi i nestane |
| Staklena stijena | zid iz `aerodrom.py` | nema finalni model (novi FP: komad stijene s okvirom) | - |

## Pokreti

- **Potvrđeno: nijedna nova animacija lika.** Ali tri modela tek treba prevesti u finalne, pa ovo nije najbrža iz prvog vala.
- **A31 traži točke kontakta za hvat i kotačiće** (kitov kofer `AE_KoferKotaci`). `FP009` je dosad samo stajao, padao ili ga se guralo. Dodati mu te točke u sceni ili povući samo kratko, 2-3 koraka.
- A31 se poziva poslije hoda (`A02_hoda(..., zauzeta=ruka)`). Od trenutka zapinjanja kofer vodi skripta epizode, a šaka pušta ručku.
- Uz panamu A204 ide na sljepoočnice, ispod oboda (uzor `ep42_obitelj.py`, `ep48_bus.py`).
- **Avion mora krenuti dok ga gledatelj gleda**, ne istodobno s padom kofera. Zato kofer padne oko f 150, a avion krene oko f 165. Dva događaja u istoj sličici bi se poništila.
- Staklo poluprozirno bez Transmission (kao police u FP026), inače se avion iza njega gubi.

## Kamera

Wie dolje i krupno, stijena iza njega, avion u gornjoj polovici i jasno manji zbog udaljenosti. Avion je tamniji ili u boji, jer je iza njega bijeli zid. Na početku mora biti vidljiv cijeli, da se poslije primijeti da ga nema.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP61 je oznaka serije u dokumentima. Tehničko ime je **EP61**, jer `clean_epizoda.py` traži skriptu `ep61_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 61 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP61 SC_08_Airport ep61_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
- **Čista scena:** scena SC_… je samo polazište. U videu ostaju likovi, predmeti iz tablice, bijeli pod i daleki bijeli zid. Tamni zid iz EP41-EP49 ovdje ne treba, jer gore nema natpisa.
- **Kamera:** `oglas_kamera.py` (`slozi`, `upisi`), uzor `ep46_kava.py`. Bez `shift_y` za natpise: likovi smiju koristiti cijelu visinu, uz sigurne zone iz dijela A.
- **Emocije:** `kompleti/emocije.json`, uvijek `jak`. F01 = neutralan, F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja. F08, F12 i F15 su samo pokreti lica. Izraz do zadnje sličice drži `drzi_lice` (uzor `ep28_kauc_krug2.py`).
- **Trup s 8 rezova:** `trup3.primijeni` za svakog lika, prije prve animacije.
- **Ruke:** na kraju `alati.popravi_laktove`; kad su šake na glavi, ustima ili očima, `pomak=0.0`.
- **Nove šifre:** u katalogu je 23. 12. 2026. zadnja A224, sljedeća slobodna A225; sljedeći slobodni model FP058. Prije dodjele provjeriti ponovno, jer se epizode ne moraju raditi redom.
- **Uši:** prema popisu asseta FL107 ima uši (bilješka da ih nema više ne vrijedi). A175 se svejedno ne koristi, kako traži dio A.
- **Logo na kraju:** zadnjih 1,5 s = f 325-360, gornji dio kadra tada mora biti prazan. Ispravan naziv je „**Wie weit?**“ (dvije riječi), ispod `wieweit.com`. Crta ga `oglas_natpisi.py` (`logo`). Zaseban FFmpeg nemamo: slaže se kao kod EP41-EP49 (Pillow slike i Blenderov montažni dio).
- **Jezici:** bez teksta osim loga, pa jedan video vrijedi za sve zemlje.
- **Zvuk:** bez govora; zvuk se dodaje na kraju.
- **Naziv memea je samo radni naziv.** Tuđa imena i marke ne idu u video, opis ni oznake objave. Tvrdnje iz dijela A o popularnosti memea nisu provjerene.

## Otvoreno za Kresimira

- Slično je EP48 (pobjegao im bus) i po gegu i po završnoj pozi. Prijedlog: ne objavljivati ih jedan iza drugoga.

## Odluke i primjedbe

- 23. 12. 2026. Kresimir: spremiti samo kontekst; render i izrada videa kasnije, u novom razgovoru.

## Datoteke

Još ih nema. Planirano: `kompleti/ep61_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP61_<Mjesto>_<Kratko>_clean.blend`.
