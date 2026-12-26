# Sprint 105 – igra radi ono što piše u pravnim dokumentima

Nalog za Claude Code u VS Codeu (Kresimir, 24. 12. 2026). Komunikacija na hrvatskom.

## Cilj
Igra „Wie weit?“ sprema se za javno otvaranje. Pravni tekstovi su napisani, ali igra još ne radi sve što u njima piše. Treba ugraditi
stranice i napraviti sve što nedostaje. Na kraju svaka tvrdnja iz tekstova mora biti točna u igri.

## Pročitaj prije rada
1. `CLAUDE.md`, `B_App/CLAUDE.md` i dijelove `B_App/pravila/` za sučelje, igrače, bazu i poslovno
2. `A_Doku/AA_Strategija/Pravne-stranice/00_PROCITAJ_HR.md` i svih pet stranica u `en/` (engleska je službena; `de/` i `hr/` su prijevodi)
3. `A_Doku/AA_Strategija/wie-weit-izvor-istine.md`
4. `A_Doku/AC_Sprint/Done/45-02c2_Blokada_Brisanje_Pravila.md` (blokade) i odjeljke o napretku (P3e) u
   `A_Doku/AC_Sprint/Done/52_Sprint_Mod_Ucenja_Jezika.md`

## Granice
- **Ništa ne objavljivati** (`npm run deploy`, `wrangler deploy`, `supabase functions deploy`) i **ništa ne pushati**. To pokreće Kresimir.
- SQL napisati u `B_App/supabase/migrations/`, a na bazi izvesti tek nakon Kresimirova odobrenja za tu datoteku. Čitanje je slobodno (`--read-only`).
  Oprez: `npm run build` upisuje tekstove u bazu; za provjeru koda koristiti `npx tsc --noEmit`, a build prepustiti Kresimiru.
- **Brisanje podataka:** prije prvog pravog pokretanja pokazati koliko bi redaka i čijih nestalo. Brisanje se uključuje tek nakon odobrenja.
- **Apple prijavu istodobno radi druga sesija.** Ne dirati `B_App/web/components/Konto.tsx` ni OAuth dio u `B_App/web/lib/server.ts`
  (odjeljak „Sprint 25-0“). Tekst uz prijavu napraviti kao zasebnu komponentu; u `Konto.tsx` je ugrađuje druga sesija.
- U radnom stablu već ima necommitanih izmjena (`Abo.tsx`, `Fahrgast.tsx`, `Familie.tsx`, `Teile.tsx`, `abo.ts`, `usePreise.ts`, `globals.css`,
  `de-DE.json`, `sucelje.md`). To je gotov posao: nadograditi, ne vraćati. `de-DE.json` mijenjaju obje sesije, zato prije svake izmjene
  ponovno pročitati datoteku i mijenjati samo svoje retke.
- Sadržaj pravnih tekstova ne mijenjati. Gemini i ChatGPT ih još pregledavaju, pa se moraju moći zamijeniti kasnije bez prepravljanja koda.
  Ako tvrdnja ne odgovara igri, a rješenje nije očito, zapisati i pitati.
- Tekst za igrača nikad u kodu; ključevi u `web/texte/de-DE.json`, ostali jezici u `ui_texte` prema pravilima projekta.

## Način rada
Najprije napravi tablicu: tvrdnja iz teksta → gdje je to u kodu ili bazi → radi / ne radi / djelomično. Provjeri sve tvrdnje, ne samo one
s popisa niže. Zatim predloži podsprintove 105-01, 105-02 … i pričekaj Kresimirovo odobrenje. Stanje vodi u
`A_Doku/AC_Sprint/Sprint-105/105_Sprint_Pravno_u_igri.md`.

## Što sigurno nedostaje (stanje 24. 12. 2026)

### 1. Stranice
- Sada postoje samo `/impressum/` i `/datenschutz/`, s tekstom „Lorem ipsum“ (`web/components/Rechtliches.tsx`). Tekstovi koriste adrese
  `/terms/`, `/refunds/`, `/privacy/`; treba još Impressum i cjenik (`/pricing/`). Stare adrese moraju raditi dalje (preusmjeravanje).
- Predloži gdje tekstovi žive tako da se mijenjaju bez builda i iz admina, po jeziku, uz sačuvane starije verzije i datum važenja.
  Baza je jedini izvor istine.
- Stranice moraju biti čitljive bez prijave i bez pokretanja igre (Paddle ih pregledava prije odobrenja domene), uredne na mobitelu
  (tablice!) i na jeziku igrača. Dok prijevoda nema, prikazati engleski uz vidljivu napomenu. Prijevod na vrhu ima poveznicu na englesku verziju.
- Cijene u cjeniku dolaze iz Paddlea (`usePreise.ts`), nikad upisane ručno; u SAD-u i Kanadi „+ tax“. `[[PRICE]]` i `[[DATE]]` ne smiju
  ostati vidljivi igraču.
