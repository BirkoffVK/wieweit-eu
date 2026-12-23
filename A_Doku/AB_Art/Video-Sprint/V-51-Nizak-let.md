# V-51 Nizak let u parku (SP51)

**Stanje:** 23. 12. 2026., v3 složena, čeka Kresimirov pregled. MP4 i logo još nisu napravljeni.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 2 - **Likovi:** Wie = `FL100`, Little Q = `FL107`, Weit = `FL127` - **Polazna scena:** `SC_07`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP51 — „That plane was so low“ (Lažna perspektiva u parku)*

- **Izvorni meme i osjećaj za gledatelja:** Meme lažne perspektive u kojem gledatelj povjeruje da iznad glave u niskom letu prolijeće golem mlazni avion, a sekundu kasnije otkrije se da je to sitan papirnati aviončić. Osjećaj koji šaljemo: **nagla panika u prvoj sekundi (instant hook!) koja se u trenutku raspadne u apsurdni antiklimaks.** Izravno se naslanja na duh *Wie weit?* (potpuno kriva procjena veličine i udaljenosti).
- **Scena i kadriranje:** `SC_07 Park` (čista popločana staza s fontanom i krošnjama u dubini). U donjoj polovici kadra krupno u 3/4 profilu stoje `FL100` (Wie, desno-sredina) i `FL107` (Little Q, lijevo-sredina) tako da im se lica stalno jasno vide i dok gledaju visoko u nebo. `FL127` (Weit) stoji korak-dva u dubini lijevo. Gornja polovica kadra ostavlja čisto nebo/krošnje za jasno vidljiv klizni let papirnatog aviončića.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–2,5 s (`f 1–60`) | Instant prijetnja:** Wie i Little Q mirno stoje (`A01 stoji i diše`), kad odjednom preko poda i njihovih tijela brzo preleti velika tamna sjena (kao sjena niskog mlažnjaka!). Oboje se snažno trznu (`A206 trzne se`, `F06 Iznenađen`) i naglo zabace glave prema nebu prateći nešto golemo (`A19 pogleda okolo` — praćenje objekta u prolazu).
  - **2,5–7,5 s (`f 60–180`) | Totalna panika:** Sjena se vraća još bliže — Wie u čistom užasu stavi ruke na glavu (`A204 ruke na glavu`, `F06 Iznenađen`) i baci se nisko prema tlu u zaklon (`A44 Čučanje` — `NOVO`, ili ako želimo bržu varijantu `A176 padne` s ostankom dolje). Little Q se ukopa i objema šakama pokrije oči (`A205 pokrije oči`, `F06 Iznenađen`). Gledatelj očekuje sudar ili katastrofu.
  - **7,5–11,5 s (`f 180–276`) | Apsurdno otkriće:** U gornji rub kadra ulazi maleni, kontrastno obojeni **papirnati aviončić** (`NOVO`), lagano se zanjiha na povjetarcu u smiješnom usporenom luku i tiho sleti točno na tlo ispred Wieova nosa. Na `f 220` u pozadini vidimo Weit koja je upravo spustila ruku nakon bacanja (`A182 baca ili ispušta mali predmet iz šake`, `F03 Zadovoljan`).
  - **11,5–15,0 s (`f 276–360`) | Sram i poanta:** Wie polako proviri prema papirnatom aviončiću (`A174 gleda u zadanu točku`), shvati koliko se osramotio i prelazi u neprekinuti `F07 Ljut`. Little Q spusti ruke s očiju, prasne u smijeh (`F04 Smijeh`), a Weit u pozadini podigne obrve (`F15 Podizanje obrva`) i uputi hladni `A189 spori treptaj` ravno u kameru.
- **Postojeće:** `FL100`, `FL127`, `FL107`; `A01 stoji i diše`, `A19 pogleda okolo`, `A174 gleda u zadanu točku`, `A182 baca ili ispušta mali predmet iz šake`, `A189 spori treptaj`, `A204 ruke na glavu`, `A205 pokrije oči`, `A206 trzne se`; izrazi `F03 Zadovoljan`, `F04 Smijeh`, `F06 Iznenađen`, `F07 Ljut`, `F15 Podizanje obrva` (Weit).
- **Novo:** jednostavni kontrastni rekvizit **papirnati aviončić** (npr. jarko žuti ili crveni da se jasno vidi na mobitelu) s animiranom putanjom kliznog leta + **tamna sjena na tlu** (niska cijena); `A44 Čučanje` (ili `A176 padne` bez nove animacije).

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
| f 1-20 | Wie, Little Q | stoje i dišu (A01) | neutralan | ispred sebe |
| f 20-60 | Wie, Little Q | sjena prijeđe preko njih, trznu se (A206, mali `uzmak`), zabace glave i prate (A19, vrsta „prati“) | iznenadjen | nebo, zamišljena putanja |
| f 60-180 | Wie | ruke na glavu (A204), zatim čučne nisko (A44) | iznenadjen | nebo, pa tlo |
| f 60-180 | Little Q | ukopa se i pokrije oči (A205, `do=` do otkrića) | iznenadjen | - |
| f 170-220 | Weit | izbačaj aviončića (A182), ruka se spusti do f 220 | zadovoljan | aviončić |
| f 180-276 | Wie, Little Q | ostaju u zaklonu dok aviončić slijeće | iznenadjen | Wie tek na kraju prema tlu |
| f 276-360 | Wie | proviri (A174 u aviončić), shvati | ljut, neprekinuto do f 360 | aviončić, pa kamera |
| f 276-360 | Little Q | spusti ruke, prasne u smijeh | odusevljen | aviončić, Wie |
| f 290-360 | Weit | podigne obrve (F15), spori treptaj (A189) | zadovoljan | kamera |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Papirnati aviončić | - | novi FP; jarko žut ili crven, povećan 1,3-1,5 puta | cijeli: klizni let, njihanje, slijetanje |
| Velika sjena | nevidljivi objekt u obliku aviona | pomoćni objekt u skripti epizode, nije FP | brzo prijeđe dvaput |

