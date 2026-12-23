# V-59 Uhvaćeni u uredu (SP59)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 2 - **Likovi:** Wie = `FL100`, Little Q = `FL107`, Weit = `FL127` - **Polazna scena:** `SC_10`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP59 — „Coldplay Kiss Cam“ (Panično skrivanje kad te šefica uhvati)*

- **Izvorni meme i osjećaj za gledatelja:** Viralna „uhvaćeni na djelu“ panika u kojoj dvoje ljudi u djeliću sekunde nestanu iz kadra i glume nevinost. Osjećaj koji šaljemo: **brutalno prepoznatljiv uredski humor („uhvaćeni u zabušavanju!“) s urnebesnim tajmingom skrivanja malog Little Q-a iza stola.**
- **Scena i kadriranje:** `SC_10 Ured`. `FL100` (Wie) sjedi u prednjem planu u 3/4 profilu na uredskoj stolici (vide se lice i noge koje vise u zraku!) malo odmaknut od stola s računalom. `FL107` (Little Q) stoji tik uz bočni rub stola nagnut nad Wieov mobitel. `FL127` (Weit) ulazi čisto u srednjoj dubini iza njih.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–5,0 s (`f 1–120`) | Slatko zabušavanje:** Wie sjedi odmaknut od računala (`A04 sjedi`) i pokazuje nešto urnebesno na mobitelu (`A09 pokaže mobitel drugome`, `F04 Smijeh`). Little Q stoji tik uz njega, viri u ekran (`A10 pogleda u tuđi mobitel`, `F04 Smijeh`) — oboje se potpuno opušteno zabavljaju na poslu.
  - **5,0–8,5 s (`f 120–204`) | Uhvaćeni!:** U dubini kadra ušeta Weit (`A02 hoda`) i stane ravno iza njih. Oboje se u istoj desetinki sekunde panično trznu (`A206 trzne se`, `F06 Iznenađen`).
  - **8,5–12,0 s (`f 204–288`) | Munjevito zataškavanje:** Wie u panici brzinom munje spremi mobitel u džep (`A08b sprema mobitel u džep`), povuče se stolicom natrag do stola (`A191 primakne se sa stolicom stolu`) i počne hiperaktivno, „najmarljivije na svijetu“ lupati po tipkovnici (`A17 tipka na računalu`, `F09 Razmišlja`). Istovremeno, Little Q bez razmišljanja čučne ravno ispod ruba stola (`A44 Čučanje` — `NOVO`) tako da mu iznad plohe stola viri **samo vrh pletene kape i oči koje vire**!
  - **12,0–15,0 s (`f 288–360`) | Tiha presuda:** Weit ne čini ništa — samo stoji iza njih, pogleda Wiea koji lažno tipka, pa vrh Little Q-ove kape, okrene se kameri (`A174 gleda u zadanu točku`), podigne obrve (`F15 Podizanje obrva`) i izvede dugi `A189 spori treptaj` (`F03 Zadovoljan`).
- **Postojeće:** `FL100`, `FL127`, `FL107`, mobitel, računalo; `A02 hoda`, `A04 sjedi`, `A08b sprema mobitel u džep`, `A09 pokaže mobitel drugome`, `A10 pogleda u tuđi mobitel`, `A17 tipka na računalu`, `A174 gleda u zadanu točku`, `A189 spori treptaj`, `A191 primakne se sa stolicom stolu`, `A206 trzne se`; izrazi `F03 Zadovoljan`, `F04 Smijeh`, `F06 Iznenađen`, `F09 Razmišlja`, `F15 Podizanje obrva` (Weit).
- **Novo:** `A44 Čučanje` (za Little Q-a iza stola — ista nova funkcija kao za `SP51`, pa se dvostruko isplati!).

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
| f 1-120 | Wie | sjedi, pokazuje mobitel (A09, `ruka=` bliža Little Q-u, `otvori=0.9`) | odusevljen | mobitel, Little Q |
| f 1-120 | Little Q | stoji uz stol, viri u ekran (A10) | odusevljen | mobitel |
| f 120-185 | Weit | uđe (A02) i stane iza njih (A37) | neutralan | obojica |
| f 185-204 | Wie | trzne se sjedeći (A221) | iznenadjen | kamera, pa zaslon |
| f 185-204 | Little Q | trzne se (A206) | iznenadjen | kamera |
| f 204-288 | Wie | spremi mobitel (A08b), primakne se (A191), tipka kao lud (A17, veća brzina) | razmislja | zaslon |
| f 204-288 | Little Q | čučne iza stola (A44), vire samo kapa i oči | iznenadjen | lijevo-desno, samo očima |
| f 288-330 | Weit | pogleda Wiea, pa kapu | neutralan | Wie, Little Q |
| f 330-360 | Weit | obrve (F15), spori treptaj (A189) | zadovoljan | kamera |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Uredski stol | `FP040` | postoji (vrh u sceni oko 0,52 m) | - |
| Uredska stolica | `FP041` | postoji | pomiče se kroz A191 |
| Računalo | `FP042` | postoji | - |
| Mobitel | `FP047` | postoji, u ruci ga poveća A06 | kroz A09 i A08b |

## Pokreti

- **A206 je samo za lika koji stoji** (sjedećem digne kukove). Za Wiea koristiti `A221_razbudi_se`, koja radi i s mobitelom u desnoj ruci.
- **A44 čučne** je zajednička sa SP51: jedna funkcija, `A44_cucni`. Dubina se računa tako da oči ostanu iznad ploče stola: Little Q je visok 0,97 m, a ploča je na oko 0,52 m.
- A08b zatim A191 zatim A17: ukupno oko 2 s do prvog tipkanja, stane u zadano vrijeme. Pozu za tipkanje priprema `A17b_za_racunalo`.
- A09 vraća mobitel k sebi prije nego što ga A08b spremi u džep.
- Šake sjedećeg lika između radnji leže na stolu, ne vise uz tijelo.

## Kamera

**Kamera je ispred stola, stol je između nje i likova.** Samo tada Little Q-u iznad ploče vire kapa i oči, a Weit iza njega ga vidi cijelog, što pojačava geg. Zato:

- Wieove noge u zraku se ne vide (stol ima leđnu ploču). Ako su važne, vide se samo na početku, dok sjedi odmaknut i bočno od stola.
- Monitor staviti na suprotni kraj stola od Wieova lica, a kameru zakrenuti 20-30°, da mu ne pokrije glavu.
- Weit stoji u sredini između njih dvojice, viša je, pa joj je lice iznad obojice.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP59 je oznaka serije u dokumentima. Tehničko ime je **EP59**, jer `clean_epizoda.py` traži skriptu `ep59_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 59 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP59 SC_10_Office ep59_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

- Ništa što mijenja priču.

## Odluke i primjedbe

- 23. 12. 2026. Kresimir: spremiti samo kontekst; render i izrada videa kasnije, u novom razgovoru.

## Datoteke

Još ih nema. Planirano: `kompleti/ep59_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP59_<Mjesto>_<Kratko>_clean.blend`.
