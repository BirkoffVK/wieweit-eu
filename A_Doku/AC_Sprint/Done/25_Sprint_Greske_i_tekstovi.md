# 25 — Sprint: Greške, netočni i suvišni tekstovi

> **Stanje:** ugrađen 24. 11. 2026 – čeka Kresimirov test (testna lista u odj. 9). Nova verzija od 23. 11. 2026; **stari broj: 25**.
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

### Odluke Kresimira 24. 11. 2026 (prije početka)
- **C6 / J4:** Erfolge su u bazi (Kresimir provjerio) – ostaje samo provjera da Fahrgast ne pokazuje „0 von 0“.
- **Tekst:** stroži drugi prolaz (`03_…`, odj. 2); iznimke iz pravila 1.7 ostaju.
- **J3:** naslov s ligom – „Deine Bilanz · Bundesliga“ (prati ligu iz izbornika).
- **F1 / N1:** Regio svugdje „kostenlos mit Konto“, 🔒 u izborniku liga van; **blok Abo igraču bez pretplate se ne prikazuje** (pretplatnik vidi stanje i dva gumba) – kako predlaže N1.
- **D3:** 🔊 **uvijek u zaglavlju** (i na mobitelu, svi prikazi); 🌙 ostaje u Mehr.
- **D5:** „Fahrplanänderungen“ u Mehr maknuti do objave (na dan objave prazan popis).
- **A2:** Hilfe = 4 točke + „Zurück zum Spiel“ + zatvoreno „Mehr Details“ (Raketen i Blitzer, km, provjera odgovora, Freundesligen, Regio, Duell, Bahnpunkte i Erfolge); naslov „Hinfahrt“ van.
- **I2:** „knapp verloren“ samo kod razlike do 2.
- **K2:** oznake „H1 … H8“ van, bez zamjene.
- **M3:** blok računa s „Abmelden“ van iz Tagesbilanza (samo u Konto).
- **„Zum Abo“:** bez spominjanja Aboa dok nema odluke o pretplati – Fahrtenbuch („Ältere Tage: nur Kilometer.“), Freundesliga i granice liga bez „mit dem Abo“ i bez gumba „Zum Abo“.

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

## 8. Što je ugrađeno (Claude, 24. 11. 2026)
Kopije svih datoteka prije izmjena: `B_App/web/_tmp/sprint25-vorher-2026-11-24/` (`.txt`, i podmapa `worker/`). `tsc` prolazi (web, worker);
igra nije pokretana (pravilo: test radi Kresimir).

**Greške**
- **O1** – uzrok: prije zatvaranja dana server namjerno vraća samo vlastiti odgovor, ostala mjesta su `null` (04b); pri povratku u
  Bundesligu sa završenom vožnjom `indexBauen` je pao na `null`. `lib/erkennen.ts` i `lib/fahrt.ts` preskaču prazna mjesta;
  novi `app/error.tsx` („Etwas ist schiefgelaufen.“ + „Neu laden“) umjesto prazne stranice. **Dijeljeno sa serverom:** prije sljedećeg
  deploya funkcije `fahrt` pokrenuti `npm run supabase:sync` (nije hitno).
- **C1 / C2 / M2** – Tagesbilanz je pitao server prije nego što je vožnja spremljena. Sada Bahnpunkte i usporedba čekaju potvrdu
  servera i učitaju se iznova (`speicher` iz `Partie.tsx` → `Tagesbilanz.tsx`).
- **I1** – odbio izazvani (`ich_eroeffne_runde_1 = false`): „Du hast abgelehnt.“ bez Revanche; izazivač: „X hat abgelehnt.“ +
  „Anderen Gegner suchen“. **I2** „knapp“ do razlike 2. **I6** „Verloren 2 : 9 · −16“ u jednom redu. **N7** „Gelöschter Fahrgast“.
- **J3** „Deine Bilanz · Bundesliga / Regio X“. **J5** Bahnpunkte u jednom redu, „Stufe …“ ispod. **J7** gramatika, „Heimat löschen“.
  **N6** gost: „Dein Profil … gelöscht“. **L4** broj članova iz tablice dana. **M3** blok računa van iz Tagesbilanza (gost vidi gumb
  „📱 Fahrten sichern“). **K2** bez „H1…H8“. **K3** izvor jednom ispod Steckbriefa („Daten: Wikidata, Stand …“).
