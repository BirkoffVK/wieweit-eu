# V-44 Tko zapravo poznaje susjede? (EP44)

**Stanje:** 22. 12. 2026., scena i hrvatski natpisi odobreni; render 1080×1920 gotov; tablica jela po jeziku odobrena, jezici u drugoj sesiji.
**Vrsta:** oglas (po ligama) - **Platforma:** Facebook, TikTok - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Tko zapravo poznaje susjede? (`AD_RACE` – Interrail lige)*

- **Poruka i osjećaj za gledatelja:** Čisti dopamin utrke i lokalnog ponosa! Gledatelj bez ijedne riječi razumije srž igre: tri gumba, dva spora vozila za obične odgovore i jedna spektakularna raketa za genijalni rijedak odgovor koja preleti cijelu regiju. Pitanje iz susjedstva odmah budi natjecateljski refleks („pa ja bih se sjetio još rjeđeg!“).
- **Ciljana publika:** Lokalna publika u svakoj od 12 europskih Interrail regija (20–55 god., glavni format za plaćene oglase na Facebooku i TikToku).
- **Scena i kadriranje (poboljšano za mobitel u odnosu na široke karte):** 3D regionalna karta — prvo složiti referencu na postojećoj `FK01` (DACH), a strukturu pripremiti za nove `IR-` karte (`NOVO`, npr. `IR-EXYU`). Gornjih 33% (y = 0–620 px) ostaje mirna tamnija pozadina za 2D UI; srednji pojas čine **krupna lica i poprsja** `FL100`, `FL107` i `FL127` odmah iza tri velika dugmeta `FP010` (lica moraju biti krupna da se namigivanje i bijes jasno vide na mobitelu!); donjih ~35% zauzima nagnuta 3D karta s **3 jasno odvojene staze** za `FP014` (autobus), `FP015` (auto) i `Raketu`.
- **Kontrast rakete i regionalne odjeće:** Mijenjati boje odjeće prigušenim regionalnim tonovima po ligi, a **boju rakete i traga uvijek suprotstaviti odjeći i karti** (uz bijelu/žutu/plavu odjeću → grimiznocrvena raketa `#D9383A` + zlatni trag `#F5B731`; uz crvenu odjeću → kobaltno plava raketa `#2563EB` + svijetlozlatni trag).
- **Režija i gluma po fazama (408 f):**
  - **0,0–3,0 s (`f 1–72`) | Prvi pokušaj (Wie):** Sva tri lika stoje (`A01 stoji i diše`). Wie samouvjereno namigne u stranu (`A178 gesta odmjeravanja` + `F12 Namigivanje`) i bahato lupi veliko dugme (`A201 pritisne veliko dugme`). Njegov autobus `FP014` jedva se odmakne — osmijeh mu odmah splasne.
  - **3,0–6,0 s (`f 72–144`) | Drugi pokušaj (Little Q):** Mali Little Q veselo lupi svoje dugme (`A201`, `F02 Veseo`) i uzbuđeno poskakuje (`A209 poskakuje na mjestu`) dok njegov auto `FP015` prestigne Wieov autobus, ali i dalje ostane u prvoj trećini karte.
  - **6,0–10,0 s (`f 144–240`) | Lansiranje (Weit):** Mirna Weit bez žurbe pritisne svoje dugme (`A201`, `F03 Zadovoljan`). `Raketa` kratko zadrhti na rampi (~0,4 s / 10 f) i zatim poleti u **jasno vidljivom visokom paraboličnom luku (~1,8 s / 43 f)** s jakim kontrastnim tragom preko cijele karte (vrh luka ostaje ispod y = 620 px da ne uđe u 2D UI!).
  - **10,0–17,0 s (`f 240–408`) | Slavlje i neprekinuti bijes:** Weit slavi (`A14 pobjeda`, ruke ispod y = 620 px, `F04 Smijeh` → `F03 Zadovoljan`) i mirno trepne prema kameri (`A189 spori treptaj`). Čim raketa sleti (`f 225`), Wie eksplodira u **neprekinuti `F07 Ljut`** s `A204 ruke na glavu` i drži bijes sve do zadnje sličice `f 408`.
