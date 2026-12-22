# Prompt: oglas EP46 na svim jezicima sučelja

Radi u `C:\B_U_26\wieweit-eu`, u postojećoj mapi (ne u worktreeu: potrebne skripte još nisu u gitu). Kresimir je plan odobrio 22. 12. 2026.; ne traži ponovno potvrdu za ono što ovdje piše.

## Cilj

Oglas EP46 („Mozak prije i poslije prve kave“, 17 s) postoji na hrvatskom i njemačkom. Treba **41 novi video**: isti 3D video i isti sadržaj, samo preveden tekst. Zatim i hr i de još jednom u punoj veličini.
Ukupno 43 datoteke 1080×1920 u `A_Doku/AB_Art/Video-MPEG-proba/E46-Oglas-46/`, s imenima `EP46-Oglas_<kod>_1080.mp4`.

## Prvo pročitaj

1. `A_Doku/AB_Art/Video-Sprint/V-46-Prije-i-poslije-kave.md` (stanje i odluke)
2. `A_Doku/AB_Art/blender/oglas/kompleti/build_ep46.py` (tekstovi u `TEKST`, sličice u `config`)
3. `A_Doku/AB_Art/blender/oglas/kompleti/oglas_natpisi.py` (zajednički alat za natpise i spajanje)
4. `.claude/skills/video-scena-reklama/aplikacija.md`, dio o natpisima i izgledu

## Jezici

Kod = jezični dio (`fr`, `it` …); gdje postoje dvije zemlje, puni kod (`pt-BR`, `pt-PT`, `es-AR`, `de-CH`, `sr-ME`).

- **37 potpunih:** az-AZ, bg-BG, ca-ES, cs-CZ, da-DK, el-GR, en-GB, es-ES, et-EE, fi-FI, fr-FR, ga-IE, hu-HU, hy-AM, is-IS, it-IT, ka-GE, la-VA, lb-LU, lt-LT, lv-LV, mk-MK, mt-MT, nb-NO, nl-NL, pl-PL, pt-BR, pt-PT, ro-RO, ru-RU, sk-SK, sl-SI, sq-AL, sr-RS, sv-SE, tr-TR, uk-UA
- **4 varijante s vlastitim videom:** bs-BA i sr-ME (kafa, ne kava), de-CH (ss umjesto ß: Heissgetränk, zu Fuss), es-AR (voseo)
- **Bez vlastitog videa:** en-US, en-CA, fr-CA, es-MX (vrijedi osnovni jezik)

## Sadržaj (isti u svakom jeziku)

| Ključ u `TEKST` | hr | de |
|---|---|---|
| pitanje | Nabroji topli napitak. | Nenne ein Heißgetränk. |
| prije / poslije | Prije kave / Poslije kave | Vor dem Kaffee / Nach dem Kaffee |
| kava | Kava | Kaffee |
| pjesice / raketa | pješice / raketa | zu Fuß / Rakete |
| traka | Što rjeđi odgovor, to dalje stigneš. | Je seltener die Antwort, desto weiter kommst du. |
| rijetko | Mate čaj | Mate-Tee |
| naslov | Jutarnji trening za mozak | Morgentraining fürs Gehirn |
| podnaslov | 3 besplatne vožnje svaki dan | Jeden Tag 3 Fahrten kostenlos |

- **Iznimka:** u `es-AR` i `pt-BR` mate piju gotovo svi, pa ne može biti raketa. Ondje je `rijetko` = salep, u uobičajenom pisanju tog jezika.
- `+7 km`, `+87 km`, „Wie weit?“ i `wieweit.com` ostaju isti na svim jezicima.
- Prijevod je izravan i prirodan, igraču se obraća na „ti“ kao aplikacija. Kratko: pitanje i naslov moraju stati u jedan red.

### Izrazi iz aplikacije

Uzmi ih iz baze, ne izmišljaj: tablica `ui_texte`, stupci `schluessel`, `sprache`, `wert` (jsonb, pa `wert::text`).

- `fahrzeug.zu_fuss`, `fahrzeug.rakete`: nazivi vozila (veliko ili malo početno slovo prilagodi jeziku, u hr je „raketa“)
- `worker.heute_text`: rečenica o rijetkosti. Uzmi samo taj dio, bez uvoda („Kreni –“) i bez rečenice o cilju
- `vodic.k1`: kako se u tom jeziku kaže „vožnje“ i „svaki dan“; `einladung.kostenlos`: „besplatno“

Čitanje, iz mape `B_App/web`: `npx supabase db query --remote --read-only -f <datoteka.sql> --output-format json`. **Samo SELECT.** Nikad podaci igrača.
bs-BA, sr-ME, de-CH i es-AR imaju samo dio ključeva; ostalo izvedi iz hr/sr-RS, de-DE i es-ES.

