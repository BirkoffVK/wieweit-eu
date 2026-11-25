# 29 — Sprint: Navigacija i struktura

> **Stanje:** ugrađen 24. 11. 2026 – Kresimir testira zajedno s ostalim sprintovima (testna lista u odj. 9). **Jedna nova migracija + deploy `fahrt`.** Nova verzija od 23. 11. 2026; **stari broj: 29, prvi dio (29a)**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Duel dobiva svoje mjesto u navigaciji, tipka „natrag“ radi kako igrač očekuje, Fahrgast se dijeli na „Mein Spiel“ i „Konto“,
igrač dobiva ime prije nego što ga drugi vide. **Pravila duela se ovdje ne mijenjaju** – to je Sprint 30.

**Opseg:** 9 nalaza (težina 4: 0 · 3: 2 · 2: 4 · 1: 3) · veličina: srednji.

Stari Sprint 29 (15 nalaza) razdvojen je na dva, kako je procjena i sama tražila: ovaj (navigacija, 9 nalaza) i Sprint 30 (Duell, 6 nalaza).
Razlog: preslagivanje zaslona i promjena pravila duela na poslužitelju različiti su rizici i ne trebaju ići zajedno.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **D1:** „Duell“ ide u donju navigaciju umjesto „Karte“; Karte u „Mein Spiel“ (Kresimir 23. 11.).

### Zahtjev Kresimira 24. 11. 2026 – redoslijed stranice Fahrgast (uz D4 / J2; „ne smijemo zaboraviti“)
- Stranica ide **po tome što igrač gleda najčešće**; prijava/odjava se radi jednom – ne smije biti na vrhu kao velik blok.
- „Anmelden“ ostaje gore, ali **kompaktno – po mogućnosti u jednom redu sa Spitznameom**.
- **„Zahlung & Rechnungen“ ide dolje.**
- Kresimir: „**nema nigdje prikaza Erfolge**“ – na početku sprinta provjeriti što točno ne vidi (odjeljak u Fahrgastu nedostaje /
  prazan / Erfolge se ne vide nigdje drugdje) i to riješiti u ovom sprintu.
- Prijedlog Claudea (24. 11., **nije odluka** – proći s Kresimirom prije izvedbe):
  1. glava u jednom redu: Spitzname · razina i Bahnpunkte · do 3 značke · desno mali znak „✓ angemeldet“ / „Anmelden“;
  2. Erfolge & Bahnpunkte; 3. Fahrtenbuch; 4. Bilanz; 5. Profil (Spitzname, Heimat, online-status);
  6. Konto na dnu (e-pošta i Abmelden, Abo sa „Zahlung & Rechnungen“, podaci preuzeti/obrisati); 7. Hilfe.
  Skokovi na vrhu: Erfolge · Fahrtenbuch · Bilanz · Profil · Konto.

### Odluke Kresimira 24. 11. 2026 (prije početka)
- **Erfolge:** „odjeljak nije na Fahrgastu“ → Erfolge su sada prvi odjeljak i nikad ne nestaju bez riječi.
- **Fahrgast:** **jedna stranica**, redoslijed: glava (ime · Anmelden/✓) → Erfolge & Bahnpunkte → Fahrtenbuch → Bilanz → (Karte) →
  Profil → Konto na dnu (prijava/odjava, Abo sa „Zahlung & Rechnungen“, podaci) → Hilfe.
