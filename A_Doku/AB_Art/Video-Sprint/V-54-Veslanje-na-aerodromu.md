# V-54 Veslanje na aerodromu (SP54)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 16,0 s (384 sličice)
**Val izrade:** 2 - **Likovi:** Wie = `FL100`, Little Q = `FL107`, Weit = `FL127` - **Polazna scena:** `SC_08`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP54 — „The Viking Row“ (Zarazno veslanje na aerodromu)*

- **Izvorni meme i osjećaj za gledatelja:** Poznati fizički meme u kojem ljudi na potpuno apsurdnim javnim mjestima sjednu u red i sinkronizirano „veslaju“ nevidljivim veslima. Osjećaj koji šaljemo: **zarazna ludost dosade — prvo misliš „kakav čudak“, a tri sekunde kasnije i sam veslaš s mrtvo-ozbiljnim licem!**
- **Scena i kadriranje:** `SC_08 Aerodrom` (niz od 3 sjedala u čekaonici, koferi `FP009` uz noge). **Dijagonalni kut duž reda sjedala u dubinu** (1. sjedalo sprijeda = `FL107` Little Q, 2. sjedalo u sredini = `FL100` Wie, 3. sjedalo straga = `FL127` Weit). Ovakav dijagonalni raspored je savršen za 9:16 jer sva 3 lika sjede u 3/4 profilu, lica su im krupna i nijedna glava ne zaklanja drugu.
- **Režija i gluma po fazama (384 f / 16,0 s):**
  - **0,0–4,0 s (`f 1–96`) | Dosada i iskra:** Sva troje sjede u nizu i smrtno se dosađuju (`A04 sjedi`, `F08 Pospan` / `F01 Neutralan`). Mali Little Q sprijeda odjednom živne (`F02 Veseo`), nagne torzo naprijed i krene ritmično, energično „veslati“ nevidljivim veslima (`NOVO` ritmično veslanje sjedeći — nagib torza naprijed-natrag + kružni zamah kratkih ruku).
  - **4,0–8,5 s (`f 96–204`) | Otpor pa zaraza (Wie):** Wie u sredini ga zgroženo i zbunjeno pogleda (`A174 gleda u zadanu točku`, `A181 naginje se u stranu sjedeći`, `F06 Iznenađen`). Ali ritam je prejak: oko `f 150` Wieovo rame počne nesvjesno pratiti takt, lice mu postane smrtno ozbiljno (`F09 Razmišlja`), i od `f 180` Wie već punom snagom sinkronizirano vesla s Little Q-om!
  - **8,5–12,5 s (`f 204–300`) | I Weit pada pod utjecaj:** Straga Weit pogleda obojicu uz podignute obrve (`F15 Podizanje obrva`) i hladni `A189 spori treptaj`, kao jedina normalna osoba u prostoriji — a onda se i ona bez ijedne riječi i potpuno ozbiljnog lica (`F09 Razmišlja`) ubaci u savršeni ritam!
  - **12,5–16,0 s (`f 300–384`) | Savršena sinkronizacija:** Sva troje — mali, srednji i visoka — potpuno sinkronizirano i smrtno fokusirano „veslaju“ na aerodromskim stolicama usred prazne čekaonice, pritom u zadnjoj sekundi kratko bace pogled u kameru (`A174`) ne prekidajući veslanje.
- **Postojeće:** `FL100`, `FL127`, `FL107`, `FP009`; `A04 sjedi`, `A174 gleda u zadanu točku`, `A181 naginje se u stranu sjedeći`, `A189 spori treptaj`; izrazi `F01 Neutralan`, `F02 Veseo`, `F06 Iznenađen`, `F08 Pospan`, `F09 Razmišlja`, `F15 Podizanje obrva` (Weit).
- **Novo:** `NOVO` ritmično „veslanje“ sjedeći (koristi 8 rezova torza + kružno gibanje ruku; jedna Python funkcija pokreće se na sva 3 lika s vremenskim pomakom — srednja cijena, vrhunski viralni efekt).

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
| f 1-40 | svi | sjede (A04) i dosađuju se | pospan (F08), neutralan | u prazno, svatko drugamo |
| f 40-96 | Little Q | živne, nagne se i krene veslati (nova animacija) | veseo | ispred sebe |
| f 96-150 | Wie | nagne se u stranu (A181) | iznenadjen | Little Q |
| f 150-180 | Wie | rame počne pratiti ritam, prvo jedva vidljivo | razmislja | ispred sebe |
| f 180-384 | Wie | vesla punom snagom | razmislja | ispred sebe |
| f 204-250 | Weit | obrve (F15), spori treptaj (A189) | neutralan | obojica, pa kamera |
| f 250-384 | Weit | ubaci se točno u ritam | razmislja | ispred sebe |
| f 300-384 | svi | savršeno usklađeno; zadnja sekunda pogled u kameru (A174) bez prekida veslanja | razmislja | ispred sebe, pa kamera |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Tri sjedala | `FP049` | postoji (lice prema -y, razmak sjedala 0,6 m x 0,686) | - |
| Koferi uz noge | `FP009` | postoji, boja se zadaje po objektu | - |

