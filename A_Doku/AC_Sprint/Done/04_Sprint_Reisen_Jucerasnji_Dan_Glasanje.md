# Sprint 04 — Reisen, jučerašnji dan i glasanje

## Cilj

Zamijeniti privremeni Stammtisch glavnim odjeljkom `Reisen` te automatski objaviti javnu stranicu svakog dana, privatnu osobnu stranicu i glasanje za najsmješnije odgovore jučerašnjeg dana („Perle des Tages“; u pravilu krivi odgovori).

## Odluke Kresimira (19. 11. 2026)

Imaju prednost pred prijedlozima u ostatku dokumenta.

1. **„Perle des Tages“ i glasanje otpadaju.** Igra je kviz u kojem je znanje bitno; glasanje za smiješne odgovore moglo bi odvratiti ozbiljnije igrače. Odjeljak „Glasanje“ niže vrijedi samo kao arhiva. Gumb „Lustig“ u adminu i polje `lustig` u LLM formatu više nisu potrebni (ukloniti ili ostaviti neaktivno – kasnije).
2. **Pragovi na javnoj stranici dana:**
   - odgovori s našeg popisa (YAML) prikazuju se uvijek, i ako ih je dao samo jedan igrač;
   - odgovor koji je utipkao igrač, a moderator naknadno priznao, javno tek kad ga da **najmanje 3 različita igrača** ili kad je dodan u stalni popis (Dauerhaft);
   - presjeci (smjerovi, radar, Streckenmeister, vozila): ćelija ispod **5** → „< 5“;
   - ispod **20** službenih vožnji dana: samo stanice, karta i pitanja, bez statistike („Zu wenig Fahrten für eine Statistik“).
   - Pragove provodi baza (funkcija za javne podatke dana), ne preglednik.
   - Postoci uz odgovore tek od **50** službenih vožnji po pitanju i smjeru (isto kao rijetkost).