- **F1 / N1 / F2 / „Zum Abo“** – Regio „kostenlos mit Konto“; 🔒 i provjera pretplate iz izbornika liga van; blok Abo samo uz Abo ili
  probu (i bez skoka „Abo“); Fahrtenbuch/Freundesliga/granice bez spominjanja Aboa; granice liga i duela tek kad su dosegnute.
- **D3** 🔊 uvijek u zaglavlju (CSS `:not(.klang)`). **D5** Fahrplanänderungen van iz Mehr (popis `AENDERUNGEN` ostaje u kodu).
- **A2** Hilfe: 4 točke, „Zurück zum Spiel“, zatvoreno „Mehr Details“ (7 tema).

**Tekst (stroži prolaz, `03_…`)** – početni zaslon (pravilo „Seltene Antworten bringen dich weiter.“ iznad izbora; donji odlomak i
uputa „Wähle zuerst …“ van; kraće obavijesti 🎈/⚠️), pitanje („„X“ zählt nicht.“; redak „✓ Gezählt als …“ van jer ispravno ime već
stoji uz vozilo; „Erobert: …“ ispod karte van jer je u zaglavlju; „Ziel erreicht!“), stanje spremanja (uspjeh bez riječi, bez „Stand“),
usporedba („Fahrgast Nr. N heute“), Fahrtenbuch u Tagesbilanzu, Freunde i pozivnica (L6), Duell (I10), Fahrgast (prijava „Kein
Passwort.“, ime, online, Heimat „Freiwillig.“, podaci; brisanje ostaje cijelo), Erfolge „3 / 50“, Karte (pravilo iza ⓘ), Worker
(„Vorläufig bis Mitternacht.“, kraći hinweis o km, „Zahlen aus dem Spiel.“).

**Prijava nepriznatog odgovora (zahtjev Kresimira 24. 11. 2026):** iznad Fahrtenbucha u Tagesbilanzu „✋ Bei N Fragen kannst du bis
Mitternacht je **eine** Antwort prüfen lassen.“, a u zatvorenom retku takvog pitanja „· ✋ prüfen lassen“ – samo dok igrač još nije
izabrao; po pitanju se šalje samo jedan odgovor (pravilo iz 04a ostaje).

**Namjerno ostavljeno za kasnije:** „Gleich geht's los …“ i zaključano polje pri čitanju (A4 → Sprint 26); legenda vozila (B7 → 26);
„Dein Logo hier?“ na početnom zaslonu (A5 → 27); opis ispod pitanja (`grenzen`) – to je sadržaj u YAML-u, ne kod; objašnjenja uz sva
4 odgovora u duelu (E2 → 26); C5 (prag usporedbe) – još otvoreno. Brojanje riječi skriptom iz prvog prolaza traži pokrenutu igru –
napraviti uz Kresimirov test ili u Sprintu 33.

## 9. Testna lista za Kresimira
1. **O1:** prijavljen, Bundesliga-vožnja danas završena → 20 × Bundesliga ↔ West / Ost bez pada; isto s nezavršenom vožnjom.
2. **C1/C2/M2:** nova vožnja kao gost i kao prijavljeni – odmah, bez osvježavanja: „+… Bahnpunkte“ i usporedba bez „nur zum Spaß“.
3. **Erfolge:** Fahrgast → Erfolge ne kaže „0 / 0“.
4. **Duel:** izazov s drugog računa → Ablehnen → kod tebe „Du hast abgelehnt.“ (bez Revanche), kod izazivača „X hat abgelehnt.“ +
   „Anderen Gegner suchen“; popis duela „Verloren 2 : 9 · −16“; Teilen nakon poraza 2 : 9 bez „knapp“.
5. **Fahrgast:** naslov Bilanz s ligom (promijeni ligu); Bahnpunkte u jednom redu; „Heimat löschen“; bez bloka Abo (osim s
   Aboom); prijava samo „Kein Passwort.“.
