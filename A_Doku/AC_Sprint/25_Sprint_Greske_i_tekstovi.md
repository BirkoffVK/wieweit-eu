# 25 — Sprint: Greške, netočni i suvišni tekstovi

> **Stanje:** nije započet – čeka Kresimirov znak. Nova verzija od 23. 11. 2026; **stari broj: 25**.
> **Izvori** (sve u `Arhive-Not-Done/Sprint21 - prva kontrola/`): Claudeova procjena `01_Nalazi_cjeloviti_izvjestaj.md`
> (oznake nalaza i brojevi snimaka `21a_snimke/` su iz tog izvještaja), odluke `02_Odluke_Kresimira.md`,
> ChatGPT-ova revizija `ChatGPT/000-UX revizija projekta „Wie weit.md`.
> Nalazi i prijedlozi iz procjene prepisani su doslovno; promijenjeni su samo brojevi sprintova (nova numeracija 25–36).
> Zlatna pravila: `KORIJEN-Sprint-21/21_Sprint_VAZNO_UI_UX_procjena.md` (odjeljak 1, uključujući 1.7).

## 1. Cilj
Ukloniti sve što je pogrešno: pad igre, krivo stanje nakon vožnje, krivi i proturječni tekstovi – i provesti kraćenje teksta po zlatnom pravilu 1.7.

**Opseg:** 27 nalaza (težina 4: 1 · 3: 6 · 2: 9 · 1: 11) · veličina: srednji do veći.

## 2. Odluke Kresimira koje vrijede za ovaj sprint
- **O1 je prva stavka** (pad igre pri povratku iz Regio lige u Bundesligu).
- **Regio lige su besplatne uz prijavu** (Kresimir 23. 11.) – tekstovi se usklađuju svugdje (F1, N1, J9).
- **Zlatno pravilo 1.7** (Kresimir 23. 11.): za svaku riječ pitanje „može li se bez nje?“ – vidi
  `Arhive-Not-Done/Sprint21 - prva kontrola/03_Tekst_pravilo_1-7_i_strozi_prolaz.md`; ovdje ide sve što je čisto brisanje ili kraćenje.

## 3. Nalazi i prijedlozi (redom kojim se rade)
Težina: 4 katastrofa · 3 veći · 2 manji · 1 kozmetika.