3. **URL ostaje s `/de/`** – kasnije dolaze zasebne mreže za AT i CH.
4. **Javne stranice dana: varijanta C** – Cloudflare Worker (isti Worker koji služi statičnu igru) složi HTML na zahtjev iz podataka u bazi, uz Cloudflare cache. Stranica za jučer postoji od 00:05 (nakon ponoćnog posla); tijekom dana +1 kratki cache i napomena „Stand: HH:MM, kann sich noch ändern“; od 00:05 dana +2 zamrznuta i trajna. Za danas i budući dan 404. Worker čita bazu javnim (anon) ključem preko funkcije koja vraća samo zbirne podatke – tajni ključ u Workeru ne treba. *(Mijenja raniju odluku „Workeri s kodom nisu potrebni“.)*
5. **Osobni dio = okvir „Deine Fahrt“ na stranici dana** (nema zasebnog `/meine-reise`): preglednik ga učitava nakon stranice preko `fahrt` s tokenom, nikad nije u keširanom HTML-u; vidi ga samo tko je taj dan vozio; bez ID-a u URL-u; danas i jučer besplatno, stariji dani „🔒 mit Meine Fahrtenbuch“; Fahrtenbuch vodi na `/de/reisen/YYYY-MM-DD#deine-fahrt`.
6. **Javno se objavljuje samo 5 najčešćih odgovora po pitanju** (najmanje vrijede); rijetki i skupi odgovori nikad javno.
7. **Igrač vidi svoje vožnje i svoje odgovore s vrijednošću, a za svaku svoju vožnju i konačni popis priznatih odgovora** na pitanja te vožnje (danas/jučer besplatno, stariji dani s Fahrtenbuchom).
8. **Svi odgovori na bilo koje pitanje iz povijesti = pretplata** (Meine Fahrtenbuch, Sprint 06).
9. **Cilj: pitanja se ne ponavljaju.** U pripremi popis od ~1400 pitanja (≈ 3 mjeseca); nova pitanja kad aplikacija zaživi.
10. **Puni popis priznatih odgovora za vlastitu vožnju tek kad je dan zatvoren** (od 00:05 sljedećeg dana; u kodu 00:15 – nakon zadnje moguće Rückfahrt, start do 23:30 + 45 min); za danas samo vlastiti odgovori sa statusom i trenutnom vrijednošću – da se popis ne prenosi igračima koji još nisu igrali.
11. **Editor-aplikacija je najvažniji alat nakon puštanja** – srce novih, zanimljivih pitanja (pitanja se ne ponavljaju).
12. **Navigacija:** „Stammtisch“ izlazi, ulazi „Reisen“; kartica „Statistik“ izlazi – osobna statistika seli na stranicu Fahrgast. Novo: Heute · Reisen · Karte · Mehr (+ 👤 Fahrgast).
13. **`/de/reisen` (početna):** Heute (trokut + „Jetzt spielen“) · Gestern unterwegs (+ „Deine Fahrt gestern“ ako je vozio) · Letzte Tage (7) · Archiv po mjesecima · **„Schwerste Frage gestern“** (pitanje na koje je najmanje igrača znalo ijedan odgovor, s postotkom) · Bahnhöfe tek sa Sprintom 05.
14. **Ekran nakon vožnje** (ideja s dokle.eu, vlastiti izgled, ne 1:1): rezultat; „weiter als X % der Fahrgäste“; histogram svih službenih vožnji dana s oznakom „Du“; brojevi ispod (hinter dir · vor dir · offizielle Fahrten heute · Durchschnitt · Bestwert) – broj igrača danas je važan svima; ispod detaljni odgovori s vrijednošću (puni popis tek kad je dan zatvoren, toč. 10).
15. **Tekst s uputama makne se s Heute** (zauzima mjesto, nakon 2 dana ga svi znaju) → zasebna stranica s uputama (poveznica iz Mehr/Fahrgast).
16. Potvrđeno 19. 11.: „Reisen“ u igri otvara stranicu Workera (`/de/reisen`), bez duplog prikaza u igri · histogram u % (rezultat igre), ne u km · histogram i „weiter als X %“ tek od 20 službenih vožnji dana (prije toga „Du bist unter den ersten N Fahrgästen heute“) · broj vožnji danas uživo na zahtjev · upute na zasebnoj stranici „So funktioniert's“ (Mehr, Fahrgast); kratka verzija na Heute samo dok igrač nema prvu službenu vožnju, zatim samo „?“; ljestvica vozila ostaje.
17. **Po pitanju igrač kandidira najviše JEDAN nepriznati odgovor za ulazak na popis – sam bira koji** (bez „Perle des Tages“ nema zabune). Ostali nepriznati pokušaji ne idu u red za pregled (manje posla za moderaciju, nema nagađanja „deset odgovora, jedan će proći“). Mijenja 03a (red za pregled), 03b (preračun: umjesto „prvi priznati pokušaj po vremenu“ vrijedi kandidirani), 03d (tekst u igri) i admin.
    - bira se **nakon vožnje** u detaljnim odgovorima (gumb „Zur Prüfung einreichen“; nakon odabira ostali pokušaji pitanja zaključani); u igri tekst „Nicht auf der Liste – nach der Fahrt kannst du eine Antwort zur Prüfung einreichen.“;
    - **samo jedan nepriznati upis na pitanju → automatski kandidat**;
    - **pitanje s pogođenim poljem → nema kandidata** (pogođeno polje ostaje, 03b);
    - **rok: do kraja dana igre (23:59 Europe/Berlin), samo službena vožnja.**

## Plan provedbe (19. 11. 2026)

Redoslijed: najprije promjene na temeljima iz Sprinta 03 (04a, 04b), zatim podaci (04c), zatim igra (04d, 04e), na kraju Worker (04f). Nakon svakog koraka Claude piše što Kresimir postavlja (SQL, deploy) i što testira; testove Claude ne pokreće.