- **2D UI (`build_ep44.py`, `AD_RACE` predložak):** Jedno kratko, intuitivno regionalno pitanje vidljivo neprekinuto `0–13 s` + 3 logično rangirana odgovora (`Vrlo često 🚌` → `Rijetko 🚗` → `SUPER RIJETKO! 🚀`). CTA (`13,0–17,0 s`): `Koliko poznaješ svoje susjede?` / `12 europskih liga · Igraj besplatno → wieweit.com`.

## Zajednički režijski okvir (isti za EP41-EP49)

- **Format i čitljivost na mobitelu:** 1080×1920 (9:16), 24 fps, 17,0 s (408 sličica), **jedan miran kadar bez rezova**. Otkrivamo u visinu i dubinu, nikad u širinu (da likovi ne postanu sitni).
- **Split-screen kompozicija:**
  - **Gornjih ~33% (y = 0 do 620 px):** mirna, tamnija kontrastna površina bez glava, šešira i podignutih ruku — tu ide čitav 2D UI i završni CTA (`wieweit.com`, bez navođenja cijene pretplate).
  - **Donjih ~67% (y = 620 do 1920 px):** krupni likovi u **3/4 profilu prema kameri** (lica moraju dominirati i biti čitljiva na malom ekranu). Desnih ~15% (TikTok/Reels tipke) i donjih ~20% (opisi) su rizične zone — ključna lica i rekvizite držati u čistom središnjem i lijevom dijelu.
- **Emocija i kontinuitet glume:** film mora biti jasan bez zvuka i bez govora. Aktivno koristi **8 horizontalnih rezova torza** (pogrbljenost, nagib naprijed, trzaj unatrag) kako bi se emocija čitala iz cijele siluete, ne samo iz lica. Kad lik uđe u ljutnju (`F07 Ljut`), drži je **neprekinuto do zadnje sličice `f 408`** bez zalutalih neutralnih ili nasmijanih sličica. `F15 Podizanje obrva` koristiti samo na `FL127` (kod `FL100` i `FL107` kapa pokriva obrve). Kod `A178 gesta odmjeravanja` ruka ide u stranu prema cilju (nikad ravno u kameru).
- **Dvije platformske verzije iz istog čistog 3D rendera (`EP<NN>_3D.mp4`, 0 teksta u 3D-u):**
  - Parametrizirana Python/Pillow/FFmpeg skripta (`CONFIG` na vrhu za brzu promjenu jezika/pitanja bez novog Blender rendera).
  - `tiktok`: ~17,0 s, brži ritam.
  - `facebook`: ~20,5 s, blago produženi mirni dijelovi za čitanje u FFmpeg-u + 14–15% veći font. Donji padding svake 2D kartice ≥ 28 px; završni CTA ostaje vidljiv do zadnje sličice.

# B. Provjera i priprema za izradu

## Likovi i pogledi

| Kad | Tko | Radi (šifra) | Emocija | Gleda |
|---|---|---|---|---|
| f 1-72 | Wie | odmjeri i namigne (A178), pritisne dugme (A201) | zadovoljan, pa razocaran | bus |
| f 72-144 | Little Q | pritisne dugme (A201), poskakuje (A209, `ruke="prazno"`) | veseo | auto |
| f 144-240 | Weit | pritisne dugme (A201) | zadovoljan | raketa |
| f 225-408 | Wie | ruke na glavu (A204) | ljut do kraja | raketa, pa kamera |
| f 240-408 | Weit | slavi (A14), spori treptaj (A189) | odusevljen, pa zadovoljan | raketa, pa kamera |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Veliko dugme (3) | `FP010` | postoji | kapa se utisne |
| Autobus, auto | `FP014`, `FP015` | postoje | voze po stazi |
| Raketa | `vozila/raketa.blend` | nema finalni model (novi FP) | plamen, trag, let po luku |
| Karta DACH | `FK01` | postoji | - |
| Karta regije, npr. bivša Jugoslavija | - | **nova karta, sljedeća šifra FK02** | - |