Fontana, staza i krošnje iz SC_07 ne ulaze u kadar (čista scena). Gornja polovica ostaje prazna, pa se aviončić dobro vidi.

## Pokreti

- **A44 čučne** je nova funkcija, ali broj već postoji u katalogu: `A44_cucni(korijen, kadar, dubina, do)`. Ista treba i za SP59, pa mora raditi na FL100 i FL107.
- Zamjena bez nove animacije: `A176_padne(..., ustaje=0)` ostane dolje. Slabija je, jer mu lice ode prema tlu.
- Redoslijed: nagib trupa upisati prije A204/A205, jer se šake računaju prema glavi u toj slici. Uz panamu A204 ide na sljepoočnice, ispod oboda (uzor `ep42_obitelj.py`).
- Put aviončića je animacija predmeta u skripti epizode. A182 sama vodi predmet po paraboli s odskokom, pa se od nje uzima samo zamah i otpuštanje, a klizanje se ključa zasebno.
- **Sjena mora pasti i na likove, ne samo na tlo.** Najjednostavnije: objekt u obliku aviona koji kamera ne vidi, a baca sjenu sunca. Oblik aviona mora biti prepoznatljiv, inače se čita kao oblak.

## Kamera

Kamera nisko i blago prema gore, da glave zabačene prema nebu ne sakriju lice i da iznad njih ostane mjesto za let. Weit lijevo u dubini mora biti cijela vidljiva od f 170.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP51 je oznaka serije u dokumentima. Tehničko ime je **EP51**, jer `clean_epizoda.py` traži skriptu `ep51_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 51 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP51 SC_07_Park ep51_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

- **Logika bacanja:** sjena prelazi već na f 1 i f 60, a Weit baca tek oko f 180. Prijedlog: obje sjene su raniji letovi istog aviončića, a bacanje pred f 180 je treće. Weit je do tada mirna u dubini, pa gledatelj tek tada shvati.
- **Veličina sjene:** mali aviončić u stvarnosti ne baca tako veliku sjenu. Prijedlog: ostaviti kao stilizaciju, jer bez nje nema gega.

## Odluke i primjedbe

- 23. 12. 2026. Kresimir: „idemo redom od 51., u svakom slučaju moramo napraviti sve“. Izrada počinje, redom 51-62.
- 23. 12. 2026. (Claude, čeka potvrdu na pregledu): sjena na f 1-46 i f 58-98 su raniji letovi, Weit baca na f 169; golema sjena ostaje stilizacija.
- 23. 12. 2026. Kresimir (pregled v1): „sjena se ne vidi na početku“. v2: prva sjena jednako velika kao druga (0,95), sporija (f 1-46), u kadru od prve sličice; okolno svjetlo 0,27 da su sjene tamnije.
- 23. 12. 2026. Kresimir pita trebaju li sjena i Weitin avion biti različiti. Provjera izvornika: popis trendova Shooglebox (kolovoz 2026., „That plane was so low“) opisuje da gledatelj očekuje mlažnjak, a otkrije se papirnati avion s rukom napisanom porukom. Različiti su namjerno. Sjenu taj izvor ne spominje (naš dodatak iz režije); izvorni video nije viđen. Odluka Kresimira: „može, reklamiramo našu web adresu“ - na avionu piše wieweit.com (FP058 v2, žut). v3: avion se zabode nosom u pod, natpis okrenut kameri od f 264 do kraja, izvan TikTokovih gumba.
- v1: umjesto A205 za Little Q-a šake idu više (`_sake_kod_glave`), viri preko njih. Wie u čučnju gleda gore da šešir ne skriva lice.

- 23. 12. 2026. Kresimir: spremiti samo kontekst; render i izrada videa kasnije, u novom razgovoru.

## Datoteke

- Skripta `kompleti/ep51_nizak_let.py` -> `A_Doku/AB_Art/Video -2 krug/EP51_Park_NizakLet_clean.blend`
- Novi model FP058 (papirnati avion), nova animacija `A44_cucni` (dijeli je SP59).