## Pokreti

- **Nova animacija: vesla sjedeći** (prva slobodna šifra), npr. `vesla(korijen, kadar, do, perioda, faza, jacina)`: trup naprijed i natrag preko `trup3`, šake opisuju kružnicu, kukovi ostaju na sjedalu.
- **Zajednički takt:** perioda npr. 24 sličice, a svaki lik se uključi na početku ciklusa. Tada su od f 300 stvarno usklađeni bez dotjerivanja.
- `jacina` od 0 do 1 omogućuje da Wieovo rame krene jedva vidljivo i naraste.
- Ruke Wiea i Weit ne smiju u susjeda: zamah ide naprijed-natrag, ne u širinu.
- `A04` s `noge="na_rubu"`, inače se vide potplati prema kameri (greška iz EP41).
- F08 postoji samo kao izraz lica; pogrbljen trup dodati posebno.

## Kamera

Koso duž reda: Little Q sprijeda, Wie u sredini, Weit straga. Visine idu od najniže prema najvišoj, pa se glave ne pokrivaju. Kut provjeriti u položaju najvećeg nagiba naprijed, jer tada Little Q može zakloniti Wiea.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP54 je oznaka serije u dokumentima. Tehničko ime je **EP54**, jer `clean_epizoda.py` traži skriptu `ep54_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 54 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP54 SC_08_Airport ep54_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
- **Čista scena:** scena SC_… je samo polazište. U videu ostaju likovi, predmeti iz tablice, bijeli pod i daleki bijeli zid. Tamni zid iz EP41-EP49 ovdje ne treba, jer gore nema natpisa.
- **Kamera:** `oglas_kamera.py` (`slozi`, `upisi`), uzor `ep46_kava.py`. Bez `shift_y` za natpise: likovi smiju koristiti cijelu visinu, uz sigurne zone iz dijela A.
- **Emocije:** `kompleti/emocije.json`, uvijek `jak`. F01 = neutralan, F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja. F08, F12 i F15 su samo pokreti lica. Izraz do zadnje sličice drži `drzi_lice` (uzor `ep28_kauc_krug2.py`).
- **Trup s 8 rezova:** `trup3.primijeni` za svakog lika, prije prve animacije.
- **Ruke:** na kraju `alati.popravi_laktove`; kad su šake na glavi, ustima ili očima, `pomak=0.0`.
- **Nove šifre:** u katalogu je 23. 12. 2026. zadnja A224, sljedeća slobodna A225; sljedeći slobodni model FP058. Prije dodjele provjeriti ponovno, jer se epizode ne moraju raditi redom.
- **Uši:** prema popisu asseta FL107 ima uši (bilješka da ih nema više ne vrijedi). A175 se svejedno ne koristi, kako traži dio A.
- **Logo na kraju:** zadnjih 1,5 s = f 349-384, gornji dio kadra tada mora biti prazan. Ispravan naziv je „**Wie weit?**“ (dvije riječi), ispod `wieweit.com`. Crta ga `oglas_natpisi.py` (`logo`). Zaseban FFmpeg nemamo: slaže se kao kod EP41-EP49 (Pillow slike i Blenderov montažni dio).
- **Jezici:** bez teksta osim loga, pa jedan video vrijedi za sve zemlje.
- **Zvuk:** bez govora; zvuk se dodaje na kraju.
- **Naziv memea je samo radni naziv.** Tuđa imena i marke ne idu u video, opis ni oznake objave. Tvrdnje iz dijela A o popularnosti memea nisu provjerene.

## Otvoreno za Kresimira

- Ništa što mijenja priču.

## Odluke i primjedbe

- 23. 12. 2026. Kresimir: spremiti samo kontekst; render i izrada videa kasnije, u novom razgovoru.

## Datoteke

Još ih nema. Planirano: `kompleti/ep54_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP54_<Mjesto>_<Kratko>_clean.blend`.