| Korak | Što | Gdje |
|---|---|---|
| **04a – jedan kandidat po pitanju** | Migracija: oznaka kandidata na pokušaju; okidač u red za pregled stavlja samo kandidate; automatski kandidat kad je na pitanju samo jedan nepriznati upis i polje nije pogođeno; preračun (03b) uzima kandidata umjesto „prvog priznatog po vremenu“. Akcija `kandidat` u `fahrt` (provjere: vlastita službena vožnja, dan još traje, polje nije pogođeno, jedan po pitanju – jedinstvenost u bazi). U igri: novi tekst kod neprepoznatog upisa, gumb „Zur Prüfung einreichen“ u detaljnim odgovorima. | `supabase/migrations`, `functions/fahrt`, `web/components/Spiel.tsx`, `web/lib/server.ts` |
| **04b – puni popis tek za zatvoren dan** | `fahrt` za danas vraća pitanja bez punih popisa odgovora (samo vlastiti odgovori, status, vrijednost); za zatvoren dan (od 00:05 sljedećeg dana) puni popis priznatih odgovora. Igra: Fahrtenbuch danas bez „alle gültigen Antworten“. | `functions/fahrt`, `Spiel.tsx` |
| **04c – javni podaci u bazi** | Histogram rezultata u `daily_summary`; funkcije za javne podatke (anon, samo zbirno, pragovi 3/5/20/50 u bazi): `reisen_tag(datum)` (stanice, pitanja, 5 najčešćih po pitanju, statistika, „Schwerste Frage“), `reisen_uebersicht()` (danas, jučer, zadnjih 7, arhiva). Akcija `tagesstand` (uživo: broj vožnji danas, histogram, prosjek, najbolji). | `supabase/migrations`, `functions/fahrt` |
| **04d – ekran nakon vožnje** | Rezultat; „weiter als X % der Fahrgäste“ + histogram s „Du“ (od 20 vožnji, prije „Du bist unter den ersten N …“); brojevi (hinter dir · vor dir · offizielle Fahrten heute · Durchschnitt · Bestwert); ispod detaljni odgovori s vrijednošću i kandidatom (04a). | `Spiel.tsx`, `Teile.tsx`, CSS |
| **04e – navigacija i upute** | Stammtisch van; „Reisen“ vodi na `/de/reisen`; kartica Statistik van → osobna statistika na Fahrgast; stranica „So funktioniert's“ (Mehr, Fahrgast); na Heute kratke upute samo dok nema prve službene vožnje, zatim „?“. | `Navi.tsx`, `Ansichten.tsx`, `Fahrgast.tsx`, `Spiel.tsx` |
| **04f – Worker** | `B_App/worker/`: jedan Worker služi statičnu igru (`web/out`) i slaže `/de/reisen`, `/de/reisen/YYYY-MM-DD`, `sitemap.xml`, `robots.txt` iz 04c (anon ključ). Isto zaglavlje/navigacija; naslov i opis po danu, kanonski URL, ‹ Vortag · Folgetag ›; `noindex` ispod 20 vožnji; 404 za danas i budućnost; cache (dan +1 kratko, od dana +2 dugo). Okvir „Deine Fahrt“ učitava preglednik preko `fahrt` s tokenom (nikad u keširanom HTML-u); stariji dani „🔒 mit Meine Fahrtenbuch“. Lokalni test `npx wrangler dev`; objava na wieweit.com → posao prije objave. | `B_App/worker/` (novo) |
| **04g – ostaci glasanja** | Ukloniti „Lustig“ iz admina i polje `lustig` iz LLM formata (03g). | `admin/`, migracija |
| **04h – dokumentacija** | `supabase/README.md`, `admin/README.md`, `B_App/CLAUDE.md`, stanje u ovom dokumentu i README tablici; popis za ručni test. | |

## Informacijska arhitektura

### `/de/reisen`

Početna stranica Reisen sadrži:

- današnji trokut i ulaz u igru;
- istaknutu karticu `Gestern unterwegs`;
- osobni današnji/jučerašnji rezultat ako postoji;
- posljednja putovanja;
- ulaz u arhivu po datumu;
- ulaz u katalog stanica;
- zanimljive odgovore i aktualno glasanje.

### `/de/reisen/YYYY-MM-DD`

Javna, indeksabilna i trajna stranica cijele aplikacije za određeni dan. Ne prikazuje pojedinačni identitet.

### `/de/reisen/YYYY-MM-DD/meine-reise`

Privatna stranica određena sesijom. Nema korisničkog ID-a u URL-u. Mora imati `noindex`, privatno cacheiranje i provjeru prava na serveru.

## Javna dnevna stranica

Stranica za jučer treba sadržavati samo podatke koji su dovoljno stabilni i sigurni:

1. datum, tri istaknute stanice i karta trokuta;
2. tri para ruta i šest mogućih smjerova;
3. broj službenih vožnji i raspodjela izbora;
4. Hinfahrt/Rückfahrt pokazatelje;
5. najčešće odgovore;
6. najrjeđe priznate odgovore uz prag anonimnosti;
7. moderirane najsmješnije odgovore (kandidate i pobjednika „Perle des Tages“);
8. najčešće završne stanice, polja ili vozila ako ne otkrivaju pojedinca;
9. poveznice na tri stanice;
10. vrijeme posljednjeg preračuna i napomenu da se podaci mogu naknadno korigirati.

