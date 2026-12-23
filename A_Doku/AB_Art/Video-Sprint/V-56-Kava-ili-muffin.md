# V-56 Kava ili muffin (SP56)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 1 - **Likovi:** Wie = `FL100`, Weit = `FL127` - **Polazna scena:** `SC_06`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP56 — „Two Doors, One Obvious Choice“ + *Side-Eye / Trying Not to Laugh**

- **Izvorni meme i osjećaj za gledatelja:** Spoj dva najotpornija reakcijska memea: lažna filozofska dilema gdje svi znaju što ćeš izabrati + osuđujući *side-eye* i pucanje od suzdržanog smijeha. Osjećaj koji šaljemo: **čista glumačka komedija lica — 0 novih 3D animacija, a maksimalan smijeh na malom ekranu.**
- **Scena i kadriranje:** `SC_06 Kafić iznutra`. Jako krupan 3/4 kadar dvoje likova koji sjede za malim stolom (`FL100` Wie lijevo, `FL127` Weit desno). Na stolu ispred Wiea stoje jasno razmaknuta dva izbora: s jedne strane skromna mala šalica kave, s druge ogroman, sjajni tamnočokoladni muffin `FP004` na tanjuriću `FP005` (blago povećan da dominira stolom).
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–5,5 s (`f 1–132`) | Lažna životna dilema:** Wie sjedi (`A04 sjedi`), stavi ruku uz bradu kao duboki mislilac (`A11 razmišlja`, `F09 Razmišlja`). Polako i dramatično gleda lijevo u šalicu (`A174`), pa desno u ogromni muffin (`A174`), pa opet u šalicu — glumi najtežu odluku u životu.
  - **5,5–9,0 s (`f 132–216`) | „Šokantni“ izbor:** Bez ikakve zadrške i u djeliću sekunde, Wie odbaci svu ozbiljnost, razvuče ogroman osmijeh (`F02 Veseo` → `F04 Smijeh`) i pohlepno privuče tanjurić s ogromnim muffinom ravno pred sebe (`A213 premjesti predmet rukom`), zadovoljno ga tapšući ili gledajući (`F03 Zadovoljan`).
  - **9,0–15,0 s (`f 216–360`) | *Side-Eye* i gušenje smijeha (Zvijezda kadra = Weit!):** Weit preko puta njega cijelo vrijeme ne govori ništa. Prvo mu uputi dugi, ledeni *side-eye* (glava mirna, samo oči snažno skrenu u stranu prema Wieu preko `A174` + `F15 Podizanje obrva`), zatim skrene pogled ravno u kameru (`A174`) — i više ne može izdržati: poklopi usta objema rukama (`A203 ruke na usta`) dok joj se oči smiju (`F04 Smijeh`) i tijelo lagano zadrhti od gušenja smijeha, a u zadnjoj sekundi spusti ruke uz `A189 spori treptaj` (`F03 Zadovoljan`).
- **Postojeće:** `FL100`, `FL127`, šalica s tanjurićem, `FP004` (muffin), `FP005` (tanjurić); `A04 sjedi`, `A11 razmišlja`, `A174 gleda u zadanu točku`, `A189 spori treptaj`, `A203 ruke na usta`, `A213 premjesti predmet rukom`; izrazi `F02 Veseo`, `F03 Zadovoljan`, `F04 Smijeh`, `F09 Razmišlja`, `F15 Podizanje obrva` (Weit).
- **Novo:** **0 novih 3D animacija** (samo precizno usmjeravanje očiju za *side-eye* preko `A174` i lagano drhtanje ramena dok su ruke na ustima `A203`).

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
| f 1-132 | Wie | sjedi (A04), ruka na bradi (A11) | razmislja | šalica, muffin, pa opet šalica (A174) |
| f 1-216 | Weit | sjedi mirno, bez reakcije (A04, A01) | neutralan | Wie |
| f 132-216 | Wie | naglo privuče tanjurić s muffinom (A213) | veseo, odusevljen, zadovoljan | muffin |
| f 216-265 | Weit | ledeni pogled sa strane: glava miruje, oči u Wiea, obrve (F15) | neutralan | Wie, samo očima |
| f 265-285 | Weit | skrene pogled | neutralan, usta se već trzaju | kamera |
| f 285-335 | Weit | poklopi usta (A203), ramena drhte | odusevljen | kamera |
| f 335-360 | Weit | spusti ruke, spori treptaj (A189) | zadovoljan | kamera |
| f 216-360 | Wie | uživa u muffinu, ne primjećuje ništa | zadovoljan | muffin |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Stol u kafiću | `FP017` | postoji | - |
| Dvije stolice | `FP018` | postoji | - |
| Šalica s kavom | `FP048` | postoji, u sceni 1,8 x 0,686 | - |
| Muffin, tanjurić | `FP004`, `FP005` | postoji, muffin povećan da dominira stolom | ide zajedno kroz A213 |

## Pokreti

- **Potvrđeno: nijedna nova animacija i nijedan novi model.**
- Pogled sa strane: `A174_gledaj` s `glava=0`, da se pomaknu samo oči. Ako ga još netko pomiče (disanje, emocija), glava će se trznuti; na kraju `EA.zagladi`.
- A213 pomiče jedan predmet, pa muffin vezati na tanjurić; `bok=` pomakne šaku na rub da ne prekrije muffin (uzor EP43).
- Drhtanje smijeha: nekoliko kratkih, malih titraja trupa u skripti epizode dok traje A203 (`do=`).
- Weit na ustima ima šake, pa se smijeh mora čitati iz očiju: stisnuti kapci i podignute obrve.

## Kamera

**Ne sjesti ih nasuprot:** tada kamera vidi dva čista profila. Stolice staviti u luk iza stola (oko 52°, uzor `ep43_dvoboj.py`), oba lica u 3/4 prema kameri. Weit je zvijezda drugog dijela i ne smije biti dalje od Wiea.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP56 je oznaka serije u dokumentima. Tehničko ime je **EP56**, jer `clean_epizoda.py` traži skriptu `ep56_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 56 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP56 SC_06_Cafe_Interior ep56_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

- Ništa. Uz SP62 najbrža za izradu.

## Odluke i primjedbe

- 23. 12. 2026. Kresimir: spremiti samo kontekst; render i izrada videa kasnije, u novom razgovoru.

## Datoteke

Još ih nema. Planirano: `kompleti/ep56_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP56_<Mjesto>_<Kratko>_clean.blend`.
