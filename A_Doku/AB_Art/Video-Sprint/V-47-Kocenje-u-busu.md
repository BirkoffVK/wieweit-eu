# V-47 Riječi u pokretu: Kočenje u busu (EP47)

**Stanje:** 22. 12. 2026., 3D v2 renderiran, hrvatski spojen (`Video-MPEG-proba/EP47-Oglas_hr.mp4`); Kresimir odobrio; jezici u drugoj sesiji (`PROMPT-EP47-48-49-svi-jezici.md`).
**Vrsta:** oglas za Učenje - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Riječi u pokretu: Kočenje u busu (`AD_METRO` – Učenje usput)*

- **Poruka i osjećaj za gledatelja:** Energija svakodnevne vožnje i jasna poruka bez dociranja: **za učenje stranog jezika ne trebaju ti radni stol, bilježnica ni gramatika — par riječi u busu i već si stanicu dalje.** Komično kočenje autobusa daje instant vizualni hook u prve 3 sekunde zbog kojeg gledatelj ne skrola dalje.
- **Ciljana publika:** Učenici, studenti i putnici u javnom prijevozu (16–35 god., TikTok i Instagram Reels).
- **Scena i kadriranje:** `SC_02 Unutrašnjost autobusa` (animirana ulica promiče kroz prozore). Gornjih 620 px je mirni tamni strop autobusa za `AD_METRO` UI. U donjih 67% `FL100` (Wie) stoji krupno u prednjem planu u 3/4 profilu uz okomiti stup (vertikalna linija stupa i stojećeg lika idealna je za 9:16), a mali `FL107` (Little Q) sjedi u dubini na sjedalu iza njega (`A04 sjedi`) i prati ga pogledom.
- **Režija i gluma po fazama (408 f — VAŽNO: Wie pusti stup da bi objema kuglicama-šakama tipkao po mobitelu!):**
  - **0,0–2,5 s (`f 1–60`) | Hrabri potez:** Wie se jednom rukom drži za okomiti stup dok se autobus lagano njiše (`A16 drži se za okomiti stup u vožnji`), a onda ambiciozno pusti stup kako bi objema rukama brzo utipkao njemačku riječ (`A07 tipka po mobitelu`, `F09 Razmišlja`).
  - **2,5–7,0 s (`f 60–168`) | Naglo kočenje (Hook!):** Autobus baš u tom trenu naglo zakoči! Pozadina iza prozora kratko trzne/uspori; Wie izvede snažan `A188 trzaj vozila` i komično akrobatsko `A180 pusti rukohvat, zanjiše se i ponovno uhvati` (panama šešir se nakrivi, `F06 Iznenađen`). Na sjedalu iza njega mali Little Q u šoku poklopi usta rukama (`A203 ruke na usta`, `F06 Iznenađen`).
  - **7,0–12,5 s (`f 168–300`) | „Uspio sam!“:** Unatoč svom tom ljuljanju, Wieov odgovor gore zasvijetli zeleno `✓`, a metro-linija skoči na sljedeću stanicu (`A1 → A2 → B1`). Wie slobodnom rukom radosno zamaše (`A12 kratko veselje`, ispod y = 620 px, `F02 Veseo`) i potpuno kulerski namjesti nakrivljeni šešir (`A208 popravi kapu`). Little Q se iza njega od srca nasmije (`F04 Smijeh`).
  - **12,5–17,0 s (`f 300–408`) | Samouvjereni kraj:** Wie se mirno drži za stup (`A16`) i zadovoljno pogleda ravno u kameru (`A174 gleda u zadanu točku`, `F03 Zadovoljan`).
- **2D UI (`build_ep47.py` — koristi istu `AD_METRO` bazu):** Gornji metro UI (`🚇 UČENJE · HR → DE`, linija `7 Grad i priroda`, metro-traka `A1 → B2`, npr. `raskrižje → die Kreuzung ✓`). CTA (`12,8–17,0 s`): `Uči riječi usput — bez gramatike` / `5.100 riječi · Početne lekcije besplatne → wieweit.com`.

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
| f 1-60 | Wie | drži stup (A16), pusti ga i tipka objema rukama (A07) | razmislja | mobitel |
| f 60-168 | Wie | trzaj (A188), zanjiše se i uhvati stup, šešir se nakrivi | iznenadjen | ispred sebe, pa stup |
| f 60-168 | Little Q | ruke na usta (A203) | iznenadjen | Wie |
| f 168-300 | Wie | veselje slobodnom rukom (A12), popravi šešir (A208) | veseo | mobitel, pa kamera |
| f 168-300 | Little Q | smije se | odusevljen | Wie |
| f 300-408 | Wie | mirno drži stup (A16) | zadovoljan | kamera (A174) |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Stup | `BU_Stup` iz kompleta | nema finalni model (novi FP) | - |
| Dvostruko sjedalo | `BU_Sjedalo2_BezStupa` iz kompleta | nema finalni model (novi FP) | - |
| Stijenka s prozorima | `BU_Stjenka` iz kompleta | nema finalni model (novi FP) | - |
| Ulica iza prozora | dijelovi kompleta | nova jednostavna pozadina | klizi, pri kočenju uspori i stane |
| Mobitel | `FP047`, u ruci `EK_Telefon` | postoji | - |

## Pokreti

- **A180 počinje samo ako lik drži stup.** Gemini traži da ga Wie prije kočenja pusti i tipka objema rukama. Treba nova animacija (sljedeća slobodna šifra A222:
  zanjiše se bez oslonca i uhvati stup) ili proširen A180.