**Javno se nikad ne pokazuje tko je gdje putovao – svatko vidi isključivo svoje dionice; javno samo zbirni podaci** (odluka Kresimira 18. 11. 2026).

Za vrlo male uzorke ne prikazivati rijedak odgovor ili precizan presjek koji se može povezati s osobom. Definirati prag, npr. najmanje 5 službenih pojavljivanja za detaljni presjek; konkretan prag potvrditi pravno i produktno.

## Privatna osobna stranica

Za službenu vožnju prikazati:

- polazište, odredište i putanju;
- odgovore i status priznanja;
- rezultat prije/poslije eventualnog preračuna;
- osvojena polja, prijeđene stanice, vozilo i završnu stanicu;
- Hinfahrt i Rückfahrt kao jednu cjelinu;
- usporedbu s agregatom bez otkrivanja drugih igrača;
- osobne smiješne odgovore, primljene glasove i pobjede;
- jasnu oznaku `offizielle Fahrt`.

Ako nije igrao, ne izmišljati praznu vožnju; ponuditi javni pregled dana. Replay se ne prikazuje.

## Glasanje za najsmješnije odgovore

**Naziv u igri: „Perle des Tages“** – pobjednik glasanja (odluka Kresimira 18. 11. 2026). Kandidati su uglavnom krivi odgovori odobreni kao sigurni; smije se glasati za vlastiti odgovor, jedan glas po danu (odluke 17. 11. 2026).

### Izvor kandidata

Kandidat mora:

- potjecati iz prve službene dnevne igre;
- biti odgovor jučerašnjeg dana **koji nije bio na našem popisu**; od tih je smiješan svaki koji moderator tako procijeni (odluka Kresimira 18. 11. 2026). Neki mogu biti i naknadno priznati – doraditi kad igra zaživi. U pravilu je to krivi odgovor, npr. „Papa“ za lik iz Gospodara prstenova ili „Makarska“ za hrvatski grad na S koji nije na moru. Ne mora biti prihvaćen kao točan;
- proći zasebno moderatorsko odobrenje za javnu objavu (*odluka Kresimira 17. 11. 2026*);
- biti siguran, bez osobnih podataka, reklame, mržnje i identifikacijskih elemenata;
- pripadati jučerašnjem datumu prije zaključavanja liste kandidata.

### Glas

- **Jedan glas po identitetu i danu** (odluka Kresimira 17. 11. 2026).
- Baza nameće jedinstvenost glasa, ne samo preglednik.
- Korisnik ne smije moći glasati nakon zatvaranja.
- **Smije se glasati i za vlastiti odgovor** (odluka Kresimira 17. 11. 2026).
- Brojač može biti približno live, ali autoritativan je zapis baze.

### Zatvaranje

Glasanje traje tijekom dana +1 i zatvara se u ponoć prema službenoj vremenskoj zoni igre. Pobjednik i konačni broj glasova postaju trajni dio javne stranice. Neriješen rezultat mora imati unaprijed definirano pravilo, npr. zajednički pobjednici ili ranije odobren kandidat; preporuka su zajednički pobjednici radi transparentnosti.

### Osobne statistike

Voditi odvojeno:

- broj korisnikovih odgovora koji su proglašeni smiješnima/uvršteni;
- ukupan broj primljenih glasova;
- broj dnevnih pobjeda.

Ne spajati ova tri značenja u jedan nejasan brojač.

## Dnevni posao objave

Nakon ponoći:

1. zatvoriti prethodno glasanje;
2. zamrznuti pobjednike;
3. izgraditi ili osvježiti jučerašnju javnu stranicu;
4. pripremiti kandidate za novo glasanje;
5. provjeriti agregate i minimalne pragove;
6. ažurirati sitemap i Reisen arhivu;
7. zabilježiti uspjeh ili alarmirati operatera.

Objava mora biti ponovljiva bez duplikata.

## UI i ton

Reisen ne smije izgledati kao suhi admin izvještaj. Tri stanice čine priču dana. Koristiti kartu, kratke činjenice, zanimljive odgovore i jasan prijelaz između `Heute`, `Gestern` i arhive. Igra ostaje najistaknutija akcija.

## Testovi i prihvaćanje

