# V-43 Dvoboj za zadnji muffin (EP43)

**Stanje:** 22. 12. 2026., 3D scena v1 složena (`Video -2 krug/EP43_Kafic_Dvoboj_clean.blend`), hrvatski natpisi spremni (`build_ep43.py`); Kresimir je 22. 12. 2026. renderirao i odobrio hrvatski tekst. Sljedeće, tek na njegovu riječ: hrvatski spojeni video i ostali jezici (kao EP42).
**Vrsta:** oglas - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Dvoboj za zadnji muffin (`Duel` – 1 na 1 s prijateljem)*

- **Poruka i osjećaj za gledatelja:** Čista natjecateljska iskra i slatka osveta u 1-na-1 dvoboju! Umjesto apstraktnog objašnjavanja pravila i karata, jedan jedini muffin nasred stola čini ulog dvoboja opipljivim i smiješnim bez ijedne riječi. Gledatelj osjeća onu poznatu želju: „Hoću ovako pobijediti prijatelja na kavi!“
- **Ciljana publika:** Natjecateljski igrači kvizova, društva, parovi i kolege (18–40 god., TikTok i Instagram Reels).
- **Scena i kadriranje:** `SC_06 Kafić iznutra`. Gornjih 620 px čini tamni gornji zid kafića. U donjih 67% krupan 3/4 kadar dvoje likova za malim stolom (`FL100` lijevo, `FL127` desno, dovoljno razmaknuti za šešir i ruke). Točno u sredini stola stoji bijeli tanjurić `FP005` s kontrastnim tamnočokoladnim muffinom `FP004` (blago povećan kako bi bio jasno uočljiv na malom ekranu).
- **Režija i gluma po fazama (408 f):**
  - **0,0–4,0 s (`f 1–96`) | Prerano slavlje:** Oboje sjede (`A04 sjedi`) i igraju dvoboj (`A07 tipka po mobitelu`). Wie završi prvi, uvjeren da je muffin već njegov — kratko izvede bahatu gestu prema muffinu (`A178 gesta odmjeravanja` u stranu + `F12 Namigivanje`, `F03 Zadovoljan`) i već pohlepno pruži svoju kratku ruku prema tanjuriću (`A179 poseže za predmetom izvan dosega`).
  - **4,0–9,0 s (`f 96–216`) | Hladni preokret:** Weit ga potpuno ignorira, mirno dovrši unos (`A07 tipka po mobitelu`), a njezina traka u gornjem `VS` grafikonu u sekundi pregazi Wiea zlatnom raketom. Weit pogleda ravno u Wiea (`A174 gleda u zadanu točku`), ležerno podigne obrve (`F15 Podizanje obrva`) i izvede dugi, ledeni `A189 spori treptaj`.
  - **9,0–13,0 s (`f 216–312`) | Tiha „krađa“ nagrade:** Bez ikakve žurbe i s blagim smiješkom (`F02 Veseo`), Weit jednim glatkim potezom ruke privuče tanjurić s muffinom na svoju stranu stola (`A213 premjesti predmet rukom`). Wie se u šoku trzne unatrag (`A206 trzne se`, `F06 Iznenađen`), a od `f 240` prelazi u neprekinuti `F07 Ljut` i očajnički stavi ruke na glavu (`A204 ruke na glavu`, ispod y = 620 px).
  - **13,0–17,0 s (`f 312–408`) | Zadnji pogled:** Weit zadovoljno pogleda u kameru (`A174`, `F03 Zadovoljan`) pokraj svog osvojenog muffina; Wie mrko gleda prazan stol pa u kameru (`A174`, neprekinuto `F07 Ljut`).
