# Sadržaj iz aplikacije

**Supabase je jedini izvor istine** (`A_Doku/AA_Strategija/wie-weit-izvor-istine.md`). U video ne ide izmišljeno pitanje, odgovor, vozilo ni ime karte.
Iznimka su privremeni tekstovi koje Kresimir odobri; u skripti ih označi kao privremene.

## Što gdje živi

| Treba za video | Izvor |
|---|---|
| Pitanja i odgovori Vožnje, rijetkost | `katalog_fragen`, `katalog_antworten` + `_text` |
| Duel | `duell_fragen`, `duell_optionen`, `duell_texte` |
| Učenje (riječi, rečenice) | `lern_begriffe`, `lern_woerter`, `lern_saetze` |
| Karte, obrisi, kolodvori, rute | `karte`, `obrisi_zemalja`, `netz_orte`, `netz_texte`, `rute` |
| Vozila, kilometri, pragovi rijetkosti | `regeln` |
| Natpisi sučelja na jeziku igrača | `ui_texte` |

Čitanje iz baze: iz mape `B_App/web`, `npx supabase db query --remote --read-only -f <datoteka.sql> --output-format json`. **Samo SELECT.** Promjena sadržaja nije posao videa.
Stupce prvo pogledaj u bazi ili u `B_App/CLAUDE.md`, ne pogađaj ih. Iz baze nikad ne uzimaj podatke igrača.

## Gotov materijal

| Što | Gdje |
|---|---|
| Snimke pitanja iz igre (8 kom., njemački, DACH) | `A_Doku/AB_Art/Video-Karte/odgovori/pitanje_1..8.mp4`, popis `pitanja.json` |
| Nova snimka igre (gost na test.wieweit.com) | `kompleti/snimi_kviz.mjs`, rezanje `kompleti/rezi_snimku.py` |
| Slika ili video na ekranu mobitela, tableta, laptopa, TV-a | `blender/oglas/ekrani/`, upute u `UPUTA.md` |
| Karta DACH (finalna) i odobreni film s kartom | `finalni/karte/FK01_*`, `Video-Karte/EP24_Karta_Pod.blend` (ne mijenjati) |
| Oglas: 3D dio i natpisi | `kompleti/ep24_promo.py`, `kompleti/compose_ep24_promo.py` |

`snimi_kviz.mjs` igra vožnju kao gost: pokreni ga samo na testnoj domeni i samo kad snimka treba. Popis odgovora u njemu vrijedi za jedan dan i jednu kartu.

## Oglas s natpisima

1. 3D se renderira **bez ikakvog teksta**. Tekst se dodaje poslije, pa ista slika služi za sve jezike.
2. Tekst, vremena i boje mijenjaju se samo u bloku `CONFIG` u `compose_ep24_promo.py`; 3D se ne renderira ponovno.
3. Jedno kratko pitanje, tri odgovora od čestog prema rijetkom, svaki sa svojim vozilom, na kraju poziv i `wieweit.com`.
4. Glavna misao igre: **što je odgovor rjeđi, to dalje stigneš.** Vozilo uz odgovor mora to pokazati (npr. bus, auto, raketa).
5. Svi tekstovi na jednom jeziku, jeziku ciljne skupine. Prijevod po `wie-weit-metoda-prijevod-sadrzaja.md`, nikad napamet.
6. Cijene i pretplata ne idu u geg (vodič, poglavlje 1).

## Vizualni identitet

- Logo: `B_App/web/public/wieweit-logo.svg`. Font: Poppins (`B_App/web/public/fonts/`).
- Boje (`B_App/web/app/globals.css`): petrolej `#1C6E8C`, žuta `#F4B41E`, zelena `#2E9E5B`, crvena `#D64545`, podloga `#F5F6F3`, tekst `#14191B`.
- Oznake rijetkosti: siva česti, zelena rijetki, žuta s crnim tekstom najrjeđi odgovor.
- Svaki oglas ima logo i ove boje. Bez tuđih marki, naziva i logotipa (vlak nije „ICE“).

**Vozilo uz odgovor uvijek izračunaj iz baze** (22. 12. 2026.): udio `pv_monat` odgovora u pitanju → rijetkost → vozilo. Ni najčešći odgovori na početku dana nisu bicikl ni pješke, nego obično bus, auto ili vlak (Berlin = bus, Pariz = vlak). Raketa = odgovor s oznakom `jackpot`.

**Pitanja u videu smiješ sam napisati** (Kresimir 22. 12. 2026.); ne moraju postojati u bazi. Pitanje kratko i razumljivo odmah, odgovori točni, a vozilo, oznaka i kilometri u skladu s pravilima igre.

