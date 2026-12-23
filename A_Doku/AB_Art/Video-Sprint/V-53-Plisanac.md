# V-53 Utjeha s plišancem (SP53)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 2 - **Likovi:** Little Q = `FL107` - **Polazna scena:** `SC_05`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP53 — „Punch the Monkey“ (Utjeha s plišancem kad te sve pregazi)*

- **Izvorni meme i osjećaj za gledatelja:** Najjači emotivni meme 2026. (mali makaki koji, kad mu je svega previše, čvrsto prigrli velikog plišanca). Osjećaj koji šaljemo: **čista, neodoljiva toplina i „tako se i ja danas osjećam“ trenutak koji ljudi masovno spremaju i šalju prijateljima.** Nema agresije ni ljutnje — samo preslatka, tiha predaja.
- **Scena i kadriranje:** `SC_05 Dnevni boravak`. Solo epizoda s jednim krupnim likom (`FL107` Little Q) da lice bude ogromno i čitljivo. Stolić s tanjurićem `FP005` i kontrastnim tamnim muffinom `FP004` stoji dolje-lijevo; iza njega je kauč na kojem već od 1. sličice sjedi veliki, mekani stilizirani **plišani medvjedić ili jastuk** (`NOVO`, toplih pastelnih tonova).
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–3,5 s (`f 1–84`) | Prvi peh:** Little Q veselo priđe stoliću (`A02 hoda`, `F02 Veseo`) i ispruži kratke ruke prema velikom muffinu (`A179 poseže za predmetom izvan dosega`). Taman kad vrhom šake dotakne tanjurić, muffin se skotrlja sa stolića na pod (samostalna animacija predmeta). Little Q ostane u šoku (`F06 Iznenađen`).
  - **3,5–7,0 s (`f 84–168`) | Drugi peh:** Pokuša se sabrati i popraviti kapu (`A208 popravi kapu`), ali mu kapa sklizne malo previše na oči (`A199` varijanta / nakrivljena kapa). Umjesto da se naljuti, ramena mu teško klonu i torzo se pogrbi (`A13 razočaranje`, `F05 Tužan`). Dosta mu je svega.
  - **7,0–11,0 s (`f 168–264`) | Povlačenje u sigurnost:** Bez ikakve žurbe i bez drame, Little Q se okrene prema kauču (`A20 okrene se prema liku ili predmetu`, `A02 hoda` sporo), sjedne na kauč (`A05a sjeda` — kratke noge stoje ravno naprijed kao kod djeteta!) tik uz velikog plišanca.
  - **11,0–15,0 s (`f 264–360`) | Ikonična slika:** Little Q objema kratkim rukama čvrsto prigrli velikog plišanca uz prsa (`NOVO` grljenje predmeta sjedeći), prisloni obraz uz njega i s velikim, tužnim, preslatkim izrazom (`F05 Tužan`) pogleda ravno u kameru (`A174 gleda u zadanu točku`). Držati taj pogled mirno i neprekinuto do `f 360`.
- **Postojeće:** `FL107`, `FP004` (muffin), `FP005` (tanjurić); `A02 hoda`, `A05a sjeda`, `A13 razočaranje`, `A20 okrene se prema liku ili predmetu`, `A174 gleda u zadanu točku`, `A179 poseže za predmetom izvan dosega`, `A208 popravi kapu`; izrazi `F02 Veseo`, `F05 Tužan`, `F06 Iznenađen`.
- **Novo:** jednostavan stilizirani rekvizit **veliki plišani medvjedić/jastuk** + `NOVO` poza grljenja predmeta objema rukama sjedeći + kotrljanje muffina sa stolića (niska do srednja cijena — ogroman potencijal za dijeljenje).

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
| f 1-40 | Little Q | priđe stoliću (A02) | veseo | muffin |
| f 40-84 | Little Q | posegne (A179), muffin se skotrlja na pod | veseo, pa iznenadjen | muffin, prati pad |
| f 84-120 | Little Q | popravi kapu (A208), kapa sklizne preko očiju | razocaran | ispred sebe |
| f 120-168 | Little Q | ramena padnu, pogrbi se (A13) | razocaran | tlo |
| f 168-264 | Little Q | okrene se (A20), sporo do kauča (A02), sjedne (A05a) | razocaran | plišanac |
| f 264-300 | Little Q | prigrli plišanca, nasloni obraz (nova animacija) | razocaran | plišanac |
| f 300-360 | Little Q | mirno drži zagrljaj | razocaran, neprekinuto do f 360 | kamera (A174) |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Kauč | `FP021` | postoji | - |
| Stolić | `FP008` (niži) ili `FP023` | postoji; FP023 ima ukrase na ploči, pa je FP008 čišći | - |
| Tanjurić, muffin | `FP005`, `FP004` | postoji | muffin se kotrlja i padne |
| Veliki plišani medvjedić | - | novi FP | meko se stisne u zagrljaju, glava se malo nagne |

Medvjedić ne smije biti blijed: na bijeloj sceni pastel nestane. Topla smeđa ili medena boja, visok barem kao trup Little Q-a.

## Pokreti

- **Nova animacija: grljenje predmeta sjedeći** (prva slobodna šifra). Obje šake oko predmeta, trup nagnut prema njemu, obraz uz njega, uz lagano disanje. Ruke Little Q-a su vrlo kratke (oko 0,23 m), pa se ne sklapaju iza medvjedića: šake leže sprijeda na njegovu trbuhu. Medvjedić se pritom privuče uz lika.
- **A199 ovdje ne odgovara:** ona stavlja kapu sa stola na glavu. Klizanje kape preko očiju je pokret kape oko središta glave (`_kapa_oko_glave`, uzor A223 i A224), a kapa ostaje objekt.
- A208 dosad nije korištena na FL107 ni u jednoj epizodi. Zbog kratkih ruku pogledati baš taj kadar; ako šake ne dosežu rub, dovoljno je da se kapa pomakne na dodir sa strane.
- Pad muffina: s ruba stolića, odskok i kotrljanje prema kameri, da ostane u kadru.
- U tablici emocija nema jake „tuge“; najbliža je `razocaran`. Oči nakon A13 moraju biti širom otvorene i dignute prema kameri. Kapu prije završnog pogleda malo dići da ne pokriva oči.

## Kamera

Krupno na kauč: završna slika (lice, medvjedić i kapa) mora ispuniti kadar. Stolić dolje lijevo, blizu kauča, da je put kratak.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP53 je oznaka serije u dokumentima. Tehničko ime je **EP53**, jer `clean_epizoda.py` traži skriptu `ep53_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 53 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP53 SC_05_Living_Room ep53_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

- Medvjedić ili jastuk. Prijedlog: medvjedić, jer jastuk (FP025) na bijelom ne nosi istu emociju.

## Odluke i primjedbe

- 23. 12. 2026. Kresimir: spremiti samo kontekst; render i izrada videa kasnije, u novom razgovoru.

## Datoteke

Još ih nema. Planirano: `kompleti/ep53_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP53_<Mjesto>_<Kratko>_clean.blend`.
