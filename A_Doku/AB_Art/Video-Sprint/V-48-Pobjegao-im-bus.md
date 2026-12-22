# V-48 Pobjegao im bus! (Igra koja te potpuno uvuče) (EP48)

**Stanje:** 22. 12. 2026., 3D v1 renderiran, hrvatski spojen (`Video-MPEG-proba/EP48-Oglas_hr.mp4`); Kresimir odobrio; jezici u drugoj sesiji (`PROMPT-EP47-48-49-svi-jezici.md`).
**Vrsta:** geg s kratkim natpisom - **Platforma:** TikTok, Instagram Reels - **Trajanje:** 17 s (408 sličica), jedna verzija za sve mreže
**Izvor:** Geminijev prijedlog, koji je Kresimir poslao 22. 12. 2026.

Datoteka ima dva dijela. **A** je Geminijeva režija, prenesena doslovno. **B** je provjera prema našim skriptama, modelima i bazi.
Priču i glumu vodi A. Gdje B ispravlja šifru, model ili brojku, vrijedi B.

# A. Režija (Gemini, u cijelosti)

## Priča, scena i gluma

*Pobjegao im bus! (Igra koja te potpuno uvuče)*

- **Poruka i osjećaj za gledatelja:** Čisti, univerzalni komični geg razumljiv u svakoj zemlji na svijetu bez ijedne riječi: **kad otvoriš WieWeit?, vrijeme tako proleti da zaboraviš na sve oko sebe — pa i na vlastiti autobus!** Opušteni, simpatični kraj kad mali Little Q nevino slegne ramenima u kameru tjera ljude da podijele video.
- **Ciljana publika:** Šira mobilna publika u pokretu i ljubitelji brzih igara (18–40 god., TikTok i Instagram Reels).
- **Scena i kadriranje (KRITIČNO za poantu!):** `SC_01 Gradska ulica i stajalište`. Postaviti kameru **dijagonalno duž pločnika**: u donjem lijevom dijelu krupno stoje `FL100` (Wie) i `FL107` (Little Q) u 3/4 profilu (lica velika i čitljiva), a srednji i desni dio dubine ostavlja **potpuno otvoren, nezaklonjen pogled na cestu, znak `BUS` i prolazak autobusa `FP014`** (velike glave i staklena nadstrešnica ne smiju sakriti autobus!). Gornjih 620 px čine mirno nebo i gornji rub zgrada. **0 novih 3D animacija.**
- **Režija i gluma po fazama (408 f):**
  - **0,0–3,0 s (`f 1–72`) | Dosadno čekanje → ulazak u igru:** Wie se smrtno dosađuje na stanici (`A03 čeka`, `F08 Pospan`), a zatim vadi mobitel iz džepa (`A08a vadi mobitel iz džepa`) i počne tipkati (`A07 tipka po mobitelu`). Znatiželjni Little Q odmah se propne na prste (`A187 propinje se na prste`, `F02 Veseo`) da mu viri u ekran.
  - **3,0–9,0 s (`f 72–216`) | Pobjeda… i propušteni bus:** Gore pogode `🚀 SUPER RIJETKO!`. Oboje u zanosu slave — Wie `A14 pobjeda` (ruke ispod y = 620 px, `F04 Smijeh`), Little Q oduševljeno poskakuje (`A209 poskakuje na mjestu`, `F04 Smijeh`). **Točno između `f 120` i `f 228`** iza njihovih leđa cestom glatko projuri njihov bijelo-plavi gradski autobus `FP014` i nestane iz kadra dok oni ništa ne primjećuju!
  - **9,0–13,0 s (`f 216–312`) | Bolno buđenje:** Wie se smiri, baci pogled niz cestu (`A19 pogleda okolo`) i shvati da je bus otišao — oštar trzaj (`A206 trzne se`, `F06 Iznenađen`), a od `f 252` neprekinuti očaj i bijes (`F07 Ljut` + `A204 ruke na glavu`).
  - **13,0–17,0 s (`f 312–408`) | Komični zaključak:** Wie ostaje bijesan zagledan u praznu cestu pa u kameru (`A174`, neprekinuto `F07 Ljut`), dok se mali Little Q mirno okrene prema kameri (`A174`) i potpuno nevino, simpatično slegne ramenima (`A36 slegne ramenima`, `F03 Zadovoljan`).
