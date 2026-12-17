# Sprint 87-01 – Interrail razrađen: Vožnja na tri razine (zajedničko - Interrail - lokalno) (KONCEPT)

Složeno 12. 12. 2026 (razgovor s Kresimirom). Status: **koncept – bez koda i bez SQL-a; prvo razgovor.**
Razrada Sprinta 87 na cijelu kartu i postojeće stanje pitanja (Kresimir: „u osnovi je to jedna te ista stvar“).
Kasnije: Claude Code čita ovaj dokument (uz `87_Koncept_Interrail.md`) i implementira po podsprintovima (87-02 …) nakon dogovora otvorenih pitanja.
Veza: `87_Koncept_Interrail.md` (prva ideja; linije odbačene 12. 12. – Sprint 87 = ovaj dokument + 87-01a), `Sprint-84` (izbor zemlje), `Sprint-86` (izgled po zemlji).

## Ideja (Kresimir 12. 12.)

- Svaki igrač svaki dan može odigrati **tri Vožnje različitog dosega**:
  1. **Zajedničko** – ista pitanja 1:1 na svim kartama i svim jezicima (kao Švicarska, samo preko svih zemalja).
  2. **Interrail** (razina 2) – zemljopisna igra regije: skupina država u Europi, dio velike zemlje u Americi / Australiji.
     Pitanja većinom zemljopis + zajedničke osobine regije, provučena kroz naše kategorije. **Svaka regija ima vlastita, potpuno različita pitanja.**
  3. **Lokalno** (razina 3) – **nacionalna razina**: vlastita pitanja za svaku državu, bez obzira koliko je velika (HR, AT … i jednako SAD, Kanada, Brazil, Australija kao cjelina).
     Odluka Kresimira 12. 12.: **ispod regije se ne dijeli** – velike zemlje imaju razinu 2 = regije (zemljopis), razinu 3 = cijela zemlja (nacionalna pitanja: povijest, sport, poznate osobe, nacionalni parkovi …).
- Prijedlog tempa: **6 pitanja po Vožnji × 3 Vožnje = 18 pitanja dnevno.**
- Cilj: zadržati korisnike, pokazati širinu sadržaja i vizualno bogate ljuske po zemlji (Sprint 86).
- **Duel i Skretnica ostaju jezično podijeljeni** (ed_02 se ne mijenja, novi jezici nastaju kao i do sada) – pakirati ih zajedno ne bi bilo fer.
  Iznimka: **unutar jedne zemlje s više jezika duel je 1:1** – Švicarska (chd / chf / chi) danas, zatim **Kanada** (cae / caf), kasnije **Belgija**.
- ~~en + es uz svaku grupu pitanja~~ – odustano (R9): pitanja su ista na svim jezicima, a **svaka Interrail igra ima svoje jezike** (87-01a); engleski možda kasnije svugdje.

## Utvrđeno 12. 12. (baza, samo čitanje)

### Vožnja (Katalog ed_02) – već je zajednički sadržaj

- Šifra pitanja (`katalog_fragen.code`, npr. `07.01.01`) i šifra odgovora (`07.01.01_005`) **iste su u svim skupinama**;
  skupina i izdanje su zasebni stupci (`zielgruppe`, `edition`); samo `kat_id` nosi prefiks (`kat_dede_e02_07_01_01`).
- 197 šifri pitanja; **156 u svih 12 skupina**, od toga **152 pravi 1:1** (isti tekst; en-US / en-CA razlike samo pravopis – soccer, gas, movies).
- 4 zajednička pitanja spominju „svoju“ zemlju – za zajedničko izdanje prepisati neutralno:
  `02.02.10` (znamenitost zemlje), `05.06.08` (hotelski lanac u zemlji ili Europi), `18.03.03` (stadion izvan zemlje), `03.03.10` (samo primjeri oznaka).
- 41 pitanje nije u svim skupinama – sve zemljopisna (Dalmacija, Tirol, Vojvodina, Škotska, kantoni, rijeke / jezera / planine zemlje) → razina 2 ili 3.
- Odgovori u 156 zajedničkih pitanja: 13.414 različitih, **10.577 (79 %) u svih 12 skupina**; ostalo su lokalne dopune pojedinih skupina.
- **Učestalost (pv)** je prepisana iz njemačkog (pravilo): za zajedničke odgovore 100 % ista u svim skupinama, fr-FR / it-IT 99 % (88 / 89 odstupa – provjeriti).
- Razlike među jezicima su upravo one koje su navedene u popisima izmjena pri svakom prijevodu – sve ostalo je ostalo 1:1.

### Duel ed_02 – tri zasebna kompleta (ostaje tako)

- de-DE → de-AT, de-CH (+ chf / chi 1:1), fr-FR, it-IT; en-GB → en-US / AU / CA; hr-HR → sr-RS, bs-BA.
- Haiku uzorak 300 pojmova (de / en / hr): šifra = isti točan odgovor 99 %; pitanje isto ~70 %; pravi 1:1 (pitanje + odgovor + sva 3 distraktora) **2 %**.

### Polja u bazi

- `katalog_fragen.geltung` (admin „K1“): `welt`, `kontinent:EU`, `region:DACH`, `land:HR`, `laender:GB` … – opisuje **gdje leže odgovori**;
  igra ga ne čita (samo admin: Editor, čarobnjak Novi izvor).
