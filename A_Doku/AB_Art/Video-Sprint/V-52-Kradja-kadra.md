# V-52 Krađa kadra u uredu (SP52)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 2 - **Likovi:** Wie = `FL100`, Weit = `FL127` - **Polazna scena:** `SC_10`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP52 — „Mogging / Frame-mogging“ (Zasjenjivanje bez truda u uredu)*

- **Izvorni meme i osjećaj za gledatelja:** Meme u kojem se jedna osoba silno trudi ispasti „glavna faca“ i dominirati kadrom, dok druga pokraj nje bez ikakvog napora samo ušeta, napravi sitan potez i ukrade svu pažnju. Osjećaj koji šaljemo: **komična taština koja se u sekundi ispuhuje pred potpunom, tihom karizmom.**
- **Scena i kadriranje:** `SC_10 Ured`. `FL100` (Wie) stoji jako krupno u prednjem planu lijevo-sredina u 3/4 profilu (dominira ekranom). Iza njega u srednjem planu vidi se radni stol s krivo postavljenom/nakrivljenom kartonskom kutijom ili šalicama i monitorom. `FL127` (Weit) ima čist ulaz s desne strane bez preklapanja glava i panama šešira.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–5,5 s (`f 1–132`) | Wieov „šou“ za kameru:** Wie stoji kao filmska zvijezda (`A01 stoji i diše`), samodopadno objema rukama popravi panama šešir (`A208 popravi kapu`), izbaci prsa i zabaci ramena (8 rezova torza — `A85 Ponosan stav`, `NOVO`), pogleda ravno u kameru (`A174 gleda u zadanu točku`, `F03 Zadovoljan`) i baci svoj bahati potpisni namig u stranu (`A178 gesta odmjeravanja` + `F12 Namigivanje`).
  - **5,5–10,5 s (`f 132–252`) | Tiha krađa kadra:** Dok Wie još drži svoju „herojsku“ pozu, Weit sasvim mirno i bez žurbe ušeta iza njega (`A02 hoda`), uopće ga ne pogleda, jednim besprijekorno smirenim potezom poravna predmet na stolu (`A213 premjesti predmet rukom`) i lagano pritisne gumb monitora/aparata za kavu (`A202 gurne ili pritisne jednom rukom`). Zatim zastane točno u srednjem planu, okrene lice kameri (`A174`), podigne obrve (`F15 Podizanje obrva`) i izvede savršen, magnetičan `A189 spori treptaj` (`F03 Zadovoljan`).
  - **10,5–15,0 s (`f 252–360`) | Slomljeni ego:** Weit mirno nastavi hodati i izađe iz kadra (`A02 hoda`). Wie tek tad shvati da mu je ukrala cijelu scenu: šokirano se trzne (`A206 trzne se`, `F06 Iznenađen`), ponosni stav mu se trenutno sruši (torzo klone), a izraz prijeđe u čisti, neprekinuti `F07 Ljut` zagledan za njom pa ravno u kameru (`A174`).
- **Postojeće:** `FL100`, `FL127`; `A01 stoji i diše`, `A02 hoda`, `A174 gleda u zadanu točku`, `A178 gesta odmjeravanja`, `A189 spori treptaj`, `A202 gurne ili pritisne jednom rukom`, `A206 trzne se`, `A208 popravi kapu`, `A213 premjesti predmet rukom`; izrazi `F03 Zadovoljan`, `F06 Iznenađen`, `F07 Ljut`, `F12 Namigivanje`, `F15 Podizanje obrva` (Weit).
- **Novo:** `A85 Ponosan stav` (niska cijena — samo izbacivanje prsa i lagano naginjanje torza unatrag kroz 8 rezova kralježnice).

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
| f 1-60 | Wie | popravi panamu (A208), izbaci prsa (A85) | zadovoljan | kamera |
| f 60-132 | Wie | odmjeri u stranu s namigom (A178, `namig=True`), vrati se u ponosan stav | zadovoljan | u stranu, pa kamera |
| f 132-165 | Weit | uđe zdesna iza njega (A02) | neutralan | predmet na stolu |
| f 165-225 | Weit | poravna predmet (A213), pritisne gumb (A202) | zadovoljan | predmet, monitor |
| f 225-252 | Weit | okrene se (A20), obrve (F15), spori treptaj (A189) | zadovoljan | kamera |
| f 132-252 | Wie | drži pozu, ne primjećuje ništa (A85, A01) | zadovoljan | kamera |
| f 252-300 | Weit | mirno izađe (A02) | zadovoljan | ispred sebe |
| f 262-360 | Wie | trzne se (A206), prsa splasnu, ramena padnu | iznenadjen, od oko f 285 ljut do kraja | za njom, pa kamera |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Uredski stol | `FP040` | postoji | - |
| Računalo | `FP042` | postoji (zaslon stalno svijetli) | po želji zaslon promijeni boju na pritisak |
| Predmet koji stoji krivo | `FP003_Kutija_2` ili `FP048` | postoji | zakret i pomak kroz A213 |

## Pokreti

- **A85 ponosan stav** je nova funkcija s postojećim brojem iz kataloga: `A85_ponosan_stav(korijen, kadar, do)`. Prsa van i trup natrag preko `trup3.primijeni`, s čistim povratkom u pogrbljen trup.
- A178 traži praznu ruku i cilj u stranu. Namig je već u njoj, pa F12 ne treba dodavati posebno.
- **Vrijeme od f 132 do f 252 je tijesno:** ulazak, A213 (1,6 s), A202 (0,8 s), A20 (0,6 s) i A189 zajedno troše gotovo svih 5 s. Ako je zbijeno, prvo izbaciti A202; poravnati predmet i pogled u kameru nose geg.
- Pogled u kameru i spori treptaj su vrhunac i trebaju barem 1 s mira.

## Kamera

Wie lijevo i krupno, stol u srednjem planu desno. **Weit stoji s druge strane stola, licem prema kameri**; s prednje strane bi stolu bila okrenuta licem, a kameri leđima. Stol je nizak (oko 0,52 m), pa je iznad njega dobro vidljiva.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP52 je oznaka serije u dokumentima. Tehničko ime je **EP52**, jer `clean_epizoda.py` traži skriptu `ep52_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 52 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP52 SC_10_Office ep52_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

Još ih nema. Planirano: `kompleti/ep52_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP52_<Mjesto>_<Kratko>_clean.blend`.
