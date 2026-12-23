# V-62 Epski hod u busu (SP62)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 1 - **Likovi:** Wie = `FL100`, Little Q = `FL107` - **Polazna scena:** `SC_02`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP62 — „Slow-Mo Hero Walk“ (Epski filmski pohod za zadnje sjedalo u busu)*

- **Izvorni meme i osjećaj za gledatelja:** Viralni format u kojem netko najbanalniji svakodnevni cilj odigra kao epski, usporeni akcijski film — samo da bi ga stvarnost u sekundi pregazila. Osjećaj koji šaljemo: **komični kontrast brzina (usporena filmska drama Wiea vs. munjeviti trk malog Little Q-a) — 100 % gotove animacije, 0 novoga!**
- **Scena i kadriranje:** `SC_02 Unutrašnjost autobusa`. Kamera gleda ravno niz prolaz autobusa u dubinu (savršena vertikalna perspektiva za 9:16): u prednjem planu lijevo je **jedno slobodno sjedalo** pokraj okomitog stupa; `FL100` (Wie) dolazi iz srednje dubine prolazom licem prema kameri; `FL107` (Little Q) utrčava s desne bočne strane prolaza bez ikakvog clippinga s Wieom.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–2,5 s (`f 1–60`) | Cilj uočen:** Wie u prolazu ugleda jedino slobodno sjedalo (`A174 gleda u zadanu točku`). Oči mu zasjaje, zauzme filmski ozbiljan, odlučan izraz (`F09 Razmišlja` → `F03 Zadovoljan`).
  - **2,5–8,5 s (`f 60–204`) | Epski „slow-motion“:** Wie kreće prema sjedalu pretjerano, dramatično usporenim korakom kao heroj akcijskog filma (`A02 hoda` postavljeno na izrazito nisku brzinu, naglašen zamah ruku i ponosno držanje torza). Gledatelj osjeća tu „epsku napetost“ — ostaje mu još samo jedan korak do sjedala.
  - **8,5–11,0 s (`f 204–264`) | Munjevita krađa:** Doslovno mu ispred nosa u punoj brzini projuri mali Little Q (`A173 trči` na visokoj brzini, `F02 Veseo`), u letu uskoči i sjedne ravno na to slobodno sjedalo (`A05a sjeda` ubrzano)!
  - **11,0–15,0 s (`f 264–360`) | Hladna stvarnost:** Wie se ukoči u šoku (`A206 trzne se`, `F06 Iznenađen`), a od `f 285` prelazi u **neprekinuti `F07 Ljut`** dok se poniženo hvata za okomiti stup pokraj sjedala (`A16 drži se za okomiti stup u vožnji`). Ispod njega na osvojenom sjedalu mali Little Q udobno sjedi (`A04 sjedi`), široko se smije (`F04 Smijeh`) i veselo mu mahne u lice (`A18 maše`, `broj=2`), pa baci sretan pogled u kameru (`A174`).
- **Postojeće:** `FL100`, `FL107`; `A02 hoda` (ekstremno sporo), `A04 sjedi`, `A05a sjeda`, `A16 drži se za okomiti stup u vožnji`, `A18 maše`, `A173 trči` (brzo), `A174 gleda u zadanu točku`, `A206 trzne se`; izrazi `F02 Veseo`, `F03 Zadovoljan`, `F04 Smijeh`, `F06 Iznenađen`, `F07 Ljut`, `F09 Razmišlja`.
- **Novo:** **apsolutno ništa novo** — 100 % gotove animacije i scena!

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
| f 1-60 | Wie | stoji u prolazu, ugleda sjedalo (A174) | razmislja, pa zadovoljan | sjedalo |
| f 60-204 | Wie | epski spor hod (A02), ponosan trup | zadovoljan | sjedalo |
| f 204-264 | Little Q | protrči ispred njega (A173) i sjedne (A05a, ubrzano) | veseo | sjedalo |
| f 235-285 | Wie | ukoči se (A206, mali `uzmak`) | iznenadjen | Little Q |
| f 285-360 | Wie | uhvati se za stup (A16) | ljut, neprekinuto do f 360 | Little Q |
| f 264-310 | Little Q | sjedi (A04), mahne (A18, `broj=2`) | odusevljen | Wie |
| f 310-360 | Little Q | uživa | odusevljen | kamera (A174) |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Sjedalo | `FP053` | postoji, ali je **dvostruko** | - |
| Stup | `FP052` | postoji | - |
| Kofer ili kutija na drugom mjestu | `FP009` ili `FP003_Kutija_2` | postoji | - |

## Pokreti

- **Potvrđeno: nijedna nova animacija i nijedan novi model.**
- **Slobodno mora biti samo jedno mjesto.** `FP053` ima dva, pa bi Wie inače mogao sjesti pokraj. Rješenje bez novog modela: na drugo mjesto staviti kofer ili kutiju.
- Spor hod: `A02_hoda(..., brzina=0.25)` daje oko 0,2 m/s, dakle oko 1,2 m u 6 s. Wie zato kreće oko 1,5 m od sjedala.
- Disanje i treptanje Wiea usporiti u istom omjeru, inače se vidi da su samo noge spore.
- Trk i sjedanje Little Q-a: `EA.sjedni(..., trci=True)`. Od f 204 do f 264 stane trk do oko 2 m, okret i ubrzano sjedanje.
- Prolaz ispred Wiea ostaviti barem 0,3 m, da se ne dodirnu.
- A16 njiše lika kao u vožnji. Bus ovdje stoji u čistoj sceni, pa njihanje smanjiti na najmanje.

## Kamera

Ravno niz prolaz, kamera nisko. Sjedalo lijevo sprijeda, licem prema kameri ili ukoso prema njoj, stup odmah uz njega. Little Q ulazi zdesna iza Wiea ili iz ruba kadra. Na kraju su oba lica jedno iznad drugoga: Wie gore, Little Q dolje.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP62 je oznaka serije u dokumentima. Tehničko ime je **EP62**, jer `clean_epizoda.py` traži skriptu `ep62_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 62 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP62 SC_02_Bus_Interior ep62_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

- Ništa. Uz SP56 najbrža za izradu.

## Odluke i primjedbe

- 23. 12. 2026. Kresimir: spremiti samo kontekst; render i izrada videa kasnije, u novom razgovoru.

## Datoteke

Još ih nema. Planirano: `kompleti/ep62_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP62_<Mjesto>_<Kratko>_clean.blend`.