- **2D UI (`NOVO` — `build_ep43.py`):** Jednostavan, snažan `WIE vs WEIT` dvoboj (1 kratko pitanje + 2 debele vodoravne trake koje se pune u utrci: Wie stane nisko, Weit proleti u zlatno-zelenu raketu). Priču o kartama za duele NE animirati — samo čista linija u CTA-u (`12,8–17,0 s`): `Izazovi prijatelja 1 na 1` / `Besplatne karte za duele svaki dan → wieweit.com`.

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
| f 1-96 | Wie | tipka (A07), odloži mobitel (A26), odmjeri i namigne (A178), posegne (A179) | zadovoljan | muffin |
| f 1-150 | Weit | tipka (A07), mirno dovrši | mirna | svoj ekran |
| f 150-216 | Weit | pogleda Wiea, spori treptaj (A189), odloži mobitel (A26) | F15 | Wie |
| f 216-312 | Weit | privuče tanjurić s muffinom (A213) | veseo | muffin |
| f 216-408 | Wie | trzne se (A206, `uzmak=0`), ruke na glavu (A204) | iznenadjen, od f 240 ljut do kraja | muffin, prazan stol, kamera |
| f 312-408 | Weit | sjedi uz muffin | zadovoljan | kamera (A174) |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Muffin | `FP004` | postoji, u sceni malo povećan | miče se s tanjurićem |
| Tanjurić | `FP005` | postoji | premješta se (A213) |
| Stol i dvije stolice | `FP017`, `FP018` | postoje | - |
| Mobitel | `FP047`, u ruci `EK_Telefon` | postoji | - |

## Pokreti

- Sve šifre postoje.
- **A178, A179 i A213 traže praznu ruku.** Zato je u tablici dodano odlaganje mobitela (A26) za oboje; Gemini ga ne spominje.
- A179 je gesta za predmet izvan dosega: muffin mora stajati toliko daleko da ga Wie ne dohvati.
- Muffin i tanjurić vezati zajedno prije A213.

## Sadržaj iz aplikacije

- **Duel pitanje iz baze** (`HR-02.04.02-001`, lagano, aktivno): „Koji je najveći grčki otok?“ Odgovori: Krf, Rodos, Kos, **Kreta** (točno).
  U kadru se vide dva: **Kreta** (Weit) i Rodos (Wie).
- Rečenica o kartama: „Odvozi dnevne vožnje, osvoji karte za duele → wieweit.com“.

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP43 SC_06_Cafe_Interior ep43_dvoboj.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP43_ZidTamni`), isto za svih 9.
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

- 22. 12. 2026. Kresimir: kontekst spremiti sada, video se u tom razgovoru ne radi.
- 22. 12. 2026. Kresimir: sitne ispravke napraviti prema stanju u bazi; novog lika bira Claude, uz našu trojku smiju ponekad doći još dva ili tri lika.

## Datoteke

`kompleti/ep43_dvoboj.py` (3D), `kompleti/build_ep43.py` (2D natpisi, dvije trake), scena `Video -2 krug/EP43_Kafic_Dvoboj_clean.blend`.

## Izvedeno (v1, 22. 12. 2026.)

- **Pitanje iz baze:** „Koji je najveći grčki otok?“ Wie: Rodos (netočno), Weit: **Kreta** (točno). Odgovor je isti u svim zemljama, pa se samo prevodi.
- Wie odgovori na 42. sličici, Weit na 146.; ocjene za oboje tada; muffin prelazi 227-247; šok od 236., ljut od 256.; završna ploča od 308.
- Završni tekst: „Izazovi prijatelja 1 na 1“, „Odvozi vožnje, osvoji karte za duele“, wieweit.com.
- Stolice su u luku iza stola (52°), da se oba lica vide u 3/4. Muffin je 1,35 puta veći, s tamnom kapom i žutom košaricom (boje samo ovdje, preko `odjeca`).

## Svi jezici (22. 12. 2026.)

- **Stanje:** GOTOVO. 43 videa 1080×1920 u `Video-MPEG-proba/E43-Oglas-43/` (`EP43-Oglas_<kod>_1080.mp4`), složio Kresimir skriptom `kompleti/slozi_ep43_svi.py`, pregledana po jedna sličica iz svakog. Tekst po jeziku: `build_ep43.py` (`TEKST`).
- **3D render:** `EP43-Kafic_v1_0001-0408.mp4` (1080×1920), novi ne treba.
- **Pitanje:** iz baze (`…-02.04.02-001`), osim ca, ga, is, la, es-AR i sr-ME, kojih u bazi nema, i hu, gdje je pitanje kraće. U oglasu ispravljeno prema bazi: nl „Griekse eiland“, sr i bs „Krit“, hy „Հռոդոս“, pt „Rodes“, lv „Rodosa“, uz manje jezične dorade (fi, lt, az, ro, hy, nl).
- **Riječi iz aplikacije:** duel, vožnja, karta, točno i netočno (`duell.sr_richtig`, `duell.sr_falsch`).