**Natpisi za oglase (od EP46):** zajednički alat `kompleti/oglas_natpisi.py`, a epizoda ima samo `build_epNN.py` s blokom `CONFIG` (uzor `build_ep46.py`). Vremena su sličice 3D videa.
Prije rendera pogledaj natpise preko sličica: `python build_epNN.py --pregled <mapa sličica>`. Poslije rendera ista naredba bez parametara složi `EPNN-Oglas_<jezik>.mp4`.
**Jedna verzija od 17 s za sve mreže** (Kresimir 22. 12. 2026.: razlika između TikTok i Facebook verzije nije se vidjela). Dvije samo kad se stvarno razlikuju, npr. drugo pitanje ili kraj.
Sličice vozila uzimaju se iz `blender/render/fahrzeuge/` (iste kao u aplikaciji), ne emoji. Nazivi vozila na jeziku igrača: `ui_texte`, ključ `fahrzeug.<id>`, stupac `wert`.
Drugi jezik istog oglasa: novi blok u `TEKST` i `--jezik <xx>`, isti render. Tekst je izravan prijevod postojećeg, a nazivi vozila i rečenica o rijetkosti dolaze iz `ui_texte` (`fahrzeug.<id>`, `worker.heute_text`).

**Oglas na svim jezicima** (EP46, 22. 12. 2026.; uzor `TEKST` u `build_ep46.py`):
- Pismo je isto kao u aplikaciji (`B_App/web/app/globals.css`): Poppins, a znak koji Poppins nema (ćirilica, grčki, armenski, gruzijski, malteški „ħ“) uzima se iz Segoe UI, znak po znak. `oglas_natpisi.py` to radi sam; ništa se ne podešava po jeziku.
- Naslov poziva do oko 28 znakova, inače se slova smanje; pitanje mora stati u jedan red. Dulja rečenica o rijetkosti sama se lomi iza zareza.
- **Što smije biti „besplatno“ (Kresimir 22. 12. 2026.):** samo ono što jest: dnevne vožnje, nekoliko karata za duel i prve lekcije u Učenju. Uz plaćeno (Family, više računa, cijelo Učenje) piše „Probaj besplatno“, nikad „Igraj besplatno“. Pretplatu i cijenu u oglasu ne spominjemo.
- Rijedak odgovor provjeri po zemlji: što je kod nas raketa, drugdje je svakodnevica (mate u Argentini i Brazilu → salep).
- Puna veličina: render na 100 %, pa `--oznaka 1080 --iste-slicice` (3D sličice rastavljaju se samo jednom za sve jezike). Novi render alat sam prepozna.

**Metoda: oglas na svim jezicima** (dogovoreno s Kresimirom 22. 12. 2026.; vrijedi za svaki sljedeći oglas):
1. hr i de verzija gotove i odobrene (mali render 50 % je dovoljan).
2. Kresimir jednom renderira istu scenu na 100 % (1080 × 1920). Jedan render vrijedi za sve jezike; reci mu to jednom rečenicom i zašto. Prije toga pogledaj je li postojeći render već 1080 × 1920; ako jest, novi ne treba.
3. Dok se renderira: prijevodi u `TEKST` u `build_epNN.py`, jedan Sonnet agent provjeri sve jezike odjednom, pregledne slike (jezik po retku, 4 trenutka), jedan krug ispravaka.
4. Skripta `slozi_epNN_svi.py`: kopija `slozi_ep46_svi.py`, promijeni uvoz `build_epNN`, broj epizode, `VIDEO` i `CILJ`. Prije predaje isprobaj je na jednom jeziku.
5. **Slaganje pokreće Kresimir** u PowerShellu, ne Claude u pozadini. Daj mu jednu naredbu s punim putanjama (radi iz bilo koje mape). Oko 16 s po jeziku, 43 jezika oko 11 minuta. Skripta preskače gotove i smije se prekinuti.
6. Kad javi da je gotovo: prebroji datoteke i pregledaj po jednu sličicu iz svakog videa.

**Broj jezika u oglasu:** izbrojiti jezike sučelja u bazi (`ui_texte`, bez varijanti; 39 na dan 22. 12. 2026.), ne prepisivati iz vodiča.
**Vlastiti raspored natpisa** (npr. dvije kartice s pitanjem na dva jezika): uzor `build_ep41.py`, koji zamijeni samo `pripremi`.
**Svaki oglas ima svoje pitanje i odgovore** (Kresimir 22. 12. 2026.); prije pisanja pogledati pitanja u ostalim `V-NN`, ništa se ne ponavlja. Redoslijed: hrvatska verzija, Kresimirov pregled, zatim prijevod i skripta za sve jezike u zasebnoj sesiji.
**Odgovor mora imati smisla u kulturi ciljanog jezika** (Kresimir 22. 12. 2026.): pitanje i ostali tekst se prevode, a odgovor se bira po zemlji (hr ajvar, nl hagelslag, fi salmiakki …). Uz hrvatsku verziju odmah pripremi tablicu odgovora po jeziku; uzor `Video-Sprint/PROMPT-EP41-svi-jezici.md`.