- `katalog_fragen_text.grenzen`: kratka uputa **ispod pitanja** za igrača (Partie.tsx), po jeziku; **ne utječe na bodovanje** (priznaje se samo popis odgovora s aliasima); 49 tekstova, uglavnom en.
- Odgovori nemaju polje dosega (`katalog_antworten`: status, aktiv, jackpot, `neu`).
- Vožnja danas: `fragen_pro_tag` = 8 (pravila igre), pitanja se vrte otprilike svakih 20 dana.

## Novo polje „u kojoj igri se pitanje pojavljuje“ (odlučeno R5)

- Na pitanju (`katalog_fragen`), uređivo u adminu. Vrijednosti:
  - `zajednicko` – obvezno identičan prijevod na svim jezicima (danas 152)
  - `interrail:<regija>` – npr. `interrail:DACH`, `interrail:EXYU`, `interrail:US-NE`
  - `lokalno:<podrucje>` – npr. `lokalno:HR`, `lokalno:AT`, `lokalno:US`, `lokalno:BR` (uvijek cijela država)
- Odluka Kresimira 12. 12.: **pitanja razine 2 i 3 su potpuno različita po regiji / zemlji** (jedno pitanje = jedna razina, jedno područje).
- **Regije kao popis u bazi** (regija → države ili dijelovi države), uređivo u adminu – ne slobodan tekst u svakom pitanju.
- Pravilo prijevoda: zajedničko = identično na svim jezicima; Interrail = identično na svim jezicima regije (kao CH).

## Razina 2 – Interrail regije (dogovoreno 12. 12.)

Potpun popis s dijelovima karte (ISO šifre), jezicima i odlukama O1–O9: **`87-01a_Interrail_popis_regija.md`**.

- **27 Interrail regija**: Europa 12 (DACH, Benelux, Britanski otoci, Francuska, Iberija, Apenini, Sjever i Baltik, V4, Ex-YU, Jugoistok, Istok i Kavkaz, Turska), SAD 6, Kanada 3, Brazil 4, Australija 2.
- Jezikom potpuno spremno 15 (DACH, Brit, FR, Apenini, 6 × US, 3 × CA, 2 × AU).
- Za start regije u kojima već imamo sadržaj: DACH, Ex-YU, Britanski otoci, Francuska, Apenini (+ SAD / Kanada kad budu spremni).

## Potrošnja pitanja

| Razina | Potrošnja | Ciklus 30 dana | Ciklus 90 dana |
|---|---|---|---|
| Zajedničko | 6 / dan | 180 (imamo 152) | 540 |
| Interrail, po regiji | 6 / dan | 180 po regiji | 540 |
| Lokalno, po državi (nacionalno) | 6 / dan | 180 po državi | 540 |

Primjer: 27 regija × 180 ≈ **4.900** Interrail pitanja za ciklus od 30 dana. Skupo nije pitanje nego lista odgovora (~80 po pitanju, aliasi, učestalost).
Što smanjuje posao:
1. **Razmak ponavljanja po razini** (pitanje Vožnje se igra drukčije svaki put; već danas se vrte ~20 dana).
2. **Predlošci iz podataka koje imamo**: okruzi / pokrajine iz obrisa i zavičaja (RS 25 okruga, BA 18 područja, HR županije, AT savezne zemlje, US savezne države), rijeke, planine, jezera, otoci, gradovi.
3. **Kategorije**: Interrail = zemljopis + zajedničke osobine regije provučene kroz naše 24 grupe.

## Odluke R1–R9 (Kresimir 12. 12. 2026)

| # | Pitanje | Odluka |
|---|---|---|
| R1 | Razmak ponavljanja po razini | **nije bitno sada** – globalni parametar igre; admin treba pokazivati koliko je dana složeno |
| R2 | Popis i granice regija | **odlučeno** – 87-01a, O1–O9 (27 Interrail regija) |
| R3 | Učestalost (pv) za Interrail / nacionalna pitanja | **jedan izvor, zatim kopiranje**: učestalost se kasnije skine jednom (za engleski) i kod prijevoda kopira na sve jezike – kao danas iz njemačkog |
| R4 | Lokalne dopune odgovora u zajedničkim pitanjima | **kasnije** – rješava se pri kreiranju pitanja |
| R5 | Polje razine | **novo polje** (`geltung` ostaje opis sadržaja); svaka Interrail regija = **vlastita IR igra i karta** (27 po 87-01a) |
| R6 | Linije iz 87 (Orient Express …) | **obrisano** – Sprint 87 je ova razrada; linije ne trebaju |
| R7 | Karte | **zasebne karte za svaku IR igru** – treba ih još napraviti u adminu (čarobnjak karte) |
| R8 | Pitanja po Vožnji | **6** na svim razinama (za sada) – 18 dnevno |
| R9 | en + es uz svaku grupu | **odustano** – ista pitanja na svim jezicima; jezike određuje IR igra (87-01a); engleski svugdje možda kasnije |

## Sljedeći korak

Plan implementacije: **`87_Plan_podsprintova.md`** (87-02 … 87-12, pilot IR-DACH).

## Podloge

- Pregled preklapanja: `B_App/_tmp/zajednicka_pitanja/README.md` (+ `voznja_po_pitanju.tsv`, `duel_po_pitanju.tsv`).