## Pokreti

- Sve šifre likova postoje. Vožnja, drhtanje i let rakete postoje kao kod u `ep24_promo.py`.
- A209 s rukama uz tijelo, da ruke ne uđu u gornju trećinu.
- Vrh luka rakete ostaje ispod y = 620.
- Scena nije lokacija nego karta na postolju. Ime scene u naredbi služi samo kao polazište; pri izradi krenuti od `ep24_promo.py`.

## Sadržaj iz aplikacije

- 12 aktivnih Interrail liga potvrđeno je u bazi.
- **Prva liga: DACH** (izdanje 03, `02.01.70`): „Nenne eine Stadt im DACH-Raum, die direkt an der Donau liegt.“
  Wien = `🚌 Bus · Srednje`, Ulm = `🚗 Auto · Rijetko`, **Passau** = `🚀 Raketa!` (zamjena: Donaueschingen).
- **Druga liga: bivša Jugoslavija** (izdanje 03, `03.06.86`): „Navedi poznati most na prostoru bivše Jugoslavije.“
  Stari most = `🚌 Bus · Srednje`, Pelješki most = `🚗 Auto · Srednje`, **Zmajski most** = `🚀 Raketa!` (zamjena: Čevljarski most).
- Rijetkost je izračunata kao na početku dana u igri (iz posjećenosti odgovora, stanje baze 22. 12. 2026.); kasnije je pomiču stvarni odgovori igrača.
- Ranije predložena pitanja (`01.02.70`, `01.02.85`) otpadaju: ondje nijedan odgovor ne počinje kao bus.

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP44 SC_05_Living_Room ep44_susjedi.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP44_ZidTamni`), isto za svih 9.
- **Gornja trećina (y 0-620):** rješava se pomakom kamere (`shift_y`) kao u `ep24_promo.py`. Ruke kod slavlja ostaju ispod te crte: manji `intenzitet` za A12 i A14.
- **Emocije:** iz `kompleti/emocije.json`, uvijek `jak`. F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja.
  F08 (pospan) postoji samo kao izraz lica, bez jake verzije s tijelom u toj tablici. Ljutnja do kraja: `drzi_lice`.
- **Trzaj lika koji sjedi:** `A221_razbudi_se` (prazne ruke, kukovi ostaju na sjedalu). A206 je samo za lika koji stoji: sjedećem digne kukove.
- **Kamera i zid:** `oglas_kamera.py` (`slozi`, `upisi`), kao u `ep46_kava.py`.
- **Savijanje trupa** (8 rezova): `trup3.primijeni`.
- **2D sloj:** zaseban FFmpeg nemamo; slaže se kao `compose_ep24_promo.py` (Pillow slike + Blenderov montažni dio), s blokom `CONFIG`. **Jedna verzija od 408 sličica za sve mreže** (Kresimir 22. 12. 2026.; vrijedi umjesto dvije verzije iz dijela A). Zajedničku osnovu dovoljno je napraviti jednom, za prvu epizodu koja krene.
- **Izgled:** logo i boje iz `video-scena-reklama/aplikacija.md`, font Poppins.

## Otvoreno za Kresimira

- Ništa; sve odlučeno 22. 12. 2026.

## Odluke i primjedbe

- 22. 12. 2026. Kresimir: umjesto karte DACH (već je u EP24) ide **karta Europe**, jedan render za sve jezike. Zato otpadaju i pitanja za pojedine lige iz „Sadržaj iz aplikacije“.
- 22. 12. 2026. Claude: pitanje „Navedi jelo iz susjedne zemlje.“ (vlastito, nije iz baze). Odgovori nisu mjesta, pa se ne kose s tim kamo vozila voze.
  hr: Ćevapi (Često, bus), Gulaš (Rijetko, auto), Potica (Super rijetko!, raketa) - tri različite susjedne zemlje. Rijetkost je procjena, nije iz baze. **Odobreno** (Kresimir 22. 12. 2026.) uz uvjet: jela ovise o jeziku na koji se prevodi, tablica u `PROMPT-EP44-svi-jezici.md` (odobrena).
- 22. 12. 2026. Kresimir: kontekst spremiti sada, video se u tom razgovoru ne radi.
- 22. 12. 2026. Kresimir: sitne ispravke napraviti prema stanju u bazi; novog lika bira Claude, uz našu trojku smiju ponekad doći još dva ili tri lika.

## Datoteke

- Scena: `kompleti/ep44_susjedi.py` -> `A_Doku/AB_Art/Video -2 krug/EP44_Karta_Susjedi_clean.blend`; natpisi: `kompleti/build_ep44.py`.
- Novi modeli: `FK02` karta Europe, `FP050` raketa, `FP051` pult i stepenica. Pokreti: samo postojeći (A178, A201, A13, A209, A14, A189).
- Vremena (sličice): plavo dugme 38, autobus stane 51; zeleno 88, auto stane 124; crveno 165, raketa poleti 178 i sleti 221; poziv od 308.
- Natpisi: red pokaže odgovor na pritisak dugmeta, ocjenu kad vozilo stane.

## Oglas na 43 jezika (22. 12. 2026.)

- **Tekst po jeziku:** `kompleti/build_ep44.py` (`TEKST`); jela iz odobrene tablice u `PROMPT-EP44-svi-jezici.md`. Kopija prije izmjena: `kompleti/Arhiva/build_ep44_2026-12-22_prije-svih-jezika.py`.
- **Slaganje:** `kompleti/slozi_ep44_svi.py` u `Video-MPEG-proba/E44-Oglas-44/` (`EP44-Oglas_<kod>_1080.mp4`).
- **Stanje:** GOTOVO. 43 videa 1080×1920, složio Kresimir, pregledana po jedna sličica iz svakog. Natpisi u redu odgovora podignuti da ne diraju rub.

### Jela: izmjene za 11 jezika

**Odluka Kresimira 22. 12. 2026.: „Da, unesi“; zatim „Da, pošalji“ za bs i mk bez Karađorđeve šnicle, zbog imena.** Uneseno u `build_ep44.py` i u tablicu u `PROMPT-EP44-svi-jezici.md`.

| Kod | Prije | Uneseno | Zašto |
|---|---|---|---|
| cs | Bryndzové halušky | Brynzové halušky | češki pravopis (cs.wiki); sadašnje je slovački |
| pl | Banosz | Banusz | poljski naziv (pl.wiki) |
| sk | Svíčková | Sviečková | slovački pravopis; sadašnje je češki |
| hu | Csevap | Csevapcsicsa | uobičajeni mađarski naziv |
| es-AR | Chivito | Chivito uruguayo | u Argentini je chivito i domaće jare s ražnja |
| ka | ფლოვი | ქუთაბი (AZ) | krivo napisano (treba ფლავი), a to je i gruzijsko jelo |
| tr | Humus, Haçapuri, Şopska salatası | Haçapuri, Şopska salatası, Fesencan (GE, BG, IR) | humus smatraju svojim, a porijeklo je sporno |
| ga | Iasc agus sceallóga | Maróg Yorkshire | riba i krumpirići su u Irskoj svakodnevno domaće jelo |
| bs | Pljeskavica, Pašticada, Cicvara | Pašticada, Mućkalica, Jagnjetina u mlijeku (HR, RS, ME) | pljeskavica i cicvara su i bosanske |
| mk | Плескавица | Муќкалица | pljeskavica je i makedonska; pravopis: mk.wiki |
| sr-ME | Pašticada | Soparnik | pašticada je i bokeljsko jelo |

Osim gdje piše wiki, iz znanja, bez izvora. Slabije uvjerljivo i ne predlaže se: az Qormə səbzi, uk Плацинда, lt Bigosas, ro i sl gulaš (isti slučaj kao u odobrenom hr), de-CH Käsknöpfle, fi Janssoninkiusaus, is Smurbrauð.
