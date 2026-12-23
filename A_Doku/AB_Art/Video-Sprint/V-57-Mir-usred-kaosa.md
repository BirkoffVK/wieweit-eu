# V-57 Mir usred kaosa (SP57)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 1 - **Likovi:** Wie = `FL100`, Little Q = `FL107`, Weit = `FL127` - **Polazna scena:** `SC_08`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP57 — „Chill Guy“ (Apsolutni mir usred totalnog kaosa)*

- **Izvorni meme i osjećaj za gledatelja:** Jedan od najvećih memea zadnjih godina — lik koji ostaje potpuno opušten, zavaljen i nasmiješen dok oko njega sve gori. Osjećaj koji šaljemo: **urnebesni vizualni kontrast između smirenog prvog plana i potpunog kaosa u pozadini (idealno za ponovno gledanje / *replay value*!).**
- **Scena i kadriranje:** `SC_08 Aerodrom`. Dubinsko kadriranje 9:16: u donjem prednjem planu (desno-sredina, krupno!) na sjedalu je zavaljen `FL100` (Wie). Iza njega, u potpuno čistoj srednjoj dubini čekaonice, odvija se ludnica s `FL107` (Little Q), `FL127` (Weit) i odbjeglim koferom `FP009`.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–3,0 s (`f 1–72`) | Savršeni zen:** Wie sjedi potpuno opušteno, zavaljen s rukama po naslonu (`A04 sjedi`, `A210 raširi se sjedeći`), spokojno se smješka ravno prema kameri (`A174 gleda u zadanu točku`, `F03 Zadovoljan`).
  - **3,0–10,5 s (`f 72–252`) | Eksplozija kaosa u pozadini:** Iza Wieovih leđa preko čekaonice juri odbjegli kofer `FP009` na kotačićima (samostalna putanja klizanja), a za njim u potpunoj panici trči mali Little Q (`A173 trči`, `F06 Iznenađen`). Weit stoji pokraj i u šoku stavlja ruke na usta (`A203 ruke na usta`, `F06 Iznenađen`). Kofer se u punoj brzini zabije u rub/stupiće i prevrne, a Little Q se hvata za glavu (`A204 ruke na glavu`, `F06 Iznenađen`).
  - **10,5–15,0 s (`f 252–360`) | Nula stresa:** Dok kofer proklizi tik kraj Wieovih cipela, Wie se **uopće ne trzne ni za milimetar**. Ostaje zavaljen (`A210`), samo još malo zadovoljnije podigne kutove usana (`F03 Zadovoljan`), baci jedan hladnokrvni namig (`F12 Namigivanje`) i ostane spokojno gledati ravno u kameru (`A174`) do `f 360`.
- **Postojeće:** `FL100`, `FL127`, `FL107`, `FP009` (kofer); `A04 sjedi`, `A173 trči`, `A174 gleda u zadanu točku`, `A203 ruke na usta`, `A204 ruke na glavu`, `A210 raširi se sjedeći`; izrazi `F03 Zadovoljan`, `F06 Iznenađen`, `F12 Namigivanje`.
- **Novo:** **0 novih animacija likova** — samo putanja brzog klizanja i prevrtanja postojećeg kofera `FP009` po podu (niska cijena).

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
| f 1-360 | Wie | zavaljen (A04, A210), lagano diše | zadovoljan, neprekinuto | kamera (A174) |
| f 72-150 | Little Q | trči za koferom (A173) | iznenadjen | kofer |
| f 90-252 | Weit | stoji, ruke na usta (A203, `do=`) | iznenadjen | kofer, pa Little Q |
| f 150-165 | - | kofer udari u stupiće i prevrne se | - | - |
| f 165-252 | Little Q | stane (A37), ruke na glavu (A204) | iznenadjen | kofer |
| f 252-300 | Wie | kofer proklizi do njegovih cipela, on se ne trzne | zadovoljan, usta malo šira | kamera |
| f 300-330 | Wie | namig (F12) | zadovoljan | kamera |
| f 330-360 | Wie | mirno drži pogled | zadovoljan | kamera |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Tri sjedala | `FP049` | postoji | - |
| Odbjegli kofer | `FP009` | postoji, ima kotačiće; jaka boja | klizanje, udar, prevrtanje, klizanje na boku |
| Stupići s trakom | `AE_Stupici` iz kompleta | nema finalni model (novi FP, dijele ga SP57 i SP61) | jedan se zatrese ili padne na udar |

## Pokreti

- **Potvrđeno: nijedna nova animacija lika.** Novi je samo model stupića.
- A210 je rađena za kauč. Na sjedalima FP049 ruke idu preko naslona susjednih sjedala, pa Wie mora sjediti na srednjem (`mjesto`). Pogledati visinu ruku.
- **Kofer prvo padne, a zatim klizi do Wiea:** nakon udara nastavi na boku prema prednjem planu i stane tik do cipela. Tako vrijede oba dijela priče.
- Kofer mora voziti po dijagonali iz dubine prema kameri, ne samo poprijeko, inače je u okomitom kadru predug put izvan slike.
- Wie ne smije dobiti nijedan trzaj glave: oči i glava zaključani na kameru od f 1 do f 360, samo disanje i treptanje.

## Kamera

Wie sprijeda desno i krupno, kaos lijevo i iza njega. Njegova glava ne smije pokriti mjesto udara. Kamera malo viša, da se vidi pod iza sjedala.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP57 je oznaka serije u dokumentima. Tehničko ime je **EP57**, jer `clean_epizoda.py` traži skriptu `ep57_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 57 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP57 SC_08_Airport ep57_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

Još ih nema. Planirano: `kompleti/ep57_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP57_<Mjesto>_<Kratko>_clean.blend`.