## Koraci

1. **Scena za punu veličinu.** U pozadinskom Blenderu otvori `A_Doku/AB_Art/Video -2 krug/EP46_Kuhinja_Kava_clean.blend` i spremi kopiju `EP46_Kuhinja_Kava_1080_clean.blend` u istu mapu (veze na modele su relativne). Izvornik ne mijenjaj.
   U kopiji: postavke kao u `mp4_proba.py`, ali `resolution_percentage = 100`, `constant_rate_factor = "HIGH"` i `filepath = "//..\\Video-MPEG-proba\\EP46-Kuhinja_1080_"`.
   Zatim javi Kresimiru putanju: **render pokreće Kresimir** (Render Animation), ne ti.
2. **Prijevodi.** Napiši sva 41 bloka u `TEKST`. Zatim jedan Sonnet agent provjeri sve jezike odjednom: pravopis, padeže, prirodnost, obraćanje na „ti“, je li mate ondje stvarno rijedak napitak.
   Prihvati što je točno. Nesigurna mjesta navedi Kresimiru u završnoj poruci.
3. **Pismo.** Poppins (`B_App/web/public/fonts`) ima samo latinicu. Za bg, mk, ru, uk, el, hy, ka koristi Segoe UI za **sav prevedeni tekst** (`C:/Windows/Fonts/segoeui.ttf`, `seguisb.ttf`, `segoeuib.ttf`); isto za az ako Poppins nema „ə“.
   Naziv „Wie weit?“ i `wieweit.com` ostaju u Poppinsu. Prije slaganja provjeri da nijedan znak nema prazan kvadratić (usporedi s fontom, ne samo pogledom).
   Promjene u `oglas_natpisi.py` neka budu dodaci (npr. font po jeziku u CONFIG-u i `--oznaka 1080` u imenu datoteke): isti alat koristi i druga sesija za sljedeći oglas, pa hr i de moraju izgledati isto kao sada.
4. **Pregled bez videa.** `python build_ep46.py --jezik <xx> --pregled <mapa>`; sličice su u `A_Doku/AB_Art/Video -2 krug/_rad/slicice/EP46_2026-12-22_111930` i `…_111820` (pet do sedam njih kopiraj u svoju radnu mapu).
   Složi pregledne slike s više jezika odjednom i pogledaj svaki jezik jednom: tekst stane, ništa nije sitno ni odrezano, kartice se ne dodiruju. Jedan krug ispravaka.
5. **Slaganje** kad Kresimir javi da je render gotov: `EP46-Kuhinja_1080_0001-0408.mp4` predaj s `--video`, a cilj s `--izlaz`. 3D sličice rastavi samo jednom, za sve jezike.
   Jezike slaži jedan za drugim (skripta već koristi više jezgri). Duge naredbe pusti u pozadini, u nekoliko dijelova.
6. **Završni pogled:** jedna pregledna slika, po jedna sličica (slavlje s raketom) iz svakog videa. Prebroji datoteke: 43.
7. **Zapis:** stanje i popis jezika u `V-46-Prije-i-poslije-kave.md`; ako nešto vrijedi za svaki sljedeći oglas (font, dugačak tekst), kratko u `aplikacija.md`.

Dok render nije gotov, napravi korake 1-4 i stani s jasnom porukom što čekaš.

## Pravila

- S Kresimirom na hrvatskom, kratko i jednostavno. Najviše jedno pitanje, na kraju poruke.
- Ništa ne commitaj i ne pushaj. Ništa ne briši: staro ide u `Arhiva/` pored. Prije većeg zahvata u skriptu spremi kopiju u `kompleti/Arhiva/`.
- Postojeće `EP46-Oglas_hr.mp4` i `EP46-Oglas_de.mp4` u Kresimirovoj mapi ne diraj i ne prepisuj.
- Kresimirov otvoreni Blender ne diraj (ni preko MCP-a). Radi samo s pozadinskim: `"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b`.
- Python: `/c/Users/novar/AppData/Local/Python/bin/python.exe`. Bez prettiera. Crtica „-“, ne „·“.
- Bez dodatnih mjerenja i testova osim onih gore. Druge epizode, modele i animacije ne diraj; na njima radi druga sesija.
- Jedna verzija od 17 s za sve mreže, bez posebne verzije za Facebook.

## Gotovo je kad

U `E46-Oglas-46/` postoje 43 videa `EP46-Oglas_<kod>_1080.mp4`, svi pregledani na sličici, a Kresimir ima kratku poruku s putanjom i popisom nesigurnih prijevoda.