- **2D UI (`NOVO` — `build_ep48.py`, lagani mini-UI da 3D geg ostane zvijezda):** 1 kratko pitanje (`0–9 s`) → zlatni bedž `🚀 SUPER RIJETKO!` → CTA (`12,8–17,0 s`): `Pazi da ne propustiš stanicu!` / `3 besplatne vožnje dnevno → wieweit.com`.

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
| f 1-72 | Wie | čeka (A03), izvadi mobitel (A08a), tipka (A07) | pospan, pa zadovoljan | cesta, pa mobitel |
| f 1-72 | Little Q | propne se (A187) | veseo | Wieov ekran |
| f 72-216 | Wie | slavi (A14) | odusevljen | Little Q, ne cesta |
| f 72-216 | Little Q | poskakuje (A209, `ruke="prazno"`) | odusevljen | Wie |
| f 120-228 | autobus | prođe iza njih i nestane iz kadra | - | - |
| f 216-312 | Wie | spremi mobitel (A08b), pogleda okolo (A19), trzne se (A206), ruke na glavu (A204) | iznenadjen, od f 252 ljut do kraja | niz cestu |
| f 312-408 | Wie | stoji | ljut | prazna cesta, pa kamera |
| f 312-408 | Little Q | slegne ramenima (A36) | zadovoljan | kamera (A174) |

Wie = `FL100`, Weit = `FL127`, Little Q = `FL107`.

## Predmeti

| Predmet | Model | Stanje | Pomični dijelovi |
|---|---|---|---|
| Autobus | `FP014` | postoji; bijelo-plava boja postavlja se u sceni | vozi kroz kadar, kotači se vrte |
| Znak stajališta | dio kompleta ulice | nema finalni model (novi FP) | - |
| Pločnik i cesta | `UL_Plocnik`, `UL_Cesta` iz kompleta | nemaju finalni model (novi FP ili jednostavne plohe) | - |
| Mobitel | `FP047`, u ruci `EK_Telefon` | postoji | - |

## Pokreti

- Sve šifre postoje, **0 novih animacija** je točno. Novi **modeli** ipak trebaju: znak i cesta.
- A204 treba obje ruke, zato je dodan A08b (mobitel u džep).
- A36 traži prazne ruke; Little Q ih ima.
- Raspored provjeriti prvi: autobus se od f 120 do f 228 mora cijelo vrijeme vidjeti između glava.

## Sadržaj iz aplikacije

- **Pitanje** (izdanje 03, `05.04.05`): „Navedi svjetski poznati muzej u Europi.“
  Louvre = `🚆 Vlak · Rijetko` (najčešći odgovor u bazi), **Muzej Van Gogha** = `🚀 Raketa!` (zamjena: Deutsches Museum).
- Rijetkost je izračunata kao na početku dana u igri (iz posjećenosti odgovora, stanje baze 22. 12. 2026.); kasnije je pomiču stvarni odgovori igrača.
- „3 besplatne vožnje dnevno“ odgovara vodiču.

## Tehnički okvir za izradu

- **Slaganje:** skill `video-produkcija`, pa `bash krug2.sh EP48 SC_01_City_Bus_Stop ep48_bus.py v1 "<sličice>"` u mapi `kompleti/`. Kresimir pokreće render.
- **Pozadina:** čista bijela scena s jednim tamnijim jednobojnim zidom straga (petrolejska iz našeg identiteta, materijal `EP48_ZidTamni`), isto za svih 9.
- **Gornja trećina (y 0-620):** rješava se pomakom kamere (`shift_y`) kao u `ep24_promo.py`. Ruke kod slavlja ostaju ispod te crte: manji `intenzitet` za A12 i A14.
- **Emocije:** iz `kompleti/emocije.json`, uvijek `jak`. F02 = veseo, F03 = zadovoljan, F04 = odusevljen, F05 = razocaran, F06 = iznenadjen, F07 = ljut, F09 = razmislja.
  F08 (pospan) postoji samo kao izraz lica, bez jake verzije s tijelom u toj tablici. Ljutnja do kraja: `drzi_lice`.
- **Trzaj lika koji sjedi:** `A221_razbudi_se` (prazne ruke, kukovi ostaju na sjedalu). A206 je samo za lika koji stoji: sjedećem digne kukove.
- **Kamera i zid:** `oglas_kamera.py` (`slozi`, `upisi`), kao u `ep46_kava.py`.
- **Savijanje trupa** (8 rezova): `trup3.primijeni`.
- **2D sloj:** zaseban FFmpeg nemamo; slaže se kao `compose_ep24_promo.py` (Pillow slike + Blenderov montažni dio), s blokom `CONFIG`. **Jedna verzija od 408 sličica za sve mreže** (Kresimir 22. 12. 2026.; vrijedi umjesto dvije verzije iz dijela A). Zajedničku osnovu dovoljno je napraviti jednom, za prvu epizodu koja krene.
- **Izgled:** logo i boje iz `video-scena-reklama/aplikacija.md`, font Poppins.