- **NAV-01:** **vlastite ikone** (izvedba u Sprintu 31).
- **Zadano ime:** „**Gast-**“ + **zadnjih 6 znamenki** (npr. Gast-716593); u bazi može ostati više znamenki.

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| D1 | **3** | **Duel je skriven:** nalazi se u sredini stranice „Freunde“, ispod Freundesliga; u navigaciji ga nema (11). Za igrača bez prijatelja u igri to je jedini razlog da ostane nakon vožnje. (heuristika 6, Jakob) | Vlastito mjesto u navigaciji „⚔️ Duell“ (npr. umjesto „Karte“, koja ide u Fahrgast / Mehr) – odluka. |
| D2 | **3** | Prikazi (Heute, Freunde, Karte, Mehr, Fahrgast, Hilfe) ne ulaze u povijest preglednika. Tipka „natrag“ na mobitelu izlazi iz igre. (Jakob, heuristika 3) | Svaki prikaz dobije adresu (`?ansicht=…`) i unos u povijest. |
| D4 | 2 | Fahrgast ima 9 odjeljaka i 3159 px (prijava, Abo, Fahrtenbuch, Erfolge, Bilanz, ime, Heimat, podaci, pomoć). Skokovi na vrhu pomažu, ali to su dvije različite stvari. (Miller, Gestalt) | Podijeliti: **„Mein Spiel“** (Bilanz, Erfolge, Fahrtenbuch, Karte) i **„Konto“** (prijava, ime, Heimat, Abo, podaci). |
| J2 | 2 | Fahrgast kod prijavljenog počinje s „Konto“ i velikim gumbom „**Abmelden**“; Erfolge su na 1200 px, Bilanz na 1660 px; stranica 3363 px, 492 riječi. | Potvrđuje D4: „Mein Spiel“ (Bilanz, Erfolge, Fahrtenbuch) gore; „Konto“ (prijava, Abo, ime, Heimat, podaci) zasebno, Abmelden na dnu. |
| E4 | 1 | Ime gosta „Fahrgast-15716593“ je dugo i lomi se u dva reda. | Kraće zadano ime (npr. „Fahrgast 4711“) i poziv da upiše nadimak. |
| J8 | 1 | Prijavljeni igrač bez nadimka svugdje je „Fahrgast-95819178“ (liga, duel, tablica) – igra ga nigdje ne pozove da upiše ime. Uz E4. | Nakon prijave ili prvog ulaska u ligu jedno pitanje: „Wie sollen dich deine Freunde sehen?“ |
| L1 | 2 | Pozivnica glasi „**Fahrgast-95819178** lädt dich in die Freundesliga „UX-Test“ ein“ (31) – prijatelja poziva broj, ne osoba. Pojačava J8. | Prije prve pozivnice jedno pitanje „Wie sollen dich deine Freunde sehen?“; u pozivnici nadimak. |
| L2 | 2 | Novi član, čim uđe, iznad tablice čita „Ältere Tage und die ganze Liga-Geschichte gibt es mit dem Abo. Zum Abo“ (32). Prva rečenica u ligi je prodaja – i nije usklađena s F1 / F3. | Pokazati tek kad dodirne „Gestern“ ili stariji dan. |
| L7 | 1 | Izbornik lige: „✓ heute gefahren“ stoji uz Bundesligu i Regio West, ali ne uz Regio Nord, koja je danas vožena (Fahrtenbuch pokazuje N) – oznaka se čita iz preglednika, ne iz računa. (heuristika 1) | Oznaku uzeti s poslužitelja za prijavljenog igrača. |

## 4. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

- **Donja navigacija:** aktivno odredište vidljivo i označeno i za čitač zaslona; natpis ostaje uz ikonu; dodirna površina najmanje 44 px;
  poštovati `env(safe-area-inset-bottom)`; nijedan sadržaj ispod navigacije (vidi MOB-02 u Sprintu 26).
- **Tipka „natrag“ (uz D2):** prvo vraća prethodni prikaz unutar igre; osvježavanje stranice zadržava prikaz; vožnja u tijeku se pri tome ne gubi.
- **NAV-01 (novo, T 2):** emoji u navigaciji izgledaju različito na Androidu, iPhoneu i računalu → vlastiti skup ikona s natpisom.
  Izvedba je u Sprintu 31, ali **odluku treba donijeti prije ovog sprinta**, da se navigacija ne radi dvaput.

## 5. Kriteriji prihvaćanja (prijedlog; testira Kresimir)
- „Duell“ je dostupan jednim dodirom sa svakog glavnog prikaza na mobitelu.
- Tipka „natrag“ u 10 nizova navigacije vraća prethodni prikaz i ne izlazi iz igre (npr. Heute → Duell → Freunde → natrag → natrag); isto nakon osvježavanja.
- Vožnja u tijeku preživi „natrag“ i osvježavanje.
- Bez vodoravnog skrolanja na 320–414 px.
- Pozivnica u Freundesligu nosi nadimak, ne „Fahrgast-12345678“.