6. **Tagesbilanz:** prijavljen – nema bloka „Abmelden“; gost – gumb „📱 Fahrten sichern“; „Fahrgast Nr. N heute“; nema „Stand“.
7. **Regio:** nigdje „mit dem Abo“, nema 🔒 u izborniku liga; Mehr „Regio-Ligen: kostenlos mit Konto.“
8. **Zaglavlje na mobitelu (360 px):** 🔊 vidljiv; provjeri da se zaglavlje tijekom vožnje ne lomi (ako se lomi → B6, Sprint 26).
9. **Mehr:** nema Fahrplanänderungen; Hilfe (❓): 4 točke, „Zurück zum Spiel“ vodi na Heute, „Mehr Details“ se otvara.
10. **Tekst:** prođi vožnju, Tagesbilanz, Freunde, pozivnicu, duel i Fahrgast – javi gdje sada nešto fali (vraćamo jednu rečenicu).
11. **Worker** (`npm run dev` u `worker/`): stranica dana bez „H1…“, „Vorläufig bis Mitternacht.“; stranica kolodvora – izvor jednom
    ispod Steckbriefa, „Zahlen aus dem Spiel.“
12. **Prijava odgovora:** odigraj vožnju s barem dva kriva upisa na istom pitanju → u Tagesbilanzu redak „✋ Bei 1 Frage …“ i oznaka
    „✋ prüfen lassen“ na tom pitanju; nakon slanja jednog odgovora oznaka nestaje, ostali upisi su „Nicht eingereicht“. Pitanje s
    jednim krivim upisom nema oznaku (šalje se automatski).

## 10. Test Kresimira (24. 11. 2026)
- **O1:** lige se ne ruše ✅.
- **Novo (Kresimir):** za vrijeme pitanja nije se moglo otići (navigacija skrivena). → `Spiel.tsx`: navigacija uvijek vidljiva;
  na mobitelu se skriva samo dok je tipkovnica otvorena (`.seite.tippt .navi`). Promjena lige usred vožnje i dalje nije ponuđena.
- **Prijava na provjeru u Regio vožnji (Kresimir: „nema ✋“):** pravilo 04a ostaje, potvrdio Kresimir 24. 11.: na provjeru
  se šalju **samo pitanja na koja igrač nije našao točan odgovor**; kad je kasnije pogodio, slanje bi bilo nepravedno. Kresimir
  je u toj vožnji svako pitanje na kraju pogodio, pa oznake s pravom nema. Kratko ugrađena iznimka je vraćena: `fahrt/index.ts`
  vraćen iz kopije, migracija `20261124160000_kandidat_auch_getroffen.sql` premještena u `web/_tmp/test-2026-11-24/` (nije
  izvršena, deploy nije rađen).
- **Novo (odluka Kresimira): „Heutige Fahrten löschen“** u Mehr → Test (Prototyp), samo u Testmodusu (klijent `TESTMODUS`,
  server `WIEWEIT_TESTMODUS=1`). Briše današnje vožnje prijavljenog igrača u svim ligama (s odgovorima i prijavama), današnje
  Erfolge i ponovo računa Bahnpunkte; duel i lige ostaju. Migracija `20261124170000_test_heute_loeschen.sql`, `fahrt`
  (`aktion: heute_loeschen`), `server.ts` (`heuteLoeschen`), `Ansichten.tsx`; lokalne kopije današnjeg dana se brišu.
- **Novo (zahtjev Kresimira): Fahrtenbuch u Tagesbilanzu** se otvara i zatvara (zadano otvoreno); uz km stoji najviše
  mogućih na tom pitanju („+70 / 96 km“, najrjeđi odgovor, Rakete uključena).
- **Novo (odluka Kresimira): ista karta kod pitanja i nakon odgovora.** Zaslon s „Nächste Frage“ ima isti raspored kao pitanje
  (traka napretka, „Selten gewinnt in …“, mala karta, ispod kartica s rezultatom). Na karti ostaje „noch X km bis …“; prekidač
  kamere maknut (kamera prati), „Wie weit komme ich?“ je u kartici ispod karte. `KartenRahmen` prop `mini`, `Wegweiser` izvezen.
- **Novo (odluka Kresimira): nakon krivog upisa odmah „Nächste Frage“** u kartici pitanja (ne u traci dolje – na iPhoneu bi je
  tipkovnica prekrila). Pritisak = odustajanje, Signalstörung kao kad istekne vrijeme; bez pritiska upisuje se dalje do kraja vremena.
- **Novo (odluka Kresimira): „Nächste Frage“ nakon odgovora** više nije u traci dolje nego u kartici rezultata, na istom mjestu
  kao nakon krivog upisa (odmah ispod rezultata; Wegweiser i nova polja su ispod gumba). Isto u duelu („Nächste Frage“ / „Weiter“).
  Mijenja odluku Sprinta 26 (B1) o fiksnoj traci.