| # | T | Nalaz | Prijedlog |
|---|---|---|---|
| O1 | **4** | **Pad stranice:** prijavljeni igrač u izborniku lige prijeđe iz Regio lige (West, Ost) natrag u **Bundesligu** → „This page couldn’t load“. Ponovljeno **3 od 3 puta**; nakon ponovnog učitavanja stranice igra radi. Greška: `Cannot read properties of null (reading 'n')` u `lib/erkennen.ts:111` (`indexBauen`), pozvano iz `Partie.tsx:138` – u popisu odgovora pitanja nalazi se prazan unos. Smjer Bundesliga → Regio radi; gost koji se sa zaključane Regio stranice vrati gumbom „Zur Bundesliga“ ne ruši igru. Uzrok nije utvrđen (Bundesliga-vožnja toga dana bila je završena; nije isprobano s nezavršenom). | **Prvo u Sprintu 25:** naći uzrok; do tada `indexBauen` neka preskoči prazne unose, a igra dobije zaštitu od pada (poruka + „Neu laden“ umjesto prazne stranice). |
| C1 | **3** | **Greška:** odmah nakon vožnje nema bloka „+78 Bahnpunkte“; pojavi se tek nakon osvježavanja stranice (baza ih je izračunala – provjereno). Nagrada se ne vidi kad je najvažnija. (heuristika 1) | Učitati bodove tek kad je vožnja spremljena na serveru (ili ponoviti upit). |
| C2 | **3** | **Greška:** odmah nakon vožnje „Im Vergleich“ kaže „Du bist der erste Fahrgast heute … deine Fahrt nur zum Spaß, nicht in der Statistik“, a iznad piše „✅ Offizielle Fahrt gespeichert“ (09). Nakon osvježavanja ispravno („unter den ersten 2“). | Isto: osvježiti usporedbu nakon spremanja. |
| M2 | **3** | C1 i C2 ponovljeni kod **prijavljenog** igrača: nakon vožnje nema bloka Bahnpunkte, a pod „✅ Offizielle Fahrt gespeichert“ piše „Du bist der erste Fahrgast heute … deine Fahrt nur zum Spaß, nicht in der Statistik“ (36). Nije samo problem gosta. | Kao C1 / C2 (Sprint 25). |
| C6 | **3** | **Greška / podaci:** Fahrgast → Erfolge kaže „0 von 0 Erfolgen“ u obje kartice (15); baza za ovog igrača ne vraća nijedan Erfolg, ni „Erste Fahrt“ nije dodijeljen. Bahnpunkte i razine rade. | Provjeriti `select count(*), count(*) filter (where aktiv) from erfolge;` i ponovno pokrenuti `npm run supabase:erfolge`; naći zašto su se ugasili. |
| J4 | 2 | „**0 von 0 Erfolgen**“ i kod igrača s 411 Bahnpunkte – potvrđuje C6; značke se ne mogu pregledati dok tablica `erfolge` nije napunjena. | Kao C6 (provjera + `npm run supabase:erfolge`). |
| I1 | **3** | **Greška:** igrač koji **sam odbije** izazov vidi „*Fahrgast-95819178 hat die Herausforderung abgelehnt.*“ – a odbio je on. Ispod mu se nudi „Revanche“ i poziv u ligu. (`Duell.tsx:440` ne razlikuje tko je odbio.) | Tko je odbio: „Du hast abgelehnt.“ bez Revanche. Izazivač: „X hat abgelehnt.“ + „Anderen Gegner suchen“. |
| I2 | 2 | Tekst za „Teilen“ kod poraza uvijek kaže „**knapp** verloren“ – i kod 2 : 9 (`Duell.tsx:571`). | „knapp“ samo kod razlike ≤ 2; inače „… 2 : 9 verloren. Wer fordert mich heraus?“ |
| I6 | 1 | Popis duela: „Verloren · Rang -16“, „Unentschieden · Rang +1“ – čita se kao „rang −16“; rezultat je u drugom redu. | „Verloren 2 : 9 · −16“ (pravi minus), sve u jednom redu. |
| F1 | **3** | **Regio besplatno** (odluka 23. 11.) nije provedeno u tekstovima: Mehr „Regio-Ligen … – mit dem Abo“ (16); Fahrgast → Abo „alle Regio-Ligen“; izbornik liga pokazuje 🔒; Fahrplanänderungen „Abo: alle Regio-Ligen“. Stranica Regio lige sama kaže „kostenlos“ (17). (heuristika 4) | Svugdje „kostenlos mit Konto“; umjesto 🔒 oznaka „mit Konto“ ili ništa. |
| N1 | 2 | Abo-tekstovi proturječe odluci „Regio besplatno“ na pet mjesta u `Abo.tsx`: „Alle Regio-Ligen und dein ganzes Fahrtenbuch sind offen“, „Mit dem Abo: alle Regio-Ligen …“, proba „Wähle eine Regio-Liga“, „deine Heimat-Liga gibt es mit dem Abo“, „Regio … · 🏠 mit Abo“. Proširuje F1 / F3. | Dok nema odluke o pretplati (F3): igraču bez pretplate blok Abo ne prikazivati; postojećem samo stanje i dva gumba. |
| J9 | 1 | Abo: „Abo aktiv · Monatsabo 3,99 € · Gekündigt zum 20. Dezember 2026“ – jasno. | Tekst uskladiti s F1 (što Abo još donosi). |
| F2 | 2 | Gostu piše „Du bist in 0 von 10 möglichen Freundesligen – mit dem Abo mehr“, iako bez računa ne može osnovati nijednu (11). | Gostu samo poziv na prijavu; granice tek prijavljenom. |
| J3 | 2 | Brojevi si proturječe: Fahrtenbuch „**6** offizielle Fahrten in allen Ligen“, Bilanz ispod „**3** Offizielle Fahrten“ (po svemu broji samo izabranu ligu – Bundesliga 17., 18. i 23. 11. – a to nigdje ne piše). | Naslov „Deine Bilanz · Bundesliga“ ili zbroj svih liga. |
| J5 | 1 | Blok Bahnpunkte lomi se u tri reda: „411 Bahnpunkte / · Stufe / Bus“ (28). | „411 Bahnpunkte“ u jednom redu, „Stufe Bus“ ispod. |
| J7 | 1 | Gramatika: „Dazu 1 Fahrt „nicht offiziell“ … – **zählen** nicht.“ → „zählt nicht“. „Zurück zu „Zuhause““ (Heimat) ne kaže što radi. | Ispraviti; „Heimat löschen“. |
| L4 | 1 | Organizatoru naslov ostaje „UX-Test · 1 Mitglied“, a tablica ispod već pokazuje „1 von 2 gefahren“. | Broj članova uzeti iz iste tablice. |
| M3 | 2 | U Tagesbilanzu prijavljenog igrača, između usporedbe i karte, stoji cijeli blok računa: „Angemeldet als … Deine offiziellen Fahrten sind auf allen Geräten gespeichert.“ + gumb „**Abmelden**“ + još jedna rečenica. Odjava usred rezultata. (heuristika 8) | Van iz Tagesbilanza; račun samo u „Konto“. |
| A2 | 2 | Pomoć „?“ je duga stranica teksta bez gumba za povratak; naslov „Hinfahrt“ (Rückfahrt više ne postoji); ne spominje Duell, Bahnpunkte, Erfolge, Regio, zvuk (03). | Skratiti, dodati primjer i gumb „Zurück zum Spiel“; uskladiti sa stanjem igre. |
| D3 | 2 | 🔊 i 🌙 na mobitelu **nisu u zaglavlju** (skriveni), samo u Mehr → Darstellung. U Sprintu 24 napisao sam da je gumb u zaglavlju – na mobitelu to nije točno. | 🔊 na mobitelu u zaglavlje tijekom vožnje i duela (tamo zvuk svira). |
| D5 | 1 | Mehr: „Fahrplanänderungen“ staju 20. 11. (nema duela, bodova, zvuka); testni alati vidljivi (poznato, do objave); Impressum nedostaje (Sprint 35). | Dopuniti; „Werben“ kontakt. |
| K2 | 1 | Stranica dana: uz pitanja stoje interne oznake „H1 … H8“ (`worker/src/seiten.ts:271`). | „Frage 1“ ili bez oznake. |
| K3 | 1 | Bahnhof – Steckbrief: „(Wikidata Q16085, Stand 31.12.2025)“ uz svaki podatak. | Jedan sitni red na dnu: „Daten: Wikidata, Stand 31.12.2025“. |
| N6 | 1 | Gostu piše „Dein **Konto** und alle deine Fahrten sind entfernt“, iako račun nije imao. | Gostu: „Dein Profil und alle deine Fahrten sind gelöscht.“ |
| N7 | 1 | Kod protivnika se završeni dueli s obrisanim igračem zovu „**Offenes Duell** · Unentschieden · 5 : 5“ i „Offenes Duell · abgelehnt“. | „Gelöschter Fahrgast“ umjesto „Offenes Duell“. |
| I10 | 2 | **Tekst** (isti prolaz kao odjeljak 7): pet zaslona duela udvoje ima ≈ 225 riječi objašnjenja; ime protivnika ponavlja se do 3× u jednom odlomku; dvije gramatičke greške. | Vidi 8.5 – cilj ≈ 45 riječi. |
| L6 | 1 | Kartica pozivnice ima ≈ 45 riječi („Jeden Tag dieselbe Fahrt wie alle in der Bundesliga – in eurer Freundesliga seht ihr …“, „Dein Name in der Tabelle (Spitzname – nicht dein echter Name):“, „Ohne Namen erscheinst du als …“). | „Gleiche Fahrt, eigene Tabelle. Kostenlos, ohne Anmeldung.“ + polje „Dein Spitzname“. |