## 6. Otvoreno za Kresimira
1. Gdje se otvaraju „Mein Spiel“ i „Konto“ (danas 👤 u zaglavlju otvara Fahrgast) – prijedlog pri početku sprinta.
2. NAV-01: emoji ostaju ili vlastite ikone.

## 7. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.

## 8. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije prije izmjena: `B_App/web/_tmp/sprint29-vorher-2026-11-24/` (`.txt`). `tsc` prolazi (web, worker); migracija provjerena lokalno.

**Nova migracija:** `20261124140000_sprint29_gast_name.sql` – `anzeige_name` = Spitzname ili „Gast-“ + zadnjih 6 znamenki;
`neue_fahrgast_nr` daje brojeve s jedinstvenih zadnjih 6 znamenki; Spitzname ne smije počinjati s „Gast-123…“.
**Edge Function:** `supabase/functions/_shared/fahrgast.ts` (ista zabrana za Spitzname) → deploy `fahrt`.

- **D1** (`Navi.tsx`, `Spiel.tsx`, `Ligen.tsx`): navigacija Heute · Freunde · **⚔️ Duell** · Reisen · Mehr; crvena brojka „du bist dran“
  na Duellu; Duell je vlastiti prikaz (`?ansicht=duell`), Freunde bez dijela s duelima; poveznica `?duell=KOD` otvara Duell;
  Tagesbilanz „⚔️ Duell“ vodi tamo; Worker-navigacija isto (Karte → Duell). Karte: gumb „🗺️ Deine Karte“ u Fahrgastu.
- **D2**: svaki prikaz ima adresu `?ansicht=…` i unos u povijesti; tipka „natrag“ vraća prethodni prikaz; igra dana ostaje
  montirana (vožnja se ne gubi).
- **D4 / J2** (`Fahrgast.tsx`): novi redoslijed (gore); glava u jednom redu (ime · „Anmelden“ ili „✓ angemeldet“); skokovi
  Erfolge · Fahrtenbuch · Bilanz · Profil · Konto; Konto (prijava/Abmelden), Abo i podaci na dnu.
- **Erfolge** (`Erfolge.tsx`): umjesto praznog mjesta „Erfolge sind noch nicht eingerichtet.“ / „Noch keine Erfolge – fahr deine
  erste Fahrt.“
- **E4**: zadano ime „Gast-123456“ (`lib/server.ts` `zadanoIme`, migracija).
- **J8 / L1**: prije prve pozivnice u Freundesligu, bez nadimka: „Wie sollen dich deine Freunde sehen?“ (Weiter / Später);
  ulazak u ligu pozivnicom već traži nadimak; ako dijeljenje nakon spremanja ne uspije, pozivnica se kopira.
- **L2**: već riješeno u Sprintu 25 (bez rečenice o Abou u ligi).
- **L7** (`LigaWahl.tsx`): „✓ heute gefahren“ i sa servera (vožnje računa danas), ne samo iz preglednika.

## 9. Testna lista za Kresimira
1. **SQL** `20261124140000_sprint29_gast_name.sql`; **deploy** `fahrt` (zbog `_shared/fahrgast.ts`).
2. Navigacija na mobitelu: Heute · Freunde · Duell · Reisen · Mehr; Duell s crvenom brojkom kad si na potezu.
3. Tipka „natrag“: Heute → Duell → Freunde → Mehr → natrag ×3 vraća redom; nakon osvježavanja prikaz ostaje; vožnja u tijeku
   ostaje kad odeš u Mehr i vratiš se.
4. Fahrgast: glava „Gast-xxxxxx · Anmelden“ (ili ime · ✓ angemeldet); Erfolge prvi; Konto, Abo i podaci na dnu; „Deine Karte“.
5. Bez nadimka: ime svugdje „Gast-123456“; Spitzname „Gast-123456“ odbijen.
6. Freundesliga → „Freunde einladen“ bez nadimka → pitanje → Weiter (ime spremljeno, pozivnica dijeli/kopira) ili Später.
7. Izbornik liga: ✓ kod lige vožene na drugom uređaju (prijavljen).