- **Greška (Kresimir):** u otvorenom pitanju Fahrtenbucha redak „Eingereicht (deine einzige Antwort) … wird geprüft“ bio je
  stisnut u uski stupac – pravila za retke Fahrtenbucha (`.fahrtenbuch li`: mreža 2rem, točka) vrijedila su i za unutarnje
  popise. → CSS vraća izgled za `.pruefung` i `.alle-antworten`; boje prijave iz tema (čitljivo i u tamnom). Pitanje s
  odgovorima tek od ponoći više ne pokazuje „0 / 0 km“, nego samo km.
- **Novo (odluke Kresimira): Mehr zbijen.** „Fahrgast“ i „Regeln“ – naslov i gumb u jednom redu („👤 Deine Daten“,
  „❓ So funktioniert's“); lige bez naslova i bez retka „Regio-Ligen: kostenlos mit Konto.“ – 6 gumba u 2 reda po 3 (trenutna
  žuta); redak o Freundesligen maknut; Ton i Design kao dva gumba („🔊 Ton: an/aus“, „🌙 Dunkel: an/aus“, usklađeni sa zaglavljem);
  Werben prije Impressuma („Sponsor werden“). Provjeriti na mobitelu.
- **Novo (odluke Kresimira, pravilo 1.1 – točke 1, 3, 6): put i natrag na svakoj podstranici.** Ispod zaglavlja jedan redak
  „‹ Heute › Fahrgast“: ‹ i svaki korak vode natrag, zadnji korak je naslov stranice (h1). Roditelj je stranica s koje je
  igrač došao (npr. 👤 iz Heute → „‹ Heute › Fahrgast“); otvoreno izravno (adresa, Reisen, e-pošta) → pod Mehr, karta pod
  Fahrgast. U donjoj navigaciji svijetli glavna stranica s koje je došao. Natrag ide kroz povijest preglednika (isto kao tipka
  „natrag“). Vrijedi za Fahrgast, So funktioniert's, Deine Karte, otvorenu Freundesligu („‹ Freundesligen › Liga XY“) i
  otvoren duel („‹ Duell › gegen Anna“); stari gumbi „‹ Alle Freundesligen“ / „‹ Alle Duelle“ / „‹ Zurück“ maknuti.
  Novo: `components/Pfad.tsx`; `Spiel.tsx` (put u stanju i povijesti), `Ligen.tsx`, `Duell.tsx`, `Fahrgast.tsx`, `Ansichten.tsx`.
- **Novo (odluke Kresimira): bez međuzaslona između pitanja.** Nakon točnog odgovora, isteka vremena ili „Nächste Frage“ (nakon
  krivog upisa) odmah sljedeće pitanje; vozilo vozi na maloj karti za vrijeme 5 s čitanja (30 s kreće nakon toga). Ispod karte
  obavijest o prethodnom odgovoru: „🚆 Superintendent · selten · +70 km“ ili „⚠️ Signalstörung“, sponzor vozila, kartice novih
  kolodvora, „Ziel erreicht!“; „Wie weit komme ich?“ maknut iz toka. Dok se tipka na mobitelu, obavijest se skriva kao karta.
  Zadnje pitanje: kratka vožnja s rezultatom, nakon ~1 s sama Tagesbilanz („Zur Tagesbilanz“ preskače). Mijenja odluke
  Sprinta 26 (B1/B2/B4) za tijek vožnje.
- **Novo (Kresimir):** izbor liga maknut iz Mehr (samo gore u zaglavlju); gumb „Regio-Ligen / Andere Ligen“ u Tagesbilanzu
  otvara izbornik u zaglavlju.
- **Novo (zahtjev Kresimira): karta na početnoj** upola niža (okvir 3 : 2 umjesto 3 : 4 na mobitelu) i kadar samo oko
  dnevnog trokuta (`Karte` kamera `"dreieck"`).
