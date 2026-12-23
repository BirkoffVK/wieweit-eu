# V-60 Prihvaćanje sudbine (SP60)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 1 - **Likovi:** Wie = `FL100`, Little Q = `FL107` - **Polazna scena:** `SC_09`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP60 — „Dog Eyes Closed / Accepting Fate“ (Mirno prihvaćanje sudbine)*

- **Izvorni meme i osjećaj za gledatelja:** Planetarno poznata reakcija (pas zatvorenih očiju na suncu) — trenutak kad shvatiš da je katastrofa neizbježna pa umjesto bježanja samo mirno sklopiš oči i prihvatiš sudbinu. Osjećaj koji šaljemo: **komični zen u sekundi prije neminovnog kraha — kontrast između Little Q-ove panike i Wieovog blaženog mira.**
- **Scena i kadriranje:** `SC_09 Kuhinja`. Krupni 3/4 kadar `FL100` (Wie) koji stoji uz kuhinjski stol. Na rubu stola stoji visoki, okomiti toranj od **3 kartonske kutije `FP003`** (okomita linija tornja savršeno puni 9:16 kadar!). `FL107` (Little Q) stoji korak iza lijevo s čistim pogledom na Wiea i toranj.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–4,5 s (`f 1–108`) | Remek-djelo:** Wie ponosno stavi treću kutiju na vrh tornja (`A213 premjesti predmet rukom`, `F02 Veseo`) i zadovoljno je dvaput potapše po vrhu kao majstor svog zanata (`A207 potapše predmet`, `F03 Zadovoljan`).
  - **4,5–8,0 s (`f 108–192`) | Trenutak istine:** Baš od tog ponosnog tapšanja cijeli toranj od 3 kutije počne se zlokobno njihati i naginjati ravno prema Wieu (samostalna animacija kutija). Little Q iza njega u užasu stavi ruke na glavu (`A204 ruke na glavu`, `F06 Iznenađen`). Wie pogleda gore u nagib tornja (`A174 gleda u zadanu točku`, kratki `F06 Iznenađen`).
  - **8,0–11,5 s (`f 192–276`) | Prihvaćanje sudbine:** Umjesto da pobjegne ili zadrži kutije, Wie spusti ramena, blago podigne lice kao prema suncu, polako sklopi kapke i zadrži zatvorene oči punih 2,5 sekunde uz blaženi, potpuno pomireni osmijeh (`F03 Zadovoljan` + produženi zatvoreni kapci, varijanta `A189 spori treptaj`).
  - **11,5–15,0 s (`f 276–360`) | Pad i mir:** Kutije se uz tresak sruše oko Wieovih nogu (paziti da ne prolaze kroz glavu — padaju pokraj/ispred njega na pod!). Wie tek tad mirno otvori oči, pogleda ravno u kameru (`A174`) i ostane u istom tom pomirenom, blago nasmiješenom izrazu (`F03 Zadovoljan`) dok Little Q u pozadini ne može vjerovati (`A204`, `F06`).
- **Postojeće:** `FL100`, `FL107`, `FP003` (3× kartonska kutija); `A01 stoji i diše`, `A174 gleda u zadanu točku`, `A189 spori treptaj`, `A204 ruke na glavu`, `A207 potapše predmet`, `A213 premjesti predmet rukom`; izrazi `F02 Veseo`, `F03 Zadovoljan`, `F06 Iznenađen`.
- **Novo:** **0 novih animacija likova** — samo animacija ljuljanja i pada 3 kutije `FP003` + zadržavanje zatvorenih kapaka na `FL100` (niska cijena).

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
| f 1-60 | Wie | stavi treću kutiju na vrh | veseo | kutija |
| f 60-108 | Wie | dvaput je potapše (A207) | zadovoljan | kutija, pa kamera |
| f 1-108 | Little Q | gleda s divljenjem (A01) | veseo | toranj |
| f 108-192 | - | toranj se njiše, svaki put jače, i nagne prema Wieu | - | - |
| f 120-276 | Little Q | ruke na glavu (A204, `do=`) | iznenadjen | vrh tornja |
| f 140-192 | Wie | digne pogled (A174) | iznenadjen, kratko | vrh tornja |
| f 192-276 | Wie | spusti ramena, digne lice, polako zatvori oči i ostane tako | zadovoljan, kapci zatvoreni | - |
| f 276-300 | Wie | kutije padnu oko njega, on miruje | zadovoljan, kapci zatvoreni | - |
| f 300-360 | Wie | mirno otvori oči | zadovoljan | kamera (A174) |
| f 276-360 | Little Q | ne može vjerovati (A204) | iznenadjen | Wie |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Kuhinjski stol | `FP029` | postoji (vrh 0,53 m) | - |
| Tri kutije | `FP003_Kutija_1` (velika) i dvije `FP003_Kutija_2` (manja) | postoji, dvije veličine | njihanje, nagib, pad svake zasebno |

## Pokreti

- **Potvrđeno: nijedna nova animacija lika i nijedan novi model.**
- **Visina tornja:** kutije su visoke 0,19 m (velika) i 0,23 m (manja), stol 0,53 m, pa je vrh trećeg na oko 1,18 m, a Wie je visok 1,27 m. Kutije u sceni smanjiti na oko 0,7 (vrh oko 0,98 m), da ih može složiti i potapšati odozgo.
- A213 hvata predmet jednom rukom za vrh, što kod kutije ne izgleda uvjerljivo. Bolje `A148_spusti_predmet` (obje ruke) s kutijom već u rukama na f 1 (`A146_nosi_predmet`).
- **Zatvorene oči:** A189 zatvara oko samo 8 sličica. Za 2,5 s i više kapke držati izravno (parametar `kapci` = 1 iz `emocije.json`) od oko f 200 do f 300 i u tom rasponu isključiti treptanje iz A01.
- Uz panamu lice dignuti prema kameri, inače obod baci sjenu na zatvorene oči i geg se ne vidi.
- Njihanje: tri njihaja s rastućim nagibom, gornja kutija kasni za donjima. Pad: jedna ispred, dvije uz bok, nijedna kroz glavu, šešir ili stol; kratak odskok i smirivanje do oko f 300.

## Kamera

Wie u sredini, toranj desno od njega, Little Q lijevo iza. Zatvorene oči su vrhunac, pa kadar računati prema Wieovu licu, a tek onda prema vrhu tornja.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP60 je oznaka serije u dokumentima. Tehničko ime je **EP60**, jer `clean_epizoda.py` traži skriptu `ep60_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 60 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP60 SC_09_Kitchen ep60_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

Još ih nema. Planirano: `kompleti/ep60_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP60_<Mjesto>_<Kratko>_clean.blend`.