- Javni URL radi bez prijave i ne sadrži privatni ID ili sirovi neodobren odgovor.
- Privatni URL za dvije različite sesije vraća različite osobne podatke bez promjene URL-a.
- Neovlašteni pristup tuđoj vožnji nije moguć.
- Danas i jučer osobno su besplatni.
- Kandidat iz replaya ili odgovor bez odobrenja „Lustig – darf öffentlich“ ne može u glasanje (status točnosti nije važan).
- Dupli glas odbija baza.
- Ponoćni posao je idempotentan i ispravno rješava ljetno/zimsko vrijeme.
- Naknadni preračun osvježava statistike, ali ne mijenja zatvoren popis/pobjednika glasanja.
- `Stammtisch` je uklonjen iz glavne navigacije ili preusmjeren na Reisen.
- Prazna, mala i vrlo velika dnevna populacija imaju smislen prikaz.

## Izvan opsega

Kompletna naplata i sve trajne stranice stanica. Reisen može najprije koristiti ograničeni skup kartica, ali URL i podatkovni ugovor moraju biti konačno oblikovani.

## Stanje provedbe

| Korak | Stanje | Datum |
|---|---|---|
| 04a – jedan kandidat po pitanju | ✅ napravljeno (tsc, deno check, SQL parser); čeka postavljanje i ručni test | 19. 11. 2026 |
| 04b – puni popis tek za zatvoren dan | ✅ napravljeno (tsc, deno check); čeka deploy funkcije i ručni test | 19. 11. 2026 |
| 04c – javni podaci u bazi | ✅ napravljeno; sve migracije (02 → 04c) i funkcije provjerene na lokalnom Postgresu 16 s testnim podacima; čeka postavljanje | 19. 11. 2026 |
| 04d – ekran nakon vožnje | ✅ napravljeno (tsc); čeka ručni test (bez novog SQL-a; treba 04c + deploy funkcije) | 19. 11. 2026 |
| 04e – navigacija i upute | ✅ napravljeno (tsc); čeka ručni test | 19. 11. 2026 |
| 04f – Worker | ✅ napravljeno i provjereno u kontejneru; **Kresimir: lokalno radi** (`npm run build` + `npm run dev`, 19. 11.) | 19. 11. 2026 |
| 04g – ostaci glasanja | ✅ admin bez gumba „Lustig“, LLM format `ID|art|Antwort|sicher|Grund` (stari s ja/nein se još prihvaća); stupci u bazi ostaju | 19. 11. 2026 |
| 04h – dokumentacija | ✅ `supabase/README.md` (04a–04c), `admin/README.md`, `worker/README.md`, `B_App/CLAUDE.md`, ovaj dokument; popis za ručni test u odjeljku niže | 19. 11. 2026 |

**04a – datoteke:** `supabase/migrations/Done/20261119100000_sprint04a_kandidat.sql` (okidač prije upisa `journey_answers_kandidat`,
`kandidat_eintragen`, novo tijelo `answer_entries_from_answer`, `kandidat_waehlen`), `supabase/functions/fahrt/index.ts`
(akcija `kandidat`, `kandidatur` u odgovoru, `eingabeNeu`), `web/lib/typen.ts` (`Ergebnis.kandidatur`), `web/lib/server.ts`
(`serverKandidat`), `web/components/Spiel.tsx` (tekst kod neprepoznatog upisa, `Kandidatur` u popisu odgovora), `web/app/globals.css`.

**04b – datoteke:** `supabase/functions/fahrt/index.ts` (`tagAbgeschlossen`, `nurEigene` u `fahrtAntwort`: do 00:15 sljedećeg dana
pitanja nose samo vlastiti odgovor + `anzahl_antworten`), `web/lib/typen.ts` (`Frage.nur_eigene`), `web/components/Spiel.tsx`
(`fuellen`, tekstovi „… nach Mitternacht“, bez pretrage dok popis nije pun). Baza nije mijenjana.

**04c – datoteke:** `supabase/migrations/Done/20261119120000_sprint04c_reisen.sql` (`reisen_konst`, `reisen_offen`, `reisen_zelle`,
`reisen_histogramm`, `reisen_vergleich`, `tagesstand`, `reisen_fragen`, `reisen_schwerste`, `reisen_tag`, `reisen_archiv`,
`reisen_uebersicht`), `supabase/functions/fahrt/index.ts` (akcija `tagesstand`), `web/lib/server.ts` (`serverTagesstand`).
Razlike od plana: histogram se ne sprema u `daily_summary` nego računa uživo (prati preračune); dan je javan od 00:15
(isto kao 04b i `game_date_open`); histogram posebno za Hin i Rück (Rück na stranici dana tek od 20 Rückfahrten).