- **ODLUKA KRESIMIRA 24. 11. 2026 – Regio lige po dnevnom trokutu (mijenja F1 od 23. 11.):** Regio liga je otvorena na dan
  kad je barem jedan od **tri kolodvora trokuta Bundeslige u njezinoj regiji**; ostale su taj dan **zatvorene za sve**
  (i uz Abo/probu) – u izborniku vidljive, ne mogu se odabrati, uz njih „ab morgen“ / „ab Do., 26.11.“. Otvorene i dalje
  traže Konto (F1). Zatvorena liga otvorena adresom → „Heute geschlossen … wieder am …“ + „Zur Bundesliga“.
  Server: migracija `20261124180000_regio_dreieck.sql` (`regio_offen()`, `recht('spiel')`, `mein_status` + `regio_offen`),
  `fahrt` → 403 „Diese Regio-Liga ist heute geschlossen.“. Igra: `lib/liga.ts` `regioOffen()` / `regioWiederOffen()`
  (iz `spiel.json`: trokut Bundeslige + `bl` polja kolodvora; `laender` lige iz `content/spiele.yaml` preko build-data),
  `LigaWahl`, `Spiel`, `Abo.tsx` (`RegioSperre geschlossen`), tekst u Regeln. Plan trokuta zasad ne jamči tri različite
  regije (2–3 lige dnevno); ideja „tri kolodvora u tri regije“ za `plan.mjs` – otvoreno.
- **Novo (Kresimir):** „Nächste Frage“ (odustajanje) uvijek vidljiv u kartici pitanja, jedan gumb; pitanje više ne drži
  stalno mjesto za tri retka (visina po tekstu, najviše 3 retka).
- **Novo (Kresimir): prijava odgovora kraće i s potvrdom.** Oznaka „✋ prüfen“; gumb „Prüfen“ (umjesto „Zur Prüfung
  einreichen“), zatim u istom retku „„…“ senden?“ + „Senden“ / „Abbrechen“; iznad samo „Nicht auf der Liste.“ Popis upisa više
  nije stisnut (CSS `.kandidat-wahl` unutar Fahrtenbucha). Migracije 170000 i 180000 Kresimir izvršio 24. 11. ✅
- **Novo (odluke Kresimira): Fahrgast složen iznova.** Spitzname desno u retku „‹ … › Fahrgast“; „✓ angemeldet“, traka
  skokova, naslovi „Erfolge & Bahnpunkte“, „Fahrtenbuch“, „Deine Bilanz · …“, legenda kalendara, „Freiwillig.“, dupli
  Spitzname u kartici imena i „Hilfe“ maknuti. Kartica bodova „451 Bahnpunkte · Stufe Bus“ u jednom retku (traka i „noch …
  bis …“ ostaju) je gumb → nova stranica **Erfolge** („‹ Fahrgast › Erfolge“: lige kao gumbi po 3, popis, značke, Letzte
  Bahnpunkte). Ispod kartice 6 liga (2 × 3): odabrana liga mijenja kalendar i Bilanz (bez slova B/N/O). Bilanz ima 9. polje
  „🗺️ Deine Karte“. Kalendar se širi s ekranom do 520 px. „0 / 0“ = u bazi nema aktivnih Erfolga (tablica `erfolge`) →
  `npm run supabase:erfolge`; prikaz broja sada samo kad popis postoji.
- **Novo (odluke Kresimira): ime, Heimat i dijalog Konto.** Ime bez naslova: polje i „Online zeigen“ u retku, ispod
  „Speichern“ / „Entfernen“ (Entfernen = opet „Gast-…“). Heimat bez naslova i bez ponovljenog sažetka; „Bahnhofsseite“ uz
  „Heimatbahnhof“, spremljeno mjesto uz pretragu. Konto, Abo i podaci maknuti s dna → gumb „Konto“ (gost: „Anmelden“) desno
  uz ime otvara dijalog: prijava/odjava, Abo („Abo kündigen“ dok nije otkazan; „Doch behalten“ samo nakon otkaza;
  „Zahlung & Rechnungen“), „Meine Daten herunterladen“, brisanje. Poveznice na konto/abo/daten (`bereichZeigen`) otvaraju
  dijalog.
- **Novo (odluke Kresimira): Abo uvijek u jednom od tri stanja, isto složeno** (mijenja N1 iz Sprinta 25): „Kein Abo“ +
  zeleni „Abo“ (otvara cijene; „Mit dem Abo: dein ganzes Fahrtenbuch mit allen Details und mehr Freundesligen.“ – tekst
  potvrditi), „✅ Abo aktiv · Monatsabo“ + zeleni „Abo kündigen“, „Abo bis … · gekündigt“ + zeleni „Doch behalten“. Svi gumbi
  u dijalogu iste širine; „Zahlung & Rechnungen“ samo kad postoji Abo iz Paddlea. Proba (14 dana za Regio) maknuta iz prikaza.
  Gumb gore desno: zeleni „Konto & Abo“, naslov dijaloga isti.
