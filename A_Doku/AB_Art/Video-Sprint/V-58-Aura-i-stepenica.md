# V-58 Aura i stepenica (SP58)

**Stanje:** 23. 12. 2026., kontekst spremljen, ništa još nije izrađeno.
**Vrsta:** geg, organski skeč bez teksta (serija SP51-SP62) - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 15,0 s (360 sličica)
**Val izrade:** 1 - **Likovi:** Wie = `FL100`, Weit = `FL127` - **Polazna scena:** `SC_03`
**Izvor:** paket SP51-SP62 koji je Kresimir poslao 23. 12. 2026.

Datoteka ima dva dijela. **A** je režija iz paketa, prenesena doslovno. **B** je provjera prema našim skriptama, katalozima i modelima.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B. Kadrovi u B su prijedlog unutar faza iz A.

# A. Režija (iz paketa, u cijelosti)

## Priča, scena i gluma

*SP58 — „Aura Farming“ (Skupljanje „aure“ pa pad na -1000)*

- **Izvorni meme i osjećaj za gledatelja:** Ogroman TikTok trend u kojem netko dramatično, filmski pokušava ispasti nevjerojatno „kul“, a onda u sekundi napravi banalan kiks i izgubi svu „auru“. Osjećaj koji šaljemo: **slatka komedija bahatosti koja uvijek dobije što zaslužuje — 100 % gotove animacije, 0 novoga!**
- **Scena i kadriranje:** `SC_03 Terasa kafića` (povišena terasa sa stubama i zidićem). Kamera gleda dijagonalno niz stube prema prednjem planu: `FL100` (Wie) dolazi odozgo po stubama ravno prema kameri u 3/4 profilu (ispod stuba je čist pod za siguran pad). `FL127` (Weit) sjedi za okruglim stolom blago u dubini desno sa šalicom kave.
- **Režija i gluma po fazama (360 f / 15,0 s):**
  - **0,0–6,0 s (`f 1–144`) | Maksimalno „farmanje aure“:** Wie silazi povišenom terasom pretjerano polaganim, filmskim, samouvjerenim hodom (`A02 hoda` vrlo sporo, `po_tlu=True` preko stube). Usput kulerski namjesti panama šešir (`A208 popravi kapu`), baci samodopadni pogled (`F03 Zadovoljan`) i uputi bahati namig u stranu prema Weit (`A178 gesta odmjeravanja` + `F12 Namigivanje`).
  - **6,0–10,0 s (`f 144–240`) | Aura -1000:** Točno na zadnjoj stepenici Wie izgubi korak i spektakularno se strovali naprijed na koljena i ruke nasred terase (`A176 padne`, `F06 Iznenađen` → od `f 205` neprekinuti `F07 Ljut`). Panama šešir mu se pritom komično nakrivi.
  - **10,0–15,0 s (`f 240–360`) | Hladni komentar bez riječi:** Dok se Wie ljutito pridigne i nervozno poravnava šešir (`A208 popravi kapu`, `F07 Ljut` do kraja), Weit za stolom uopće ne reagira dramatično — samo mirno podigne šalicu, s užitkom otpije gutljaj kave (`A15 pije kavu za stolom`), pogleda u kameru (`A174`), podigne obrve (`F15 Podizanje obrva`) i izvede ledeni `A189 spori treptaj` (`F03 Zadovoljan`).
- **Postojeće:** `FL100`, `FL127`, šalica s tanjurićem; `A02 hoda` (sporo, `po_tlu=True`), `A04 sjedi`, `A15 pije kavu za stolom`, `A174 gleda u zadanu točku`, `A176 padne`, `A178 gesta odmjeravanja`, `A189 spori treptaj`, `A208 popravi kapu`; izrazi `F03 Zadovoljan`, `F06 Iznenađen`, `F07 Ljut`, `F12 Namigivanje`, `F15 Podizanje obrva` (Weit).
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
| f 1-45 | Wie | na vrhu stuba popravi panamu (A208) | zadovoljan | kamera |
| f 45-80 | Wie | odmjeri u stranu s namigom (A178, `namig=True`) | zadovoljan | Weit |
| f 80-144 | Wie | silazi vrlo sporo (A02, `po_tlu=True`) | zadovoljan | kamera |
| f 1-240 | Weit | sjedi (A04), prati ga bez uzbuđenja | neutralan | Wie |
| f 144-205 | Wie | promaši zadnju stubu, padne na koljena i ruke (A176), šešir se nakrivi | iznenadjen | tlo |
| f 205-360 | Wie | pridigne se, popravi šešir (A208, `kapa=`) | ljut, neprekinuto do f 360 | tlo, pa kamera |
| f 240-310 | Weit | otpije gutljaj (A15) | zadovoljan | Wie, pa šalica |
| f 310-360 | Weit | obrve (F15), spori treptaj (A189) | zadovoljan | kamera |

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Stube s komadom terase | `UL_Terasa` iz kompleta | nema finalni model (novi FP: samo stube i komad poda, bez kuće) | - |
| Stol, stolica | `FP017`, `FP018` | postoji (isti kao EP49 na terasi) | - |
| Šalica, tanjurić | `FP048`, `FP005` | postoji, šalica 1,8 x 0,686 | šalica kroz A15 |

## Pokreti

- **Animacije su sve gotove, ali „apsolutno ništa novo“ ne vrijedi za model:** stube nose geg, a u finalnim modelima ih nema.
- Stube na terasi: tri visine po 0,15 m (u sceni oko 0,10 m). A02 s `po_tlu=True` je provjerena za rubnik i jednu stubu; niz od tri pogledati na sličicama. A25 (silazi stepenicama) nije izrađena i ne treba ako je hod uredan.
- **A208 i A178 ne idu usred hoda** (obje šake, odnosno prazna ruka i miran stav). Zato su na vrhu stuba, a onda kreće hod.
- **Promašena stuba:** prije A176 dodati u skripti kratak propad tijela (3-4 sličice), da se vidi razlog pada. A176 drži stopala na tlu, pa počinje tek kad su oba na donjem podu.
- A176: `lezi=` tako da ustajanje počne oko f 235. Šešir se nakrivi preko `_kapa_oko_glave` (najviše oko 11°).

## Kamera

Sprijeda, koso na stube, kamera nisko. Ispred stuba barem 1 m čistog poda za pad. Weit desno gore na terasi, licem prema kameri; Wie je pri silasku ne smije zakloniti.

## Tehnički okvir za izradu

- **Priprema:** skill `video-produkcija` (vodi ostale). Tamo su opća pravila; ovdje je samo ono što vrijedi za ovu seriju i ovaj video.
- **Oznake:** SP58 je oznaka serije u dokumentima. Tehničko ime je **EP58**, jer `clean_epizoda.py` traži skriptu `ep58_*.py`, a `krug2.sh` datoteke po istoj oznaci. Broj 58 je i broj priče.
- **Slaganje:** u mapi `kompleti/`, kad skripta postoji: `bash krug2.sh EP58 SC_03_Cafe_Terrace ep58_<kratko>.py v1 "<sličice>"`. MP4 renderira Kresimir.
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

Još ih nema. Planirano: `kompleti/ep58_<kratko>.py` -> `A_Doku/AB_Art/Video -2 krug/EP58_<Mjesto>_<Kratko>_clean.blend`.
