# V-55 Akrobacija za muffin (SP55)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 2 - **Likovi:** Wie = `FL100`, Weit = `FL127` - **Polazna scena:** `SC_09`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP55 — „Hitting the Zara Larsson“ (Apsurdna akrobacija za običan muffin)*

- **Izvorni meme i osjećaj za gledatelja:** Trend izvođenja pretjerane, dramatične „delfin-poze“ samo da bi se dohvatila banalna sitnica. Osjećaj koji šaljemo: **urnebesna lijenost i prekompliciranje najjednostavnije stvari — savršeno skrojeno za kratke ruke naših likova!**
- **Scena i kadriranje:** `SC_09 Kuhinja`. Blagovaonski stol stoji blago koso u donjoj polovici kadra; na desnom rubu stola stoji tanjurić `FP005` s velikim tamnim muffinom `FP004`. `FL100` (Wie) stoji s lijeve strane stola s dovoljno čistog poda oko sebe za siguran pad bez clippinga. `FL127` (Weit) stoji opušteno korak iza desno i promatra ga.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–3,0 s (`f 1–72`) | Pogrešna procjena:** Wie stoji s krive strane stola, ugleda muffin na suprotnom rubu (`A174 gleda u zadanu točku`), ali mu se ne da napraviti dva koraka okolo. Samouvjereno namigne u stranu prema muffinu (`A178 gesta odmjeravanja` + `F12 Namigivanje`, `F03 Zadovoljan`) uvjeren da ga može dohvatiti s mjesta.
  - **3,0–8,0 s (`f 72–192`) | Cirkuska „delfin“ akrobacija:** Wie podigne jednu nogu visoko unatrag u zrak, maksimalno izvije torzo (8 rezova!) vodoravno iznad stola (`NOVO` pretjerana poza balansiranja na jednoj nozi preko stola) i očajnički zatreperi kratkom rukom svega par centimetara od muffina (`A179 poseže za predmetom izvan dosega`, `F09 Razmišlja` → `F06 Iznenađen`). Weit ga promatra podignutih obrva (`F15 Podizanje obrva`).
  - **8,0–11,5 s (`f 192–276`) | Gravitacija pobjeđuje:** Wie u naporu izgubi ravnotežu i spektakularno se strovali na pod uz stol (`A176 padne` na čistom podu, bez sudara sa stolom; `F06 Iznenađen` → od `f 240` neprekinuto `F07 Ljut`).
  - **11,5–15,0 s (`f 276–360`) | Dva obična koraka:** Dok Wie ljutito popravlja nakrivljeni šešir (`A208 popravi kapu`, `F07 Ljut`), Weit sasvim mirno napravi dva obična koraka (`A02 hoda`), ležerno uzme tanjurić s muffinom (`A213 premjesti predmet rukom`), nasmiješi se (`F03 Zadovoljan`) i baci svoj hladni `A189 spori treptaj` u kameru (`A174`).
- **Postojeće:** `FL100`, `FL127`, `FP004` (muffin), `FP005` (tanjurić); `A02 hoda`, `A174 gleda u zadanu točku`, `A176 padne`, `A178 gesta odmjeravanja`, `A179 poseže za predmetom izvan dosega`, `A189 spori treptaj`, `A208 popravi kapu`, `A213 premjesti predmet rukom`; izrazi `F03 Zadovoljan`, `F06 Iznenađen`, `F07 Ljut`, `F09 Razmišlja`, `F12 Namigivanje`, `F15 Podizanje obrva` (Weit).
- **Novo:** `NOVO` kratka pretjerana poza balansiranja na jednoj nozi uz nagib torza preko ruba stola (~2,5 s prije `A176 padne` — srednja cijena, maksimalno iskorištava kratke ruke).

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
| f 1-30 | Wie | ugleda muffin na drugom kraju stola (A174) | zadovoljan | muffin |
| f 30-72 | Wie | odmjeri s namigom (A178, `namig=True`) | zadovoljan | muffin |
| f 72-192 | Wie | noga visoko natrag, trup vodoravno iznad stola (nova animacija), ruka zatreperi (A179) | razmislja, pa iznenadjen | muffin |
| f 72-192 | Weit | gleda, obrve gore (F15) | neutralan | Wie |
| f 192-240 | Wie | izgubi ravnotežu i padne pokraj stola (A176) | iznenadjen | tlo |
| f 240-360 | Wie | ustane, popravi šešir (A208, `kapa=`) | ljut, neprekinuto do f 360 | muffin, pa Weit |
| f 276-300 | Weit | dva obična koraka (A02) | neutralan | muffin |
| f 300-360 | Weit | uzme tanjurić (A213), spori treptaj (A189) | zadovoljan | muffin, pa kamera |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Kuhinjski stol | `FP029` | postoji (ploča oko 1,03 x 0,58 m, vrh 0,53 m) | - |
| Tanjurić, muffin | `FP005`, `FP004` | postoji, muffin 1,3-1,5 puta veći | muffin ide s tanjurićem |

## Pokreti

- **Nova animacija: balansira na jednoj nozi preko stola** (prva slobodna šifra). A179 stojeći nagne trup samo do 15°, pa vodoravan trup i podignuta noga moraju biti u novoj; treperenje šake preuzeti iz A179.
- **Pad ne smije kroz stol.** A176 pada ravno naprijed, a Wie je u tom trenutku okrenut prema stolu. Nova animacija zato treba završiti posrtanjem u stranu i okretom uz rub stola, pa tek onda A176 na čist pod prema kameri.
- Trajanje A176 zadati da ustajanje počne oko f 270 (`lezi=`), a šešir se pri padu nakrivi preko `_kapa_oko_glave` (najviše oko 11°).
- A213 premjesti tanjurić po stolu. Ako ga Weit do kraja drži, poslije toga `A182b_u_saci`. Muffin je vezan na tanjurić.
- Muffin je dalje od dosega Wiea i s punim nagibom, inače geg ne vrijedi; ruka staje nekoliko centimetara prije.

## Kamera

Stol koso, muffin desno sprijeda, Wie lijevo. Podignuta noga i ispružena ruka šire kadar u okomitom formatu: stol postaviti više u dubinu, ne poprijeko. Lice Wiea u akrobaciji okrenuto prema kameri.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP55 je oznaka serije u dokumentima. Tehničko ime je **EP55**, jer `clean_epizoda.py` traži skriptu `ep55_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 55 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP55 SC_09_Kitchen ep55_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

Još ih nema. Planirano: `kompleti/ep55_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP55_<Mjesto>_<Kratko>_clean.blend`.