## 4. Dopune iz revizije
Iz ChatGPT-ove revizije (23. 11. 2026). ChatGPT je radio iz dokumenata i 37 snimaka, ne iz koda ni iz pokrenute igre – stavke označene „novo“ treba prvo provjeriti u igri. Sve je **prijedlog** dok Kresimir ne odluči.

- **C1, C2 i M2 su jedna greška, ne tri:** stanje nakon spremanja vožnje. Pričekati potvrdu poslužitelja, pa bodove i usporedbu osvježiti zajedno.
- **O1:** isprobati i s **nezavršenom** Bundesliga-vožnjom (u procjeni nije isprobano; prije je stajalo u starom Sprintu 31 kao „još nepregledano“).
- **F1 / N1:** pretražiti u kodu sve tekstove o Regio ligama i pretplati, da nijedan ne ostane proturječan.
- **Tekst:** mjerilo ostaje pravilo 1.7. Tekst ostaje kad bi igrač bez njega pogriješio ili nešto nepovratno izgubio – to pravilo 1.7 već kaže („Ostaje i kad je dugo“).

## 5. Kriteriji prihvaćanja (prijedlog; testira Kresimir)
- 20 uzastopnih promjena lige (Regio ↔ Bundesliga) bez pada – sa završenom i s nezavršenom vožnjom toga dana.
- Odmah nakon vožnje, bez osvježavanja stranice: isti Bahnpunkte i ista usporedba kao nakon osvježavanja – kao gost i kao prijavljeni igrač.
- Nigdje u igri ne piše da Regio lige traže pretplatu.
- Fahrgast → Erfolge ne kaže „0 von 0“.
- Broj riječi prebrojan istom skriptom kao u prvom prolazu (polazište ≈ 1570, cilj prvog prolaza ≈ 530, drugi prolaz još manje).

## 6. Uz to
Tekst: odjeljci 7 i 8.5 izvještaja + stroži prolaz (`03_…`). Što traži preslagivanje zaslona, ide u Sprintove 28, 29 i 30.
N1 ovisi o temi pretplate (F3, odgođeno): dok nema odluke, vrijedi prijedlog iz retka N1.

## 7. Pravila izvedbe
Kao svaki sprint: prije početka proći otvorena pitanja s Kresimirom (prijedlog nije odluka); kopije prije izmjena u `_tmp`, ništa se ne briše, git i deploy samo Kresimir, bez testiranja bez izričite dozvole; na kraju „Što je ugrađeno“ i testna lista za Kresimira.