- Podnožje igre (`Teile.tsx`, `Fuss`) i stranica Workera (`worker/src/seiten.ts`): poveznice na svih pet stranica. Oznaka „Prototyp“ se miče
  tek pri otvaranju; pripremiti i javiti.

### 2. Prihvaćanje uvjeta
- Kratka rečenica s poveznicama na uvjete i zaštitu podataka prije prvog igranja kao gost i pri prijavi, bez dodatnog koraka.
  Uz prijavu i napomena za mlađe od 16 godina.
- Predloži treba li spremati koju je verziju uvjeta igrač vidio i kada. Uvjeti obećavaju obavijest 30 dana prije promjene
  (točka 12) i prije promjene cijene (točka 6): treba način da se ona pošalje ili prikaže.

### 3. Napredak u Učenju na računu
- Sada je samo u pregledniku (`web/lib/lernen.ts`: `standLaden`, `standSpeichern`, ključ `wieweit:lernen:<jezik>`).
- Gotovo je kad igrač na drugom uređaju vidi isti napredak, kad postojeći lokalni napredak prijeđe na račun bez gubitka, kad se stanja s dva
  uređaja ispravno spoje i kad igra radi i bez mreže. Igrač smije čitati i mijenjati samo svoje (RLS). Malo upisa („ništa teško često“, 45-P2).
- Napredak ulazi u preuzimanje podataka i briše se s računom.

### 4. Rokovi brisanja (noćni poslovi)
- Gosti (anonimni računi) bez igranja 12 mjeseci. „Bez igranja“ računati prema stvarnoj aktivnosti, ne samo prema `last_sign_in_at`.
  Računi s e-poštom, Googleom ili Appleom se **ne** brišu.
- Zapisi o blokadama i povezani retci u `admin_protokoll`: 12 mjeseci nakon isteka blokade. Trajna blokada ostaje dok traje.
- `paddle_events`: 3 godine nakon kraja godine u kojoj pretplata završi; aktivna pretplata se ne dira. Rok mora biti lako promjenjiv,
  još ga potvrđuje porezni savjetnik.
- Provjeriti da brisanje igrača ne ruši duele, lige i statistiku drugih igrača te da zbrojevi ostaju.

### 5. Preuzimanje i brisanje podataka
- `daten_export` / `daten_export_fortschritt` / `datenExport`: usporediti s tablicom u točki 3 zaštite podataka i dopuniti što fali
  (npr. grupni dueli, Skretnica, vozne karte, Family, predloženi odgovori, brojke o korištenju, blokade, Učenje).
- Brisanje računa: provjeriti što ostane u svakoj tablici (posebno `duelle`, `answer_reviews`, `admin_protokoll`, `paddle_events`,
  `erstattungen`) i usporediti s tekstom.
- Brisanje računa dok platitelj ima pretplatu: vidi nalog 2, točka 3.

### 6. Pretplata, povrat i odustanak
- U „Konto & Abo“ stalno vidljive poveznice: otkazivanje, povrat novca i odustanak od ugovora. U roku od 14 dana od prve uplate jasan gumb
  („Vertrag widerrufen“) koji vodi do Paddleova postupka. Provjeriti u službenoj Paddle dokumentaciji koja je poveznica ispravna.
- Uz gumbe za kupnju poveznice na uvjete i povrat.
- Provjeriti da povrat u Paddleu odmah gasi pristup, za Family svim članovima, te da se račun i napredak ne brišu.
- Povrat za neiskorišteni dio (blokada dulja od 7 dana, naše brisanje računa; i kad platitelj e-poštom zatraži brisanje prije kraja razdoblja – izmjena 24. 12.): provjeriti što admin već ima (`erstattungen`) i dopuniti što fali.

### 7. Blokade
- Provjeriti da igrač s računom kod svake mjere (uklonjen nadimak ili naziv lige, ograničena vidljivost, blokada) vidi što je učinjeno, zašto,
  do kada i kako uložiti prigovor. `meine_sperre` i `SperreHinweis` već postoje; provjeriti obje razine i uklanjanje nadimka.

## Provjera na kraju
- `npx tsc --noEmit` prolazi; stranice pregledane na mobitelu (375 px) i računalu, na engleskom, njemačkom i hrvatskom.
- Svaki posao brisanja isproban na probnim podacima: briše što treba, a susjedne slučajeve ne dira.
- RLS isproban s dva različita igrača.
- Tablica tvrdnji iz prvog koraka ponovno prođena; za svaku piše radi, ili što još čeka i na koga.
- Kresimiru predati: popis SQL datoteka redom izvođenja, naredbe za objavu (samo napisane, ne pokrenute) i popis otvorenih pitanja.

## Nastavak
Sve izmjene nakon pregleda tekstova (24. 12.) su u [105_PROMPT_2_Konacni_tekstovi.md](105_PROMPT_2_Konacni_tekstovi.md). Gdje se razlikuje od ovog naloga, vrijedi nalog 2.