- **Greška (Claude, nađena pri testnim podacima):** `regioOffen()` u igri uspoređivao je `bl` polja („DE-BY“) s `laender`
  („BY“) – sve Regio lige bile bi zatvorene. Ispravljeno (`lib/liga.ts`). Server (`bahnhof_land`) nije bio pogođen.
- **Novo (odluke Kresimira): testni podaci v2** – `web/scripts/testdaten.mjs` prepisan (stara verzija u
  `web/_tmp/testdaten-vorher-2026-11-24/`), pomoćne funkcije `supabase/testdaten/testdaten_hilfe.sql` (nije migracija, samo
  dev). 100 registriranih + 200 gostiju (gosti: `is_anonymous`, bez e-pošte), vožnje od 1. 10. do danas u svim ligama (Regio
  samo na dan kad je otvorena i samo registrirani), rast ~25 → ~250/dan, testne kopije dana iz plana gdje dana nema u bazi,
  krivi upisi → kandidati, Spitznamen/Heimat/Online, 20 Freundesliga, 600 završenih duela s rangom, `--ich <e-mail>`: tvoj
  račun u 4 lige + 3 izazova. Okidači napretka isključeni za vrijeme uvoza, napredak na kraju po igraču. `--loeschen` briše sve.
  **Dopuna (Kresimir: „testni podaci za mene“):** s `--ich` i Kresimirov račun dobiva vožnje od 1. 10. (Bundesliga ~90 %
  dana, Regio ~60 % otvorenih dana; pravi dani i danas netaknuti; oznaka `hin_result.testdaten`) i 25 završenih duela s
  rangom. Testna pitanja za duel: 24 teme × 30 (`duell_testdaten_TT_NNN`, paket „testdaten“, odgovori A–D, jedan točan).
  `--loeschen --ich …` briše i to. Napomena: `npm run supabase:duell` testna pitanja isključi (aktiv = false).
- **Greška (Kresimir, Android):** otvorena tipkovnica gurnula je pitanje i polje iznad vidljivog dijela (karta i redak „wo“
  nestanu, preglednik zadrži stari pomak). → `Partie.tsx`: dok se tipka (dodirni zaslon < 900 px) stranica se vrati na vrh,
  i ponovo kad tipkovnica promijeni visinu prozora (`visualViewport`).
- **Novo (Kresimir, po uzoru na dokle.eu na mobitelu): kompaktno pitanje dok se tipka.** Na mobitelu s otvorenom
  tipkovnicom samo brojač, pitanje, opis, sat i polje – bez zaglavlja, trake napretka, karte, obavijesti, testnog retka i
  okvira kartice. „Nächste Frage“ je mali gumb (≥ 44 px) gore uz brojač, kao „Preskoči“ kod dokle.eu (umjesto velikog
  žutog ispod polja).
- **ODLUKE KRESIMIRA (po uzoru na dokle.eu na mobitelu):**
  1. **Zaslon rezultata se vraća** (mijenja „bez međuzaslona“ od ranije danas): nakon odgovora velika karta s vožnjom i
     zvukom (kamera, „Wie weit komme ich?“ na karti), ispod kartica: brojač, pitanje, odgovor, udio igrača, vozilo +
     sponzor, +km, „Nächste Frage“ / „Zur Tagesbilanz“, ispod gumba kartice novih kolodvora. Ništa ne kreće samo (ni
     zadnje pitanje).
  2. **Pregled upisa** ispod polja: ~0,4 s nakon zadnjeg slova server prepozna upis (bez spremanja); kad se prizna kao
     alias ili s ispravkom – „→ Kölner Dom“ (zeleno). Igrač time prije slanja vidi je li upis na popisu (kao Dokle).
  3. **Udio igrača** umjesto riječi rijetkosti: „0,4 % der Fahrgäste“ (iz `answer_daily_stats`, satni izračun, pitanje s
     ≥ 20 vožnji); bez dovoljno vožnji – riječ (Sprint 27); Rakete ostaje „Rakete“. Edge Function `fahrt`
     (`aktionAntwort` → `anteil`) – treba deploy.