**04d – datoteke:** `web/components/Vergleich.tsx` (novo: „Im Vergleich“, kartice Hin/Rück – odluka Kresimira 19. 11. 2026;
nakon Hinfahrta samo Hin), `web/components/Spiel.tsx` (na ekranu prije Rückfahrta i u Tagesbilanz), `web/app/globals.css`.
Ispod 20 vožnji: „Du bist unter den ersten N Fahrgästen heute“; „Nur zum Spaß“ se uspoređuje, ali nije u statistici.
Detaljni odgovori s vrijednošću i kandidatom već su u Fahrtenbuchu (04a/04b).

**04e – datoteke:** `web/components/Navi.tsx` (Heute · Reisen · Karte · Mehr; Reisen = poveznica `REISEN_URL`, zadano `/de/reisen/`,
lokalno `NEXT_PUBLIC_WIEWEIT_REISEN_URL`), `web/components/Ansichten.tsx` (Statistik i Stammtisch van; `FahrtenListe`, `StatistikTeil`,
`RegelnAnsicht` „So funktioniert's“, `RegelnKnopf`; Mehr: gumb umjesto pravila), `web/components/Fahrgast.tsx` (Ø pro Tag, Bester Tag,
km² gesamt, „Deine Fahrten“ iz službenih vožnji; lokalno statistika iz preglednika; gumb uputa), `web/components/Konto.tsx` (`HilfeKnopf` ❓),
`web/components/Teile.tsx` i `Spiel.tsx` (❓ u svim zaglavljima; kratke upute na Heute samo dok nema nijedne vožnje; „Regeln“ okvir uklonjen;
`?ansicht=karte|mehr|fahrgast|regeln` za povratak sa stranica Workera), `web/app/globals.css`.

**04f – datoteke:** `B_App/worker/` (novo): `wrangler.jsonc` (assets `../web/out`, `SUPABASE_URL`, `INDEXIEREN` = `"0"`), `package.json`,
`scripts/vorbereiten.mjs` (`src/daten.json` iz igre, `.dev.vars` s javnim ključem), `scripts/deploy.mjs`, `src/index.ts` (rute, cache),
`src/seiten.ts` (HTML: `/de/reisen/`, dan, arhiva, 404, sitemap, robots; karta trokuta SVG), `src/stil.ts`, `src/klient.ts`
(„Deine Fahrt“ u pregledniku), `README.md`. Do objave sve `noindex` + `robots.txt` Disallow. „Gestern unterwegs“ → „Zuletzt
unterwegs“ ako jučer nije bilo dana. Prava za starije dane (Fahrtenbuch) samo u pregledniku do Sprinta 06 (upisano u posao prije objave).

## Popis za ručni test – cijeli Sprint 04 (Kresimir)

Postavljanje: migracije 04a i 04c u SQL Editoru, deploy funkcije `fahrt`, `npm run build` u `web/`, `npm run dev` u `worker/`.

1. **Kandidat (04a):** pitanje s jednim krivim upisom → automatski „Eingereicht“; s više krivih → gumbi, jedan izbor, ostali „Nicht eingereicht“; prvo krivo pa točno → ništa; u adminu samo kandidati; priznanje → „✓ anerkannt“ i preračun.
2. **Puni popis (04b):** danas samo vlastiti odgovor i „… nach Mitternacht“; prošli dan (Testmodus) puni popis s pretragom.
3. **Im Vergleich (04d):** nakon Hinfahrta i u Tagesbilanz; ispod 20 vožnji „unter den ersten N“; kartice Hin/Rück.
4. **Navigacija i upute (04e):** Heute · Reisen · Karte · Mehr; ❓ → So funktioniert's; Fahrgast s 9 pločica i „Deine Fahrten“; Heute bez dugog teksta (osim novog uređaja).
5. **Reisen (04f, localhost:8787):** početna, stranica jučerašnjeg dana (karta, pitanja; ispod 20 vožnji bez statistike), arhiva, 404 za danas, okvir „Deine Fahrt“ (vožnja odvožena na 8787), povratak u igru.
6. **Admin (04g):** nema gumba „Lustig“; LLM prompt bez polja ja/nein; „Anwenden“ radi s novim formatom.
7. Svijetla/tamna tema, mobitel/računalo.

