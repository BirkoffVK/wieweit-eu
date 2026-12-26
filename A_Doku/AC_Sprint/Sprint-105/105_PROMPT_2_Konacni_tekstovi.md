# Sprint 105 – nalog 2: konačni tekstovi i što igra još mora raditi

Kresimir, 24. 12. 2026. Nastavlja se na `105_PROMPT_Pravne_stranice_u_igru.md` i na tvoj dokument `105_Sprint_Pravno_u_igri.md`.

## Stanje
- Pravni tekstovi **en / de / hr su konačni** (`A_Doku/AA_Strategija/Pravne-stranice/`). Pregledali su ih Gemini i ChatGPT; odvjetnika nema i neće ga biti. Odluke su u `Pravne-stranice/00_PROCITAJ_HR.md`, odjeljak „Odluke bez odvjetnika“.
- **Načelo (Kresimir):** gdje je dvojbeno, igra i tekst idu u korist igrača. Tko više ne želi imati posla s nama, dobiva novac natrag.
- Pauza iz tvog dokumenta prestaje. Prijevodi na ostale jezike rade se u drugoj sesiji; **nacrte u bazi osvježi tek kad Kresimir javi da su prijevodi gotovi**, da se to radi jednom.

## Najprije
Pročitaj nove tekstove (uvjeti 5, 6, 7, 9, 12 i 15; pravila o povratu cijela; zaštita podataka 3, 7 i 8) i usporedi ih sa svojom tablicom tvrdnji i s onim što je 105-02 već napravio. Javi razlike i predloži podsprintove za točke ispod (nastavak numeracije). Zatim stani i čekaj odobrenje, kao dosad.

## Što se u tekstovima promijenilo
1. **Brisanje računa (uvjeti 7, povrat).** Platitelj ne može izbrisati račun gumbom dok plaćeno razdoblje traje. Želi li ranije, piše nam; brišemo u 30 dana i **vraćamo neiskorišteno vrijeme**. Ovo poništava raniju izmjenu „igrač sam briše = bez povrata“.
2. **Godišnja pretplata (uvjeti 6, povrat).** Nakon produljenja igrač je može otkazati uz rok od mjesec dana i dobiva povrat za vrijeme nakon prestanka. Vrijedi za sve zemlje.
3. **Otkaz i odustanak bez prijave (uvjeti 6, povrat).** Poveznica na dnu svake stranice.
4. **Cijena (uvjeti 6).** Cijena aktivne pretplate ne raste bez pristanka; bez pristanka pretplata završava na kraju plaćenog razdoblja.
5. **Promjena uvjeta (12).** Bez pristanka stari uvjeti vrijede do kraja plaćenog razdoblja.
6. **Mjere (5).** O mjeri odlučuje čovjek; obavijest u igri dobiva i gost.
7. **Zemlje (15).** Igra se ne nudi u Ujedinjenom Kraljevstvu i Brazilu. Odjeljak za UK i redak za Brazil su maknuti; pravilo za Njemačku je sada opće pravilo u točki 6.
8. **Zaštita podataka.** Novi redak „Obrazac za otkazivanje ili odustanak“ (točka 3); izjave se čuvaju kao podaci o plaćanju (točka 7).

## Što igra mora raditi

### 1. Otkaz bez prijave (§ 312k BGB)
- Na dnu **svake** stranice (igra i pravne stranice) poveznica „Verträge hier kündigen“, prevedena na jezik stranice.
- Vodi na stranicu bez prijave (slaže je Worker, kao pravne stranice) s obrascem: vrsta otkaza (redovni / izvanredni s razlogom), ime, e-pošta kojom je plaćeno, koja pretplata, od kada (zadano: najraniji mogući dan).
- Gumb „jetzt kündigen“ (preveden). Nakon slanja: potvrda na ekranu koja se može spremiti (sadržaj, datum i sat primitka, dan prestanka) i ista potvrda **odmah e-poštom**.
- Izjava se upisuje u bazu i vidi u adminu kao novi zadatak. Pretplatu u Paddleu gasi Kresimir; predloži može li se pouzdano automatski kad e-pošta odgovara točno jednoj pretplati.
- Zaštita od zloporabe (ograničenje broja slanja), bez CAPTCHA-e koja bi otežala otkaz.

### 2. Odustanak bez prijave (§ 356a BGB)
- Uz poveznicu za otkaz i „Vertrag widerrufen“ → obrazac (ime, e-pošta, pretplata) → gumb „Widerruf bestätigen“ → potvrda na ekranu i e-poštom s datumom i satom.
- U „Konto & Abo“ istaknuto dok traje 14 dana od prve uplate. Zamjenjuje dosadašnju poveznicu na paddle.net (ona smije ostati kao druga mogućnost).
- Izjava ide u admin; puni povrat radi Kresimir u Paddleu, ostalo već radi 105-02 (pristup prestaje, Family svima).

### 3. Brisanje računa dok platitelj ima plaćeno razdoblje
- Gumb ne briše. Poruka: najprije otkaži pretplatu (gumb odmah uz poruku); račun možeš izbrisati kad plaćeno razdoblje završi (pokaži datum); želiš li ranije, piši na kontakt@wieweit.com.
- Pozvani član Familyja i igrač bez pretplate brišu račun odmah, kao dosad.
- Makni upozorenje „ostatak se ne vraća“.
- Kad admin izbriše račun na zahtjev igrača, nastaje stavka povrata za neiskorišteno vrijeme (isto kao kod našeg brisanja).

### 4. Povrati u adminu
- Novi slučaj: otkaz godišnje pretplate nakon produljenja uz rok od mjesec dana → povrat za vrijeme nakon dana prestanka.
- Uz svaku stavku starost uplate. Paddle vraća na karticu do 120 dana, na PayPal do 179; nakon toga jasno piše „doznaka“.
- Novac i dalje vraća Kresimir; admin samo računa i pokazuje.

### 5. Zatvorene zemlje: GB i BR
- Worker za `request.cf.country` „GB“ ili „BR“ ne daje igru ni API, nego kratku stranicu „WieWeit? is not available in your country“ (za BR i na portugalskom).
- Pravne stranice te stranice za otkaz i odustanak ostaju dostupne i ondje.
- Popis zemalja je postavka u adminu, da se zemlja otvori bez izmjene koda. Uključuje ga Kresimir.
- Posebna zabrana prodaje u Brazilu (tvoja tvrdnja 66) time otpada. Jezici en-GB i pt te britanska karta ostaju za igrače drugdje.

### 6. Obavijest o mjeri gostu
Što smo učinili, zašto, do kada i kako prigovoriti vidi u igri i gost, ne samo igrač s računom.

### 7. E-pošta
Potvrda otkaza i odustanka je druga iznimka od pravila „e-pošta samo za kod“ (prva je D2, promjena cijene). Promjena cijene sada traži **pristanak** platitelja: bez pristanka pretplata završava na kraju plaćenog razdoblja. Za sada bez koda; cijene postojećih pretplata u Paddleu se ne mijenjaju.

### 8. Završna provjera (105-08)
U provjeru dodaj: otkaz i odustanak bez prijave (ekran, e-pošta, admin), brisanje računa platitelja, pristup iz GB i BR (lažno zaglavlje zemlje), obavijest gostu.

## Granice
- `web/components/Konto.tsx` i prijavu s Appleom radi druga sesija; ti i dalje predaješ zasebnu komponentu s pravnim tekstom i kvačicom 16+.
- Probe samo s lažnom adresom Supabasea, nikad `next dev` na pravu bazu.
- SQL tek nakon Kresimirova odobrenja. Bez objave i bez pusha. Paddle se ne mijenja.