- **ODLUKE KRESIMIRA (popis odgovora i transparentnost):** puni popis odgovora ostaje **od ponoći** (odluka 04b od 19. 11.).
  Varijanta A s filterom: tijekom dana vlastiti odgovor s današnjim udjelom („Stand jetzt“) i „Vorläufig – endgültig nach
  Mitternacht.“ u rezultatu; od ponoći puni popis s **konačnim** udjelom i km (usklađeni), **filter po vozilu** („Alle 34 ·
  🚶 2 · …“) i tražilica. **Rezultat pri dolasku se sprema** (migracija `20261124190000_start_werte.sql`: `hin_result_start`,
  `km_start`, `vehicle_start`, okidači pri spremanju; stare vožnje iz prvog zapisa o preračunu) i nakon preračuna se
  pokazuje: „Bei Ankunft 312 km · 74 % → endgültig 298 km · 71 %“ (Tagesbilanz, Fahrtenbuch) i po pitanju „vorher +84“.
  Server `fahrt`: `hin_start`, `endgueltig`, `p` po odgovoru (od ponoći), `anteil` vlastitog odgovora (tijekom dana).
  Što se računa svaki sat: samo statistika (udjeli) – km igrača se mijenjaju jednom, nakon ponoći (i kad se prizna prijava).
- **Novo (Kresimir): zaslon rezultata na mobitelu** kao zaslon pitanja – bez zaglavlja, karta 32 % visine (upola manja),
  kompaktna kartica, bez skrolanja; „Nächste Frage“ oko 60 % visine (palac). Kartice gradova samo na računalu; na mobitelu
  jedan redak „Neu: Kiel · Lübeck“ ispod gumba.
- **Greška (Kresimir, mobitel):** nakon neuspjelog odlaska na Google i povratka tipkom „natrag“ gumbi u Konto ostali
  isključeni („Code senden“) dok se dijalog ne otvori ponovo (preglednik vrati stranicu iz memorije sa stanjem „radi …“). →
  `Konto.tsx`: stanje se vraća na `pageshow` / povratak na karticu i 5 s nakon odlaska. Google na mobitelu preko
  `http://192.168.178.173:3000` ne radi dok ta adresa nije u Supabase → Authentication → URL Configuration → Redirect URLs.
- **Migracija 190000:** prva verzija pukla u SQL Editoru (okidači na desecima tisuća redaka testnih podataka) → dopuna
  postojećih redaka s isključenim okidačima u jednom bloku. Izvršeno ✅
- **Greška (Kresimir):** u dijalogu Konto „Bestätigen“ (i „Code senden“) bio je na punu širinu, a polje za kod stisnuto –
  pravilo „svi gumbi u dijalogu iste širine“ vrijedilo je i za gumb u retku s poljem. → CSS: u retku s poljem gumb širok
  koliko tekst, polje ostatak; kod s razmakom između znamenki.
- **ODLUKE KRESIMIRA (manji iPhone, uski ekran):** < 400 px zaglavlje samo ikona marke, bez 🔇/🌙 (u Mehr) i bez „Tag N“;
  Tagesbilanz – karta 3 : 2 (max 40 % visine) i „Ganze Strecke“ = kadar oko trase dana (i na računalu), rezultat bez
  skrolanja; < 500 px Fahrgast – ime i „Konto & Abo“ u drugom retku, lige kratko („Nord“, „Südwest“; i na stranici Erfolge).
- **Novo (Kresimir): rezultat dana u Tagesbilanzu** – „Sylt → Leipzig“ lijevo, „85 %“ desno u istom retku; ispod
  „618 / 750 km bis Magdeburg“ (dosegnuto / duljina trase); „9 Felder erobert“ sitno ispod.
- **Greška (Kresimir, Regio):** „Could not find the function public.regio_offen without parameters in the schema cache“ →
  `fahrt` poziva `regio_offen` s izričitim datumom (`p_datum`). Treba deploy `fahrt`.
- **Novo (Kresimir): rezultat dana, druga verzija** – lijevo „Schleswig → Goslar · 336 km“ (duljina trase), „208 km bis
  Uelzen · vorläufig“, „7 Felder erobert“ (nakon preračuna i „Bei Ankunft … → endgültig …“); desno „67 %“ okomito u sredini;
  gušći reci (samo tekst – 44 px vrijedi za dodirne elemente). Greška `regio_offen` (PGRST202): migracija 180000 provjeriti
  u bazi; `fahrt` ne odbija vožnju kad funkcija nedostaje.