- A208 traži obje ruke: Wie na trenutak pusti stup i odloži mobitel, ili šešir popravi jednom rukom (dorada).
- Nakrivljeni šešir je zaseban objekt; A208 ga zna vratiti (`kapa=`).

## Sadržaj iz aplikacije

- **raskrižje → die Kreuzung** potvrđeno je u bazi (`W-07-0152`), linija 7. Riječ je u njemačkom razina A2, u hrvatskom B1.
- Broj riječi: „**više od 5.000 riječi**“ (u bazi je 5.804 aktivnih riječi s hrvatskim i njemačkim; „5.100“ iz vodiča je starije stanje).
- Vlakić ide **jednu stanicu dalje** (ne `A1 → A2 → B1` nakon jedne riječi).

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP47 SC_02_Bus_Interior ep47_kocenje.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP47_ZidTamni`), isto za svih 9.
- **Gornja trećina (y 0-620):** rješava se pomakom kamere (`shift_y`) kao u `ep24_promo.py`. Ruke kod slavlja ostaju ispod te crte: manji `intenzitet` za A12 i A14.
- **Emocije:** iz `kompleti/emocije.json`, uvijek `jak`. F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja.
  F08 (pospan) postoji samo kao izraz lica, bez jake verzije s tijelom u toj tablici. Ljutnja do kraja: `drzi_lice`.
- **Trzaj lika koji sjedi:** `A221_razbudi_se` (prazne ruke, kukovi ostaju na sjedalu). A206 je samo za lika koji stoji: sjedećem digne kukove.
- **Kamera i zid:** `oglas_kamera.py` (`slozi`, `upisi`), kao u `ep46_kava.py`.
- **Savijanje trupa** (8 rezova): `trup3.primijeni`.
- **2D sloj:** zaseban FFmpeg nemamo; slaže se kao `compose_ep24_promo.py` (Pillow slike + Blenderov montažni dio), s blokom `CONFIG`. **Jedna verzija od 408 sličica za sve mreže** (Kresimir 22. 12. 2026.; vrijedi umjesto dvije verzije iz dijela A). Zajedničku osnovu dovoljno je napraviti jednom, za prvu epizodu koja krene.
- **Izgled:** logo i boje iz `video-scena-reklama/aplikacija.md`, font Poppins.

## Otvoreno za Kresimira

- Riječ je o pokretu, ne o sadržaju: nova animacija (sljedeća slobodna šifra) ili jedna ruka ostaje na stupu. Odlučuje se pri izradi.

## Odluke i primjedbe

- 22. 12. 2026. Kresimir: kontekst spremiti sada, video se u tom razgovoru ne radi.
- 22. 12. 2026. Kresimir: sitne ispravke napraviti prema stanju u bazi; novog lika bira Claude, uz našu trojku smiju ponekad doći još dva ili tri lika.
- 22. 12. 2026. Izrada v1: Wie pusti stup i tipka, bus zakoči (ulica iza prozora stane), maše, jednom promaši i uhvati stup (nova A223), šešir se nakrivi; kasnije ga namjesti jednom rukom (nova A224), mobitel mu ostaje u ruci. Slavi mobitelom, bez A12. Novi modeli FP052 stup, FP053 sjedalo, FP054 stijenka s prozorima, FP055 ulica.
- Natpisi: kartica linije 7 (raskrižje = die Kreuzung, tipkanje zapne kod kočenja), ispod traka A1-B2, vlakić ide jednu stanicu dalje. Završna kartica „Uči riječi usput - bez gramatike“ / „Više od 5.000 riječi - prve lekcije besplatne“.
- 22. 12. 2026. Kresimir: ispod nakrivljenog šešira proviri glava. v2: šešir se okreće oko središta kugle glave (`_kapa_oko_glave`), nagib 11°.

## Datoteke

3D: `kompleti/ep47_kocenje.py` -> `A_Doku/AB_Art/Video -2 krug/EP47_Bus_Kocenje_clean.blend`. Natpisi: `kompleti/build_ep47.py`.

## Oglas na svim jezicima (22. 12. 2026.)

- **Tekst po jeziku:** `kompleti/build_ep47.py` (`TEKST`, 42 jezika, bez latinskog). Kopija prije izmjena: `kompleti/Arhiva/build_ep47_2026-12-22_prije-svih-jezika.py`.
- **Slaganje:** `kompleti/slozi_ep47_svi.py` u `Video-MPEG-proba/E47-Oglas-47/` (`EP47-Oglas_<kod>_1080.mp4`); render `EP47-Bus_v2`. Pokreće Kresimir.
- **Parovi jezika (provjereno u kodu i bazi):** Učenje uči svaki jezik iz svakog, pa par s njemačkim postoji za sve jezike oglasa **osim latinskog**: `jezici.lernen` je za `la` uključen, ali u `lern_woerter` nema nijedne latinske riječi. de, de-CH i lb uče engleski (die Kreuzung / d’Kräizung → junction), jer je luksemburška riječ gotovo ista kao njemačka. Latinski je za sada preskočen; kad dobije riječi, dovoljno je dodati red `la` u `TEKST` i pokrenuti `slozi_ep47_svi.py la`.
- **Oznake para:** ukrajinski UA (ne UK), norveški NO, crnogorski ME; ostali po kodu jezika.
- **Stanje:** prijevodi upisani i pregledani na sličicama; slaganje pokreće Kresimir, zatim pregled po jedne sličice iz svakog. Odgovori potvrđeni preko glavne sesije 22. 12. 2026.