## Otvoreno za Kresimira

- Cesta i znak na bijeloj čistoj sceni ili s nebom i zgradama.

## Odluke i primjedbe

- 22. 12. 2026. Kresimir: kontekst spremiti sada, video se u tom razgovoru ne radi.
- 22. 12. 2026. Kresimir: sitne ispravke napraviti prema stanju u bazi; novog lika bira Claude, uz našu trojku smiju ponekad doći još dva ili tri lika.
- 22. 12. 2026. Izrada v1: bus ne samo prođe nego dođe, stane na stajalištu, nitko ne uđe i ode (f 104-226), da se propuštena prilika jasno vidi. Pozadina kao u ostalim oglasima (tamni petrolej), uz cestu, pločnik i znak: novi FP056 i FP057; autobus je FP014.
- Natpisi: pitanje i pravilo, „Super rijetko!“ Muzej Van Gogha +87 km, kad bus ode „A bus? Otišao bez njih!“. Louvre nije prikazan (jedan rezultat je čitljiviji).

## Datoteke

3D: `kompleti/ep48_bus.py` -> `A_Doku/AB_Art/Video -2 krug/EP48_Bus_Stajaliste_clean.blend`. Natpisi: `kompleti/build_ep48.py`.

## Oglas na svim jezicima (22. 12. 2026.)

- **Tekst po jeziku:** `kompleti/build_ep48.py` (`TEKST`, 43 jezika). Kopija prije izmjena: `kompleti/Arhiva/build_ep48_2026-12-22_prije-svih-jezika.py`.
- **Slaganje:** `kompleti/slozi_ep48_svi.py` u `Video-MPEG-proba/E48-Oglas-48/` (`EP48-Oglas_<kod>_1080.mp4`); render `EP48-Bus_v1`. Pokreće Kresimir.
- **Odgovor:** raketu u bazi imaju samo Muzej Van Gogha i Deutsches Museum. Svugdje je Muzej Van Gogha, samo nizozemski ima Deutsches Museum.
- **Stanje:** prijevodi upisani i pregledani na sličicama; slaganje pokreće Kresimir, zatim pregled po jedne sličice iz svakog. Odgovori potvrđeni preko glavne sesije 22. 12. 2026.

| Jezik | Muzej |
|---|---|
| hr | Muzej Van Gogha |
| de | Van Gogh Museum |
| az | Van Qoq muzeyi |
| bg | Музей Ван Гог |
| bs | Muzej Van Gogha |
| ca | Museu Van Gogh |
| cs | Van Goghovo muzeum |
| da | Van Gogh-museet |
| de-CH | Van Gogh Museum |
| el | Μουσείο Βαν Γκογκ |
| en | Van Gogh Museum |
| es | Museo Van Gogh |
| es-AR | Museo Van Gogh |
| et | Van Goghi muuseum |
| fi | Van Goghin museo |
| fr | Musée Van Gogh |
| ga | Músaem Van Gogh |
| hu | Van Gogh Múzeum |
| hy | Վան Գոխի թանգարան |
| is | Van Gogh-safnið |
| it | Van Gogh Museum |
| ka | ვან გოგის მუზეუმი |
| la | Museum Van Gogh |
| lb | Van Gogh Museum |
| lt | Van Gogo muziejus |
| lv | Van Goga muzejs |
| mk | Музеј Ван Гог |
| mt | Mużew Van Gogh |
| nb | Van Gogh-museet |
| nl | Deutsches Museum |
| pl | Muzeum Van Gogha |
| pt-BR | Museu Van Gogh |
| pt-PT | Museu Van Gogh |
| ro | Muzeul Van Gogh |
| ru | Музей Ван Гога |
| sk | Van Goghovo múzeum |
| sl | Van Goghov muzej |
| sq | Muzeu Van Gogh |
| sr | Muzej Van Goga |
| sr-ME | Muzej Van Goga |
| sv | Van Gogh-museet |
| tr | Van Gogh Müzesi |
| uk | Музей Ван Гога |