- **Novo (Kresimir): Tagesbilanz gušća** – razmaci između dijelova 8 px (`.bilanz-seite`); dodirne površine ≥ 44 px ostaju.
- **Novo (Kresimir):** usporedba bez naslova „Im Vergleich“ (ostaje za čitač zaslona); legenda, Ø, Bestwert i broj vožnji u
  jednom retku. Karta s kadrom trase („Ganze Strecke“, početna) prilagođava se stvarnom obliku okvira (ResizeObserver) –
  cijela trasa ispunjava prozor i na računalu (uspravan okvir) i na mobitelu (širok).
- **Novo (Kresimir):** „Fahrtenbuch“ u Tagesbilanzu istog izgleda kao „Entdecke deine heutige Strecke“ (obični ▸ redak, isti
  font); oba retka visoka ≥ 44 px za dodir.
- **Novo (Kresimir): Duell** – izazovi („fordert dich heraus“) jače istaknuti: okvir 3 px, blaga žuta podloga, veće ime.
  Pitanja u duelu više ne skaču: objašnjenja ne ulaze između odgovora; ⓘ stoji desno u retku odgovora; ispod odgovora redom
  „✓ Richtig! / ✗ Leider falsch“, „Nächste Frage“, pa objašnjenja (točan i vlastiti odmah, ostali na ⓘ).
- **Tagesbilanz – rezultat nikad u 4 reda (Kresimir):** svaki redak u kartici rezultata („Sylt → Leipzig · 714 km“, „618 km bis Magdeburg · vorläufig“, „9 Felder erobert“) ostaje jedan redak; ako ne stane, slova tog retka se smanjuju (najmanje 10 px, tek tada „…“). `useEinZeilig` u `spiel/Tagesbilanz.tsx`, CSS `.es-links > *`. Napomena: nakon ponoćnog preračuna, kad se rezultat promijenio, postoji i četvrti redak „Bei Ankunft … → endgültig …“ – otvoreno pitanje.
- **Link/dijeljenje na iPhoneu nije radio (Kresimir):** uzrok – na `http://192.168.…:3000` preglednik nema `navigator.share` ni `navigator.clipboard` (samo na https); greška se tiho gutala. Novo `lib/teilen.ts` (`teilenOderKopieren`): dijeljenje → kopiranje → staro kopiranje preko skrivenog polja; ako ništa ne uspije, gumb pokazuje „Teilen nicht möglich“. Korišteno u Tagesbilanz (Ergebnis teilen), Duell (Link an Freund schicken, rezultat duela) i Freundesliga (Einladung). Pravi izbornik za dijeljenje na iPhoneu radi tek na https (produkcija).
- **Duel na mobitelu očišćen (odluke Kresimira):** dok je pitanje na ekranu nema gornjeg zaglavlja ni retka „‹ Duell › gegen …“ (donja navigacija ostaje); rezultat je jedan uski redak bez okvira i bez Ranga („Kresimir 0 : ? Gegner · R1 · 1/3“); iznad pitanja samo područje (🎵 Musik …); nakon odgovora četiri odgovora postaju niža (44 px) da stanu presuda, gumb i objašnjenja. Usput popravljeno: ⓘ je nasljeđivao „width: 100%“ gumba odgovora pa je stajao lijevo i prekrivao odgovor – sada je desno. `Duell.tsx` (klasa `body.duell-frage-an`, `.duell-kopf.bei-frage`, `.duell-antworten.beantwortet`), CSS samo za dodirne ekrane < 900 px.
- **Stranica Duell – riječ „Duell“ 5 puta (odluka Kresimira):** maknut drugi naslov „⚔️ Duelle“ (redak „Rang … gewonnen …“ odmah ispod naslova stranice) i traka „Du bist dran – Duell gegen …“ (isti duel je prvi na popisu i istaknut žutim okvirom). ⚔️ na „Duell starten“ ostaje. `Duell.tsx` (DuellTeil), `Ligen.tsx`.
- **Otvoreno (nakon testiranja):** polja Bilanza kao gumbi – kamo vodi klik (razgovor s Kresimirom).
- **Otvoreno (nakon testiranja):** vlastita stranica za Werben – razgovor s Kresimirom.
