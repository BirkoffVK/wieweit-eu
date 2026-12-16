# Slike imenica za Lernen – Fooocus (15. 12. 2026)

Jedna slika po šifri riječi (`lern_woerter.kod`), zajednička za sve jezike. Ključ = šifra: `webp/<šifra>.webp`.

## Stanje
- Izvor: `izvor/lern_woerter_de_en.json` (baza, samo čitanje: njemački redak + engleski).
- **2.997 imenica** (der / die / das / samo množina) → **2.781 prompt = 2.781 slika**, u **87 paketa po 32** (`wildcards/lernen_001.txt` … `lernen_087.txt`).
- Sinonimi dijele sliku (Auto / Wagen, Aufzug / Fahrstuhl, duplikati iste riječi): 409 šifri dobiva kopiju iste slike.
- Isti engleski za različita značenja (head = Kopf / Leiter, cup = Tasse / Pokal …) razdvojen ručno (`MOTIV` u `pripremi.py`, popis u `kolizije.txt`);
  ženski oblici (Ärztin, Kollegin …) dobivaju „female …“.
- Redoslijed paketa: najprije konkretno po razini (A1 → B2), **od paketa 078 sumnja na apstraktno** (310 riječi na -ung, -heit, -keit, -schaft …;
  samo po nastavku – ima i konkretnih, npr. Zeitung, Wohnung). Apstraktne možeš preskočiti: bez slike igra ne pokazuje ništa.
- `popis.tsv`: paket, red, šifre, njemački, engleski, razina, sumnja na apstraktno, prompt – za pregled u Excelu.

## Postupak u Fooocusu (provjereno na instalaciji `C:\A_Flutter\lllyasviel-Fooocus-8da1d3f`, verzija 2.5.5)
1. Kopiraj `wildcards/lernen_*.txt` u `C:\A_Flutter\lllyasviel-Fooocus-8da1d3f\wildcards\`. **Fooocus popis wildcards čita pri pokretanju** –
   kopiraj prije pokretanja ili ga ponovno pokreni.
2. **Preset:** ne `realistic` (`run_realistic.bat` = fotografski model + LoRA „film photography“ – vuče prema fotografiji, protiv „flat illustration“).
   Za ilustracije `run.bat` (zadani model juggernautXL). Za crtani izgled može i `run_anime.bat` – isprobaj na prvom paketu i zadrži jedan za cijeli posao.
3. Postavke (iste za sve slike):
   - **Aspect Ratio 1024 × 1024** (kvadrat; skripta inače reže sredinu),
   - **Image Number 32** (najviše 32; više = `default_max_image_number` u `config.txt`),
   - **Styles:** isključi „Fooocus V2“ (dodaje nasumične riječi u prompt → neujednačen stil); za ujednačen izgled npr. „Flat 2d Art“ ili „Simple Vector Art“,
   - Negative prompt: `text, letters, words, watermark, logo, frame, border, multiple objects`,
   - Advanced › Developer Debug Mode › **„Read wildcards in order“** uključeno (u kodu: redak = broj slike u zadatku, `i % broj redaka`).
   - „Save Metadata to Images“ nije nužno – skripta prompt čita iz `outputs\<datum>\log.html`, koji Fooocus uvijek piše.
4. Prompt: samo `__lernen_001__` → Generate. Zatim `__lernen_002__` … do `__lernen_087__`.
   Svaki redak paketa je cijeli prompt (riječ + stil), pa se ništa drugo ne upisuje.
5. Slika koja ti se ne sviđa: generiraj je ponovno (isti prompt) – skripta uzima **najnoviju** sliku za isti prompt.
   Pojedinačno: u prompt upiši cijeli redak iz `popis.tsv` (stupac prompt), bez wildcards.

## Preimenovanje u šifre
Fooocus ne zna sam imenovati izlaznu datoteku (ime = `datum_vrijeme_broj.png`). Zato je svaki prompt jedinstven, a skripta iz `log.html`
(ili metapodataka slike) pročita prompt i nađe šifru. Pokreće se Fooocusovim Pythonom (ima Pillow):

```
C:\A_Flutter\lllyasviel-Fooocus-8da1d3f\venv\Scripts\python.exe preimenuj.py C:\A_Flutter\lllyasviel-Fooocus-8da1d3f\outputs
```
(u mapi `B_App\_tmp\_imenice`)
- izlaz: `webp/<šifra>.webp`, 512 × 512, kvaliteta 80 (≈ 25–50 KB po slici),
- sinonimi: ista slika upisuje se pod svaku šifru,
- `izvjestaj.txt`: koliko je nađeno, koje slike nisu iz paketa, koje šifre još nemaju sliku,
- postojeća webp se ne dira; `--ponovo` prepisuje sve.
- Testirano 15. 12. na lažnom `log.html` u obliku Fooocusa 2.5.5 (3 slike, uključivo prompt s apostrofom) – radi.

Može se pokretati nakon svakog paketa ili na kraju.

## Nije ovdje (kad se tema otvori)
Upload u Supabase Storage (bucket `lernen`), tablica `lern_bilder` (šifra, datoteka, izvor, odobrenje), pregled u adminu i prikaz u Lernenu –
po uzoru na slike kolodvora (bucket `bahnhof`, Inhalte › Netz).

## Ponovno slaganje promptova
`py -X utf8 pripremi.py` (nakon novog izvoza u `izvor/` ili izmjene `PREDLOZAK` / `MOTIV`). Promijenjeni prompt = nova slika
(stari se više ne prepoznaju).
